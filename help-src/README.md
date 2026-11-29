# Generated help centre (source)

`en/<section>/<slug>.md`: the Lumen8 help centre (platform modules and the utility agent API at api.lumen8.ai),
written by the MiniMax-M3 batch job on 2026-11-28 only from a fact pack extracted from the live app (a7067f9b) and
API (41ed660e), checked by a second M3 pass plus code checks (no prices, no parent or sister brand, no invented links).
The site is English only; the DE/FR/IT/ES/NL translations stay staged outside the repo.

Publishing rule (`tools/help_pages.py`): a page goes to `help/<section>/<slug>.html` only with `status: review` and
`check_markers: 0`. Everything else (incl. modules not yet confirmed as customer-facing) is listed in `HIDDEN.md`.
To publish one: resolve every `[CHECK: …]`, set `check_markers: 0` and `status: review`, run
`python tools/help_pages.py`. `tools/check.py` (deploy gate) fails on a published [CHECK] point or a stale help/.
