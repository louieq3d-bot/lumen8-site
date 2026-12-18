"""On-page screening calculators for three keyword pages (L8-KW-05 and friends), rendered by tools/site_pages.py.

Each calculator is a plain form; js/calc.js recomputes the result as the reader types. The same formulas live here so
the page ships with the result for the default inputs already filled in (readable without JavaScript) and so the
worked example in the page copy can be checked against the calculator: tools/site_pages.py fails the build if a
default result is missing from the page copy.

  l8-003  /guides/mini-grid-cost/                   capex per connection from kWp, kWh, connections and unit costs
  l8-018  /guides/avoided-emissions-calculation/    kWh x grid factor / 1000, factors from /data/grid-emission-factors/
  l8-022  /guides/telecom-tower-solar-hybrid/       diesel litres, USD saved and simple payback for a tower hybrid

Default inputs are illustrative values, labelled as such on the page; they are not quotes, prices or benchmarks.
"""
from __future__ import annotations

import html
import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOTE = ("Screening estimate, not engineering design. The default inputs are illustrative values that show the "
        "arithmetic; replace them with figures for your own site.")


def fmt(x: float, dp: int = 0) -> str:
    """1234.5 -> '1,235' (dp=0); same rounding as js/calc.js (half away from zero)."""
    q = 10 ** dp
    v = math.floor(abs(x) * q + 0.5) / q
    return ("-" if x < 0 and v else "") + f"{v:,.{dp}f}"


# ------------------------------------------------------------------------------------------------------ formulas
def minigrid(v: dict) -> dict:
    solar, batt, net = v["kwp"] * v["pv_cost"], v["kwh"] * v["batt_cost"], v["conn"] * v["net_cost"]
    sub = solar + batt + net
    total = sub * (1 + v["other_pct"] / 100)
    return {"solar": solar, "batt": batt, "net": net, "other": total - sub, "total": total,
            "per_conn": total / v["conn"] if v["conn"] > 0 else None, "per_kwp": total / v["kwp"] if v["kwp"] > 0 else None}


def emissions(v: dict) -> dict:
    kg = v["kwh"] * v["factor"]
    return {"kg": kg, "t": kg / 1000}


def telecom(v: dict) -> dict:
    load = v["load"] * 8760
    grid_share = min(max(v["grid_h"], 0), 24) / 24
    e_grid, e_diesel = load * grid_share, load * (1 - grid_share)
    solar = min(v["kwp"] * v["yield"], load)
    d_diesel = min(solar, e_diesel)
    d_grid = min(solar - d_diesel, e_grid)
    litres = d_diesel * v["sfc"]
    usd_d, usd_g = litres * v["diesel"], d_grid * v["tariff"]
    net = usd_d + usd_g - v["om"]
    return {"load": load, "e_diesel": e_diesel, "e_grid": e_grid, "solar": solar, "d_diesel": d_diesel, "d_grid": d_grid,
            "litres": litres, "usd_d": usd_d, "usd_g": usd_g, "gross": usd_d + usd_g, "net": net,
            "payback": v["capex"] / net if net > 0 else None}


# --------------------------------------------------------------------------------------------- grid factor list
def ifi_factors() -> list[tuple[str, str, int]]:
    """(country, column, gCO2/kWh) from the sourced table on /data/grid-emission-factors/ (content/kw/l8-019.json)."""
    p = json.loads((ROOT / "content" / "kw" / "l8-019.json").read_text(encoding="utf-8"))
    body = "\n".join(s.get("body_md", "") for s in p["sections"])
    rows = re.findall(r"^\|\s*([A-Z][A-Za-z -]+?)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*Combined margin\s*\|\s*IFI dataset v2\.0", body, re.M)
    if len(rows) < 8:
        raise SystemExit("calculators: could not read the IFI table from content/kw/l8-019.json")
    out = []
    for country, firm, inter in rows:
        out.append((country, "intermittent", int(inter)))
        out.append((country, "firm", int(firm)))
    return out


