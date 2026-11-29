---
title: "Explore village map layers"
description: "Change basemaps, enable intelligence overlays, filter map entities and navigate around selected villages in Lumen8."
product: lumen8
lang: en
section: how-to
slug: explore-village-map-layers
status: needs-review
check_markers: 1
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Explore village map layers

The Village energy map combines village data with optional intelligence overlays. You can change the basemap, filter the entities shown, enable intelligence layers and navigate around a selected village.

## Before you start

Open the Village energy map from the **DESA** module. Its address is `#/analyst`.

## Switch the basemap

1. Open **Toggle layers**.
2. Find **BASEMAP**.
3. Select one of these basemaps:
   - **Satellite**
   - **Dark**
   - **Streets**
   - **Topo**
   - **Light**
4. Select **Close layers**, move the pointer away, or pin the panel to keep it open.

You can also use these shortcuts:

- **S** switches to satellite.
- **M** switches to streets.
- **T** switches to topography.
- **D** switches to dark.

Select **Street overlay** to show roads and road names on satellite imagery.

## Enable intelligence layers

1. Open **Toggle layers**.
2. Select a preset:
   - **DEFAULT** shows villages only.
   - **ECON** shows ability to pay, subsidy gap and fiscal capacity.
   - **GRID** shows Gridfinder MV lines, GPPD plants, composite score and RUPTL targets.
   - **CLIMATE** shows the hazard composite, sea-level exposure and earthquakes.
   - **POLITICAL** shows developability, adat density and election windows.
   - **SOLAR** shows PVOUT, P90 yield, confidence grade and optimum tilt.
   - **CLEAR** turns off every layer.
3. Use the tick boxes to enable individual overlays.

You can also use these shortcuts:

- **H** toggles the heatmap.
- **Shift+H** toggles the 3D hexagons.
- **G** toggles the composite electrification score.
- **N** toggles nighttime view.
- **X** toggles the hazard composite.

## Filter mapped entities

1. Open the map filters.
2. Use **Search village / province / lat,lon** to filter by village, regency or province.
3. Enter a latitude and longitude, such as `-8.6, 120.4`, to move the map to that point.
4. Under **FILTERS**, adjust:
   - **Only unelectrified**
   - **UNELEC HH**
   - **ELEC %**
   - **TOPOGRAPHY**
   - **PRIORITY TIER**
   - **PROVINCES — n/36**
5. Select **Reset filters** to clear the filters and show all 8,493 villages.

The map, lists and charts update to match the filtered entities.

## Navigate around a selected village

1. Select a village dot on the map. The map moves to the village and its intelligence profile opens.
2. Review the available dossier tabs, including **OVERVIEW**, **ECONOMICS**, **INTEL**, **GRID**, **CLIMATE** and **REGULATORY**.
3. Select a village while holding **Shift** to show the inline 3D village extrusion.
4. Pan and zoom the map using its navigation controls.
5. Select **R** to reset the map to the national view.
6. Select **Esc** to close the village profile.

If the browser does not support WebGL, the map uses a simpler clustered view with the same village dots.

## If something goes wrong

- If the map shows **Map data not available**, [CHECK: is refreshing the page the supported remedy for “Map data not available”?]
- If a black basemap appears while map overlays remain visible, wait for the map to recover. The interface may show **Map GPU context lost — recovering…**.
- If the map reports that self-hosted tiles are unreachable, start the tile service with `docker compose --profile tiles up -d`.
- If villages are missing, select **Reset filters**, then refresh if needed.
- If the map style has not finished loading, wait for **Style is not done loading** to clear.
- If WebGL is unavailable, use the clustered fallback and avoid the inline 3D view.

## Related

- [Choose and compare villages](../getting-started/choose-and-compare-villages.md)
- [Navigate in three dimensions](../how-to/navigate-in-three-dimensions.md)
- [Save and share a village view](../how-to/save-and-share-a-village-view.md)
- [Ask a village question](../how-to/ask-a-village-question.md)
- [Troubleshoot missing or stale data](../troubleshooting/troubleshoot-missing-or-stale-data.md)
