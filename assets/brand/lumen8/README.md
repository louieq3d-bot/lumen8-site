# Lumen8 brand pack

Lumen8 is the sustainable development platform at lumen8.ai: a geospatial planning engine and a feasibility-study
service for clean power and energy access. The identity is the existing **3D LUMEN8 logo**: white, panelled,
textured letters with a 3D "8", and SUSTAINABLE DEVELOPMENT set below them. The 3D raster is the primary logo.
It is never redrawn in another style and its letterforms never change. Flat one-colour traces of its silhouette
exist only for print, embossing and places where the texture fails.

Brand sheet: `brand-sheet.html` in this folder (open it locally; all paths are relative).

## Files

| File | Use |
|---|---|
| `lumen8-lockup-dark.png` | **Primary logo.** White 3D LUMEN8 with SUSTAINABLE DEVELOPMENT, for dark grounds. 1000 × 272, transparent. Same file as `assets/lockup.png`. |
| `lumen8-lockup-light.png` | The ink version for white and light grounds. Same file as `assets/lockup-ink.png`. |
| `lumen8-wordmark-dark.png`, `-light.png` | LUMEN8 without the descriptor line, 1000 × 187. Same files as `assets/wordmark.png` and `wordmark-ink.png`. |
| `lumen8-mark-dark.png`, `-light.png` | The 3D "8" alone, cropped from the wordmark at native size (154 × 187). |
| `lumen8-logo-mono-white.svg`, `-mono-black.svg` | One-colour lockup traced from the 3D silhouette. Print, embossing, foil, stamps, photos. |
| `lumen8-wordmark-mono-white.svg`, `-mono-black.svg` | One-colour wordmark, same trace. |
| `lumen8-mark-mono-white.svg`, `-mono-black.svg` | One-colour "8", same trace. Also the source of the favicons. |
| `lumen8-app-icon.png` | 1024 rounded app icon: the 3D 8 on #04060C. Web, decks, marketing. |
| `lumen8-app-icon-square.png` | 1024 square, for iOS and store uploads (the OS rounds the corners). |
| `favicon.svg`, `favicon.ico` | Browser icons: the flat 8 on a rounded #04060C square. The ICO holds 16, 32 and 48 px. |
| `png/` | Logos at 1600 px wide (3D and mono, lockup and wordmark), the mark at 256 high (3D) and 1024 high (mono), the 8 on the ground at 1024, icon 192 and 512, maskable 512, apple-touch 180, avatar 400, favicons 16/32/48, email logos at 400 px wide (dark and light). |
| `marketing/` | Social card 1200 × 630, LinkedIn profile 1584 × 396, LinkedIn company 1128 × 191, X header 1500 × 500, Facebook cover 1640 × 624, avatar 400 × 400, `email-signature.html`, and `render.py` that rebuilds them. |
| `MESSAGING.md` | Name rules, descriptor, line, descriptions of 25/50/150/300 words, boilerplate, proof points, voice, banned words and names. |
| `brand.json` | Colours with roles, module colours, gradients, type, logo files, icon geometry, clear space, minimum sizes, naming. |
| `src/` | The scripts and the one extra source image (see Rebuild). |

The lockup is already stacked (name over descriptor), so there is no separate stacked file.

## Colour

| Name | Hex | Role |
|---|---|---|
| Ground | `#04060C` | Site, app, social and icon ground |
| Ground 2 | `#070B14` | Raised sections |
| Panel | `#0B1020` | Cards and panels |
| Ink | `#EAF0F8` | Main text on dark |
| Ink 2 | `#AAB4C6` | Secondary text and sub-lines |
| Muted | `#6F7B91` | Labels and captions |
| Cyan | `#22D3EE` | Primary accent: links, the key phrase in a headline |
| Cyan 2 | `#67E8F9` | Highlighted words on very dark grounds |
| Blue | `#3B82F6` | Buttons, charts |
| Blue 2 | `#60A5FA` | Chart and hover blue |
| Green | `#34D399` | Positive values, impact, end of the accent rule |