# -------------------------------------------------------------------------------------------------- definitions
# field: (id, label, unit, default, min, step, hint)
CALCS = {
    "l8-003": {
        "kind": "minigrid", "title": "Mini-grid capex per connection calculator",
        "fields": [
            ("kwp", "Solar PV capacity", "kWp", 60, 0, "any", ""),
            ("pv_cost", "Installed solar cost", "USD per kWp", 1000, 0, "any", "Modules, mounting, inverters and installation."),
            ("kwh", "Battery storage", "kWh", 200, 0, "any", ""),
            ("batt_cost", "Installed battery cost", "USD per kWh", 400, 0, "any", "Batteries, battery inverters and installation."),
            ("conn", "Connections", "number", 300, 1, "1", ""),
            ("net_cost", "Distribution network and connection cost", "USD per connection", 500, 0, "any",
             "Poles, conductors, service drops and meters, spread over the connections."),
            ("other_pct", "Other costs", "% of the lines above", 20, 0, "any",
             "Powerhouse, development, logistics and contingency."),
        ],
        "outputs": [("per_conn", "Capex per connection", "USD", 0), ("total", "Total capex", "USD", 0),
                    ("per_kwp", "All-in capex per kWp of solar", "USD", 0), ("solar", "Solar", "USD", 0),
                    ("batt", "Battery", "USD", 0), ("net", "Network and connections", "USD", 0), ("other", "Other costs", "USD", 0)],
    },
    "l8-018": {
        "kind": "emissions", "title": "Avoided emissions calculator",
        "fields": [
            ("kwh", "Annual renewable generation", "kWh per year", 100000, 0, "any", ""),
            ("factor", "Grid emission factor", "kg per kWh", 0.677, 0, "any",
             "Pick a factor above or type your own; state its source, year and gas basis beside the result."),
        ],
        "outputs": [("t", "Avoided emissions", "tonnes per year", 1), ("kg", "Avoided emissions", "kg per year", 0)],
    },
    "l8-022": {
        "kind": "telecom", "title": "Telecom tower solar hybrid savings calculator",
        "fields": [
            ("load", "Average tower load", "kW", 2, 0, "any", ""),
            ("grid_h", "Grid supply", "hours per day", 12, 0, "any", "Use 0 for an off-grid tower on diesel alone."),
            ("diesel", "Diesel price", "USD per litre", 1.2, 0, "any", "Delivered to site, including transport."),
            ("sfc", "Generator fuel use", "litres per kWh", 0.5, 0, "any", "From the generator's datasheet at its real loading, or fuel records."),
            ("tariff", "Grid tariff", "USD per kWh", 0.15, 0, "any", ""),
            ("kwp", "Solar PV size", "kWp", 10, 0, "any", ""),
            ("yield", "Usable solar yield", "kWh per kWp per year", 1400, 0, "any",
             "Energy delivered to the load after system and battery losses."),
            ("capex", "Installed system cost", "USD", 30000, 0, "any", "Solar, batteries, controller and installation."),
            ("om", "Added operating cost", "USD per year", 300, 0, "any", "Maintenance of the new solar and battery system."),
        ],
        "outputs": [("litres", "Diesel saved", "litres per year", 0), ("gross", "Fuel and grid savings", "USD per year", 0),
                    ("net", "Net savings after operating cost", "USD per year", 0), ("payback", "Simple payback", "years", 1),
                    ("usd_d", "Diesel savings", "USD per year", 0), ("usd_g", "Grid savings", "USD per year", 0)],
    },
}
FN = {"minigrid": minigrid, "emissions": emissions, "telecom": telecom}

