#!/usr/bin/env python3
"""Copy reviewed keyword pages from the m3 staging area into content/kw/ (the input of tools/site_pages.py).

A page is imported only when its verdict is "publish", it passes lumen8-cleared/lint_l8.py (no [CHECK]/[DATA] left,
no unsourced number, banned word or bad link) and it is not on HOLD. Editor notes are stripped.

  python tools/import_kw.py [STAGING]     (default C:/Users/louie/scratch/m3-keyword-pages)
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STAGE = Path(sys.argv[1] if len(sys.argv) > 1 else "C:/Users/louie/scratch/m3-keyword-pages")
CLEARED = STAGE / "lumen8-cleared"
OUT = ROOT / "content" / "kw"
sys.stdout.reconfigure(encoding="utf-8")
# Bahasa Indonesia pages: lint-clean, but the reviewer found machine-translation debris (stray Chinese tokens, mixed
# English) in them; they wait for a native speaker's read before they are indexed.
HOLD = {"l8-031": "Bahasa: native review", "l8-032": "Bahasa: native review", "l8-033": "Bahasa: native review",
        "l8-035": "Bahasa: native review",
        # tool-copy pages written for an on-page calculator the site does not have yet
        "l8-003": "tool copy: describes a calculator that is not built", "l8-018": "tool copy: describes a calculator that is not built",
        "l8-022": "tool copy: describes a calculator that is not built"}

index = {r["id"]: r for r in json.loads((STAGE / "lumen8" / "index.json").read_text(encoding="utf-8"))}
OUT.mkdir(parents=True, exist_ok=True)
done, skipped = [], []
for v in sorted((CLEARED / "verdicts").glob("l8-*.json")):
    verdict = json.loads(v.read_text(encoding="utf-8"))
    pid = v.stem
    if verdict.get("verdict") != "publish":
        skipped.append((pid, "dropped: " + verdict.get("reason", "")[:120]))
        continue
    if pid in HOLD:
        skipped.append((pid, "held: " + HOLD[pid]))
        continue
    lint = subprocess.run([sys.executable, "-I", str(CLEARED / "lint_l8.py"), pid], capture_output=True, text=True)
    if lint.returncode:
        skipped.append((pid, "lint failed: " + lint.stdout.strip().replace("\n", " ")[:200]))
        continue
    page = json.loads((CLEARED / f"{pid}.json").read_text(encoding="utf-8"))
    for k in ("notes_for_editor", "editor"):
        page.pop(k, None)
    spec = index[pid]
    page.update({"id": pid, "url": spec["url"], "lang": spec["lang"], "type": spec["type"]})
    (OUT / f"{pid}.json").write_text(json.dumps(page, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    done.append(pid)
for f in OUT.glob("l8-*.json"):
    if f.stem not in done:
        f.unlink()
print(f"import_kw: {len(done)} imported")
for pid, why in skipped:
    print(f"  {pid}: {why}")
