# SEO notes (on-page pass, 2026-11-08)

## What changed
- Titles (54-63 chars, brand + intent) and meta descriptions (135-158 chars) rewritten and unique on index, modules, utility-scale, rural-electrification. OG/Twitter titles follow.
- Added on all four public pages: absolute `rel=canonical`, `robots` (index,follow,max-image-preview:large), `og:site_name`, `og:locale`, `og:image:width/height/alt`, `twitter:title/description/image`.
- JSON-LD (`@graph`) per page: WebPage + BreadcrumbList; Organization (logo, hello@lumen8.ai contactPoint) + WebSite on the home page; Service on utility-scale and rural-electrification (no prices, ratings or addresses). `sameAs` omitted: no real social accounts exist in the repo.
- Brand logo images (loader, header, footer) got width/height attributes (CSS already sets `width:auto`, so no visual change).
- sitemap.xml: lastmod refreshed to 2026-11-08, absolute URLs, 4 indexable pages.
- No visible copy, headings or claims were changed.

## Verified, left as is
- lang="en", one h1 per page, all `<img>` have alt (decorative ones `alt=""`), below-fold images already lazy, favicon/apple-touch-icon present, og.png exists (1200x630), preconnect for Google Fonts already present, no 404 in local links, every page linked from all pages.
- investors.html is intentionally `noindex` and Disallowed in robots.txt (not in sitemap). Note: a Disallow stops Google from seeing the noindex; the URL could still appear bare if linked externally. Remove the Disallow for /investors.html if you want a strict noindex.
- Scripts already sit at the end of `<body>`, so `defer` would add little and risks load-order breakage; not changed.

## Open items (not fixed)
- ~~Module count~~ fixed 2026-12-04 (L8-KW-07): modules.html numbers fourteen modules (01 Utility to 14 Jarvis) and every total on the site says fourteen; the "16 modules" figure is gone. The home page SDG cards now state the number of modules each card actually lists (SDG 2: 3, SDG 7: 7, SDG 9: 5, SDG 13: 8, SDG 15: 1).
- Heading levels skip (h2 to h4/h5 in footer and cards; rural-electrification has h3s directly after the h1). Cosmetic-class styled, left to avoid design change.
- Nothing is crawlable behind the single-page JS "module" views: modules are anchors (#wind, #hydro...) on modules.html, not separate URLs.
- Google Fonts CSS is render-blocking; self-hosting fonts would help LCP.

## Keyword map
| Intent | Target page | Status |
|---|---|---|
| AI platform for clean energy / sustainable development | / | covered |
| solar and storage plant design software, utility-scale solar feasibility | /utility-scale.html | covered |
| rural electrification planning, village electrification software | /rural-electrification.html | covered |
| mini-grid design software / village mini-grid | /rural-electrification.html, /modules.html | partial (no dedicated page) |
| wind farm siting software, turbine selection | /modules.html#wind | gap: needs own page |
| run-of-river hydropower / geothermal screening tool | /modules.html#hydro, #geothermal | gap: needs own pages |
| agrivoltaics / precision agriculture, aquaculture, hydroponics design | /modules.html | gap |
| carbon accounting / impact verification for energy projects (SDG ledger) | /modules.html | gap |
| solar for telecom towers / port shore power / supply-chain costing | /modules.html | gap |
| bankable project finance for solar in emerging markets | none | gap |

## Content gaps to write later
Dedicated pages for: mini-grids, wind, hydro, geothermal, agriculture/aquaculture/hydroponics, telecom towers, ports/shore power, carbon & impact verification, project finance; plus an About/contact page, a blog or case studies, and FAQ content (the FAQ on the pages could also get FAQPage markup if kept visible).

## Entity facts (L8-KW-07, 2026-12-04)
- Organization JSON-LD (home page, `#organization`) now has `sameAs`: the Lumen8 LinkedIn company page (linkedin.com/company/lumen8-ai) and Facebook page (id 61596621797686). Add other profiles only once they exist.
- Author: no named person has been decided, so articles and guides keep `author` = the Organization. Add a Person (name, role, sameAs) only when the owner names one.

## AI search: llms.txt and Markdown copies (L8-SEO-06, 2026-12-04)
- `/llms.txt` lists the pages; its `## Markdown copies` section (end of file, outside the site_pages markers) points to the copies.
- `python tools/md_copies.py` writes a Markdown copy of the main content of every public page next to it (`/modules.html` -> `/modules.html.md`, `/guides/x/` -> `/guides/x/index.html.md`) and `/llms-full.txt` (home, studies, utility-scale, rural electrification, modules, mini-grids, guides hub in one file). Stdlib only, deterministic, re-runnable: it rewrites only changed files and deletes `*.html.md` files whose page is gone or became noindex.
- Skipped: 404, investors, marketing/, help-src/, .claude/, every noindex page (the redirect stubs and the old brand folders), and pages with no `<main>`/`<article>`.
- Re-run it and commit after changing or adding pages (it is not yet part of tools/check.py).
- Jekyll: GitHub Pages enables jekyll-optional-front-matter, which renders front-matter-less `.md` files into extra HTML pages (live check 2026-12-04: /marketing/listing-kit.md served raw as text/markdown AND rendered as /marketing/listing-kit.html). `_config.yml` sets `require_front_matter: true`, so the copies are served raw only and no `page.html.html` duplicates appear. Side effect: the internal docs that were rendered by accident (marketing/*.html, help-src/*.html, assets/brand/lumen8/MESSAGING.html) stop being published as HTML; their raw .md stays reachable as before.