# ------------------------------------------------------------------------------------------- published benchmarks
# Figures exactly as printed in the cited report (page numbers are the report's own). Checked on the date given; the
# calculator states where the reader's capex per connection sits against the per-connection averages (js/calc.js too).
BENCH = {
    "l8-003": {
        "checked": "18 December 2026",
        "sources": {
            "esmap19": ("ESMAP 2019", "https://documents1.worldbank.org/curated/en/300241561040821658/pdf/Mini-Grids-for-Half-"
                        "a-Billion-People-Market-Outlook-and-Handbook-for-Decision-Makers-Executive-Summary.pdf",
                        "ESMAP (World Bank), Mini Grids for Half a Billion People: Market Outlook and Handbook for Decision "
                        "Makers, Executive Summary, Technical Report 014/19, June 2019"),
            "amda22": ("AMDA 2022", "https://www.africamda.org/wp-content/uploads/2025/01/AMDAs-Benchmarking-Africas-"
                       "Minigrids-Report_2022.pdf",
                       "Africa Minigrids Developers Association (AMDA), Benchmarking Africa's Minigrids Report 2022"),
            "amda24": ("AMDA 2024", "https://www.africamda.org/wp-content/uploads/2025/04/Benchmarking-Africas-Minigrids-"
                       "Report-2024-Online-version.pdf",
                       "Africa Minigrids Developers Association (AMDA), Benchmarking Africa's Minigrids Report 2024"),
        },
        # metric, figure, sample or region, data year, source, where, per-connection value (None: not per connection), label
        "rows": [
            ("Capex per connection", "USD 930 (average)", "35 companies in 12 African countries", "2020",
             "amda22", "p. 43", 930, "AMDA 2022, 2020 data"),
            ("Capex per connection", "USD 1,046 (average)", "Western and Central Africa, from 27 companies",
             "2021 to Q3 2024", "amda24", "Figure 12, p. 45", 1046, "AMDA 2024, Western and Central Africa"),
            ("Capex per connection", "USD 1,948 (average)", "Eastern and Southern Africa, from 27 companies",
             "2021 to Q3 2024", "amda24", "Figure 12, p. 45", 1948, "AMDA 2024, Eastern and Southern Africa"),
            ("Capex per connection", "USD 1,988 (average)", "53 operating mini grids surveyed, Africa and Asia",
             "Not stated (published 2019)", "esmap19", "p. 44", 1988, "ESMAP 2019, 53 surveyed mini grids"),
            ("Capex per connection", "USD 2,175 (average)", "More than 7,500 planned (estimated) mini grids in ESMAP's database",
             "Not stated (published 2019)", "esmap19", "p. 45", 2175, "ESMAP 2019, planned mini grids"),
            ("All-in capex per kWp", "USD 6,807 per kWp (four-year rolling average)", "African mini grids, from 27 companies",
             "2021 to Q3 2024", "amda24", "p. 44", None, ""),
            ("Capex per kW of firm output (generator plus battery inverter kW, not solar kWp)", "About USD 3,900 per kWfirm (survey median USD 3,908, projects above USD 8,000 per kWfirm removed)",
             "Solar and solar-hybrid mini grids", "2018", "esmap19", "pp. 21-22", None, ""),
        ],
    },
}


def bench_refs(pid: str) -> list[list]:
    """[[USD per connection, label], ...] in ascending order, for the position line (same list goes to js/calc.js)."""
    return sorted([r[6], r[7]] for r in BENCH[pid]["rows"] if r[6] is not None)


def bench_position(x, refs: list[list]) -> str:
    """Where a capex per connection sits against the cited averages; js/calc.js builds the same sentence."""
    if x is None:
        return ""
    x = round(x)   # compare the figure the page shows, not the unrounded one
    def items(sel):
        t = [f"USD {fmt(v)} ({l})" for v, l in refs if sel(v)]
        return ", ".join(t[:-1]) + " and " + t[-1] if len(t) > 1 else "".join(t)
    parts = [f"{w} {items(f)}" for w, f in (("above", lambda v: x > v), ("equal to", lambda v: x == v),
                                             ("below", lambda v: x < v)) if items(f)]
    return ("Your capex per connection against published averages (nominal USD; different years, regions and cost scopes, "
            "see table below): " + "; ".join(parts) + ".")


def defaults(pid: str) -> dict:
    return {f[0]: f[3] for f in CALCS[pid]["fields"]}


def results(pid: str) -> dict:
    return FN[CALCS[pid]["kind"]](defaults(pid))


def show(value, unit: str, dp: int) -> str:
    if value is None:
        return "n/a"
    s = fmt(value, dp)
    return f"USD {s}" if unit == "USD" else s


