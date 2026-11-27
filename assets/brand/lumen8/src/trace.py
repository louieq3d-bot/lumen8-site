"""Trace flat one-colour SVGs from the silhouettes of the existing 3D LUMEN8 rasters.

No potrace on this PC, so this uses OpenCV: the alpha channel is upsampled 4x (bicubic), blurred a little to smooth
the texture and the antialiasing, thresholded, cleaned of the thin panel-line slits inside the letters, and traced
with cv2.findContours. Each contour is smoothed along its length (sigma 0.9 px) and simplified to within 0.2 px of the source (at the source's 1000 px width), so
curves stay smooth at print sizes while straight edges and corners stay sharp.

Run from the repo root:
    python assets/brand/lumen8/src/trace.py
Writes lumen8-logo-mono-*.svg, lumen8-wordmark-mono-*.svg and lumen8-mark-mono-*.svg into assets/brand/lumen8/.
"""
import os
import cv2
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(HERE)
ASSETS = os.path.abspath(os.path.join(KIT, "..", ".."))  # repo/assets
UP = 4          # upsample factor
THRESH = 60     # alpha threshold (0-255) after blur; low, so the half-transparent panel lines count as solid
EPS = 1.0       # simplification tolerance in upsampled px (0.25 px at source size)


def mask_from_alpha(alpha, eight_from=None):
    a = cv2.resize(alpha, None, fx=UP, fy=UP, interpolation=cv2.INTER_CUBIC)
    a = cv2.GaussianBlur(a, (0, 0), 2.2)
    m = (a > THRESH).astype(np.uint8) * 255
    # Fill holes that are not real counters: thin slits from panel lines and small specks of texture.
    cnts, hier = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    if hier is not None:
        for i, c in enumerate(cnts):
            if hier[0][i][3] < 0:
                continue  # outer contour
            area = cv2.contourArea(c)
            hole = np.zeros_like(m)
            cv2.drawContours(hole, [c], -1, 255, -1)
            inner = cv2.distanceTransform(hole, cv2.DIST_L2, 5).max() / UP  # half-width at source scale
            if area / (UP * UP) < 40 or inner < 2.2:
                cv2.drawContours(m, [c], -1, 255, -1)
    # Remove tiny islands (specks of texture outside the letters).
    n, lab, stats, _ = cv2.connectedComponentsWithStats(m, 8)
    for k in range(1, n):
        if stats[k, cv2.CC_STAT_AREA] < 30 * UP * UP:
            m[lab == k] = 0
    # Close then open at about 1 px (source scale): fills the panel-line nicks on the edges and smooths texture
    # bumps, while the narrowest gap between letters (3 px, N to 8) stays open.
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, k)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, k)
    if eight_from is not None:
        m = fix_eight(m, a, eight_from * UP)
    return m


