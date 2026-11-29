---
title: "Size a grow farm system"
description: "Size a Grow farm from hourly energy demand through equipment, costs, financing metrics and supporting engineering outputs."
product: lumen8
lang: en
section: how-to
slug: size-a-grow-farm-system
status: needs-review
check_markers: 2
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Size a grow farm system

Sizing a farm in Lumen8 Grow starts with your design: the site, crops and shares, enclosure, cover, screen, vents, lights, hydroponic systems and add-ons. The engine calculates hourly energy demand and supply, sizes electrical equipment, provides engineering sizing for HVAC and pumps, produces a bill of materials with quantities, prices the bill against the rate book, and calculates financing metrics.

Every result is **Indicative**. Grow computes on one weather year in your browser. It supports design decisions, but it is not a quote or a permit-grade result.

## Before you start

Complete these design steps:

- **Place**: select a site and floor area.
- **Crop**: select at least one crop and set its share. You can select up to three crops, and their shares must add to one.
- **Environment**: select the enclosure, cover, screen, vent and light mode.
- **System**: select a hydroponic system for each crop.
- **Add-ons**: select the equipment and systems your design needs.
- **Build**: run the model.

The **Build** action remains unavailable until the earlier steps are complete.

## How the system is sized

### 1. Energy demand

The energy stage creates an hourly electricity-load profile for the farm.

Per-square-metre drivers, including lighting, heating and cooling, are converted to farm kilowatts using the floor area. Heating and cooling demand are then divided by the relevant coefficient of performance to obtain electrical input.

Constant equipment inputs, such as fans and pumps, can be:

- A constant load.
- An hourly load series.
- `null`, which means no load.

If a required coefficient of performance is missing while thermal demand is present, the relevant load class is marked as missing and a **MISSING_COP** issue is raised. If there is no thermal demand, the missing coefficient does not affect the result.

The **Energy** tab shows hourly demand by class, including lighting, cooling, heating, dehumidification, fans, pumping, aeration, dosing, treatment, cold room and other loads.

### 2. Equipment and hourly supply

The supply model dispatches available equipment in this order:

1. Solar serves the load first.
2. Remaining solar surplus charges the battery.
3. Any further surplus is exported when export is allowed; otherwise, it is curtailed.
4. Battery discharge serves the remaining load.
5. Grid import serves the remaining load when the site is on-grid.
6. A genset operates at its minimum-load floor to serve the remaining load. Excess generation charges the battery; otherwise, it is dumped.
7. Load that remains uncovered is recorded as **unmet**.

The model keeps a proportional record of solar-origin energy held in the battery for the solar-share calculation.

Solar is automatically sized at 50 percent of the farm’s annual electricity demand. Battery storage is automatically sized at four hours of mean load.

### 3. Resilience and power cuts

The **Power cuts** tab reads the grid book’s outage scenario and calculates:

- The share of load met across the year.
- The difference between planned and met harvest.
- The effect of a selected outage profile.

The time-of-use tariff assigns each hour to peak, standard or off-peak. It uses separate schedules for weekdays, Saturdays and Sundays, with high and low seasons.

### 4. Bill of materials

The cost stage reads the farm layout, plumbing, climate and energy sizing. It creates cost lines for the bill of materials.

At this stage, only the quantity is set on each line. Each line also identifies the add-on that produced it. A base-farm line has no add-on attached.

**Design** and **contingency** appear as placeholder lines. The pricer resolves them as percentages of the base total, in order.

The **Engineering** tab provides design-day HVAC sizing, the electrical schedule, pump selection and wind pressure for the structure. The **Water & plumbing** tab provides reservoir sizing and pump head.

### 5. Costs

The pricer reads a rate book containing:

- Market and currency.
- Exchange rate and exchange date.
- Item unit.
- Low, typical and high rates.
- Currency year.
- Source.
- Status.

The core calculates money in US dollars and converts local rates using the rate book’s exchange rate. If the selected rate band is unavailable, it uses the typical rate.

The **Cost** tab shows:

- The bill of materials.
- Priced and unpriced lines.
- Capital cost by category.
- Capital cost per square metre.
- Operating cost by category. [CHECK: is operating cost displayed on the Cost tab?]

A missing rate is never treated as zero. The affected line is named as unpriced, and the displayed total covers only the priced items.

### 6. Financing metrics

The **Business** tab includes:

- Revenue.
- Net present value.
- Internal rate of return.
- Payback in years.
- Debt service coverage ratio.
- Cost per kilogram.
- Tornado sensitivity results.

