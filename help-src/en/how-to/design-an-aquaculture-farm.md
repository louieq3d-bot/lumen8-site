---
title: "Design an aquaculture farm"
description: "Configure an Aqua farm by choosing a site, species, system, farm units and operating assumptions before simulation."
product: lumen8
lang: en
section: how-to
slug: design-an-aquaculture-farm
status: needs-review
check_markers: 2
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Design an aquaculture farm

Design an aquaculture farm in Lumen8 by placing the site, choosing a suitable species and production system, configuring the farm units, and saving the operating assumptions needed for simulation.

This procedure covers the **PLACE**, **SPECIES**, **DESIGN** and **OPS** stages of the Aqua studio. It does not run the simulation. For that, continue to **RESULTS** and select **Run**.

## Before you start

- Open the **AQUA** module. The studio opens on the **PLACE** step with the Lampung vannamei demo loaded.
- Decide whether you will use a pinned site or an existing demo project.
- Keep the species and system compatible. Aqua refuses a system that the selected species does not allow.
- Have your site coordinates and intended farm scale available.

## 1. Configure the site

1. Open **PLACE**.
2. Select a point on the map. The site is pinned only when the current project expects a pin.
3. Review the coordinates shown in the status bar.
4. Alternatively, select **Pin centre** to pin the map centre.
5. Optionally, select **Find best sites** to search the visible area.
6. Review each candidate’s country, suitability class and suggested species.
7. Select a candidate to fly to and pin the chosen site.

For project work, use the pinned site. The suitability atlas and globe use baked one-degree data.

## 2. Choose the species

1. Open **SPECIES**.
2. Search by species name, or use the filters for fed, extractive, penaeid, finfish or seaweed.
3. Review the suggested species for the pinned site.
4. Check the species information shown alongside the selection, including:
   - thermal range;
   - salinity range;
   - oxygen thresholds; and
   - market grade.
5. Select the species card for the species you want to model.

Aqua supports shrimp, finfish and seaweed species, including the species and farm systems listed in the studio. Seaweed is extractive and does not use formulated feed.

## 3. Choose the farm system

1. Open **DESIGN**.
2. Review the available systems.
3. Select the system required by the chosen species.
4. Review the selected system’s:
   - typical depth;
   - typical unit area;
   - liner;
   - seepage;
   - aerator type;
   - preparation days; and
   - fallow days.

## 4. Set the farm scale

1. On **DESIGN**, adjust **Water area (ha)**.
2. Enter the required **Units**.
3. Enter **Unit area (m²)**.
4. Enter **Depth (m)**.
5. Review the resulting water area and farm layout.

[CHECK: how the farm layout is reviewed or edited directly in the live interface is not specified.]

## 5. Configure aeration

1. Open **OPS**.
2. Select **Aeration type**. Available types include paddlewheel, aspirator, diffused-air and none.
3. Enter **Aeration power (kW per ha)**.
4. Select **Aeration control**.
5. For automatic dissolved-oxygen control, enter **Aeration on set-point (mg L⁻¹)** and **Aeration off set-point (mg L⁻¹)**.
6. For scheduled control, complete the 24 schedule entries.

Aerator placement is calculated from the pond’s area and selected power. Ponds use evenly spaced aerators along the long side.

## 6. Configure the production cycle

1. On **OPS**, enter **Density**.
2. Enter **Seed weight (g)**.
3. Enter **Max DOC**.
4. Enter **Feed protein fraction**.
5. Select **Feed mode**.
6. If you select FCR mode, enter **FCR target**.
7. Enter **Exchange percent per day**.
8. Select **Harvest rule**.
9. If you select fixed harvest, enter **Harvest DOC**.
10. Enter **Cycles per year**, or use **auto**.
11. Select **Save project**.

Density is expressed by system type:

- animals per square metre for ponds and tanks;
- animals per cubic metre for cages; and
- animals per metre of line for seaweed.

Cycles are constrained by the culture period, preparation period and fallow period. If the chosen cycle cannot fit the available calendar, Aqua returns **NO FEASIBLE CYCLE**.

## 7. Configure power and solar

1. Select **PV mode**. Available modes are none, ground, roof and floating.
2. Enter **PV capacity (kWp)**.
3. Enter **Battery (kWh)**.
4. Enter **FPV cover fraction**.
5. Select **Power**. Available modes are grid, diesel, pv, pv+bess and hybrid.

Unmet critical kilowatt-hours are a hard failure. Add grid, PV, battery or another available supply if the selected configuration cannot meet the critical load.

## 8. Prepare the simulation

1. Confirm that the site is pinned.
2. Confirm that the species and compatible system are selected.
3. Check the farm size, aeration, stocking, feed, harvest, cycle and power values.
4. Select **Save project**.
5. Review the status message. A successful save shows **Project saved in this browser**.

Aqua can rerun the model when an input changes. This is enabled by default and can be switched off. A live rerun begins only after the first run and only when the edited inputs differ from those used by that run.

## Tips

- Use **Find best sites** for initial exploration, then pin the exact project site.
- Select a demo when you need a complete example before building a project from scratch.
- Leave **Cycles per year** on **auto** unless you have a fixed production plan.
- Check that **Aeration power (kW per ha)** is suitable for the selected pond area.
- Treat unknown values as **NOT ASSESSED**, not as zero.
- The default interactive tier is not bankable. A bankable run uses Monte Carlo analysis and reports P10 and P90.

## If something goes wrong

### The demo cannot be loaded

Some demos are unavailable until their species and system data have loaded. Select another demo and try again once the species library has resolved.

### The selected system is refused

Return to **DESIGN** and choose a system supported by the selected species.

### A cycle cannot be scheduled

Aqua returns **NO FEASIBLE CYCLE** when the configured cycle falls outside the available calendar windows. Review **Max DOC**, preparation days, fallow days and **Cycles per year**.

### The energy design fails

Unmet critical kilowatt-hours mean the farm did not run. Add PV, battery or grid capacity, then review the result.

### The project cannot be saved

Confirm that you have selected a species. The studio stores the project in this browser. If browser storage is unavailable, it displays **Project store unavailable**.

### The site cannot be screened

Run the farm before screening the site. Site compliance also depends on the compliance-rules library and the site grids loading successfully.

## Related

- [Run an aquaculture simulation](../how-to/run-an-aquaculture-simulation.md)
- [Review aquaculture site suitability](../how-to/review-aquaculture-site-suitability.md)
- [Review aquaculture 3D playback](../how-to/review-aquaculture-3d-playback.md)
- [Export aquaculture results](../how-to/export-aquaculture-results.md)
- [CHECK: confirm the related procedure page exists in the help centre](../how-to/assimilate-aquaculture-operations-data.md)
