---
title: "Review utility metrics"
description: "Read the utility studio headline metrics, the fidelity tier behind each number, and the warnings that qualify them."
product: lumen8
lang: en
section: how-to
slug: review-utility-metrics
status: review
check_markers: 0
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Review utility metrics

## What this does

The utility-scale studio shows its headline numbers in two places: the always-visible metrics dock, and the engineering pack's **COST & FINANCE** tab. Every figure carries the fidelity tier of the stage that produced it, so a number computed from a short archive is never mistaken for a number computed from a long one. This guide explains where the numbers come from, what each tier means, and which caveats travel with the pack.

## Before you start

You need a completed run. **RUN DESIGN** must have finished, because the metrics dock and the pack are built from what the run produced. If a stage did not run, its row shows an em-dash and the reason — never a zero.

## Read the metrics dock

The metrics dock sits along the bottom of the utility workspace and lists eight headline numbers in a fixed order:

- **MWp** — installed DC capacity.
- **MWac** — inverter AC capacity.
- **DC/AC** — installed DC divided by AC capacity.
- **GCR** — ground coverage ratio, shown as percent.
- **specific_yield** — annual energy per unit of installed capacity.
- **P90** — the high-percentile generation figure.
- **LCOE** — levelised cost of energy.
- **CAPEX** — capital cost.

Each value is tagged with the tier of the stage that produced it. The dock is the answer to "where did this number come from?", which the results column does not answer.

## Choose what the number is worth

Three fidelity tiers are available before a run:

- **INTERACTIVE** — browser-only. A three-year weather archive, a coarse terrain lattice, and a flat-ground fallback if no height data is reachable. One simulated year, so P50, P75, P90 and P99 of the exceedance set are all that single year. There is no real P90 on this tier; the only P90 is the parametric uncertainty stack.
- **STANDARD** — a ten-year archive and a finer terrain lattice. The P90 is estimated from the spread of annual sunshine across the archive years, not simulated.
- **BANKABLE** — a 25-year archive, with the P90 produced by simulating every archive year. It refuses the flat-ground fallback, and it refuses an indicative tariff: the Finance stage fails with **TARIFF_NOT_BOUND** unless a real PPA price is typed.

Picking a tier chip recomputes nothing. Press **RUN DESIGN** again to apply it.

## Know what each headline metric means

- **LCOE** is the plant's lifetime cost per kilowatt-hour in the project currency. It is the net present cost divided by the present value of delivered energy, discounted at the discount rate. It is a cost measure: it does not use the PPA price, the debt terms or tax.
- **NPC** is the discounted sum of everything the plant costs over its life, and is the numerator of LCOE. It excludes revenue, debt and tax.
- **NPV (equity)** is the net present value to the equity investor: the equity cheque, then each year's equity cashflow, discounted at the discount rate. It is one of the four gates of the business case verdict.
- **Project IRR** is the unlevered return on the asset, before debt and tax. **Equity IRR** is the levered return to the equity investor after the loan and tax, and is compared with the **Hurdle equity IRR**.
- **DSCR min** is the worst year's debt service coverage ratio and is the number lenders size debt on. The business case compares it with the **DSCR covenant**. Higher gearing, a shorter tenor or a higher debt rate lower it.
- **LLCR** and **PLCR** are the loan-life and project-life cover ratios, both discounted at the cost of debt.
- **LCOS** is the battery's own cost per kilowatt-hour discharged. It is blank on a solar-only plant.
- **GCR** is the width of the panel rows divided by the distance between rows. A higher GCR packs more megawatts onto each hectare but shades more from row to row.
- **DC/AC ratio** is installed panel capacity divided by inverter AC capacity. Above 1, the inverters clip the surplus in the best hours, which appears as inverter clipping on the loss chain.
- **MWp** and **MWac** are the installed DC and AC capacity of the plant.

## Read the caveats before the metrics

The single most important line on the cost and finance page is the caveat, not the IRR.

- The tariff behind every revenue line is an **INDICATIVE reference price** when you have not typed a PPA price. It is an order-of-magnitude parity check, not a market feed, not a quote, and not a price anyone has offered. While it is in use, the run carries a warning that the figures are indicative and the business case shows **NOT A PRICE**.
- Typing a **PPA price** is what turns the indicative warning off. Clearing the field puts the run back on the indicative price.
- The **merchant tail** applies after the PPA tenure ends: the plant is billed at a share of the final PPA price for the remaining project life.
- **Curtailment** is energy the plant could make but is not allowed to deliver. If **Curtailment compensated** is ticked, the offtaker pays for it and nothing is taken off revenue.
- Unit rates are public benchmarks, not tendered prices.
- Every drawing in the pack is stamped as an engineering study, not for construction.
- Grid-code profiles other than Indonesia's are engineering approximations marked unverified. Where the profile in use is unverified, the pack says so.
- A **BANKABLE** run whose grid-code profile is not the Indonesian one is still not bankable; its own tooltip says so.
- Resource grades are on the run. A weak grade means the P90 should not be quoted to a lender.
- A battery's revenue is not in the finance model. Only its CAPEX, augmentation and, for LCOS, its discharge. Grid-services revenue is not in finance either.

## Check the assumption register

The **ASSUMPTION REGISTER** lists every commercial input behind the finance model, with its value, its unit and who chose it. A value that differs from the default, or that you have touched, is marked as yours; values supplied by the cost template are marked as template values; computed values are marked as derived. The business case tab and the commercial tab read the same register, so the two screens agree row by row.

## Check the stage inspector

The stage inspector lists the ten pipeline stages — SITE, RESOURCE, TERRAIN, LAYOUT, ELECTRICAL, YIELD, STORAGE, COST, FINANCE, DOCS — with each stage's cache state, its fidelity tier badge, how long it took, a one-line summary of what it produced, the input fingerprint behind that output, the last computed timestamp and any error returned. A stage that failed contributes its error; a stage that ran degraded contributes its warning; a stage that never ran contributes an em-dash.

## If something goes wrong

- A metric shows an em-dash: the stage behind it did not run, or did not publish the field. Read the reason in the stage inspector.
- A metric looks too good: check the fidelity tier on the dock and the resource grade on the run.
- The run stopped: the status line names the stage, the message and the code. Everything after the failed stage is empty rather than zero.
- A return figure looks high with a thin DSCR: the deal is usually limited by debt, not by returns.
- A battery delivers nothing: with a flat price and no export limit there is no spread to arbitrage, so zero delivery is correct.

## Related

- [Review utility metrics](../reference/glossary.md)
- [Run your first feasibility analysis](../getting-started/run-your-first-feasibility-analysis.md)
- [Model utility energy yield](../how-to/model-utility-energy-yield.md)
- [Price a utility project](../how-to/price-a-utility-project.md)
- [Optimise a utility design](../how-to/optimize-a-utility-design.md)
