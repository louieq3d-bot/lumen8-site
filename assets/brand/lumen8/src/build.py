"""Build the LUMEN8 raster set: named copies of the 3D primaries, app icons, favicons and png/ sizes.

Run from the repo root (after src/trace.py, which makes the mono SVGs this script renders):
    python assets/brand/lumen8/src/build.py

Sources (never redrawn, only copied, cropped, scaled and placed on the brand ground):
    assets/lockup.png, lockup-ink.png, wordmark.png, wordmark-ink.png   3D logo, 1000 px wide
    src/mark-3d-source.png                                              3D "8" on dark, 512 px (from the Facebook profile
                                                                         image in .cache/facebook/lumen8-profile.png)
"""
import os
import shutil
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(HERE)
ASSETS = os.path.abspath(os.path.join(KIT, "..", ".."))
PNG = os.path.join(KIT, "png")
BG = (4, 6, 12)            # --bg #04060c
SRC_BG = (7, 11, 18)       # ground of the 3D 8 source image
os.makedirs(PNG, exist_ok=True)
sys.path.insert(0, HERE)
from svgpng import render_many  # noqa: E402


def kit(*p):
    return os.path.join(KIT, *p)


def rgba(path):
    return Image.open(path).convert("RGBA")


def trim(im, pad=0):
    box = im.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
    x0, y0, x1, y1 = box
    return im.crop((max(0, x0 - pad), max(0, y0 - pad), min(im.width, x1 + pad), min(im.height, y1 + pad)))


def scale_w(im, w):
    return im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)


def save(im, *p, **kw):
    out = kit(*p)
    im.save(out, optimize=True, **kw)
    print(os.path.relpath(out, KIT), im.size)


# ---------- 1. Raster primaries ----------
def primaries():
    pairs = {"lockup.png": "lumen8-lockup-dark.png", "lockup-ink.png": "lumen8-lockup-light.png",
             "wordmark.png": "lumen8-wordmark-dark.png", "wordmark-ink.png": "lumen8-wordmark-light.png"}
    for src, dst in pairs.items():
        shutil.copyfile(os.path.join(ASSETS, src), kit(dst))
        print(dst, "copied from assets/" + src)
    # The "8" alone, cropped from the wordmark at native size (columns 846+; a clear gap separates it from the N).
    for src, dst in (("wordmark.png", "lumen8-mark-dark.png"), ("wordmark-ink.png", "lumen8-mark-light.png")):
        im = rgba(os.path.join(ASSETS, src))
        save(trim(im.crop((846, 0, im.width, im.height)), 2), dst)


# ---------- the 3D 8 for icons ----------
def eight_cutout():
    """The 3D 8 from the source image as RGBA: the dark ground is keyed out by its distance from the source ground
    colour, so the 8 can be laid on #04060c (or anything else) without a visible box."""
    src = np.array(Image.open(os.path.join(HERE, "mark-3d-source.png")).convert("RGB")).astype(float)
    d = np.sqrt(((src - np.array(SRC_BG)) ** 2).sum(-1))
    a = np.clip((d - 4) / 26, 0, 1)
    # Un-premultiply against the source ground so the anti-aliased edge does not keep a halo.
    fg = np.where(a[..., None] > 0.01, (src - (1 - a[..., None]) * np.array(SRC_BG)) / np.maximum(a[..., None], 0.01), 0)
    out = np.dstack([np.clip(fg, 0, 255), a * 255]).astype(np.uint8)
    im = Image.fromarray(out, "RGBA")
    return trim(im, 1)


