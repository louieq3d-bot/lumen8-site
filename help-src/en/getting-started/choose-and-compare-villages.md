---
title: "Choose and compare villages"
description: "Search for villages, inspect their intelligence profiles, compare shortlisted locations and interpret map layers in Lumen8."
product: lumen8
lang: en
section: getting-started
slug: choose-and-compare-villages
status: review
check_markers: 3
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Choose and compare villages

The Village energy map helps you find candidate electrification locations. You can search by village, province or coordinates, apply filters, inspect a village profile and add locations to a side-by-side comparison.

## Before you start

Open the Village energy map from the **DESA** module on the module rail. The map is also available at `#/analyst`.

## Search for a village

1. Open the search panel in the left sidebar.
2. Enter a village name, province or regency in **Search village / province / lat,lon**.
3. Review the matching villages in the map and lists.
4. To move directly to coordinates, enter a latitude and longitude separated by a comma, such as `-8.6, 120.4`.
5. Select a village to open its intelligence profile.

Village names may repeat across provinces. Check the province and regency before selecting a match.

## Filter the visible villages

Use the controls under **FILTERS** to narrow the map and lists.

- **Only unelectrified** is enabled by default. It hides villages with no unelectrified households.
- **UNELEC HH** filters the number of unelectrified households.
- **ELEC %** filters the electrification percentage.
- **TOPOGRAPHY** filters by topography class.
- **PRIORITY TIER** filters by tier: **ALL**, **A**, **B**, **C** or **D**.
- **PROVINCES — n/36** filters by selected provinces.
- The ↺ control clears all filters and restores the full village set.

The **VILLAGES VISIBLE** count shows how many villages remain after filtering.

## Review the Top 20 list

**TOP 20** ranks the filtered villages using the selected sort control:

- **HH**: most unelectrified households
- **PSH**: highest peak sun hours
- **ACC**: lowest logistics multiplier
- **TIER**: priority tier A first
- **DARK**: lowest electrification percentage

Select a row to open that village and move the map to it.

## Inspect a village profile

The dossier opens on the right after you select a village. Its header includes:

- priority, bankability, topography, peak sun hours, logistics and electrification indicators
- village name and confidence tier
- province, regency and district
- coordinates and administrative code
- links to external maps and data
- freshness indicators for grid, climate, political and economic data

Use the dossier tabs to inspect the available evidence:

- **OVERVIEW**
- **ECONOMICS**
- **INTEL**
- **GRID**
- **CLIMATE**
- **REGULATORY**
- **TELCO**
- **MARITIME**
- **AGRI**

The **OVERVIEW** tab includes the recommended system, system sizing and related indicators. The remaining tabs present the economic, grid, climate, regulatory, telecommunications, maritime and agricultural intelligence for the selected village.

Select **Maps**, **Earth**, **OSM**, **Windy** or **Sentinel** in the dossier header to open the corresponding external source in a new tab.

## Bookmark a village

1. Select a village.
2. Select the star in the dossier header.
3. Press **B** if you prefer the keyboard shortcut.

The village appears under **BOOKMARKS** with its unelectrified household count.

## Add villages to a comparison

1. Select a village.
2. Select the chart button in the dossier header, labelled **Add to compare (C)**.
3. Repeat this for each village you want to compare.
4. Select **Open compare view** when the comparison contains villages.

You can also press **C** to add the selected village. The comparison supports up to 8 villages.

## Interpret the map

Village dots are coloured by electrification status:

- red at 0 percent
- orange below 25 percent
- amber below 50 percent
- yellow below 75 percent
- light green below 100 percent
- green at 100 percent

The **ELEC%** legend explains the colours. Dot size is proportional to the logarithm of unelectrified households. A pink ring identifies a bookmarked village. The selected village appears in cyan with a white ring and a halo.

Use these map controls:

- **R** resets the map to all of Indonesia.
- **S** switches to satellite.
- **T** switches to the topographic basemap.
- **M** switches to the streets basemap.
- **H** toggles the heatmap.
- **Shift+H** toggles the 3D hexagons.
- **G** toggles the composite electrification score.
- **N** toggles the nighttime view.
- **X** toggles the hazard composite.
- **Esc** closes the village dossier.

If the browser does not support WebGL, the map uses a simpler clustered view with the same village dots.

## Interpret map layers

Open **LAYERS** from the stacked-sheets control on the map.

### Apply a preset

A preset switches off other overlays while retaining the selected basemap.

- **DEFAULT**: villages only
- **ECON**: ability to pay, subsidy gap and fiscal capacity
- **GRID**: Gridfinder MV lines, GPPD plants, composite score and RUPTL targets
- **CLIMATE**: hazard composite, sea-level exposure and earthquakes
- **POLITICAL**: developability, adat density and election windows
- **SOLAR**: PVOUT, P90 yield, confidence grade and optimum tilt
- **CLEAR**: turns off every layer

### Choose the basemap and basic overlays

Use **BASEMAP** to select Satellite, Dark, Streets, Topo or Light. Satellite is the default.

You can also enable:

- **Place labels**
- **Street overlay**, which adds roads and names over the satellite view
- **Village markers**
- **Heatmap**
- **3D hex (unelec)**
- **Cost / CO₂ hotspots**

Under **INTEL**, you can enable **Seismic (10y)** and **Logistics arcs**. Additional collapsed groups cover economics, grid and electrification, climate and physical risk, political and social licence, and the solar resource backbone. Each group shows how many layers are enabled.

## Tips

- Use **Only unelectrified** first, then narrow the results by priority tier or province.
- Check the dossier’s confidence and freshness indicators before relying on a score.
- Use **TOP 20** to compare candidates against a chosen operational criterion.
- Keep the compare list below 8 villages so related profiles remain easy to review.
- Use **CLEAR** when an overlay obscures the village dots, then re-enable only the layers needed for your assessment.

## If something goes wrong

- If **Map data not available** appears, refresh the page and check the local data service. [CHECK: the customer-facing recovery steps for this message are not specified.]
- If **self-hosted tile server unreachable** appears, the map may not display its self-hosted tiles. [CHECK: the customer-facing recovery steps for this message are not specified.]
- If the villages vanish or a region is missing, refresh the page. [CHECK: the cause and additional recovery steps are not specified.]
- If a profile reports that political intelligence or land-rights baselines are still loading, close and reopen the panel after the baselines finish loading.
- If a figure is modelled rather than sourced, read its provenance label before using it in a decision.

## Related

- [Choose and compare villages](../getting-started/choose-and-compare-villages.md)
- [Get started with Lumen8](../getting-started/get-started-with-lumen8.md)
- [Run your first feasibility analysis](../getting-started/run-your-first-feasibility-analysis.md)
- [Explore village map layers](../how-to/explore-village-map-layers.md)
- [Ask a village question](../how-to/ask-a-village-question.md)
