---
title: "Run an aquaculture simulation"
description: "Run Aqua’s staged simulation for daily growth, aeration, risk, energy, economics, sustainability and site suitability."
product: lumen8
lang: en
section: how-to
slug: run-an-aquaculture-simulation
status: needs-review
check_markers: 3
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Run an aquaculture simulation

Aqua turns a farm design into a production-cycle calculation. It calculates environmental conditions, growth, survival, harvest, economics, energy, sustainability and site suitability. Results carry a basis: **MEASURED**, **MODELLED**, **DERIVED**, **PRIOR**, **LITERATURE**, **ASSUMED** or **INPUT**.

This guide covers running the simulation and reading its results. For setup, see **Design an aquaculture farm**.

## Before you start

- A site pin. The **Place** step resolves the pin into local metres and classifies it as inland, coastal or offshore. It also finds the country and time zone.
- A species and system. The **Species** step sets the crop. The **Design** step sets the farm system.
- Operations inputs for stocking, seed, feed, aeration, power and PV. Press **Save project** to commit them.
- A simulation tier. The default tier is interactive. A bankable run uses Latin-hypercube Monte Carlo at n=200 and reports P10 and P90. The standard tier uses n=100. [CHECK: how to switch the tier on the Aqua Design step — the labels are not stated in the sources.]

## Run the pipeline

1. Open Aqua. Say “open Aqua” or press the **AQUA** rail button. The studio mounts with the **Place** step first.
2. Complete **Place**, **Species**, **Design**, **Operations** and **Results**. Additional steps include **Compare**, **Export**, **Twin** and **Programme**.
3. On **Results**, press **Run**.
4. Watch the status bar. It shows the active stage. An interactive run takes about 60 seconds.
5. When the run lands, the seven-tile KPI strip and answer card update.

The pipeline runs in this order:

1. Site
2. Environment
3. Design
4. Layout
5. Water
6. Growth
7. Oxygen
8. Nitrogen
9. Risk
10. Harvest
11. Economics
12. Energy
13. Sustainability
14. Uncertainty band
15. Monte Carlo band

A failing stage stops the run and the Results panel marks that stage red. If a run with warnings lands, the **Overview** tab shows a warning row naming the stage and code. Press the row to open the evidence drawer with the full error and source.

## Daily growth and water

For fed pond and tank cycles, the day loop starts from the previous day’s state. It calculates ration, 24 hours of heat, water and salt, waste nitrogen, oxygen with aerator duty, and total ammonia nitrogen, then growth by RK4, size spread, survival and the daily row. Other production types follow separate daily branches.

- **Fed pond and tank**: hourly heat, water, oxygen and aerators, and total ammonia nitrogen.
- **Fed cage**: sea-surface temperature, flushing-limited oxygen and no hourly trace.
- **Seaweed line**: sea-surface temperature, salinity, nitrate and light-driven growth, with no hourly trace.
- **Pond-grown seaweed**: pond heat balance.
- **Recirculating aquaculture system**: controlled water at its set-point.
- **Flow-through raceway**: water supplied by its source.
- **Bivalve and intertidal rack**: filter-feeding without feed, using site temperature, salinity and chlorophyll-a.

The **Heat** calculation treats the pond as one well-mixed layer. Each hour sums absorbed shortwave, incoming and emitted longwave, evaporative cooling, sensible heat and the advective term for water exchange.

The **Water and salt** calculation tracks depth through evaporation, precipitation, seepage and exchange. Salt leaves through seepage. Exchange and top-up add water at the relevant intake salinity. Salt mass is conserved in every branch.

The **Growth** calculation for fed fish uses the Ursin bioenergetic rate, integrated by RK4 at dt = 1 day. Temperature, dissolved oxygen, un-ionised ammonia, salinity, density and feeding level modify the rate.

The **Cross-checks** compare growth with published curves through the thermal growth coefficient and Gompertz curve.

The **Harvest day** is selected after the simulated span. It uses either a fixed DOC or the annualised-margin optimum when prices are available.

Open-water cycles use the day’s sea-surface temperature. They have no pond heat balance or hourly trace in some branches.

## Aeration and oxygen

The dissolved-oxygen step integrates one hour at a time. Wind reaeration, aerator transfer, gross primary production, plankton and bacterial respiration, animal respiration and sediment oxygen demand contribute to the same balance. Aerator duty uses hysteresis based on the on and off set-points, with its state carried between hours.

- **Aeration type**: paddlewheel, aspirator, diffused-air or none.
- **Standard aeration efficiency**: paddlewheel 2.2 kg O₂ per kWh, aspirator 1.6 and diffused air 0.9.
- **Open water without current**: the cage returns ambient dissolved oxygen and flags the hour for review.

The product supports flow-through raceway outlet-oxygen and recirculating-system pump-energy, biofilter and heating calculations. [CHECK: verify the raceway outlet-oxygen calculation and its exact formula in the implementation.]

## Risk

The disease index returns a value from 0 to 1 and a set of flags. It is not a mortality figure. The survival calculation applies disease risk downstream as a loss hazard.

A disease with no information contributes 0. A missing outbreak prior produces a null hazard and removes the “1 in N crops fails” headline.

