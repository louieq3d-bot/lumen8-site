"""Free electrification-gap explorer for Indonesia (L8-GRO-06), rendered by tools/site_pages.py.

/data/electrification-gap-explorer/ is a static tool page: province picker, sortable province table and a "what would
it take" screen (villages x households per village x cost per connection). It uses only figures the site already
publishes on /data/indonesia-unelectrified-villages/ (content/kw/l8-030.json, PLN register as loaded in the Lumen8
village module, November 2026) plus one national access figure from the World Bank WDI API. That study publishes
per-province figures for its top five provinces only; the other 31 provinces are shown as one combined row (national
total minus the five) and are NOT split up here. When the study publishes its full province table, extend PROVINCES.

The page ships with the default results already rendered (readable without JavaScript); js/gap-explorer.js loads
gap.json (written next to the page by site_pages.py from DATA below) and recomputes. The formulas match; keep in step.
The tool lives under /data/ because /tools/ is excluded from the GitHub Pages build (_config.yml).
"""
from __future__ import annotations

import html
import json
import math

PATH = "/data/electrification-gap-explorer/index.html"
URL = "/data/electrification-gap-explorer/"
JSON_PATH = "/data/electrification-gap-explorer/gap.json"
SCRIPT = '<script src="/js/gap-explorer.js" defer></script>\n<script src="/lead-form.js" defer></script>\n'

TITLE = "Electrification Gap Explorer: Indonesia | Lumen8"
H1 = "Electrification-gap explorer: Indonesia by province"
DESC = ("Free tool: explore Indonesia's unelectrified villages and households by province, rank the provinces and "
        "screen the cost of connecting them.")

STUDY = "/data/indonesia-unelectrified-villages/"
REGISTER = "PLN register of villages without electricity, as loaded in the Lumen8 village module (November 2026)"

# National register totals and the five provinces the study publishes (content/kw/l8-030.json).
NATIONAL = {"provinces": 36, "villages": 8493, "households": 2631482, "pln_households": 1817894,
            "unelectrified": 813588, "villages_zero_pct": 4715, "villages_no_gap": 2954}
PROVINCES = [  # (name, villages in the register, unelectrified households)
    ("Papua Pegunungan", 2139, 144934),
    ("Papua Tengah", 956, 178358),
    ("Nusa Tenggara Timur", 727, 70620),
    ("Kalimantan Barat", 598, 86226),
    ("Papua Barat Daya", 444, 45773),
]
REST_LABEL = "Other 31 provinces (combined)"
# World Bank WDI, Access to electricity (% of population), EG.ELC.ACCS.ZS, Indonesia; API read 2026-12-04
# (dataset last updated 2026-11-11). Rural: EG.ELC.ACCS.RU.ZS.
WDI = {"value": 99.9, "year": 2024, "rural": 99.7, "rural_year": 2024, "updated": "2026-11-11",
       "url": "https://data.worldbank.org/indicator/EG.ELC.ACCS.ZS?locations=ID"}
# Default cost per connection: the illustrative result of the /guides/mini-grid-cost/ calculator's default inputs
# (tools/calculators.py l8-003, per_conn). Not a benchmark.
COST_GUIDE = "/guides/mini-grid-cost/"


def rest() -> tuple[int, int]:
    v = NATIONAL["villages"] - sum(p[1] for p in PROVINCES)
    h = NATIONAL["unelectrified"] - sum(p[2] for p in PROVINCES)
    return v, h


def check() -> None:
    v, h = rest()
    if v <= 0 or h <= 0 or (v, h) != (3629, 287677):
        raise SystemExit(f"gap_explorer: province figures out of step with the national totals ({v}, {h})")


def default_cost() -> float:
    import calculators as C
    return round(C.results("l8-003")["per_conn"])


