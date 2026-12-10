#!/usr/bin/env python3
"""Version the site's own CSS and JS URLs by content, so a deploy reaches visitors at once.

Cloudflare keeps lumen8.ai's static files at the edge for hours (Cache-Control max-age=14400 seen on 2026-12-10),
while the HTML is not cached. Every reference to a local stylesheet or script therefore carries ?v=<first 8 hex of
the file's SHA-1> (line endings folded to LF, so a Windows checkout and the deploy archive agree): a changed file
gets a new URL, an unchanged one keeps its cache.

  stamp(html) -> html             used by the page generators (through email_off.wrap) on their output
  python tools/asset_version.py   stamps every tracked HTML page in place (run after editing a CSS or JS file)
tools/check.py fails when a page points at an outdated version.
"""
from __future__ import annotations

import hashlib
import re
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REF = re.compile(r'((?:href|src)=")(/[A-Za-z0-9_./-]+\.(?:css|js))(?:\?v=[0-9a-f]*)?(")')


@lru_cache(maxsize=None)
def version(path: str) -> str | None:
    f = ROOT / path.lstrip("/")
    if not f.is_file():
        return None
    return hashlib.sha1(f.read_bytes().replace(b"\r\n", b"\n")).hexdigest()[:8]


def stamp(text: str) -> str:
    def fix(m: re.Match) -> str:
        v = version(m.group(2))
        return m.group(0) if v is None else f"{m.group(1)}{m.group(2)}?v={v}{m.group(3)}"
    return REF.sub(fix, text)


def main() -> None:
    files = subprocess.run(["git", "ls-files", "*.html"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
    n = 0
    for rel in files:
        p = ROOT / rel
        s = p.read_text(encoding="utf-8")
        t = stamp(s)
        if t != s:
            p.write_bytes(t.encode("utf-8"))
            n += 1
    print(f"asset_version: {n} page(s) updated")


if __name__ == "__main__":
    sys.exit(main())
