"""Render the LUMEN8 social set from HTML with headless Chrome (Playwright, channel "chrome").

Run from the repo root:
    python assets/brand/lumen8/marketing/render.py

Writes, next to this script:
    social-card-1200x630.png, linkedin-profile-1584x396.png, linkedin-company-1128x191.png, x-header-1500x500.png,
    facebook-cover-1640x624.jpg (copied from .cache/facebook/lumen8-cover.jpg when present), avatar-400x400.png

Images used: the 3D lockup (assets/lockup.png, never redrawn) and the isometric dioramas from lumen8.ai
(assets/dioramas/*.webp). Type: Space Grotesk and Inter from Google Fonts, as on lumen8.ai; JetBrains Mono for small
labels. Copy comes from lumen8.ai only (see MESSAGING.md).
"""
import os
import pathlib
import shutil
import sys

from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
KIT = HERE.parent
REPO = KIT.parent.parent.parent
ASSETS = REPO / "assets"
sys.path.insert(0, str(KIT / "src"))

LOCKUP = (ASSETS / "lockup.png").as_uri()
DIO = {k: (ASSETS / "dioramas" / f"{k}.webp").as_uri() for k in
       ("utility", "village", "wind", "maritime", "agri", "telco", "hydro")}
FONTS = ("https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700"
         "&family=Inter:wght@400;500&family=JetBrains+Mono:wght@400;500&display=swap")

LINE = "Infrastructure for a sustainable world."
SUB = "Feasibility studies for clean power and energy access, built on one geospatial engine."
DESC = "Sustainable development platform"

