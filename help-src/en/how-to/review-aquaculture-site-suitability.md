---
title: "Review aquaculture site suitability"
description: "Learn to interpret Aqua environmental conditions, regulatory screening, site class, evidence provenance and atlas candidate rankings."
product: lumen8
lang: en
section: how-to
slug: review-aquaculture-site-suitability
status: review
check_markers: 0
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Review aquaculture site suitability

Aqua helps you assess whether a pinned aquaculture site is suitable. It combines environmental conditions with regulatory screening and site-class information. It also shows the evidence behind each value and ranks candidate sites on the atlas.

This is a screening result, not legal advice. Some rules cannot be screened, and an unknown result is not a pass.

## Before you start

Run the aquaculture simulation for the site before reviewing its suitability. A site that has not been pinned cannot be screened.

Some environmental datasets are unavailable for particular locations. Where a value cannot be read, Aqua reports **NOT ASSESSED** or gives a reason. It does not replace missing data with zero.

## Review environmental conditions

1. Open the aquaculture project and run the simulation.
2. Review the **Site & permits** tab.
3. Check the **12-month temperature strip**.
4. Compare the air, sea-surface and modelled water-temperature lines with the species’ optimal band.
5. Review the remaining site facts, including:
   - **Water depth**
   - **Tide range**
   - **Distance to coast**
   - **Cyclone exposure**
   - **Marine heatwave days**
   - **Mangrove cover 1996**
   - **Mangrove cover 2020**
   - **Water area**
   - **Receiving-water type**
6. Check the note beside each fact. A value may be observed, modelled, derived or assumed.

The temperature strip shows every month on one strip. Empty months remain blank. Aqua explains why the data is unavailable instead of drawing a value.

## Interpret site class

The **Site class** describes the location as **inland**, **coastal** or **offshore**.

- A site is offshore when the bathymetric depth is below −2 metres.
- A site is coastal when its distance to the coast is no more than 5 kilometres, or its elevation is no more than 5 metres.
- Other sites are inland.

The offshore check takes priority over the coastal check. This classification is shared by the site assessment, suitability score and species-system filtering.

The **production-area traffic light** may show whether the planned production area is suitable, needs review or is unsuitable. Its status depends on the species, site conditions and available evidence.

## Review regulatory checks

1. Open **Site & permits**.
2. Review the compliance rules library status.
3. Answer any outstanding project questions, such as:
   - **What selling there means for this farm**
   - **Where is the product sold?**
   - **Export market**
   - **Province / state**
4. Review the findings in **Notes on the findings**.
5. Check each finding’s applicability and confidence.
6. Review rules that do not apply and rules that cannot yet be screened.
7. If required, issue the **Site screening certificate**.

A result can mean:

- **Allowed, with permits, certificates or duties**
- **Does not apply**
- **Ruled out by the facts supplied**
- **Cannot be screened (unknown, not a pass)**
- **Needs review**
- **Not verified (shown, not findings)**

Rules may depend on the province and export market. Unknown is never treated as a pass. Protected-area data may not be used commercially, so this screen may not read it. In that case, check the site yourself.

## Read provenance badges

Provenance badges show where each environmental value came from and how it should be treated.

Use them to distinguish between:

- observed data;
- reanalysis data;
- modelled data;
- values derived from another source;
- Aqua assumptions.

The provenance information also identifies the source, dataset and licence status. A non-commercial source can prevent the results from being included in a bankable export. See the licensing guidance for each source before relying on commercial use.

Some evidence remains contextual. For example, cyclone records may be shown without raw tracks, and the commercial terms of IBTrACS are not confirmed. Treat such items as context rather than findings.

## Review atlas rankings

1. Open the Aqua atlas on the world map.
2. Choose the environmental layer or ranking you want to inspect, such as:
   - **Suitability (S1/S2/S3/N)**
   - **Sea-surface temperature**
   - **Chlorophyll-α (algae)**
   - **Water depth**
3. Select **Find best sites**.
4. Review the returned candidate cards.
5. Open a candidate to inspect its conditions.
6. Select **Go** to commit the centred point, or **Skip** to dismiss the globe tour.

The atlas samples the visible bounds and ranks candidates using the same suitability scoring used by the point assessment. It excludes mangrove sites when mangrove exclusion is applied.

Suitability classes are:

- **S1** when the score is at least 0.83.
- **S2** when the score is at least 0.66.
- **S3** when the score is at least 0.50.
- **N** when the score is below 0.50.

A candidate is not ranked when the required sea-temperature or depth grid is missing. If no mangrove grid is available on the server, mangrove presence is not assessed for ranked cells.

## If something goes wrong

- If the site is not pinned, pin it and run the simulation again.
- If the temperature strip has empty months, review the message beside the strip.
- If the rules library did not load, no rules were screened. Reload the project before treating the result as complete.
- If the grid is outside its coverage, the result remains unavailable. Aqua reports this rather than inventing a value.
- If the site has no daily sea temperature, the species thermal envelope may not be available.
- If critical energy demand cannot be met, the farm run fails. Add the required generation, storage or grid capacity before relying on the design.

## Related

- [Design an aquaculture farm](../how-to/design-an-aquaculture-farm.md)
- [Run an aquaculture simulation](../how-to/run-an-aquaculture-simulation.md)
- [Review aquaculture 3D playback](../how-to/review-aquaculture-3d-playback.md)
- [Export aquaculture results](../how-to/export-aquaculture-results.md)
- [Troubleshoot unexpected results](../troubleshooting/troubleshoot-unexpected-results.md)
