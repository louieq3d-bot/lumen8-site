#!/usr/bin/env python3
"""Static checks for lumen8.ai, run by tools/deploy.sh before anything ships (CORE-27 local test gate).

Checks: every top-level page has a title, a description and a canonical that matches its own URL; every internal link
and asset resolves to a file in the repo; every sitemap URL exists; every public page links the legal set in its footer;
the legal pages never name Dutch law (owner rule, 2026-11-20); no retired or foreign brand name appears on a page
(ESS-QA-07); the generated pages are up to date with tools/pages.py;
tokens.css is loaded before site.css everywhere and assets/brand/lumen8/tokens.json mirrors it (--write-tokens refreshes it). With --require-seller, any
"[pending registration: ...]" marker left on a page fails (use at launch, once the company is registered).

Run from the repo root: python tools/check.py [--require-seller]
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
PAGES = sorted(p for p in ROOT.glob("*.html"))
REDIRECT_STUBS = {"agrivoltaics.html"}  # noindex redirect stubs to heliofield.io
PRIVATE = {"investors.html", "404.html"}  # investor room and the 404 page (both noindex): no canonical required
LEGAL = ["legal.html", "terms.html", "privacy.html", "dpa.html", "subprocessors.html", "refunds.html", "imprint.html"]
BANNED_BRANDS = re.compile(r"SonoAtlas|Deep Time|Ampowr|Helioflux", re.I)
DUTCH_LAW = re.compile(r"Dutch law|laws? of the Netherlands|Netherlands law|courts? (of|in) Amsterdam", re.I)

errors: list[str] = []


# re-score 2026-12-14 (P1-1): the homepage said "planned, not offered yet" while 14 other pages sold it as a fact
OVERCLAIMS = re.compile(r"(?:is|are) re-observed by satellite|annual result is signed|measured, signed and reported|"
                        r"prove it from orbit|satellites keep watching|signed dossier|with every result signed", re.I)


def err(msg: str) -> None:
    errors.append(msg)


def visible(text: str) -> str:
    text = re.sub(r"(?s)<(script|style)\b.*?</\1>", " ", text)
    text = re.sub(r"(?s)<!--.*?-->", " ", text)
    return re.sub(r"<[^>]+>", " ", text)


def lf_bytes(p: Path) -> bytes:
    """File bytes with CRLF folded to LF: a Windows checkout (core.autocrlf) has CRLF, the generators write LF."""
    return p.read_bytes().replace(b"\r\n", b"\n")


def resolves(href: str) -> bool:
    path = urlparse(href).path
    if not path or path == "/":
        return True
    target = ROOT / path.lstrip("/")
    return target.is_file() or (target / "index.html").is_file()


for page in PAGES:
    name = page.name
    s = page.read_text(encoding="utf-8")
    if name in REDIRECT_STUBS:
        continue
    if not re.search(r"<title>[^<]{10,}</title>", s):
        err(f"{name}: missing or short <title>")
    if not re.search(r'<meta name="description" content="[^"]{40,}"', s):
        err(f"{name}: missing meta description")
    want = "https://lumen8.ai/" + ("" if name == "index.html" else name)
    m = re.search(r'<link rel="canonical" href="([^"]+)"', s)
    if name not in PRIVATE and (not m or m.group(1) != want):
        err(f"{name}: canonical {m.group(1) if m else None!r} != {want!r}")
    for href in re.findall(r'(?:href|src)="(/[^"#]*)', s):
        if href.startswith("//"):
            continue
        if not resolves(href):
            err(f"{name}: broken internal link {href}")
    if name != "investors.html" and 'class="foot-legal"' not in s:
        err(f"{name}: footer lacks the legal links")
    v = visible(s)
    if OVERCLAIMS.search(s):
        err(f"{name}: claims satellite-verified or signed impact, which is planned, not offered: {OVERCLAIMS.search(s).group(0)}")
    if BANNED_BRANDS.search(v):
        err(f"{name}: retired/foreign brand name on the page: {BANNED_BRANDS.search(v).group(0)}")
    if "[pending registration:" in v:
        err(f"{name}: visible [pending registration] placeholder (tools/pages.py renders interim wording instead)")
    if "--require-seller" in sys.argv and "pending registration:" in s:
        err(f"{name}: seller details still pending")

for name in LEGAL + ["studies.html"]:
    p = ROOT / name
    if not p.is_file():
        err(f"{name}: missing")
        continue
    if DUTCH_LAW.search(visible(p.read_text(encoding="utf-8"))):
        err(f"{name}: names Dutch law")

# The generated help centre (tools/help_pages.py): the same page checks, and never a draft or a [CHECK: ...] point.
# ... and the same for the generated module and keyword pages (tools/site_pages.py)
SUBDIRS = ["help", "modules", "guides", "glossary", "compare", "data", "insights", "id", "demo", "de", "fr", "it", "es", "nl"]
HELP = sorted(f for d in SUBDIRS if (ROOT / d).is_dir() for f in (ROOT / d).rglob("*.html"))
for page in HELP:
    name = page.relative_to(ROOT).as_posix()
    s = page.read_text(encoding="utf-8")
    want = "https://lumen8.ai/" + (name[:-len("index.html")] if name.endswith("/index.html") else name)
    m = re.search(r'<link rel="canonical" href="([^"]+)"', s)
    if not m or m.group(1) != want:
        err(f"{name}: canonical {m.group(1) if m else None!r} != {want!r}")
    if not re.search(r'<meta name="description" content="[^"]{40,}"', s):
        err(f"{name}: missing meta description")
    for href in re.findall(r'(?:href|src)="(/[^"#]*)', s):
        if not href.startswith("//") and not resolves(href):
            err(f"{name}: broken internal link {href}")
    if 'class="foot-legal"' not in s:
        err(f"{name}: footer lacks the legal links")
    v = visible(s)
    if OVERCLAIMS.search(s):
        err(f"{name}: claims satellite-verified or signed impact, which is planned, not offered: {OVERCLAIMS.search(s).group(0)}")
    if BANNED_BRANDS.search(v) or re.search(r"Amproteq|AmpiTOWER|AmpiLINK|AmpiScout", v, re.I):
        err(f"{name}: forbidden brand name on a help page")
    if "[CHECK" in v:
        err(f"{name}: unreviewed [CHECK] point published (fix help-src, re-run tools/help_pages.py)")
DEMO_LANGS = ("demo", "de", "fr", "it", "es", "nl", "id")
DEMO = [p for p in HELP if "generated by tools/demo_pages.py" in p.read_text(encoding="utf-8")]
SITE_GEN = [p for p in HELP if p.relative_to(ROOT).parts[0] != "help" and p not in DEMO] + [
    p for p in (ROOT / "mini-grids.html", ROOT / "carbon-impact.html") if p.is_file()]
if SITE_GEN or (ROOT / "content" / "kw").is_dir():
    before_site = {p: lf_bytes(p) for p in SITE_GEN}
    subprocess.run([sys.executable, str(ROOT / "tools" / "site_pages.py")], check=True, capture_output=True)
    for p, b in before_site.items():
        if not p.is_file() or lf_bytes(p) != b:
            err(f"{p.relative_to(ROOT).as_posix()}: out of date with tools/site_pages.py (re-run it and commit)")
    if len(list((ROOT / "modules").glob("*.html"))) < 7:
        err("modules/: fewer than 7 module pages")
# the interactive demo (tools/demo_pages.py): seven languages, each page lists all seven (and x-default) as hreflang
if (ROOT / "demo" / "index.html").is_file():
    before_demo = {p: lf_bytes(p) for p in DEMO}
    subprocess.run([sys.executable, str(ROOT / "tools" / "demo_pages.py")], check=True, capture_output=True)
    for p, b in before_demo.items():
        if not p.is_file() or lf_bytes(p) != b:
            err(f"{p.relative_to(ROOT).as_posix()}: out of date with tools/demo_pages.py (re-run it and commit)")
    if len(DEMO) != 7:
        err(f"demo pages: {len(DEMO)} found, expected 7 (en, de, fr, it, es, nl, id)")
    for p in DEMO:
        s = p.read_text(encoding="utf-8")
        langs = set(re.findall(r'<link rel="alternate" hreflang="([a-z-]+)"', s))
        if langs != {"en", "de", "fr", "it", "es", "nl", "id", "x-default"}:
            err(f"{p.relative_to(ROOT).as_posix()}: hreflang set incomplete: {sorted(langs)}")
# Bahasa Indonesia landing pages (tools/id_pages.py): up to date, and every pair links both ways by hreflang
ID_PAGES = [p for p in HELP if "generated by tools/id_pages.py" in p.read_text(encoding="utf-8")]
if ID_PAGES:
    before_id = {p: lf_bytes(p) for p in ID_PAGES}
    subprocess.run([sys.executable, str(ROOT / "tools" / "id_pages.py")], check=True, capture_output=True)
    for p, b in before_id.items():
        if not p.is_file() or lf_bytes(p) != b:
            err(f"{p.relative_to(ROOT).as_posix()}: out of date with tools/id_pages.py (re-run it and commit)")
    for p in ID_PAGES:
        s = p.read_text(encoding="utf-8")
        alt = dict((l, h) for l, h in re.findall(r'<link rel="alternate" hreflang="([a-z-]+)" href="([^"]+)"', s))
        en = alt.get("en", "")
        enp = urlparse(en).path
        f = ROOT / ("index.html" if enp == "/" else enp.lstrip("/") + ("index.html" if enp.endswith("/") else ""))
        back = f.read_text(encoding="utf-8") if f.is_file() else ""
        if f'hreflang="id" href="{alt.get("id")}"' not in back:
            err(f"{p.relative_to(ROOT).as_posix()}: English twin {enp or '?'} lacks hreflang id back to it")
if HELP:
    before_help = {p: lf_bytes(p) for p in HELP if p.relative_to(ROOT).parts[0] == "help"}
    subprocess.run([sys.executable, str(ROOT / "tools" / "help_pages.py")], check=True, capture_output=True)
    for p, b in before_help.items():
        if not p.is_file() or lf_bytes(p) != b:
            err(f"{p.relative_to(ROOT).as_posix()}: out of date with tools/help_pages.py (re-run it and commit)")
sm = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
for loc in re.findall(r"<loc>([^<]+)</loc>", sm):
    if not resolves(urlparse(loc).path or "/"):
        err(f"sitemap: {loc} does not exist")
for name in LEGAL + ["studies.html"]:
    if f"https://lumen8.ai/{name}" not in sm:
        err(f"sitemap: {name} missing")
# house rule: public copy never names a satellite, weather or map data source ("satellite", "from orbit", "global
# weather archives", "open map data" instead). API field names and format ids inside <code>/<pre> are contract, not copy.
DATA_SOURCES = re.compile(r"Sentinel-?\d|Copernicus|NASA|PVGIS|ERA5|\bEsri\b|Gridfinder|Global Solar Atlas|Open-?Meteo|"
                          r"Overpass|OpenStreetMap|\bOSM\b|Solargis|Meteonorm|Landsat|MODIS|\bSRTM\b|Maxar", re.I)
for p in PAGES + HELP:
    s = p.read_text(encoding="utf-8")
    if re.search(r'(?is)<meta\s+name="robots"\s+content="[^"]*noindex', s):
        continue
    # one h1, and no skipped heading level (accessibility; 2026-12-10)
    body = re.sub(r"(?s)<(script|svg|template)\b.*?</\1>", "", s)
    lv = [int(x) for x in re.findall(r"<h([1-6])\b", body)]
    if p.name != "404.html" and lv.count(1) != 1:
        err(f"{p.relative_to(ROOT).as_posix()}: {lv.count(1)} h1 headings (want 1)")
    for a, b in zip(lv, lv[1:]):
        if b > a + 1:
            err(f"{p.relative_to(ROOT).as_posix()}: heading level skips h{a} -> h{b}")
            break
    v = visible(re.sub(r"(?s)<(pre|code)\b.*?</\1>", " ", s))
    # Legal disclosure exception (2026-12-18, ESS-LEG-02): /subprocessors.html must name every third party the
    # visitor's browser contacts in the app, data providers included ("never name providers outside credits and
    # legal pages"). Only that one page is exempt.
    m = None if p.name == "subprocessors.html" else DATA_SOURCES.search(v)
    if m:
        err(f"{p.relative_to(ROOT).as_posix()}: names a data source in public copy: {m.group(0)}")
# internal folders must never be published (adversarial review P0-1, 2026-12-10): unreviewed help drafts, reviewer
# notes, listing copy and generator sources were live and indexable before these entries existed
cfg = (ROOT / "_config.yml").read_text(encoding="utf-8")
for internal in ("tools", "help-src", "marketing", "content", "assets/brand/lumen8/src"):
    if not re.search(rf"^\s*-\s*{re.escape(internal)}\s*$", cfg, re.M):
        err(f"_config.yml: '{internal}' missing from exclude (it would be published)")
rob = (ROOT / "robots.txt").read_text(encoding="utf-8")
for internal in ("/help-src/", "/marketing/", "/content/"):
    if f"Disallow: {internal}" not in rob:
        err(f"robots.txt: Disallow {internal} missing")
if not (ROOT / "llms.txt").is_file():
    err("llms.txt missing")

# generated pages must match their generator (someone edited the HTML instead of tools/pages.py)
before = {n: lf_bytes(ROOT / n) for n in LEGAL + ["studies.html", "404.html"] if (ROOT / n).is_file()}
subprocess.run([sys.executable, str(ROOT / "tools" / "pages.py")], check=True, capture_output=True)
for n, b in before.items():
    if lf_bytes(ROOT / n) != b:
        err(f"{n}: out of date with tools/pages.py (re-run it and commit)")

# design tokens (Brand & Design step 4): tokens.css is the one place colours and sizes are set; every page loads it
# before site.css; site.css never re-declares the theme blocks; assets/brand/lumen8/tokens.json mirrors tokens.css.
def token_sets(css: str) -> dict:
    out = {"night": {}, "day": {}, "responsive": []}
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    media_block = r"@media([^{]*)\{((?:[^{}]*\{[^{}]*\})*[^{}]*)\}"
    for media, inner in re.findall(media_block, css):          # screen-size overrides, kept apart from night and day
        for sel, body in re.findall(r"([^{}]+)\{([^}]*)\}", inner):
            out["responsive"].append({"media": media.strip(), "selector": sel.strip(), "tokens": dict(
                (k.strip(), v.strip()) for k, v in re.findall(r"(--[a-z0-9-]+)\s*:\s*([^;]+)", body))})
    css = re.sub(media_block, "", css)
    for sel, body in re.findall(r"([^{}]+)\{([^}]*)\}", css):
        side = "day" if ('data-theme="light"]' in sel and ":is(" not in sel) else "night"
        out[side].update((k.strip(), v.strip()) for k, v in re.findall(r"(--[a-z0-9-]+)\s*:\s*([^;]+)", body))
    return out


TOKENS_CSS, TOKENS_JSON = ROOT / "tokens.css", ROOT / "assets" / "brand" / "lumen8" / "tokens.json"
if not TOKENS_CSS.is_file():
    err("tokens.css missing")
else:
    sets = token_sets(TOKENS_CSS.read_text(encoding="utf-8"))
    want = {"name": "Lumen8 design tokens",
            "source": "tokens.css (lumen8-site root); do not edit by hand, run tools/check.py --write-tokens", **sets}
    if "--write-tokens" in sys.argv:
        TOKENS_JSON.write_text(json.dumps(want, indent=1) + "\n", encoding="utf-8")
    elif not TOKENS_JSON.is_file() or json.loads(TOKENS_JSON.read_text(encoding="utf-8")) != want:
        err("assets/brand/lumen8/tokens.json out of date with tokens.css (run tools/check.py --write-tokens)")
    if re.search(r":root(\[data-theme=\"light\"\])?\s*\{[^}]*--(bg|ink|cyan)\s*:", (ROOT / "site.css").read_text(encoding="utf-8")):
        err("site.css re-declares the theme tokens; they live in tokens.css")
for page in PAGES:
    s = page.read_text(encoding="utf-8")
    i, j = s.find('href="/tokens.css'), s.find('href="/site.css')
    if j != -1 and not (-1 < i < j):
        err(f"{page.name}: loads site.css without tokens.css before it")

# Cloudflare email obfuscation turns a bare address or mailto link into a /cdn-cgi/l/email-protection link that 404s
# without its script: every address sits inside <!--email_off--> (tools/email_off.py)
sys.path.insert(0, str(ROOT / "tools"))
from email_off import exposed  # noqa: E402
from asset_version import stamp  # noqa: E402
for page in PAGES + HELP:
    if stamp(page.read_text(encoding="utf-8")) != page.read_text(encoding="utf-8"):
        err(f"{page.relative_to(ROOT).as_posix()}: CSS/JS URL version out of date (run python tools/asset_version.py)")
    hits = exposed(page.read_text(encoding="utf-8"))
    if hits:
        err(f"{page.relative_to(ROOT).as_posix()}: address outside <!--email_off--> (run python tools/email_off.py): {hits[0]}")

if errors:
    print("check: FAIL")
    for e in errors:
        print("  -", e)
    sys.exit(1)
print(f"check: OK ({len(PAGES)} pages, {len(re.findall('<loc>', sm))} sitemap URLs)")