BASE_CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:%(w)dpx;height:%(h)dpx;overflow:hidden;background:#04060c}
body{position:relative;color:#eaf0f8;font-family:'Inter',system-ui,sans-serif;-webkit-font-smoothing:antialiased}
.bg{position:absolute;inset:0;
 background:
  radial-gradient(ellipse 60%% 80%% at 72%% 70%%, rgba(34,211,238,.10), transparent 70%%),
  radial-gradient(ellipse 50%% 70%% at 20%% 10%%, rgba(59,130,246,.10), transparent 70%%),
  linear-gradient(rgba(255,255,255,.035) 1px, transparent 1px) 0 0/48px 48px,
  linear-gradient(90deg, rgba(255,255,255,.035) 1px, transparent 1px) 0 0/48px 48px,
  #04060c}
.bg:after{content:"";position:absolute;inset:0;background:radial-gradient(ellipse at center, transparent 40%%, #04060c 100%%)}
.rule{position:absolute;left:0;right:0;bottom:0;height:3px;background:linear-gradient(90deg,#22d3ee,#3b82f6 55%%,#34d399)}
.lockup{display:block;height:auto}
.line{font-family:'Space Grotesk',sans-serif;font-weight:600;letter-spacing:-.02em;color:#fff;line-height:1.08}
.line em{font-style:normal;color:#67e8f9}
.sub{color:#aab4c6;line-height:1.4}
.lab{font-family:'JetBrains Mono',monospace;font-weight:500;letter-spacing:.18em;text-transform:uppercase;color:#6f7b91}
.url{font-family:'JetBrains Mono',monospace;font-weight:500;color:#aab4c6;letter-spacing:.02em}
.dio{position:absolute;display:flex;align-items:flex-end}
.dio img{display:block;filter:drop-shadow(0 18px 30px rgba(0,0,0,.55))}
"""


def page(w, h, body, extra=""):
    return (f"<!doctype html><html><head><meta charset='utf-8'><link rel='stylesheet' href='{FONTS}'>"
            f"<style>{BASE_CSS % {'w': w, 'h': h}}{extra}</style></head><body><div class='bg'></div>{body}"
            f"<div class='rule'></div></body></html>")


def dioramas(keys, size, overlap):
    return "".join(f"<img src='{DIO[k]}' style='width:{size}px;margin-left:{-overlap if i else 0}px'>"
                   for i, k in enumerate(keys))


SPECS = {
    # 1200 x 630: Open Graph / social card. Everything inside a 60 px margin.
    "social-card-1200x630.png": (1200, 630, f"""
<div style="position:absolute;left:72px;top:78px;width:620px">
  <img class="lockup" src="{LOCKUP}" style="width:430px">
  <div class="line" style="font-size:50px;margin-top:54px">Infrastructure for a<br><em>sustainable world.</em></div>
  <div class="sub" style="font-size:21px;margin-top:22px;max-width:520px">{SUB}</div>
</div>
<div class="url" style="position:absolute;left:72px;bottom:56px;font-size:17px">lumen8.ai</div>
<div class="dio" style="right:34px;top:96px;flex-direction:column;align-items:flex-end">
  <div style="display:flex">{dioramas(['wind','utility'], 250, 64)}</div>
  <div style="display:flex;margin-top:-118px;margin-right:110px">{dioramas(['village','maritime'], 250, 64)}</div>
</div>"""),
    # 1584 x 396: LinkedIn personal profile banner. The profile photo covers roughly the lower-left 420 x 200 on
    # desktop and the centre-left on mobile, so content sits from x 470 rightwards.
    "linkedin-profile-1584x396.png": (1584, 396, f"""
<div style="position:absolute;left:470px;top:84px">
  <img class="lockup" src="{LOCKUP}" style="width:400px">
  <div class="line" style="font-size:31px;margin-top:30px">Infrastructure for a <em>sustainable world.</em></div>
  <div class="lab" style="font-size:13px;margin-top:16px">Clean power · Energy access · Food &amp; water · Connectivity</div>
</div>
<div class="dio" style="right:36px;bottom:40px">{dioramas(['utility','wind','village'], 172, 54)}</div>"""),
    # 1128 x 191: LinkedIn company page cover. The page logo overlaps the lower-left on desktop; keep the left
    # 260 px clear and keep the type large enough to read at the mobile crop.
    "linkedin-company-1128x191.png": (1128, 191, f"""
<div style="position:absolute;left:300px;top:40px">
  <img class="lockup" src="{LOCKUP}" style="width:300px">
</div>
<div style="position:absolute;left:300px;top:138px" class="lab"><span style="font-size:11px">Clean power · Energy access · Food &amp; water</span></div>
<div class="dio" style="right:24px;bottom:12px">{dioramas(['utility','wind','village'], 170, 54)}</div>"""),
    # 1500 x 500: X header. X crops top and bottom on some screens and the avatar covers the lower left, so content
    # is centred vertically in the middle 360 px and starts right of x 400.
    "x-header-1500x500.png": (1500, 500, f"""
<div style="position:absolute;left:400px;top:122px">
  <img class="lockup" src="{LOCKUP}" style="width:420px">
  <div class="line" style="font-size:31px;margin-top:32px">Infrastructure for a <em>sustainable world.</em></div>
</div>
<div class="dio" style="right:48px;top:100px;flex-direction:column;align-items:flex-end">
  <div style="display:flex">{dioramas(['wind','utility'], 210, 62)}</div>
  <div style="display:flex;margin-top:-98px;margin-right:84px">{dioramas(['village','maritime'], 210, 62)}</div>
</div>"""),
}


def main():
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome")
        for name, (w, h, body) in SPECS.items():
            pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
            tmp = HERE / f"_{name}.html"
            tmp.write_text(page(w, h, body), encoding="utf-8")
            pg.goto(tmp.as_uri())
            pg.wait_for_load_state("networkidle")
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(300)
            pg.screenshot(path=str(HERE / name))
            tmp.unlink()
            pg.close()
            print(name, w, h)
        b.close()
    cover = REPO / ".cache" / "facebook" / "lumen8-cover.jpg"
    if cover.exists():
        shutil.copyfile(cover, HERE / "facebook-cover-1640x624.jpg")
        print("facebook-cover-1640x624.jpg copied from .cache/facebook/lumen8-cover.jpg")
    else:
        print("facebook-cover-1640x624.jpg kept (no .cache/facebook/lumen8-cover.jpg to copy)")
    from build import icon  # the same 3D 8 on #04060c as the app icons
    icon(400, 0.52).convert("RGB").save(HERE / "avatar-400x400.png", optimize=True)
    print("avatar-400x400.png 400 400")


if __name__ == "__main__":
    main()
