---
title: "Size a battery storage system"
description: "Configure BESS power, duration, or energy, review the result, and compare design variants in the Utility-scale designer."
product: lumen8
lang: en
section: how-to
slug: size-a-battery-storage-system
status: review
check_markers: 1
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Size a battery storage system

Configure a battery energy storage system in the Utility-scale designer. Set its power, duration, or energy, review its operating value, and compare design variants.

## What this does

The storage stage sizes a battery from the hourly AC series received from the yield stage and dispatches it using the supplied load or price series.

## Before you start

- Place a site pin, draw a boundary, or use a quick box.
- Press **RUN DESIGN** and wait for the run to finish.
- Open **ENGINEERING PACK**.

## Enable and configure storage

1. Open the Utility-scale designer and place your site.
2. In the **STORAGE** section, set **BESS power (MW)** above zero. BESS power (MW) starts at 0, leaving storage unconfigured until you request a BESS.
3. Set **Duration (hours)**. The default is 4.
4. Set **Energy (MWh)**. This field appears once **BESS power (MW)** is above zero. To specify energy directly, edit **Energy (MWh)**; the documented workflow re-solves duration from the edited energy.
5. Set **Grid export limit (MW)** if required. A value of 0 means unconstrained export.
6. Press **RUN DESIGN**. Changing the design after a run marks the previous results as stale.

## Review the storage result

1. Open **ENGINEERING PACK** after the run finishes.
2. Open **HYBRID & SERVICES**.
3. Review the recommended battery and the reason for the recommendation.
4. Open **COST & FINANCE** and review **LCOS**, the battery's cost per kilowatt-hour discharged.

The recommendation can report that no tested battery size improved the evaluated objective, such as IRR, LCOE, or NPV. This is a ranking proxy rather than a bankability test.

LCOS is blank for a solar-only plant. It is also blank, with a warning, when the design includes battery CAPEX but the battery discharged no energy during the simulated year.

## Give the battery an operating opportunity

You can give the battery an operating opportunity in either of these ways:

- Set **Grid export limit (MW)** below the plant's AC rating. Depending on the available yield and clipping data, the battery may store energy that would otherwise be exported or clipped.
- On **HYBRID & SERVICES**, press **20 MW · 4 h + N MW export cap**, where N is 65 percent of the plant's AC rating; this adds the battery and export cap and re-runs.

## Compare design variants

1. Open **ENGINEERING PACK** after the run finishes.
2. Open **COMPARE DESIGNS**.
3. Sweep one or two design settings, up to 24 variants.
4. Rank the variants using an objective. **Minimise LCOE** is the default objective.
5. Open **OPTIMISE DESIGN** to search the design space instead of running a fixed sweep. The search can include **BESS power** and **BESS energy**, subject to its pipeline-run budget.
6. Review each result and its findings. A design is labelled **certified** only when no single change improves the best design.

[CHECK: are BESS power, BESS energy, and BESS duration all available as comparison-matrix variants?]

## If something goes wrong

- **The battery delivers nothing.** Without a price series or load, storage dispatch uses a flat price. A flat price has no spread for arbitrage. An export limit may create an opportunity to store otherwise-exported energy, subject to the available data.
- **The stage reports that no hourly AC series reached storage.** The battery cannot be sized without an hourly AC series from the yield stage. Run the design again and check the Resource and Yield stage findings.
- **The storage stage is not configured.** Set **BESS power (MW)** above zero and run the design again.
- **A capacity or timing figure looks wrong.** Confirm that the series timestep matches the model assumption. Some component models integrate each step as one hour, so a different timestep can make totals wrong.
- **The finance figures look incomplete.** Only battery CAPEX and augmentation are counted in the finance model. Discharged energy is used for LCOS, not as a finance revenue stream. Grid-services revenue is not included in the finance model.
- **The recommendation does not establish bankability.** The storage ranking is a proxy. It does not amount to a bankability test.

## Related

- [Configure a utility project](../how-to/configure-a-utility-project.md)
- [Design a utility layout](../how-to/design-a-utility-layout.md)
- [Optimize a utility design](../how-to/optimize-a-utility-design.md)
- [Price a utility project](../how-to/price-a-utility-project.md)
- [Review utility metrics](../how-to/review-utility-metrics.md)
