---
title: "Configure a utility project"
description: "Configure a utility project with a location, market, module, inverter, design, storage and commercial inputs before running the pipeline."
product: lumen8
lang: en
section: how-to
slug: configure-a-utility-project
status: review
check_markers: 0
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Configure a utility project

Configure a utility project by defining its site, market, equipment and design inputs. The utility pipeline then runs ten stages: **SITE**, **RESOURCE**, **TERRAIN**, **LAYOUT**, **ELECTRICAL**, **YIELD**, **STORAGE**, **COST**, **FINANCE** and **DOCS**.

## Before you start

Have one of the following ready:

- A map location that you can place on the map.
- A boundary file in GeoJSON, KML, KMZ, zipped Shapefile or vertex CSV format.
- A known site from the built-in list.

A site pin and a boundary are required before **RUN DESIGN** becomes available. You can also use a quick box around the pin.

## Configure the site

1. Open the **Utility-scale designer**.
2. In the place search box, enter a place or paste coordinates as `lat, lon`. Select **Go to lat, lon** if available.
3. Choose one of these site methods:
   - Select **DROP PIN**, then click the map to place the site.
   - Select **DRAW SITE**, click each corner, then double-click or press Enter to close the boundary. Press Backspace to remove the last corner.
   - Select **□ 50 ha**, **□ 150 ha** or **□ 300 ha** to create a quick rectangle around the pin.
   - Select **IMPORT**, then choose or drag in a boundary file.
4. Confirm the resolved **SITE** details, including the location, country, CRS and timezone.
5. Set **Grid code / jurisdiction**. Choose the profile that applies to the site.
6. Set **Currency** and **Units**.
7. Review the boundary area and any exclusion zones.
8. For each exclusion zone, choose a **No-build zone type** and enter its setback where required.
9. Use **DRAW BOUNDARY**, **DRAW NO-BUILD**, **MOVE CORNERS**, **CLOSE RING**, **UNDO** or **REDO** to maintain the boundary.

## Select a module and inverter

1. In **DESIGN**, set **Mounting structure**. Available structures include:

   - **Single-axis tracker — 1P, ±60°**
   - **Single-axis tracker — 2P shared-row, terrain-following**
   - **Dual-axis tracker — pedestal**
   - **Fixed tilt — 2P, 20°**
   - **Fixed tilt — 1P, 10° (high GCR)**

2. Set **PV module**. Choose one of the listed modules, such as **JA Solar JAM72D40-585/MB · 585 W**, **Trina Vertex N 720 W**, **LONGi Hi-MO 6 580 W** or **First Solar Series 7 550 W**.
3. Set **Inverter**. Choose a listed inverter, such as **Sungrow SG4400UD-MV-US (central) · 4,400 kW**, **SMA Sunny Central 4600 UP**, **Huawei SUN2000-330KTL-H1 (string)** or **Sungrow SG350HX (string)**.
4. Set **Ground coverage ratio**. The available range is 0.20 to 0.65, with a default of 0.40.
5. Confirm that the selected module and inverter are suitable for the design before running it.

## Set the sizing target

1. In **SIZING**, set **What drives the size** to either:
   - **Land area — fill the whole site**
   - **DC capacity — build to a target MWp**
2. If you selected **DC capacity — build to a target MWp**, enter **Target DC capacity (MWp)**. The default is 100 MWp.
3. Review the fit estimate. It indicates whether the target can fit on the site.
4. After a run, check the packed capacity and whether the land or DC target constrained the design.

## Configure storage

1. In **STORAGE**, enter **BESS power (MW)**. The default is 0, which produces a solar-only design.
2. When BESS power is above zero, set **Duration (hours)**. The default is 4 hours.
3. Review **Energy (MWh)**. Editing the energy value re-solves the duration.
4. Set **Grid export limit (MW)**. A value of 0 means that export is unconstrained.
5. Check whether the storage result includes a dispatch. A battery requires an hourly AC series and a price or load series to evaluate its operation.