def icon(size, h_share, rounded=False, radius_share=0.2237, ground=BG):
    """The 3D 8 centred on the ground; h_share is the 8's height as a share of the icon."""
    e = eight_cutout()
    h = round(size * h_share)
    e = e.resize((round(e.width * h / e.height), h), Image.LANCZOS)
    e = e.filter(ImageFilter.UnsharpMask(radius=1.2, percent=40, threshold=2)) if size >= 512 else e
    can = Image.new("RGBA", (size, size), ground + (255,))
    can.alpha_composite(e, ((size - e.width) // 2, (size - e.height) // 2))
    if rounded:
        m = Image.new("L", (size * 4, size * 4), 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, size * 4 - 1, size * 4 - 1), radius=round(size * 4 * radius_share), fill=255)
        can.putalpha(m.resize((size, size), Image.LANCZOS))
    return can


def icons():
    save(icon(1024, 0.56, rounded=True), "lumen8-app-icon.png")
    save(icon(1024, 0.56).convert("RGB"), "lumen8-app-icon-square.png")
    # Maskable: Android may crop to a circle of 80 % of the canvas. The 8 (about 0.81:1) at 50 % height fits inside
    # that circle with room to spare.
    save(icon(512, 0.50).convert("RGB"), "png", "icon-maskable-512.png")
    save(icon(180, 0.58).convert("RGB"), "png", "apple-touch-icon-180.png")
    save(icon(512, 0.56).convert("RGB"), "png", "icon-512.png")
    save(icon(192, 0.58).convert("RGB"), "png", "icon-192.png")
    save(icon(1024, 0.56, rounded=True), "png", "app-icon-1024.png")
    save(icon(400, 0.52).convert("RGB"), "png", "avatar-400.png")


def favicons():
    """At 16-48 px the 3D texture turns to mush, so favicons use the flat traced 8 in white on the brand ground."""
    tmp = kit("png", "_mark-white-256.png")
    render_many([(kit("lumen8-mark-mono-white.svg"), tmp, 256, None)])
    mark = rgba(tmp)
    os.remove(tmp)
    sizes = {}
    for s, share, r in ((16, 0.80, 0.18), (32, 0.74, 0.2), (48, 0.72, 0.2), (64, 0.72, 0.2), (256, 0.66, 0.2)):
        big = s * 8
        can = Image.new("RGBA", (big, big), (0, 0, 0, 0))
        ImageDraw.Draw(can).rounded_rectangle((0, 0, big - 1, big - 1), radius=round(big * r), fill=BG + (255,))
        h = round(big * share)
        m = mark.resize((round(mark.width * h / mark.height), h), Image.LANCZOS)
        can.alpha_composite(m, ((big - m.width) // 2, (big - m.height) // 2))
        sizes[s] = can.resize((s, s), Image.LANCZOS)
    for s in (16, 32, 48):
        save(sizes[s], "png", f"favicon-{s}.png")
    sizes[48].save(kit("favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48)],
                   append_images=[sizes[16], sizes[32]])
    print("favicon.ico 16/32/48")
    # SVG favicon: the traced 8 on a rounded #04060c square.
    svg = open(kit("lumen8-mark-mono-white.svg"), encoding="utf-8").read()
    vb = [float(v) for v in svg.split('viewBox="', 1)[1].split('"', 1)[0].split()]
    d = svg.split(' d="', 1)[1].split('"', 1)[0]
    side = vb[3] / 0.72
    ox = vb[0] - (side - vb[2]) / 2
    oy = vb[1] - (side - vb[3]) / 2
    fav = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{ox:.2f} {oy:.2f} {side:.2f} {side:.2f}">'
           f'<rect x="{ox:.2f}" y="{oy:.2f}" width="{side:.2f}" height="{side:.2f}" rx="{side * 0.2:.2f}" fill="#04060c"/>'
           f'<path fill="#FFFFFF" fill-rule="evenodd" d="{d}"/></svg>\n')
    open(kit("favicon.svg"), "w", encoding="utf-8").write(fav)
    print("favicon.svg")


# ---------- png/ sizes ----------
def pngs():
    # 3D logos at 1600 px wide. The 3D sources are 1000 px wide, so these are a 1.6x Lanczos upscale: fine on screen,
    # but for print at large sizes use the mono SVGs.
    for src, name in (("lockup.png", "logo-dark"), ("lockup-ink.png", "logo-light"),
                      ("wordmark.png", "wordmark-dark"), ("wordmark-ink.png", "wordmark-light")):
        im = trim(rgba(os.path.join(ASSETS, src)))
        save(scale_w(im, 1600), "png", f"{name}-1600w.png")
    jobs = []
    for svg, name, w in (("lumen8-logo-mono-white", "logo-mono-white-1600w", 1600),
                         ("lumen8-logo-mono-black", "logo-mono-black-1600w", 1600),
                         ("lumen8-wordmark-mono-white", "wordmark-mono-white-1600w", 1600),
                         ("lumen8-wordmark-mono-black", "wordmark-mono-black-1600w", 1600),
                         ("lumen8-mark-mono-white", "mark-mono-white-1024h", None),
                         ("lumen8-mark-mono-black", "mark-mono-black-1024h", None)):
        if w is None:  # the mark: 1024 px high
            vb = open(kit(svg + ".svg"), encoding="utf-8").read().split('viewBox="', 1)[1].split('"', 1)[0].split()
            w = round(1024 * float(vb[2]) / float(vb[3]))
        jobs.append((kit(svg + ".svg"), kit("png", name + ".png"), w, None))
    render_many(jobs)
    for _, p, _, _ in jobs:
        print(os.path.relpath(p, KIT), Image.open(p).size)
    # 3D mark sizes: native crop height is 187 px; 256 high is a mild upscale, 512 on the ground uses the icon source.
    for src, name in (("wordmark.png", "mark-dark-256h"), ("wordmark-ink.png", "mark-light-256h")):
        im = rgba(os.path.join(ASSETS, src))
        m = trim(im.crop((846, 0, im.width, im.height)))
        save(m.resize((round(m.width * 256 / m.height), 256), Image.LANCZOS), "png", f"{name}.png")
    save(icon(1024, 0.62).convert("RGB"), "png", "mark-on-ground-1024.png")
    # Email logos, 400 px wide (shown at 200 px for sharp retina), on a solid ground so dark-mode mail clients
    # cannot invert or lose them.
    for src, ground, name in (("lockup.png", BG, "email-logo-dark-400w"), ("lockup-ink.png", (255, 255, 255), "email-logo-light-400w")):
        im = trim(rgba(os.path.join(ASSETS, src)))
        im = scale_w(im, 352)
        can = Image.new("RGBA", (400, im.height + 48), ground + (255,))
        can.alpha_composite(im, (24, 24))
        save(can.convert("RGB"), "png", f"{name}.png")


if __name__ == "__main__":
    primaries()
    icons()
    favicons()
    pngs()