def data() -> dict:
    check()
    v, h = rest()
    return {
        "updated": "2026-12-04",
        "register": {"label": REGISTER, "study": "https://lumen8.ai" + STUDY, **NATIONAL},
        "provinces": [{"name": n, "villages": a, "unelectrified": b} for n, a, b in PROVINCES],
        "rest": {"name": REST_LABEL, "villages": v, "unelectrified": h, "provinces": NATIONAL["provinces"] - len(PROVINCES)},
        "wdi": {"indicator": "EG.ELC.ACCS.ZS", **WDI, "source": "World Bank, World Development Indicators"},
        "defaults": {"cost_per_connection_usd": default_cost(), "cost_source": "https://lumen8.ai" + COST_GUIDE},
        "note": "Only the five provinces the study publishes are listed individually; the other 31 are one combined row.",
    }


# ---------------------------------------------------------------------------------------------------- formulas
def fmt(x: float, dp: int = 0) -> str:
    q = 10 ** dp
    v = math.floor(abs(x) * q + 0.5) / q
    return ("-" if x < 0 and v else "") + f"{v:,.{dp}f}"


def figures(villages: int, unelec: int) -> dict:
    return {"villages": villages, "unelectrified": unelec,
            "share_v": villages / NATIONAL["villages"] * 100, "share_h": unelec / NATIONAL["unelectrified"] * 100,
            "avg": unelec / villages}


def screen(villages: float, hh: float, cost: float) -> dict:
    conn = villages * hh
    return {"connections": conn, "investment": conn * cost}


def default_hh() -> int:
    return round(NATIONAL["unelectrified"] / NATIONAL["villages"])


def default_screen() -> dict:
    return screen(NATIONAL["villages"], default_hh(), default_cost())


# --------------------------------------------------------------------------------------------------------- render
def _row(name: str, f: dict, rank: str, tag: str = "td") -> str:
    return (f'<tr><td>{rank}</td><th scope="row">{html.escape(name)}</th><td>{fmt(f["villages"])}</td>'
            f'<td>{fmt(f["share_v"], 1)}%</td><td>{fmt(f["unelectrified"])}</td><td>{fmt(f["share_h"], 1)}%</td>'
            f'<td>{fmt(f["avg"], 1)}</td></tr>')


