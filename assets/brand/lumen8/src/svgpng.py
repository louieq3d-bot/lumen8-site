"""Render SVG files to PNG with headless Chromium (Playwright). Used by build.py and for checking traces.

    python svgpng.py in.svg out.png WIDTH [background-css]
"""
import base64
import sys
from playwright.sync_api import sync_playwright


def render_many(jobs):
    """jobs: list of (svg_path, png_path, width, background or None). Height follows the SVG's aspect ratio."""
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome")
        pg = b.new_page(device_scale_factor=1)
        for svg_path, png_path, width, bg in jobs:
            svg = open(svg_path, encoding="utf-8").read()
            vb = svg.split('viewBox="', 1)[1].split('"', 1)[0].split()
            vw, vh = float(vb[2]), float(vb[3])
            height = round(width * vh / vw)
            uri = "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode()
            html = (f"<html><body style='margin:0;background:{bg or 'transparent'}'>"
                    f"<img src='{uri}' style='display:block;width:{width}px;height:{height}px'></body></html>")
            pg.set_viewport_size({"width": width, "height": height})
            pg.set_content(html)
            pg.wait_for_timeout(50)
            pg.screenshot(path=png_path, omit_background=bg is None,
                          clip={"x": 0, "y": 0, "width": width, "height": height})
        b.close()


if __name__ == "__main__":
    render_many([(sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4] if len(sys.argv) > 4 else None)])
