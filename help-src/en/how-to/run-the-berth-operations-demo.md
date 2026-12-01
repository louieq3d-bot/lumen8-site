---
title: "Run the berth operations demo"
description: "Run the 12-step guided OPS berth demo in Maritime, from port selection to results card, and read the evidence behind each step."
product: lumen8
lang: en
section: how-to
slug: run-the-berth-operations-demo
status: needs-review
check_markers: 0
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# Run the berth operations demo

The berth operations demo is a guided, one-click run of the shore-power (OPS) business case. It opens the Maritime workspace, picks a port, frames a berth area of interest, builds the 3D berth twin, sizes and places equipment, routes a cable, simulates a year of calls, computes the business case and renders a daylight hero view — all without you driving the mouse.

Every figure it shows comes from the same engines a hand-driven session calls. The demo sets one input itself: the unit price. It is labelled as an assumption on the results card.

## Before you start

- Open **Maritime** in the Lumen8 workspace.
- The demo needs the port registry to load. The first step waits up to 12 seconds for the Maritime port-list element to mount and up to 25 seconds for the maritime baselines to finish loading.
- Watch the feed badge while the demo runs. If it reads **SYNTHETIC**, the vessels you see are generated demo data, not real AIS.

## Launch the demo

1. Select the **▶ DEMO OPS** chip in the Maritime header.
2. The workspace routes to `#/maritime` and the demo overlay opens. During the run, the overlay is shown above the berth twin.
3. A step ticker appears with twelve rows. Each row moves from running to done and shows the one-line evidence that step produced, plus a running clock so you can see the run is progressing.
4. Press **SHOW STEPS** to expand the ticker if it is collapsed.

## The twelve steps

1. **Open Maritime Intelligence** — the registry loads; the step reports the number of facilities covered.
2. **Select the port** — the port row scrolls into view, the **PORT INTELLIGENCE** panel fills, and the map flies to the port. The step reports the port name, its annual vessel calls and its quay length.
3. **Port-level OPS economics** — the six-tab dossier opens on **Money**, showing the **YEAR-1 REVENUE WATERFALL**, the **20-YEAR CASHFLOW AND CUMULATIVE NPV** and the **NPV SENSITIVITY** tornado. Read the port programme NPV, IRR and payback in years.
4. **Frame the berth AOI** — the demo waits up to fifteen seconds for OpenStreetMap to return the quay bearing, then frames a rectangle on that bearing. If OSM does not answer, a fallback bearing is used. The step reports the rectangle's metres, the quay bearing in degrees, and whether the bearing came from OSM or is assumed.
5. **Build the 3D berth twin** — the twin opens full screen on the AOI with satellite tiles, the OSM quay, ocean and cranes. The step reports the ground resolution in metres per pixel, the quay source, and any warnings.
6. **Size and place the BOS shore-power unit** — the unit is sized against the design ship's hotel load plus twenty percent headroom.
7. **Drop the HVSC connection pit** — the pit is placed at the quay edge.
8. **Route and size the shore-power cable** — the route runs from the placed unit to the pit and is sized in the layer.
9. **Berth a container ship and connect it** — the ship berths alongside and connects to the pit; the cable animates to the ship and the funnel goes dark.
10. **Simulate a full year of calls** — the year runs against a berth configuration the demo sets.
11. **Compute the berth business case** — section 6 · Business case opens with the engine's inputs filled in.
12. **Daylight hero render** — the camera moves to the midday lighting preset and the named viewpoint **ship three-quarter** is applied, with the timeline playing. This step is about the view; the figures stay on screen from step eleven.

## Reading the evidence

- **Provenance chips.** Every constant that reaches a result carries a tier and a source. A number without a source is not treated as a number. Fields marked `*` are assumed defaults, not measurements.
- **Assumed unit CAPEX.** The equipment catalogue publishes no unit price for any of its 17 models, so the panel shows a dash until you type a price. The demo sets one and labels it **ASSUMED CAPEX** on the results card. It is a single hand-set figure and is not scaled to the rating of the unit sized in the run. Replace it with a vendor quote before the figure is repeated to anyone.
- **Grid connection distance.** The distance to the substation is researched for some ports only; the rest carry a placeholder that the dossier's **Grid** tab flags as the largest unpriced item, with a **GAP** block.
- **Traffic.** Read the dossier's traffic badge before quoting economics. Only some facilities have observed traffic; the rest are modelled or have no traffic figure at all.
- **Refusals.** A ship whose hotel load exceeds the unit's rating is refused and counted, not clipped. A utilisation near zero is correct in 2026, because only a few per cent of calling ships are fitted for shore power.
- **Carbon.** On today's grid, shore power adds carbon and removes local NOx, SOx and particulates at the quay. The carbon case needs renewable supply; the **Grid** tab sizes the plant needed to break even.

## Results card

The run ends with an **OPS demo results** card showing the port programme first — NPV, IRR and payback for the whole port, all berths, over twenty years — then the single berth on its own, with the unit CAPEX labelled as an assumption. The card offers three routes onward: **PORT DOSSIER** opens the port dossier, **DESIGN PACK PDF** exports the design pack, and **CASE PANEL** opens section 6 of the berth twin.

## If a step goes wrong

- A failed step turns red and shows its reason. Depending on the failure, the demo may stop.
- **Maritime mode did not mount** — the product did not start. Open Maritime from the **MARINE** entry on the module rail; the address is `#/maritime`.
- **The demo stopped** — the HUD carries the reason for the stop.
- **The berth twin did not finish booting in 60 s** — the scene took longer than the boot window allows. Close the twin and open it again.
- **No quay face — the unit has nowhere to stand** — the coastline snapshot is malformed for that AOI; the AOI needs a straight quay wall.
- **Berth computed on the LAND side of the quay** — the quay face is wound the wrong way.
- **The port registry did not load** — the ports list cannot be read. See [Troubleshoot missing or stale data](../troubleshooting/troubleshoot-missing-or-stale-data.md).
- **vessel-intel.js is unavailable, so no design ship could be built** — vessel intelligence was unavailable.

## Related

- [Investigate a maritime port](../how-to/investigate-a-maritime-port.md)
- [Draw a berth layout](../how-to/draw-a-berth-layout.md)
- [Simulate berth operations](../how-to/simulate-berth-operations.md)
- [Build a berth business case](../how-to/build-a-berth-business-case.md)
- [Troubleshoot missing or stale data](../troubleshooting/troubleshoot-missing-or-stale-data.md)