def body() -> str:
    check()
    nat = figures(NATIONAL["villages"], NATIONAL["unelectrified"])
    rv, rh = rest()
    ranked = sorted(PROVINCES, key=lambda p: -p[2])
    opts = [f'<option value="all" selected>All 36 provinces (national register)</option>']
    opts += [f'<option value="{i}">{html.escape(n)}</option>' for i, (n, _, _) in enumerate(PROVINCES)]
    opts.append(f'<option value="rest">{html.escape(REST_LABEL)}</option>')
    cost, hh, s = default_cost(), default_hh(), default_screen()
    cols = [("rank", "Rank", False), ("name", "Province", True), ("villages", "Villages in the register", True),
            ("share_v", "Share of villages", True), ("unelectrified", "Unelectrified households", True),
            ("share_h", "Share of unelectrified households", True), ("avg", "Unelectrified households per village", True)]
    head = "".join(
        (f'<th scope="col" data-key="{k}"' + (' data-sort' if sortable else '') + (' aria-sort="descending"' if k == "unelectrified" else "") + '>'
         + html.escape(t) + "</th>") for k, t, sortable in cols)  # js/gap-explorer.js wraps sortable headers in buttons
    rows = "".join(_row(n, figures(a, b), str(i)) for i, (n, a, b) in enumerate(ranked, 1))
    foot = (_row(REST_LABEL, figures(rv, rh), "–") + _row("National register, 36 provinces", nat, "–"))
    fig = lambda k, label, val, unit="": (f'<div class="calc-o{" calc-main" if k == "unelectrified" else ""}"><dt>{label}</dt>'
                                          f'<dd><output data-fig="{k}">{val}</output>{unit}</dd></div>')
    return f"""<p>This is a free screening tool. It uses only the province figures published in the Lumen8 <a href="{STUDY}">Indonesia unelectrified villages data study</a>, drawn from the {html.escape(REGISTER)}, plus one national figure from the World Bank. That study publishes figures for its five largest provinces; the other 31 provinces appear here as one combined row and are not split up until the full province table is reviewed and published.</p>
<section class="calc gap" id="explorer" aria-labelledby="gap-h">
<h2 id="gap-h">Pick a province</h2>
<form class="calc-form" id="gap-form" novalidate>
<label class="calc-f calc-wide" for="gap-prov"><span>Province</span><select id="gap-prov" name="prov">{"".join(opts)}</select>
<small>Five provinces are published individually. The combined row is the national register minus those five.</small></label>
</form>
<dl class="calc-out" aria-live="polite">
{fig("unelectrified", "Unelectrified households", fmt(nat["unelectrified"]))}
{fig("villages", "Villages in the register", fmt(nat["villages"]))}
{fig("share_v", "Share of the register's villages", fmt(nat["share_v"], 1), '<span class="calc-u">%</span>')}
{fig("share_h", "Share of the register's unelectrified households", fmt(nat["share_h"], 1), '<span class="calc-u">%</span>')}
{fig("avg", "Unelectrified households per register village", fmt(nat["avg"], 1))}
</dl>
<p class="calc-note">Source: {html.escape(REGISTER)}. Shares and households per village are computed here from the published counts. Register villages include partly electrified villages; 2,954 of them have no unelectrified households.</p>
</section>

<h2 id="provinces">Provinces ranked</h2>
<p>Sort by any column with the buttons in the header. The combined row and the national total stay at the foot of the table.</p>
<div class="doc-table"><table id="gap-table">
<caption>Unelectrified villages and households by province, PLN register as loaded in the Lumen8 village module, November 2026</caption>
<thead><tr>{head}</tr></thead>
<tbody>{rows}</tbody>
<tfoot>{foot}</tfoot>
</table></div>

<section class="calc" id="what-would-it-take" aria-labelledby="wwit-h">
<h2 id="wwit-h">What would it take?</h2>
<form class="calc-form" id="gap-screen" novalidate>
<label class="calc-f" for="gap-villages"><span>Villages</span><span class="calc-in"><input id="gap-villages" name="villages" type="number" inputmode="decimal" min="0" step="1" value="{NATIONAL["villages"]}" required aria-describedby="gap-villages-u"><b id="gap-villages-u">villages</b></span>
<small>Filled in from the province above; change it to test a subset.</small></label>
<label class="calc-f" for="gap-hh"><span>Households to connect per village</span><span class="calc-in"><input id="gap-hh" name="hh" type="number" inputmode="decimal" min="0" step="any" value="{hh}" required aria-describedby="gap-hh-u"><b id="gap-hh-u">households</b></span>
<small>Default: the selection's unelectrified households per register village, rounded to a whole household.</small></label>
<label class="calc-f" for="gap-cost"><span>Cost per connection</span><span class="calc-in"><input id="gap-cost" name="cost" type="number" inputmode="decimal" min="0" step="any" value="{cost}" required aria-describedby="gap-cost-u"><b id="gap-cost-u">USD per connection</b></span>
<small>Default USD {fmt(cost)} is the result of the <a href="{COST_GUIDE}">mini-grid cost per connection calculator</a> with its illustrative default inputs. It is not a benchmark; use your own figure and its method.</small></label>
</form>
<dl class="calc-out">
<div class="calc-o calc-main"><dt>Indicative investment</dt><dd><output data-out="investment">USD {fmt(s["investment"])}</output></dd></div>
<div class="calc-o"><dt>Connections</dt><dd><output data-out="connections">{fmt(s["connections"])}</output> <span class="calc-u">households</span></dd></div>
</dl>
<p class="sr-only" data-say aria-live="polite"></p>
<p class="calc-msg" role="status" hidden></p>
<p class="calc-note">Screening estimate, not engineering design or a budget. Villages × households per village × cost per connection. It assumes one technology and one cost for every village; in practice some villages are cheaper to reach by grid extension, some by mini-grid and some by standalone systems, and remote logistics change the cost.</p>
</section>

<h2 id="worked-example">Worked example with the defaults</h2>
<p>For the whole register: {fmt(NATIONAL["villages"])} villages × {hh} households per village = {fmt(s["connections"])} connections, close to the {fmt(NATIONAL["unelectrified"])} unelectrified households the register lists (the difference is the rounding of households per village). At USD {fmt(cost)} per connection that is about USD {fmt(s["investment"])}. Change the inputs and the result updates as you type.</p>

<h2 id="national-access">How this compares with the national access rate</h2>
<p>The World Bank reports that {fmt(WDI["value"], 1)} percent of Indonesia's population had access to electricity in {WDI["year"]}, and {fmt(WDI["rural"], 1)} percent of the rural population (World Development Indicators, <a href="{WDI["url"]}" rel="noopener">EG.ELC.ACCS.ZS</a>, data updated {WDI["updated"]}). The two figures measure different things. The national rate is a share of people; the register lists only villages with an electrification gap, so 30.9 percent of the households it lists are unelectrified. A high national rate and a concentrated gap in eastern provinces are both true.</p>

<h2 id="limits">What the explorer does not show</h2>
<ul class="doc-list">
<li>Per-province figures beyond the five published provinces. The 31 other provinces are one combined row until the full province table is reviewed and published on the <a href="{STUDY}">data study</a>.</li>
<li>Distance to the grid, solar resource, accessibility or a least-cost option by province. The study computes these, but they are not published yet.</li>
<li>Village-level data. The register is not reproduced here.</li>
<li>A reconciliation with ESDM's figure of about 5,700 villages; the data study explains why the counts differ.</li>
<li>A cost benchmark. The cost per connection is your input; the default only shows the arithmetic.</li>
</ul>

<div class="doc-summary"><p>Want this for your district, with grid distance, solar resource and the least-cost option for each village?</p><p><a class="btn primary" href="/studies.html#request"><span>Request a study for your district</span></a></p></div>

<h2 id="updates">Get the full province table</h2>
<p>The full table, every province with grid distance, solar resource and the least-cost option, is published after the
village module run is reviewed. Leave your email and we send you one message when it is out.</p>
<form class="lead-form" id="gap-updates" data-kind="contact" novalidate
  data-msg-ok="Thank you. We will email you once, when the full province table is published.">
  <input type="hidden" name="topic" value="Gap explorer: email me when the full province table is published">
  <input type="hidden" name="consent_version" value="gap-explorer-updates-2026-12-11">
  <label>Work email<input name="email" type="email" autocomplete="email" required maxlength="200"></label>
  <label>Organisation (optional)<input name="organisation" autocomplete="organization" maxlength="160"></label>
  <label class="form-check"><span><input type="checkbox" name="consent" value="1" required> Email me once when the
  full province table is published. Lumen8 may reply to me about it and nothing else; I can ask for my address to be
  deleted at any time.</span></label>
  <input type="text" name="website" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
  <p class="form-note">We use your address only for this; see the <a href="/privacy.html">privacy notice</a>.</p>
  <button class="btn primary" type="submit"><span>Email me the full table</span></button>
  <p class="form-status" role="status" aria-live="polite"></p>
</form>

<h2 id="sources">Sources</h2>
<ul class="doc-list">
<li><a href="{STUDY}">Lumen8 data study</a>: {html.escape(REGISTER)}; national totals and the five published provinces.</li>
<li><a href="{WDI["url"]}" rel="noopener">data.worldbank.org</a>: World Bank, World Development Indicators, access to electricity (% of population), Indonesia, {WDI["year"]}: {fmt(WDI["value"], 1)}; rural: {fmt(WDI["rural"], 1)}.</li>
<li><a href="{JSON_PATH}">gap.json</a>: the figures this page uses, as one small JSON file.</li>
</ul>

<h2 id="related">Related</h2>
<ul class="doc-list"><li><a href="{STUDY}">Rural electrification Indonesia: village data and method</a></li><li><a href="{COST_GUIDE}">Mini-grid cost per connection</a></li><li><a href="/guides/least-cost-electrification-planning/">Least-cost electrification planning</a></li><li><a href="/rural-electrification.html">Rural electrification with Lumen8</a></li></ul>
"""


def ld(url: str) -> list[dict]:
    return [{"@type": "WebApplication", "@id": f"{url}#app", "name": "Lumen8 electrification-gap explorer: Indonesia",
             "url": url, "applicationCategory": "BusinessApplication", "operatingSystem": "Any",
             "browserRequirements": "Requires JavaScript for interactive sorting; figures readable without it.",
             "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
             "description": DESC, "provider": {"@id": "https://lumen8.ai/#organization"}}]