## Choose the fidelity tier

Select one of these tiers before running:

- **INTERACTIVE**: uses a 3-year archive, a coarse DEM lattice and permits a flat-ground fallback.
- **STANDARD**: uses a 10-year archive, a finer DEM lattice and ray-cast shading when the solver fleet is reachable.
- **BANKABLE**: uses a 25-year archive, a finer DEM lattice and refuses a flat-ground fallback. It also requires a supplied PPA price and a multi-year P90.

Changing the tier does not recompute an existing run. Results from another tier are marked stale.

## Configure commercial and finance inputs

After a completed run, open **ENGINEERING PACK** and select **COMMERCIAL**.

1. Enter **PPA price** to replace the indicative reference price.
2. Set **PPA tenure** and **Price escalation**.
3. Set **Merchant tail after PPA** if energy will be sold after the PPA term.
4. Review or set **Curtailment** and **Curtailment compensated**.
5. Review the cost inputs, including **Cost scenario**, rate overrides, **EPC margin**, development, IDC and contingency.
6. Review the finance inputs, including **Project life**, **Discount rate**, **Gearing**, **Debt tenor**, **Debt interest rate**, **Tax rate**, depreciation and residual value.
7. Review the **O&M mode** and rate, insurance, land lease and module degradation.
8. Configure **Monte Carlo** if required. Distributions are not sampled by default.
9. Select **Apply** to re-run the design with the commercial inputs.

## Run the pipeline

1. Confirm that the site pin or boundary is valid.
2. Select **RUN DESIGN**.
3. Wait for the ten pipeline stages to finish. The status line reports each stage, the elapsed time and the selected tier.
4. Review **PIPELINE STAGES** for stage status, warnings, errors and results.
5. Check the metrics dock for installed capacity, AC capacity, DC/AC ratio, ground coverage, specific yield, generation, LCOE and CAPEX.
6. Open **ENGINEERING PACK** to review the full design and exportable documents.

## Tips

- A failed stage stops the pipeline. Later results remain absent rather than appearing as zero.
- A boundary under 1 hectare or over 20,000 hectares is refused. A site over 2,000 hectares receives a large-site note.
- The eight known sites include a baked ten-year weather record and can run without reaching the internet.
- If the resource stage cannot obtain an hourly weather record, use a known site or provide another valid record.
- If terrain data is unavailable, **INTERACTIVE** and **STANDARD** can use the declared flat-ground fallback. **BANKABLE** refuses this fallback.
- Re-running after manual layout edits discards those edits and packs the design again.
- Use **COMPARE DESIGNS** to evaluate design variants and **OPTIMISE DESIGN** to search for a stronger configuration.

## If something goes wrong

- **RUN DESIGN is disabled**: check whether a site pin or boundary is present. The button explains the specific reason.
- **Resource fails**: the weather archive may be unavailable or quota-limited. Try a known site or another valid weather source.
- **Terrain fails at BANKABLE**: provide usable terrain data or run at a tier that permits the flat-ground fallback.
- **Finance fails with a tariff warning**: enter a **PPA price** in **COMMERCIAL** and select **Apply**, or use a tier that permits the indicative reference.
- **The battery delivers nothing**: check the price or load series and the **Grid export limit**. A flat price alone does not create an arbitrage opportunity.
- **The layout cannot be solved**: review the boundary, exclusion zones, slope tolerance and terrain data. A site may have no buildable ground after constraints are applied.
- **Metrics are missing**: check the stage inspector. A metric remains absent when its source stage did not produce the required data.

## Related

- [Import a site boundary](../how-to/import-a-site-boundary.md)
- [Design a utility layout](../how-to/design-a-utility-layout.md)
- [Size a battery storage system](../how-to/size-a-battery-storage-system.md)
- [Price a utility project](../how-to/price-a-utility-project.md)
- [Optimize a utility design](../how-to/optimize-a-utility-design.md)
