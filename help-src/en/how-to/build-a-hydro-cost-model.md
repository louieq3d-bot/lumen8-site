---
title: "Build a hydro cost model"
description: "Build a hydro BOQ take-off and CAPEX band, then review OPEX and cost caveats before using the figures."
product: lumen8
lang: en
section: how-to
slug: build-a-hydro-cost-model
status: needs-review
check_markers: 8
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Build a hydro cost model

## What this does

The **COST** step turns the design cards in your hydro run into a BOQ take-off, a CAPEX band and an annual OPEX estimate. It also records the basis for each figure and identifies lines that remain unpriced.

The take-off and CAPEX band are separate. The band is engineering judgement. The BOQ requires a valid rate book before it can become a priced total. [CHECK: how pricing is initiated in the customer-facing product]

## Before you start

- Complete the **SCHEME** stage so the component design cards contain take-off quantities. [CHECK: is the COST step visible to customers?]
- Check the run for **ASSUMED** values and warnings. These are modelled defaults, not measured or quoted values.
- Confirm that positive, finite installed capacity and head values are available if you need a CAPEX band.

## Build the cost model

1. **Complete the scheme design.**  
   Run the **SCHEME** stage before cost assessment. It designs the weir, waterway and powerhouse and attaches take-off quantities to component cards.

   If the screen shows **“No quantities: no design card in the scheme carries a take-off.”**, the scheme does not contain the quantities needed for pricing. [CHECK: how the live product exposes the SCHEME stage to customers]

2. **Review the BOQ take-off.**  
   The take-off merges the BOQ lines from components in the scheme’s declared order. This keeps the audit trail reproducible.

   The take-off also adds two lump-sum site lines:
   - **River diversion during construction (cofferdam + bypass)**
   - **Site facilities (camp, offices, stores, yard, first aid, security)**

   Each site line has a quantity of 1. If a key appears more than once, its quantities are added together. Its description, basis and note come from the first occurrence.

3. **Review the CAPEX band.**  
   The band contains low, mid and high values in USD. The mid value is labelled as the CAPEX midpoint used by the finance screen.

   The engineering band can use these methods:
   - ORNL/TM-2012/501: `ICC_USD2011 = 110,168 · P^0.7 · H^-0.35`, inflated by an **ASSUMED** CPI factor of 1.43 from 2011 to 2025. This method applies to installed power from 5 to 30,000 kW and head from 3 to 500 m.
   - IEA-ETSAP small hydro: US$ 2,000–7,500/kW.
   - IEA-ETSAP mini hydro: US$ 2,500–10,000/kW.
   - Indonesian micro-hydro reference: US$ 2.0–2.5 M/MW.

   For the methods that are in scope for the run, the mid is the geometric mean of their midpoints, and the low and high are the minimum and maximum of their ranges. If high divided by low is greater than 3, the run raises **CAPEX_BAND_WIDE**.

4. **Check whether the BOQ is priced.**  
   These labels are supported by the cost model: [CHECK: are these cost outputs visible to customers?]
   - **BOQ by component**
   - **BOQ per kW**
   - **BOQ total (bottom-up)**
   - **CAPEX band**
   - **BOQ inside the band?**

   A missing rate is not treated as zero. Lines without a dated rate are excluded from the priced total, listed under **Unpriced lines** and marked **PARTIAL — unpriced lines excluded**. The total is therefore a floor.

   If the rate book cannot be read, the run may show **“Quantities cover every component, but this run has no priced BOQ (rate book not loaded)”**.

5. **Check the XLSX engineering pack.**  
   In the XLSX engineering pack, BOQ amounts use live `qty × rate` formulas with cached engine values. Totals use SUM formulas. Editing a rate therefore updates the calculated CAPEX. [CHECK: is the XLSX engineering pack visible to customers?]

6. **Review the OPEX estimate.**  
   **Operating cost** shows annual OPEX. **OPEX as share of CAPEX** shows the corresponding percentage.

   When no dated OPEX row exists in the rate book, the fallback is 2% of CAPEX per year and is labelled **ASSUMED**. It is the geometric mean of the 1.5%–2.5% small-hydro reference band.

7. **Carry the notes into the deliverables.**  
   The PDF dossier, executive brief and XLSX engineering pack draw their cost figures from the same run and state relevant caveats; they do not replace the run's screening-grade limits.

## Cost notes and labels

| Label | Meaning |
|---|---|
| **CAPEX band (low / mid / high)** | Low, mid and high values from the cost methods in scope for the run. |
| **CAPEX mid (drives finance)** | The CAPEX midpoint used by the finance screen. |
| **CAPEX per kW (mid)** | The CAPEX midpoint expressed per installed kW. |
| **BOQ by component** | Take-off lines grouped by component. |
| **BOQ total (bottom-up)** | Total of the priced lines only. |
| **Unpriced lines** | Lines without a dated rate in the rate book. |
| **PARTIAL — unpriced lines excluded** | The displayed total is a floor because some lines are excluded. |
| **Direct cost (priced lines)** | Cost of lines that carry a rate. |
| **Operating cost** | Annual OPEX from the rate book or the **ASSUMED** fallback. |
| **OPEX as share of CAPEX** | Annual OPEX expressed as a percentage of CAPEX. |
| **ASSUMED** | A modelled default rather than a measured or quoted value. |
| **NOT ASSESSED — unknown, not zero** | The run has no value for this item. |

## If something goes wrong

- **“data/hydro/rates.json missing or unreadable”**  
  The rate book could not be read, so no line can be priced and the total remains a floor. [CHECK: how rates should be added or updated in the live interface]

- **“No quantities: no design card in the scheme carries a take-off”**  
  Complete the **SCHEME** stage and rerun the cost assessment. [CHECK: is the COST step visible to customers?]

- **“capexBand needs positive finite installed_kW and head_m”**  
  The CAPEX band needs positive, finite installed capacity and head values. Complete the design basis before rerunning the cost assessment.

- **“installed_kW and head_m not both positive — CAPEX band not assessed”**  
  The band remains **NOT ASSESSED** rather than being interpreted as zero. Resolve the installed-capacity or head gap first.

- **“CAPEX band not assessed”**  
  Confirm that the design provides valid installed capacity and head values, then rerun the cost assessment.

- **“data/hydro/rates.json missing or unreadable: empty body”**  
  The rate book is present but empty. [CHECK: how the live product restores or rebuilds an empty rate book]

- **“fallback design, no quantities”**  
  The run uses a fallback design without a take-off, so there are no quantities to price.

## Tips

- Keep the take-off and CAPEX band separate in your review. The band represents engineering judgement, while the priced BOQ represents the supplier-facing cost.
- Read the basis note for every rate. A dated, sourced rate is more useful than a rate without supporting information.
- Use **Unpriced lines** as a procurement list. Obtain a quote for each line before treating the BOQ total as a complete cost estimate.
- Check **ASSUMED** values before using the model for a financing decision.

## Related

- [Screen a hydroelectric site](../how-to/screen-a-hydroelectric-site.md)
- [Design a hydroelectric scheme](../how-to/design-a-hydroelectric-scheme.md)
- [Evaluate hydro finance](../how-to/evaluate-hydro-finance.md)
- [Export a hydro executive brief](../how-to/export-a-hydro-executive-brief.md)
- [Review hydro accuracy](../how-to/review-hydro-accuracy.md)
