---
title: "Compare project scenarios"
description: "Compare villages, system designs and portfolio performance, then assess differences, bankability and data provenance."
product: lumen8
lang: en
section: how-to
slug: compare-project-scenarios
status: needs-review
check_markers: 5
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Compare project scenarios

Lumen8 provides village comparisons and side-by-side portfolio analysis. This guide shows how to open comparison tools, select alternative villages or designs, and interpret differences, bankability grades and data provenance.

## Before you start

- Most village comparison tools require you to select a village first. If nothing is selected, the interface may display **Select a village first** or **No village selected**.
- Household counts, unelectrified households and electrification percentage are sourced inputs. Peak sun hours and logistics multipliers are measured metrics.
- Household income, the Village Development Index and poverty figures are modelled.
- For financial figures, run a system design for each village separately and compare the results under the same assumptions.
- Bankability is shown in two forms:
  - `bankability`: the sizing grade displayed on the **BANK** badge.
  - `bankability_with_structure`: the grade after a commercial structure has been applied.

## Compare villages

1. Open the village energy map and select a village. Its dossier opens on the **OVERVIEW** tab.
2. Press **C** to add the selected village to the compare list. You can also use the compare control in the dossier header.
3. Add each alternative village in the same way. The manual compare list holds up to 8 villages.
4. Use **Ask · Natural-Language Village Search** to find a specific village.
5. Press **Shift+V**, or use the compare control in the dossier header after adding the villages, to open **Compare Villages · side-by-side**.
6. Review the summary table, including:
   - tenure grade;
   - developability;
   - annual average loss;
   - ability to pay;
   - `bankability`;
   - `bankability_with_structure`.
7. For capital or return figures, run a system design for each village separately and compare the results under the same assumptions.

You can also create a shortlist of up to 50 resolved villages. Open the side-by-side view from the compare control in the dossier header.

## Compare alternative utility designs

1. Open the utility project you want to compare.
2. Use the comparison controls available for the project. [CHECK: What exact controls and steps open the utility-design comparison view?]
3. Select each alternative design. [CHECK: How are alternative designs selected in the live interface?]
4. Compare the reported differences, validation results and bankability. [CHECK: Which fields and bankability labels are displayed in the utility-design comparison?]

[CHECK: Does the utility project comparison support exporting the comparison, and what file format does it use?]

## Review the Portfolio cockpit

1. Open **PORTFOLIO** from the module rail, press **Shift+I**, or go to `#/portfolio`.
2. Select a site from the **SITES** column. Each card shows the site's state of charge, photovoltaic capacity, battery size and state of health.
3. Use **7D**, **30D**, **90D**, **1YR** or **ALL** to set the timeframe. **30D** is the default.
4. Move between sections with **Overview**, **Site**, **PV Gen**, **BESS**, **Load**, **EMS**, **Network**, **O&M**, **Households**, **Social**, **Productive**, **Carbon**, **Economics** and **Government**.
5. Press Shift with the left or right arrow to move between sections from anywhere.
6. Open an available chart large with the ⤢ button to zoom, download it as a PNG, or close it.
7. Compare the selected site with the other demonstration sites using charts such as **CAPEX DISTRIBUTION BY SITE**, **LCOE BY SITE**, **IRR BY SITE** and **NPV, 25 YEARS**.

[CHECK: Is the Portfolio cockpit Economics and Government content available as a customer-facing scenario comparison workflow?]

## Interpret the differences

- **LCOE** shows the cost of a kilowatt-hour served. Compare it with the tariff the village pays. A project priced above the tariff does not cover its costs at that tariff.
- **IRR** and **NPV** depend on the financial assumptions used. Compare alternatives under the same assumptions.
- **Ability to pay (ATP)** and **willingness to pay (WTP)** are modelled from provincial survey averages, topography and tier. They are not measured in the village.
- **Annual average loss** is the climate-risk figure. Read it alongside the **CLIMATE** tab, where the climate composite and insurability grade are shown.
- **Tenure grade** and **developability** describe whether you can proceed with the project. They do not establish that the project pays.
- **Bankability** describes the outcome of the sizing assessment. `bankability_with_structure` reflects the assessment after the commercial structure has been applied.
- Portfolio tiles identify their provenance as **SYNTHETIC**, **REFERENCE** or **DERIVED**, depending on the source.

## If something goes wrong

- **No village selected. Open a village first or switch to Portfolio explorer.** Select a village on the map, then reopen the comparison.
- **No data for filter.** Review the active filter and check that the required data has loaded.
- **Map data not available.** Check for the message `Genesis server :8613 offline — run launch-genesis-server.bat to enable the building overlay.`
- **charting library unavailable** or **render error**: the affected chart is unavailable. Other charts in the section can still load.
- A comparison may look inconsistent if the alternatives use different assumptions. Check the assumptions before drawing a conclusion.

## Related

- [Choose and compare villages](../getting-started/choose-and-compare-villages.md)
- [Run your first feasibility analysis](../getting-started/run-your-first-feasibility-analysis.md)
- [Compare agrivoltaics designs](../how-to/compare-agrivoltaics-designs.md)
- [Compare crop performance](../how-to/compare-crop-performance.md)
- [Review business performance](../how-to/review-business-performance.md)