def render(pid: str) -> str:
    c = CALCS[pid]
    res = results(pid)
    rows = []
    if c["kind"] == "emissions":
        opts = "".join(
            f'<option value="{g / 1000:g}"{" selected" if (k, col) == ("Indonesia", "intermittent") else ""}>'
            f'{html.escape(k)}, {"intermittent (solar, wind)" if col == "intermittent" else "firm (hydro, geothermal)"}: '
            f'{g / 1000:g} kg CO2/kWh</option>' for k, col, g in ifi_factors())
        rows.append('<label class="calc-f calc-wide" for="calc-pick"><span>Grid factor from the table on '
                    '<a href="/data/grid-emission-factors/">grid emission factors</a></span>'
                    f'<select id="calc-pick" data-pick="factor">{opts}<option value="">Your own factor</option></select>'
                    '<small>Combined margin, IFI Dataset of Default Grid Factors v2.0 (July 2019), national grids, '
                    'CO2 only. Pick a factor that matches your grid, year and technology.</small></label>')
    for fid, label, unit, dv, mn, step, hint in c["fields"]:
        rows.append(f'<label class="calc-f" for="calc-{fid}"><span>{html.escape(label)}</span>'
                    f'<span class="calc-in"><input id="calc-{fid}" name="{fid}" type="number" inputmode="decimal" '
                    f'min="{mn}" step="{step}" value="{dv:g}" required aria-describedby="calc-{fid}-u">'
                    f'<b id="calc-{fid}-u">{html.escape(unit)}</b></span>'
                    + (f"<small>{html.escape(hint)}</small>" if hint else "") + "</label>")
    outs = []
    for i, (oid, label, unit, dp) in enumerate(c["outputs"]):
        u = "" if unit == "USD" else f' <span class="calc-u">{html.escape(unit)}</span>'
        outs.append(f'<div class="calc-o{" calc-main" if i == 0 else ""}"><dt>{html.escape(label)}</dt>'
                    f'<dd><output data-out="{oid}" data-dp="{dp}" data-usd="{1 if unit == "USD" else 0}" for="calc-form-{pid}">'
                    f'{show(res[oid], unit, dp)}</output>{u}</dd></div>')
    pos = ""
    if pid in BENCH:
        refs = bench_refs(pid)
        pos = (f'<p class="calc-note calc-bench" data-bench="{html.escape(json.dumps(refs))}">'
               f'{html.escape(bench_position(res["per_conn"], refs))}</p>\n')
    return (f'<section class="calc" data-calc="{c["kind"]}" aria-labelledby="calc-h">\n'
            f'<h2 id="calc-h">{html.escape(c["title"])}</h2>\n'
            f'<form class="calc-form" id="calc-form-{pid}" novalidate>{"".join(rows)}</form>\n'
            f'<dl class="calc-out">{"".join(outs)}</dl>\n{pos}'
            # one polite announcement of the headline result, debounced by js/calc.js (not seven outputs per keystroke)
            f'<p class="sr-only" data-say aria-live="polite"></p>\n'
            f'<p class="calc-msg" role="status" hidden></p>\n'
            f'<p class="calc-note">{html.escape(NOTE)}</p>\n</section>' + bench_html(pid))


def bench_html(pid: str) -> str:
    """The dated 'Published benchmarks' table under the calculator, every figure with its source, page and year."""
    if pid not in BENCH:
        return ""
    b, e = BENCH[pid], html.escape
    src = b["sources"]
    trs = "".join(f"<tr><td>{e(m)}</td><td>{e(fig)}</td><td>{e(smp)}</td><td>{e(yr)}</td>"
                  f'<td><a href="{e(src[k][1])}" rel="noopener">{e(src[k][0])}</a>, {e(where)}</td></tr>'
                  for m, fig, smp, yr, k, where, _v, _l in b["rows"])
    lis = "".join(f'<li><a href="{e(u)}" rel="noopener">{e(short)}</a>: {e(full)}.</li>' for short, u, full in src.values())
    return ('\n<section class="calc-sources" aria-labelledby="published-benchmarks">\n'
            '<h2 id="published-benchmarks">Published benchmarks</h2>\n'
            f'<p>Figures as printed in each report, checked on {e(b["checked"])}. They are averages from the stated '
            'samples (the per-kWfirm row is a median), not price ranges, and each report counts capex in its own way.</p>\n'
            '<div class="doc-table"><table><thead><tr><th>Metric</th><th>Figure</th><th>Sample or region</th>'
            f'<th>Data year</th><th>Source</th></tr></thead><tbody>{trs}</tbody></table></div>\n'
            '<p>To compare, set your capex per connection beside the row closest to your project in region, year and '
            'cost scope; a large gap is a reason to recheck your inputs and scope, not a verdict on the project.</p>\n'
            f'<ul class="doc-list">{lis}</ul>\n</section>')


SCRIPT = '<script src="/js/calc.js" defer></script>\n'


def check_copy(pid: str, page_text: str) -> list[str]:
    """Every headline default result must appear in the page copy's worked example."""
    c, res, miss = CALCS[pid], results(pid), []
    for oid, label, unit, dp in c["outputs"]:
        if res[oid] is None:
            continue
        s = fmt(res[oid], dp)
        if s not in page_text:
            miss.append(f"{pid}: default result {label} = {s} not in the page copy")
    return miss
