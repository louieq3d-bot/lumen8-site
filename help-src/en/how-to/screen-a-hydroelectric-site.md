---
title: "Screen a hydroelectric site"
description: "Rank river reaches, pin a site, read screening evidence on the map and run a hydrology analysis for the selected catchment."
product: lumen8
lang: en
section: how-to
slug: screen-a-hydroelectric-site
status: needs-review
check_markers: 2
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# Screen a hydroelectric site

## What this does

Screening a hydroelectric site starts on the map. You review candidate reaches, pin the point you want to study, and inspect the evidence shown around it. These include the catchment corridor and outline, river reach and waterway, nearby existing plants, and site markers.

Once a pin is set, the hydrology analysis runs for that point. It provides a flow ensemble, a flow duration curve band, and a flow grade that indicates the confidence of the flow evidence.

## Before you start

- Open Lumen8 and go to the hydro workspace. [CHECK: the exact menu path to the hydro workspace is not stated in the available interface text.]
- The map is the main surface for this work. Hydro map layers are drawn in this order: catchment glow, reach, waterway, labels, site markers, and pin.
- A live run reads data at the selected pin. The demo run replays a recorded West Java, Cianjur fixture and is not a live run.

## Rank or pin a river

1. Open the **Map legend** to see the active layers. Each active layer has a swatch in the legend.
2. Review the candidate reaches in the **ATLAS · candidates** layer. Candidates are sized by power and coloured by LCOE and score. The map includes a **USD / kWh** label for cost comparison.
3. Read the river-reach evidence. Stream order is shown by line weight, and colour indicates upland area.
4. Click the reach you want to study. If there is no river at the current map view, the interface says **Click a river here to begin**.
5. Review the evidence around the chosen reach: **Catchment corridor**, **Catchment outline**, **River reach**, **Water proximity**, and any **Existing plant (operating)** or **Existing plant (planned)** markers.
6. Set your pin. It appears as **Your pin**. The map then shows the intake, powerhouse, and live corridor between them, labelled **Intake → powerhouse · live corridor**.
7. Confirm the catchment. It is labelled **Auto-delineated from Copernicus GLO-30**. The scheme remains **Awaiting design** until the design stage runs.

## Inspect the screening evidence

Hover over map features to inspect the available evidence. The tooltips cover river reaches, scheme markers, and existing plants. The legend identifies each active layer.

- **Screening-grade estimates from RiverATLAS only. Open grade E. Field measurements required before commit.** appears with candidate points because the candidate layer uses screening-grade RiverATLAS estimates.
- **Water proximity** shows where water lies relative to the site. Its tooltip explains **water nearby — where to look, not what to build**.
- **Scheme reach** and **Headrace / penstock schematic** show how water is routed from the intake to the powerhouse.
- **Weir crest** marks the weir location, and **Diversion intake** marks the intake.
- Existing hydro plants come from the platform power-plant registry. Their markers show the plant name, capacity in MW, and status.

## Run the hydrology analysis

1. Start the analysis from your pin. [CHECK: the exact control label that starts the run from the pin is not stated in the available interface text.]
2. The pipeline runs through catchment, flow, site, scheme, energy, capex, finance, and pack. A failed stage blocks later stages.
3. Watch the **Applying…** indicator while the flow ensemble builds.
4. Review the flow evidence on the Flow step:
   - **GR4J (Perrin et al. 2003) + NASA POWER rain + Oudin PET**
   - **GR4J calibrated to GEOGloWS**
   - **FJ Mock 1973 monthly water balance (Indonesian humid-tropical priors)**
   - **HydroATLAS RiverATLAS v1.0 (WorldClim 2)**
   - **RiverATLAS v1.0 (HydroSHEDS, CC-BY 4.0)**
5. Read the flow grade. **Grade E** means the flow has low confidence; it can result from RiverATLAS-only data or disagreement among sources. It is the cheapest starting point.
6. If the Flow step shows a **Gauge here for 12 months** card, use it to identify the next evidence step. Field measurements are required before commitment.
7. Return to the map. The completed run supplies the pin, catchment polygon, corridor river, and site markers.

## Tips

- Treat a first screening run as planning evidence, not a commitment.
- Keep the **Map legend** open while comparing reaches so that each marker and colour has a clear meaning.
- Review the active flow sources before relying on the result. A source that cannot be queried becomes a warning. If every source fails, the ensemble is built from RiverATLAS-only data and the flow grade is **E**.

## If something goes wrong

- **Click a river here to begin** or **no river exists**: there is no usable reach at the current map view. Move the map or select another reach.
- **no fetch implementation available**: this source could not be queried in the current runtime. Check the connection or try another source.
- **missing data**: the feature has no usable data.
- **Style is not done loading**: the layer styling has not finished. Wait, then inspect the feature again.
- **Open a run first**: no run is available for the requested operation. Pin a site and start the analysis first.
- The flow grade is **E**: the flow evidence has low confidence. Review the available sources and follow the Flow step’s measurement guidance.

## Related

- [Design a hydroelectric scheme](../how-to/design-a-hydroelectric-scheme.md)
- [Review hydro accuracy](../how-to/review-hydro-accuracy.md)
- [Build a hydro cost model](../how-to/build-a-hydro-cost-model.md)
- [Evaluate hydro finance](../how-to/evaluate-hydro-finance.md)
- [Explore village map layers](../how-to/explore-village-map-layers.md)