Module pillars: clean power `#38BDF8`, energy access `#2DD4BF`, food, land and water `#4ADE80`, connectivity and
trade `#60A5FA`, intelligence and impact `#E2E8F0`.

Dark ground first, as on the site. No purple and no pink anywhere (the site's own rule in `site.css`). The light
theme values are in `brand.json`.

## Type

- **Space Grotesk** (500, 600, 700) for headlines and large numbers.
- **Inter** (400, 500) for body copy and sub-lines.
- **JetBrains Mono** (400, 500) for labels in tracked capitals, data, captions and URLs.

All three load from Google Fonts on lumen8.ai and are under the SIL Open Font License. The LUMEN8 letters and the
SUSTAINABLE DEVELOPMENT line are artwork, not a font: never retype them.

## Rules

- Write the name **Lumen8** in running text, as the site does. **LUMEN8** in capitals is for the logo and all-capitals
  labels only.
- Use the 3D logo wherever it fits. Use the mono traces only for print, embossing, foil, photos and one-colour jobs.
- White (dark) logo on #04060C to mid-grey and on dark, quiet photos. Ink (light) logo on white and light greys.
- Clear space: the height of the 8's upper counter (about one sixth of the letter height) on every side.
- Smallest lockup 160 px or 30 mm wide; below that use the wordmark (smallest 100 px or 20 mm). The 8 alone goes down
  to 16 px, as the flat trace.
- Don't redraw, retype, recolour, stretch, rotate or outline the logo, and don't add glows or shadows beyond the
  artwork's own.
- Never put Ampowr, AmpiTOWER or Helioflux anywhere. HelioAtlas, HelioField, AgrosIQ and dBCAD are separate sister
  brands and are not mixed into Lumen8 material. See `MESSAGING.md`.

## Email signature

`marketing/email-signature.html` uses `https://lumen8.ai/assets/brand/lumen8/png/email-logo-light-400w.png` for its
logo. **That URL is a placeholder until this folder is published**: lumen8.ai serves the repo's `main`, so the logo
only resolves once these files are committed and deployed (or the image is hosted elsewhere and the URL changed).
Fill the bracketed fields, open the file in a browser, and paste the rendered block into the mail client.

## Rebuild

Run these from the repo root (`scratch/lumen8-site`). They need Python with Pillow, NumPy, OpenCV and Playwright, and
Google Chrome installed (Playwright drives it with `channel="chrome"`; no browser download needed).

```bash
python assets/brand/lumen8/src/trace.py
```

```bash
python assets/brand/lumen8/src/build.py
```

```bash
python assets/brand/lumen8/marketing/render.py
```

- `src/trace.py` traces the mono SVGs from the alpha channel of `assets/lockup.png` and `assets/wordmark.png`
  (OpenCV; potrace is not installed on this PC).
- `src/build.py` copies the 3D primaries, builds the icons, favicons and `png/` sizes. It renders SVGs with
  `src/svgpng.py`.
- `marketing/render.py` renders the social images from HTML with the 3D lockup and the site's dioramas
  (`assets/dioramas/`), and copies the Facebook cover from `.cache/facebook/lumen8-cover.jpg` (untracked) when present.
- `src/mark-3d-source.png` is the 512 px 3D "8" on dark that the app icons are made from. It is a copy of
  `.cache/facebook/lumen8-profile.png`, kept here because `.cache/` is not in git.

## Known limits

- The 3D sources are only 1000 px wide, so the 3D `png/*-1600w.png` files are a 1.6× upscale, and the app icon's 8
  is upscaled from a 228 × 281 source. They look right on screen; for large print use the mono SVGs.
- The mono traces follow the 3D silhouette, so they include the slight extrusion on the right of each letter. The
  8's counters are rebuilt as the convex hull of the see-through area, because the 3D inner walls are half
  transparent. A few small nicks from the panel lines remain on the M, N and the 8's left waist; at the source's 1000 px
  width they are one to two pixels deep, so they show only when the logo is printed very large.
- The name and the mark have not been trademark-checked (launch plan L8-L-18).
