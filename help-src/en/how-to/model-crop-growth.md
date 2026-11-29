---
title: "Model crop growth"
description: "Learn how Lumen8 combines crop models, hourly light and climate, operating conditions, and published benchmarks to estimate growth and yield."
product: lumen8
lang: en
section: how-to
slug: model-crop-growth
status: review
check_markers: 0
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Model crop growth

Grow combines crop-specific growth models with hourly light and enclosure climate data. It then applies the selected operating conditions and compares the result with crop and enclosure benchmarks to estimate cycles, yield, and suitability.

The model runs on one weather year. Every result is indicative rather than permit-grade.

## Before you start

Choose:

- A site from **Jakarta**, **Lembang (Bandung highland)**, **Surabaya**, **Cape Town**, or **Johannesburg**
- A crop
- An enclosure
- A growing system
- Any optional add-ons that affect the model

The crop library contains lettuce, basil, tomato, sweet-pepper, chilli, cucumber, strawberry, pak-choi, kangkung, and microgreens. The enclosure library contains open, net, gh, and vf.

## How growth modelling works

### 1. Resolve the crop parameters

Lumen8 resolves the selected crop into a parameter set. The crop determines:

- Its growth model
- Its nutrient recipe
- Its temperature limits
- Its light requirements
- Its harvest behaviour
- Its reference yield

Lettuce, basil, and tomato are anchored against published field trials. The other seven crops are calibrated by canopy type, and their parameters remain marked as assumed until supported by a paper.

### 2. Build the hourly light model

The light stage calculates photosynthetic light at the canopy for every hour of the weather year. It combines:

- Sunlight
- Cover transmittance
- Structure shading
- Screen effects
- Optional roof photovoltaic shading
- The selected grow-light schedule

It then calculates the daily light integral and the heat released by grow lights into the enclosure.

### 3. Solve the enclosure climate

The climate stage calculates the enclosure’s hourly energy and vapour balance. It accounts for:

- Air and canopy temperature
- Humidity
- Cover and thermal-screen behaviour
- Natural and forced ventilation
- Heating and cooling
- Plant transpiration
- Nutrient-solution temperature

Greenhouses and net houses use their relevant enclosure climate balance. A vertical farm with sealed HVAC uses its closed-room balance.

### 4. Run the crop growth model

Lumen8 steps the crop model through the weather year using the hourly light and climate results.

Lettuce uses a two-state biomass model. Basil and tomato use light-use efficiency with temperature responses. The remaining crops share an anchored model according to canopy type.

The crop runner records:

- Start and harvest days
- Number of cycles
- Biomass per square metre
- Units per square metre where relevant
- Crop losses and stress flags

For crops with a continuous annual cycle, the model records the final cycle at the end of the year. Crop-specific rest periods are applied before production restarts.

### 5. Apply operating conditions

The selected add-ons modify the stages relevant to each system. Examples include:

- **Grow lights** changing supplied light
- **CO2 enrichment** changing the operating environment
- **Heating**, **pad-and-fan cooling**, or a **shade or thermal screen** changing climate conditions
- **Rainwater harvesting**, **RO and UV water treatment**, or a **nursery** changing water or production conditions
- **Solar**, **battery storage**, **grid connection**, and **diesel genset** changing energy supply

The results become stale after an input changes. Use **Build again** to refresh the model.

### 6. Compare the result with benchmarks

Lumen8 compares annual yield with the crop’s reference yield. The yield ratio determines the verdict:

- At least 60% of reference yield: **feasible**
- At least 20% but less than 60%: **marginal**
- Less than 20%: **infeasible**
- A crop and enclosure listed as not recommended: **not-recommended**

The verdict also identifies the largest normalised violation among the assessed rules, including heat, cold, low light, high light, humidity, nutrient-solution temperature, and energy.

Water and pollination can appear in the limit list, but they are not used as pinned verdict rules in this release.

### 7. Review validation and evidence

The **Accuracy** tab shows the validation scorecard for published field trials and includes model notes. The **Evidence** tab records:

- Sources used by the model
- Assumed input values
- Design defaults
- Source licences
- Trial data used for validation

The trial engine compares modelled predictions with published observations. It reports bias, root mean square error, the proportion within 25%, and overall results. The climate and energy benchmark engine compares a run with reference cases and records assumptions explicitly.

## Review the results

After running the model, use the results tabs to review:

- **Overview** for yield and headline KPIs
- **Climate** for hourly temperature, humidity, carbon dioxide, and ventilation
- **Light** for canopy light, daily light integral, photoperiod, and grow-light consumption
- **Crop** for yield, stress flags, and grower losses
- **Nutrients** for the recipe and priced or unpriced salts
- **Water & plumbing** for water use, irrigation, and reservoir requirements
- **Energy** for hourly demand and supply
- **Accuracy** for validation performance
- **Evidence** for sources, assumptions, and defaults

## Tips

- Treat the Overview yield as a design estimate. It is based on the selected site, weather year, and design.
- Check **Crop** for stress flags when a design is only marginal.
- Use **Accuracy** before relying on a result for a sensitive design decision.
- Check **Evidence** for every assumed input or unpriced item.
- Compare the effect of an add-on through **Compare** rather than assuming its impact.

## If something goes wrong

- If results show **Stale**, select **Build again**.
- If the build reports missing inputs, return to the blocked setup step. Its reason is shown on hover.
- If a cost is marked indicative, review **Evidence** for unpriced inputs. Lumen8 does not treat missing prices as zero.
- If climate results differ from expectations, check the site, enclosure, cover, screen, ventilation, and grow-light choices.
- If a crop warning appears, review **Crop** and **Accuracy** before changing the design.

## Related

- [Design a controlled-environment farm](../how-to/design-a-controlled-environment-farm.md)
- [Compare crop performance](../how-to/compare-crop-performance.md)
- [Size a grow farm system](../how-to/size-a-grow-farm-system.md)
- [Export a grow feasibility dossier](../how-to/export-a-grow-feasibility-dossier.md)
- [Review grow operation alerts](../how-to/review-grow-operation-alerts.md)