def fix_eight(m, a, x0):
    """The 8's counters show their 3D inner walls, which are half transparent, so a plain threshold leaves ragged
    counters. Rebuild each counter as the convex hull of the see-through area (alpha under 225), which is the
    rounded-octagon opening of the front face, and smooth the outer edge of the 8 a little more."""
    # The 8's left side carries a half-transparent extrusion, so its outline uses a higher alpha cut than the rest.
    sub = ((a[:, x0:] > 150).astype(np.uint8) * 255)
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))
    sub = cv2.morphologyEx(sub, cv2.MORPH_OPEN, k)
    outer = np.zeros_like(sub)
    cnts, _ = cv2.findContours(sub, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    c = max(cnts, key=cv2.contourArea).reshape(-1, 2).astype(float)
    # Smooth the outline along its length (Gaussian, sigma 3.5 px at source size): removes the ragged texture of
    # the extrusion but keeps the two waist notches.
    sig = 3.5 * UP
    r = int(sig * 3)
    g = np.exp(-0.5 * (np.arange(-r, r + 1) / sig) ** 2)
    g /= g.sum()
    xs = np.convolve(np.r_[c[-r:, 0], c[:, 0], c[:r, 0]], g, "valid")
    ys = np.convolve(np.r_[c[-r:, 1], c[:, 1], c[:r, 1]], g, "valid")
    cv2.fillPoly(outer, [np.column_stack([xs, ys]).round().astype(np.int32)], 255)
    see = ((a[:, x0:] < 225) & (outer > 0)).astype(np.uint8) * 255
    see = cv2.morphologyEx(see, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
    n, lab, stats, _ = cv2.connectedComponentsWithStats(see, 8)
    h, w = see.shape
    for k in range(1, n):
        x, y, bw, bh, area = stats[k]
        if area < 300 * UP * UP or x == 0 or y == 0 or x + bw >= w or y + bh >= h:
            continue  # edge shading, not a counter
        pts = np.column_stack(np.where(lab == k)[::-1]).astype(np.int32)
        hull = cv2.convexHull(pts)
        cv2.drawContours(outer, [hull], -1, 0, -1)
    m = m.copy()
    rows = slice(0, 200 * UP)  # the 8 only; the lockup's descriptor line below it (y 226+) is left alone
    m[rows, x0:] = outer[rows]
    return m


def smooth(c, sig):
    """Gaussian smoothing of a closed contour along its length: irons out pixel-scale wobble from the texture."""
    r = int(sig * 3)
    if len(c) < 2 * r + 2:
        return c
    g = np.exp(-0.5 * (np.arange(-r, r + 1) / sig) ** 2)
    g /= g.sum()
    return np.column_stack([np.convolve(np.r_[c[-r:, i], c[:, i], c[:r, i]], g, "valid") for i in (0, 1)])


def to_path(m):
    cnts, _ = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    parts = []
    for c in cnts:
        if len(c) < 8:
            continue
        p = smooth(c.reshape(-1, 2).astype(float), 0.9 * UP)
        p = cv2.approxPolyDP(p.astype(np.float32).reshape(-1, 1, 2), EPS, True).reshape(-1, 2) / UP
        if len(p) < 3:
            continue
        d = "M" + " ".join(f"{x:.2f},{y:.2f}" for x, y in p) + "Z"
        parts.append(d)
    return "".join(parts)


def bbox(m):
    ys, xs = np.where(m > 0)
    return xs.min() / UP, ys.min() / UP, (xs.max() + 1) / UP, (ys.max() + 1) / UP


def write_svg(name, m, title):
    x0, y0, x1, y1 = bbox(m)
    pad = 0.5
    vb = f"{x0 - pad:.2f} {y0 - pad:.2f} {x1 - x0 + 2 * pad:.2f} {y1 - y0 + 2 * pad:.2f}"
    d = to_path(m)
    for colour, suffix in (("#FFFFFF", "white"), ("#000000", "black")):
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="{title}">'
               f'<title>{title}</title><path fill="{colour}" fill-rule="evenodd" d="{d}"/></svg>\n')
        out = os.path.join(KIT, f"{name}-{suffix}.svg")
        with open(out, "w", encoding="utf-8") as f:
            f.write(svg)
        print(out, len(svg))


def main():
    lockup = np.array(Image.open(os.path.join(ASSETS, "lockup.png")).convert("RGBA"))[:, :, 3]
    wordmark = np.array(Image.open(os.path.join(ASSETS, "wordmark.png")).convert("RGBA"))[:, :, 3]
    write_svg("lumen8-logo-mono", mask_from_alpha(lockup, 846), "LUMEN8 Sustainable Development")
    write_svg("lumen8-wordmark-mono", mask_from_alpha(wordmark, 846), "LUMEN8")
    # The 8 alone: columns 846 and up of the wordmark (a clear 3 px gap separates it from the N at 845-847).
    eight = wordmark.copy()
    eight[:, :846] = 0
    write_svg("lumen8-mark-mono", mask_from_alpha(eight, 846), "LUMEN8 mark")


if __name__ == "__main__":
    main()
