#!/usr/bin/env python3
"""Copy reviewed keyword pages from the m3 staging area into content/kw/ (the input of tools/site_pages.py).

A page is imported only when its verdict is "publish", it passes lumen8-cleared/lint_l8.py (no [CHECK]/[DATA] left,
no unsourced number, banned word or bad link) and it is not on HOLD. Editor notes are stripped.

  python tools/import_kw.py [STAGING]     (default C:/Users/louie/scratch/m3-keyword-pages)
"""
from __future__ import annotations

import json
import re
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
        "l8-035": "Bahasa: native review"}
# l8-003, l8-018 and l8-022 (tool copy) were held until their calculators existed; they now render with the forms in
# tools/calculators.py and js/calc.js.

# wave 1 ids are l8-NNN (lumen8/index.json); wave 2 ids are lum2-NNN (wave2/lumen8/index.json, staged into lumen8-cleared
# by lumen8-cleared/stage_wave2.py). Wave-2 Bahasa pages and pages with an open [CHECK] are not staged yet.
WAVES = [("l8-", STAGE / "lumen8" / "index.json"), ("lum2-", STAGE / "wave2" / "lumen8" / "index.json")]
index = {r["id"]: r for _, f in WAVES for r in json.loads(f.read_text(encoding="utf-8"))}
OUT.mkdir(parents=True, exist_ok=True)
done, skipped = [], []
for v in sorted(f for pre, _ in WAVES for f in (CLEARED / "verdicts").glob(pre + "*.json")):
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
# 2026-12-04 clearing round: READY pages in clear-2026-12-04/<w1|w2>/lumen8/<id>.json (REPORT-2026-12-04.md), each with
# 0 markers and a clean lint (clear-2026-12-04/lint_page.py). Held: pages the 2026-12-02 review dropped whose flaw the
# clearing did not fix, and Bahasa pages (no /id/ section yet; machine-translation debris in four of them).
CLEAR = STAGE / "clear-2026-12-04"
HOLD_1204 = {
    "l8-049": "definition still describes a subsidy floor (bid minus benchmark), the flaw the 12-02 review dropped it for",
    "l8-052": "Bahasa glossary still garbled ('adalahirmation facilities')",
    "lum2-014": "Bahasa: native review (no /id/ section on the site yet)",
    "lum2-015": "Bahasa: stray Chinese text", "lum2-016": "Bahasa: stray Chinese text",
    "lum2-017": "Bahasa: stray Chinese text", "lum2-019": "Bahasa: stray Chinese text",
}
report = (STAGE / "REPORT-2026-12-04.md").read_text(encoding="utf-8") if (STAGE / "REPORT-2026-12-04.md").exists() else ""
sec = report.split("## Lumen8\n", 1)[1].split("\n## ", 1)[0] if "## Lumen8\n" in report else ""
ready = sec.split("### READY", 1)[1].split("\n### ", 1)[0] if "### READY" in sec else ""
for wave, pid in re.findall(r"^- (w[12]) `([^`]+)`", ready, re.M):
    if pid in done:
        continue
    if pid in HOLD_1204:
        skipped.append((pid, "held: " + HOLD_1204[pid]))
        continue
    src = CLEAR / wave / "lumen8" / f"{pid}.json"
    lint = subprocess.run([sys.executable, "-X", "utf8", "-I", str(CLEAR / "lint_page.py"), wave, "lumen8", pid, str(src)],
                          capture_output=True, text=True, encoding="utf-8")
    if lint.returncode:
        skipped.append((pid, "lint failed: " + lint.stdout.strip().replace("\n", " ")[:200]))
        continue
    page = json.loads(src.read_text(encoding="utf-8"))
    for k in ("notes_for_editor", "editor"):
        page.pop(k, None)
    spec = index[pid]
    page.update({"id": pid, "url": spec["url"], "lang": spec["lang"], "type": spec["type"]})
    (OUT / f"{pid}.json").write_text(json.dumps(page, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    done.append(pid)
for f in [f for pre, _ in WAVES for f in OUT.glob(pre + "*.json")]:
    if f.stem not in done:
        f.unlink()
print(f"import_kw: {len(done)} imported")
for pid, why in skipped:
    print(f"  {pid}: {why}")
