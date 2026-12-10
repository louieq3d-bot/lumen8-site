#!/usr/bin/env python3
"""Keep Cloudflare's Email Address Obfuscation off our addresses.

Cloudflare rewrites every visible address and mailto link into /cdn-cgi/l/email-protection#..., which needs its own
decoder script and 404s for visitors and crawlers without it (seen 2026-12-01). The zone setting stays as it is; we
wrap each mailto link (and any bare address in text) in <!--email_off-->...<!--/email_off-->, which Cloudflare skips.

  wrap(html) -> html            used by tools/pages.py and tools/help_pages.py on their output
  python tools/email_off.py     applies it to the hand-written pages (index, modules, utility-scale, ...)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from asset_version import stamp  # noqa: E402  (generated pages also get content-versioned CSS/JS URLs)

ON, OFF = "<!--email_off-->", "<!--/email_off-->"
ANCHOR = re.compile(r'<a\b[^>]*href="mailto:[^"]*"[^>]*>.*?</a>', re.S)
ADDR = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+")
SKIP = re.compile(r"(?s)<!--email_off-->.*?<!--/email_off-->|<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->|<[^>]*>")


def wrap(text: str) -> str:
    text = re.sub(re.escape(ON) + r"(.*?)" + re.escape(OFF), r"\1", text, flags=re.S)  # idempotent: unwrap first
    text = ANCHOR.sub(lambda m: ON + m.group(0) + OFF, text)
    out, i = [], 0
    for m in SKIP.finditer(text):                      # bare addresses in text nodes only
        out.append(ADDR.sub(lambda a: ON + a.group(0) + OFF, text[i:m.start()]))
        out.append(m.group(0))
        i = m.end()
    out.append(ADDR.sub(lambda a: ON + a.group(0) + OFF, text[i:]))
    return stamp("".join(out))


def exposed(text: str) -> list[str]:
    """Addresses Cloudflare would still rewrite (outside email_off, scripts and attributes of wrapped links)."""
    t = re.sub(r"(?s)<!--email_off-->.*?<!--/email_off-->|<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->", " ", text)
    hits = re.findall(r'href="mailto:[^"]*"', t)
    hits += ADDR.findall(re.sub(r"<[^>]*>", " ", t))
    return hits


HAND_WRITTEN = ["index.html", "modules.html", "utility-scale.html", "rural-electrification.html", "investors.html"]

if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent
    for name in sys.argv[1:] or HAND_WRITTEN:
        p = root / name
        s = p.read_text(encoding="utf-8")
        w = wrap(s)
        if w != s:
            p.write_text(w, encoding="utf-8", newline="\n")
            print("wrapped", name)