- **WSSV** replication is suppressed at or above 32 °C.
- **AHPND** is scored for early-cycle outbreaks in the first weeks of culture.
- **EHP** slows growth.
- **Streptococcus** in tilapia is scored above 27 °C.
- **Ice-ice** is scored for seaweed.

The risk stage also covers climate extremes:

- **Marine heatwaves**: contiguous days above the daily 90th-percentile threshold, subject to the configured minimum duration and maximum-gap merging rules.
- **Heatwave categories**: I to IV use multiples of the threshold delta.
- **Cold snaps**: count pond days below the cold minimum.
- **Cyclone exposure**: uses the rate and number of days.

## Energy

The load stack converts aeration, pumping, feeding, cold-chain and drying into hourly series. The PV stage uses global horizontal irradiance and ambient temperature to calculate hourly output per installed kilowatt-peak.

Dispatch meets the critical aeration load first, followed by pumps, feeding and drying.

Unmet critical kilowatt-hours is a hard fail. Add PV, battery or grid, then run again. Least-cost hybrid sizing seeks to keep unmet critical kilowatt-hours at zero. A sizing that cannot do this returns `feasible: false`.

## Economics and market

The grade ladder sorts shrimp by count per kilogram, finfish by weight class and seaweed by dried grade. Price per kilogram comes from the dated market file and the selected channel: farm-gate, wholesale or export.

- **CAPEX**: a bottom-up item list and total.
- **OPEX**: cycle items and annual fixed cost.
- **Cycle profit and loss**: revenue minus cost.
- **Project cash flow**: covers the rate book’s horizon, includes replacements in replacement years and calculates net present value, internal rate of return and payback.

Check these gaps when reading financial results:

- CAPEX prices cages or lines only. Boats, moorings and shore bases are not in the cost books, so returns may read high.
- Without a cost book, CAPEX, OPEX and running cost are unknown.
- A downside run needs a crop price. Without revenue, there is no loss to price.
- DSCR uses an **ASSUMED** annuity loan when project gearing, rate or tenor is not set.

## Sustainability

- **Nutrient budget**: nitrogen and phosphorus in feed minus nutrients in harvested biomass.
- **Carbon footprint**: feed mass and energy use multiplied by the feed emission factor.
- **Mangrove flag**: checked against the site priors.
- **Certification checks**: ASC and BAP-style indicators remain marked **VERIFY** until the current standard version is cited.

## Suitability

The atlas samples visible bounds on a one-degree grid and ranks the cells with the species-specific score. The top cards show the country, suitability class and suggested species. Select a card to move to the site and pin it.

Suitability classes are:

- **S1**: score of 0.83 or higher.
- **S2**: score from 0.66 to below 0.83.
- **S3**: score from 0.50 to below 0.66.
- **N**: score below 0.50.

## Open a result tab

The sticky tab bar contains 17 tabs in two groups:

- **Farm**: Overview, Growth, Water, Feed, Survival, Climate, Harvest, Market, Economics, Energy, Environment and 3D.
- **Deal**: Lender, Insure, Site, Model check and Evidence.

Number keys 1 to 9 open the corresponding farm tab. **Shift+1** to **Shift+5** open the corresponding deal tab. An unavailable tab keeps its position, reads `aria-disabled="true"` and shows the reason on hover.

## Tips

- Keep the interactive tier for exploration. [CHECK: how to switch the tier on the Aqua Design step — the labels are not stated in the sources.]
- A missing value is null with a warning, never zero. The studio displays **NOT ASSESSED** instead of inventing a number.
- Treat **six KPIs never filled** as a result state to investigate.
- Prefer the pinned site for a project. The grid behind the globe and suitability atlas is baked at one degree.
- Use **Run hourly sim** when you need the hourly energy simulation within the Aqua results workflow.

## If something goes wrong

- **The run stops at a stage**: open the warning row on the **Overview** tab. It names the stage and code. Press it to read the full error and source.
- **Unmet critical load**: energy dispatch failed. Add PV, battery or grid, then run again.
- **A demo refuses to load**: the release-A demos — shrimp, grouper, seaweed and pangasius — always load. The v20.1 demos require their species and system data. If that data is unavailable, Lumen8 displays a warning and refuses the run. Wait for the library to load, then try again.
- **Results appear unexpected**: compare them with the validation scorecard. 36 of 55 measured rows are **VERIFIED** against the cited primary source, while 19 are **UNVERIFIED**.
- **The run reports `aborted before start`**: check that species, system and environment inputs are present.
- **The run reports `aborted after design-year cycles`**: review the cycle and harvest inputs.
- **The run reports `not assessed`**: the required information is missing. Review the warning and evidence.
- **A cost result is unknown**: check whether the cost book is available.
- **A compliance result lacks a screening date**: add the site screening date in **YYYY-MM-DD** format.

## Related

- [Design an aquaculture farm](../how-to/design-an-aquaculture-farm.md)
- [Review aquaculture site suitability](../how-to/review-aquaculture-site-suitability.md)
- [Review aquaculture 3D playback](../how-to/review-aquaculture-3d-playback.md)
- [Export aquaculture results](../how-to/export-aquaculture-results.md)
- [Assimilate aquaculture operations data](../how-to/assimilate-aquaculture-operations-data.md)
