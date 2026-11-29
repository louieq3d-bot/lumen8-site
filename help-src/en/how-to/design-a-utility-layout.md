---
title: "Design a utility layout"
description: "Learn how Lumen8 clusters solar tables, assigns inverters, places infrastructure and presents a utility-scale layout in 3D."
product: lumen8
lang: en
section: how-to
slug: design-a-utility-layout
status: review
check_markers: 0
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Design a utility layout

The utility layout stage arranges solar tables within your site boundary, groups them into inverter blocks, places station infrastructure on suitable buildable land and prepares the result for 3D review.

## Before you start

You need a completed site configuration and a valid boundary. Before running a design:

1. Open the Utility workspace.
2. Place the site pin or select a known site.
3. Draw a boundary, apply a quick area box or import a boundary file.
4. Choose a **Mounting structure**.
5. Set the **Ground coverage ratio** and choose whether land area or DC capacity drives the design.
6. Select **RUN DESIGN**.

The layout stage runs after **Site**, **Resource** and **Terrain**. If an earlier stage fails, the layout cannot run.

## Understand the layout result

The layout stage groups tables spatially into blocks without exceeding the DC input limit of one inverter. It then assigns each block to an inverter. The result includes:

- Table positions and orientations
- Inverter assignments
- Inverter stations
- Access and service roads
- The perimeter fence
- The substation and BESS area

The layout summary reports the installed MWp, table count, fill percentage and ground coverage ratio. It also identifies the constraint that stopped the build:

- **dc_target**: the requested DC capacity was reached.
- **area_target**: the allowed footprint was reached.
- **land**: the buildable land was used before either target was reached.

## Review how tables are clustered

The layout engine uses the buildable raster produced from the boundary, terrain and exclusion zones. It packs tables using the selected mounting structure and its slope tolerance.

After packing, it groups tables into spatially coherent blocks. Each block must remain within the inverter’s DC input limit. The layout uses the following mounting structure families:

- **Single-Axis Tracker — 1P, ±60°**
- **Single-Axis Tracker — 2P shared-row, ±55°, terrain-following**
- **Dual-Axis Tracker — Pedestal Mount**
- **Fixed-Tilt Ground Mount — 1P, 10° (high-GCR)**
- **Fixed-Tilt Ground Mount — 2P, 20°**

A row is rejected when its position breaches the structure’s slope tolerance. The terrain stage uses separate north–south and east–west slope tolerances because tracker and fixed-tilt structures do not tolerate cross-slope in the same way.

## Review inverter and station placement

Each clustered block is assigned to an inverter. The station must stand on the supplied buildable raster and outside every table footprint.

The layout also reserves the substation and BESS compound. If no grid connection point is provided, the compound is placed toward the southern edge of the site. This placement is a layout rule, not a surveyed position.

The map legend distinguishes these layout elements:

- Module tables
- Inverter stations
- Roads
- Perimeter fence
- Substation and BESS compound, marked **indicative siting**

## Review the layout in 3D

After a successful run, open **ENGINEERING PACK** and select **3D SITE MODEL**.

The 3D scene presents the solved layout as:

- PV tables and their module positions
- Terrain driven by the available height model
- Access and service roads
- Inverter and MV skid stations
- MV cable trenches
- The perimeter fence
- The HV substation compound
- The BESS yard
- The gen-tie line
- The O&M building and met mast

The scene uses an orbit camera. Sunlight is recalculated from the site latitude, day of year and hour of day so that table shadows respond to the modelled sun position.

Some electrical ratings are solved, but site coordinates are not surveyed. Equipment dimensions come from the electrical design and positions follow stated layout rules. Treat objects marked **indicative: true** as indicative, not as an as-built site survey.

## Review row orientation

The layout can search alternative row rotations. It compares packed MWp and keeps an alternative only when it packs at least 1% more DC than the unrotated rows. If the DC target is already met at 0°, it does not perform this search.

This is a land-packing comparison. It does not include the energy effect of changing row orientation. Use the full design optimiser when you need to assess energy and cost effects together.

## Edit a layout

You can select **EDIT LAYOUT** after a completed run. You can move or delete rows.

Edited rows form a sketch over the solved result. Capacity, cabling, yield and cost still describe the previously solved layout. Re-running the design discards the edits.

## If the layout does not place tables

Check the stage message in the **PIPELINE STAGES** section. Common causes include:

- No buildable ground remains after exclusions and setbacks.
- The slope breaches the selected mounting structure’s tolerance.
- The site has no suitable buildable location for an inverter station.
- The buildable raster or boundary is invalid.
- The requested site area is outside the accepted range.

The **CLEAR** control removes the pin, boundary and results so you can configure the site again.

## Tips

- Review **fill efficiency** on the Layout stage row when it is below 99.5%. It shows how much of the buildable ground the table lattice used after road corridors were removed.
- Keep no-build zones clear of access and service roads.
- Use **COMPARE DESIGNS** to compare layout settings, and **OPTIMISE DESIGN** to assess the combined effect on design variables and financial outcomes.
- Treat the 3D site model as an engineering review model, not as survey evidence or a construction drawing.

## Related

- [Configure a utility project](../how-to/configure-a-utility-project.md)
- [Build a utility digital twin](../how-to/build-a-utility-digital-twin.md)
- [Optimize a utility design](../how-to/optimize-a-utility-design.md)
- [Review utility metrics](../how-to/review-utility-metrics.md)
- [Export a utility engineering package](../how-to/export-a-utility-engineering-package.md)