The **Financing** tab contains the lender case, including senior debt sizing, the amortisation schedule, the debt service reserve account and coverage ratios.

The **Confidence** tab shows the Monte Carlo range for NPV, including P10, P90 and the probability of a positive NPV.

The default financial assumptions use a 10-year horizon and an 8 percent real discount rate.

### 7. Estimate classification

The cost estimate uses the AACE International Recommended Practice No. 18R-97 classification. It reports the estimate class, the maturity of the project-definition deliverables and the expected accuracy band.

The classes are:

- **Class 1 — Check estimate or bid/tender**
- **Class 2 — Control or bid/tender**
- **Class 3 — Budget authorisation or control**
- **Class 4 — Study or feasibility**
- **Class 5 — Concept screening**

Without a quoted share, the estimate falls back to Class 5.

## Steps

1. Open **Grow** on the rail. The Studio opens on a demo farm and starts the engine.
2. Open **Place**. Select **Jakarta**, **Lembang (Bandung highland)**, **Surabaya**, **Cape Town** or **Johannesburg**, then set the floor area.
3. Open **Crop**. Select up to three crops and set their shares.
4. Open **Environment**. Select the cover, screen, vent and light mode.
   - A vertical farm allows only **Sealed HVAC** ventilation.
   - A vertical farm uses sole-source light.
5. Open **System**. Select **NFT**, **DWC (deep water culture)**, **Dutch bucket**, **Slab drip**, **Vertical NFT** or **Ebb and flow** for each crop.
6. Open **Add-ons**. Select any required equipment:
   - **solar**
   - **battery storage**
   - **grid connection**
   - **diesel genset**
   - **grow lights**
   - **CO2 enrichment**
   - **pad-and-fan cooling**
   - **heating**
   - **shade or thermal screen**
   - **rainwater harvesting**
   - **RO and UV water treatment**
   - **nursery**
   - **cold room**
7. Open **Build** and select **Build**.
8. Wait for the stages to finish. They cover site, weather, enclosure, light, climate, crop, suitability, system, nutrient, water, plumbing, loads, supply, cost, finance, market, resilience, plan, risk, lender, engineering and evidence.
9. Open **Energy** to review hourly demand by class and hourly supply.
10. Open **Engineering** to review design-day conditions, HVAC peaks, the electrical schedule, pump selection and wind pressure.
11. Open **Cost** to review the bill of materials, priced and unpriced lines, and capital costs. [CHECK: is operating cost displayed on the Cost tab?]
12. Open **Business** and **Financing** to review NPV, IRR, payback, DSCR and the lender case.
13. Open **Confidence** to review the Monte Carlo NPV range.

## Tips

- Open **Evidence** to review the sources, assumed data values and design defaults used in the run. Treat any value marked as assumed accordingly.
- Open **Accuracy** to review the validation scorecard and model notes.
- Lettuce, basil and tomato are anchored against published field trials. The other seven crops are calibrated to canopy type, with parameters carried as assumed.
- Use **Compare** to keep pinned runs and compare their measures against a selected baseline.
- Use **Methods & reproduce** to review the engine version, input hash and stage count, reproduce the run and compare differences.
- Use **Design it for me** to search design variants against a budget and constraints, then apply the selected design.

## If something goes wrong

### The design is not complete

Open the blocked step in the stepper. The reason for the block is shown on hover. Complete the missing inputs and return to **Build**.

### A cost line is unpriced

Open the **Cost** tab and review the named unpriced items. The total includes only priced items and remains indicative. Where the interface allows it, enter your own price.

### NPV is negative

Review the **Business** tab in this order:

1. Energy price.
2. Crop revenue.
3. Capital cost.
4. Discount rate.
5. Operating cost.

Do not infer a price that the rate book does not contain.

### The results are stale

A design change after the run makes the results stale. Open **Build again** from the stale banner to calculate the current design.

### The yield appears optimistic

For tomato, the model grows in proportion to light and does not include a carbon dioxide term. The **Evidence** tab warns when the design is above the Dutch calibration light or does not use CO2 enrichment.

For lettuce, heat does not reduce growth directly in the growth model. It appears as a suitability flag.

### The 3D farm appears unfinished

The 3D farm is functional, but its visual presentation is still being refined.

## Related

- [Design a controlled-environment farm](../how-to/design-a-controlled-environment-farm.md)
- [Model crop growth](../how-to/model-crop-growth.md)
- [Compare crop performance](../how-to/compare-crop-performance.md)
- [Export a grow feasibility dossier](../how-to/export-a-grow-feasibility-dossier.md)
- [Review grow operation alerts](../how-to/review-grow-operation-alerts.md)
