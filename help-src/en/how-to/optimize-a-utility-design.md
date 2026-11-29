---
title: "Optimize a utility design"
description: "Vary technical, financial and external assumptions, sweep or search the design space, and rank the resulting utility design metrics."
product: lumen8
lang: en
section: how-to
slug: optimize-a-utility-design
status: needs-review
check_markers: 0
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Optimize a utility design

Use **OPTIMISE DESIGN** to explore alternative utility-scale solar and battery designs. You can vary technical assumptions, test external drivers, search for a better design, and compare the resulting metrics. **COMPARE DESIGNS** provides a focused sweep when you want to test one or two settings against the current design.

## Before you start

You need a completed utility-project run before the engineering pack and the optimisation tools are available.

1. Open the Utility workspace.
2. Place a site pin, draw a boundary, import a boundary, or select a known site.
3. Select **INTERACTIVE**, **STANDARD**, or **BANKABLE**.
4. Select **RUN DESIGN**.
5. Wait for the run to finish, then select **ENGINEERING PACK**.

For tier and run guidance, see [Configure a utility project](../how-to/configure-a-utility-project.md).

## Vary technical assumptions

The design space includes:

- **DC/AC ratio**
- **Ground coverage ratio**
- **Tilt (fixed-tilt only)**
- **Mounting / tracker type**
- **Module catalogue id**
- **Inverter catalogue id**
- **Modules per string**
- **BESS power**
- **BESS energy**
- **Orientation**
- **Table row length**

Some settings depend on each other. A fixed-tilt structure sets the tilt, while the tracking and the row geometry determine other layout properties. The search evaluates each variant through the same implementation used for a normal utility run, so a sweep and a search agree on what a design is worth.

## Vary financial and external assumptions

You can test external drivers around a baseline design. These include:

- **Resource year**
- **CAPEX**
- **Diesel / fuel price**
- **Offtake tariff**
- **Discount rate (WACC)**
- **Curtailment**
- **Module degradation**

A sensitivity run produces a tornado chart — the low, baseline and high deltas on the chosen primary objective — and the full grid of perturbations, so each external driver can be toggled as a what-if case.

For deeper commercial inputs, open **COMMERCIAL** in the engineering pack. It holds the PPA price and tenure, price escalation, merchant tail after PPA, curtailment, project life, discount rate, gearing, debt tenor, debt interest rate, tax rate, depreciation, residual value, O&M mode and rate, insurance, land lease, module degradation, EPC margin, development, IDC, contingency, cost scenario and rate overrides, tax credits, and Monte Carlo. Nothing changes until **Apply** is pressed; Apply re-runs the design and refreshes the pack.

## Run a sweep

Use a sweep when you want to compare a small set of controlled alternatives.

1. Open **ENGINEERING PACK**.
2. Select **COMPARE DESIGNS**.
3. Choose one or two settings to vary.
4. Set the objective, such as minimising LCOE or maximising equity IRR.
5. Run the sweep.
6. Review the ranked variants and their metrics.

The comparison matrix holds 24 or more iterations. It sorts on any objective, metric or composite score, computes geometry differences between two iterations, and can promote an iteration to baseline, with one canonical baseline at a time and the previous baseline preserved.

## Run a search

Use a search when you want the tool to explore a broader design space.

1. Open **ENGINEERING PACK**.
2. Select **OPTIMISE DESIGN**.
3. Choose up to five design variables, such as:
   - **Ground coverage ratio**
   - **DC/AC ratio**
   - **Mounting structure**
   - **BESS power**
   - **BESS duration**
4. Choose the objective. Equity IRR is maximised by default.
5. Set the run budget, **Minimum DSCR**, and any plant AC limit if required.
6. Start the search.
7. Review the best design found and the evidence for its verdict.

The search uses three stages:

1. A full-factorial search while the grid remains within its configured cap.
2. Latin hypercube sampling up to the configured default limit.
3. An RBF surrogate with local refinement up to the configured maximum.

The default run budget is 32 pipeline runs. A verdict is **certified** only when no single-step change improves the best design.

## Compare the resulting metrics

Review the alternatives across the technical and financial results, including:

- **Installed DC**
- **AC capacity**
- **DC/AC ratio**
- **Ground coverage ratio**
- **Specific yield**
- **LCOE**
- **CAPEX**
- **NPV (equity)**
- **Equity IRR**
- **Minimum DSCR**
- **BESS duration**
- **BESS energy**
- **BESS power**

For detailed definitions, see [Review utility metrics](../how-to/review-utility-metrics.md).

When comparing finance results, check the tier and the assumptions used by each run. Do not compare an **INTERACTIVE** result as though it has the same evidence depth as a **BANKABLE** result.

## Interpret a sensitivity result

A tornado bar shows the change in the selected objective when one external driver moves from its baseline to its low or high value.

If a result changes several drivers together, each joint perturbation is attributed to every driver it moves. This inflates individual bars. To attribute the effects cleanly, run separate one-axis probes before asking for a tornado.

## If something goes wrong

- **Budget exhausted before the neighbourhood closed**: the search did not complete its planned refinement. Review the best result found and increase the budget if needed.
- **No feasible design to polish**: the current results did not provide a feasible starting point for local refinement.
- **No improver found** or **no single-step change improves it**: no tested single change improved the selected objective.
- **Training needs at least 3 evaluated iterations**: the surrogate cannot be trained until there are enough evaluated iterations.
- **Nothing scored**: no candidate produced a usable score.
- **None produced a usable Equity IRR**: the candidates did not produce a usable equity-return result.

## Tips

- Start with **COMPARE DESIGNS** to understand one or two variables before running a broad search.
- Keep the objective consistent when comparing variants.
- Review **GENERATION** when specific yield changes.
- Review **COST & FINANCE** when CAPEX, LCOE, NPV, IRR or DSCR drives the decision.
- Treat results with warnings as engineering or screening studies unless the run meets the evidence requirements for a bankable review.

## Related

- [Configure a utility project](../how-to/configure-a-utility-project.md)
- [Design a utility layout](../how-to/design-a-utility-layout.md)
- [Model utility energy yield](../how-to/model-utility-energy-yield.md)
- [Review utility metrics](../how-to/review-utility-metrics.md)
- [Price a utility project](../how-to/price-a-utility-project.md)
