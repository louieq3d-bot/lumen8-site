---
title: "Run an agrivoltaics model"
description: "Run an agrivoltaics model and review crop light, weather calculations, output fidelity and source licensing."
product: lumen8
lang: en
section: how-to
slug: run-an-agrivoltaics-model
status: needs-review
check_markers: 30
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Run an agrivoltaics model

## What this does

The agrivoltaics model calculates crop light for a solar-array design and compares it with the crop's daily light needs. [CHECK: is this module visible to customers?]

The model includes source and licence records. Results can therefore identify the source behind a value and whether that source permits commercial use.

## Before you start

- A site with coordinates.
- A crop from the crop library. Its record contains the light requirement and related source information.
- A weather year for the model.
- [CHECK: what are the default weather source and alternatives in the customer UI?]
- [CHECK: what is the customer-visible entry point for the agrivoltaics model?]

## Steps

### 1. Open the agrivoltaics model

1. Open the Agrivoltaics Studio. [CHECK: is this module visible to customers?]
2. Select the crop and site. [CHECK: is this combined selection step exposed in the customer UI?]

### 2. Select a crop

1. Choose a crop from the crop library.
2. Review its daily light integral requirement, optimum band, source, basis and confidence.
3. Check whether the crop has a verified light floor. If it does not, comparisons against its minimum remain not applicable rather than zero.
4. Review the crop's source records before using the result. A result with a source record identifies that source and its commercial-use status.

### 3. Select a site

1. Enter the site coordinates or select an available site. [CHECK: which site-entry options are visible to customers?]
2. Review the resolved site information and source notes. The model can resolve the site's time zone, standard UTC offset, terrain horizon and weather source separately. [CHECK: is this combined resolution result exposed in the customer UI?]
3. Review the licence information attached to the weather source. An unknown licence does not count as commercially permitted.

### 4. Set the design

1. Review the array geometry. The light model uses rows, row length, pitch, facing azimuth and table slant width. [CHECK: are all these design fields available in the customer UI?]
2. Review the module transmittance. If a supplied value is available, the T1 module-layer rule uses it. Otherwise, it derives a value from the cell gap and marks the basis as assumed. [CHECK: is module transmittance exposed in the customer UI?]
3. Review the crop zones. The model supports the under-array area, inter-row gap, outer rows and row ends, and drip edge. Open field is the reference. [CHECK: are all listed zones visible in customer results?]
4. Review the ground-cover rule for each zone. [CHECK: is this customer-facing rule documented in the UI?]

### 5. Run the model

1. Select **Run hourly sim**.
2. When a long-term weather record is needed, the run downloads it before the weather stage completes.
3. [CHECK: is this weather stage visible to customers?]
4. [CHECK: is this light stage visible to customers?]
5. The model uses the same hourly sun as the photovoltaic yield calculation. The sun is taken at mid-hour apparent solar time.
6. [CHECK: is there a customer-visible climate stage with temperature, humidity, light and enclosure-energy outputs?]

### 6. Review the light calculation

1. Compare the crop's daily light integral requirement with the modelled light.
2. Review the number of days below the requirement in each month.
3. Review the monthly profile, which contains 12 months of crop and open-field daily light integral. [CHECK: is the monthly season field visible to customers?]
4. Review the representative days. They use the 21st of each month in the modelled weather year.
5. Review the hourly zone series, which contains mean photosynthetically active radiation for each zone across the year.

### 7. Check the light engine

1. T0 is the default calculation model. It uses a two-dimensional sky view factor under infinite periodic rows, beam-row shadowing and post-occlusion factors.
2. T1 adds finite-parcel ray tracing, exact hourly sun calculations, Perez all-weather sky daylight coefficients and ground and module reflections. [CHECK: is T1 visible to customers?]
3. [CHECK: are these T1 result fields visible to customers: maps, edges, broadband results, front plane-of-array irradiance and rear irradiance?]
4. T1 refuses tracker and covered designs and returns `LIGHT_TIER_UNAVAILABLE`. [CHECK: is this exact customer-facing message shown?]
5. [CHECK: is the T0/T1 engine selection visible to customers?]

## Reading the fidelity of a result

- A result with a source record identifies its source and commercial-use status. [CHECK: is commercial-use status visible to customers?]
- An unknown source licence does not count as allowed for commercial use.
- Daily minimum and maximum temperatures represent the extremes of the 24 hourly means. They may sit slightly inside the extremes recorded by a thermometer.
- Hourly weather uses local standard time without summer time.
- If the site's time-zone cell straddles a boundary with another standard offset, check the UTC offset.
- Reanalysis radiation is labelled as weather-model output, not as a satellite retrieval or measurement.
- If the radiation kind or grid size is unknown, the result records that limitation rather than guessing.
- The long-term Global Solar Atlas value is an anchor for checking a weather record. It is not the modelled site's weather year.
- Missing values remain missing. They are not shown as zero.
- The module transmittance is marked as assumed when it is derived from the cell gap rather than supplied directly.

## If something goes wrong

- **Weather cannot be fetched: fetch is not available in this environment.** Run the model in a browser with network access.
- **The daily quota is used up.** Try again tomorrow or use NASA POWER or PVGIS.
- **The hourly quota is used up.** Try again within the hour.
- **NASA POWER returned no data.** Try another source, year or site.
- **Open-Meteo returned no data.** Try another source, year or site.
- **This point is outside PVGIS-SARAH3 coverage.** Use NASA POWER or Open-Meteo.
- **The weather clock does not match the sun.** The model may have too few sunny days to check the clock. [CHECK: is this exact customer-facing message shown?]
- **PVGIS printhorizon returned no usable horizon profile.** The run can continue, but the terrain horizon is unavailable and the far horizon is not modelled.
- **T1 failed.** Review the T1 inputs and run again. [CHECK: is the default T0 result available after a T1 failure?]
- **T1 light run cancelled.** The light job was stopped.
- **Weather request cancelled.** The build was cancelled, and the weather downloads stopped with it.
- A source may not be licensed for commercial use. [CHECK: is this exact customer-facing label shown?]
- **The layout has no rows.** Review the design inputs before running the light calculation again.
- **The layout carried no array/open area split.** Review the design inputs before running the light calculation again.

## Tips

- Review the crop's light requirement, source and confidence before interpreting the result.
- Use open field as the reference for the modelled crop zones.
- Keep design inputs unchanged when comparing two runs. [CHECK: does the customer UI mark changed designs as stale?]
- Review the weather source and its commercial-use status before using a result commercially. [CHECK: is commercial-use status visible to customers?]

## Related

- [Compare agrivoltaics designs](../how-to/compare-agrivoltaics-designs.md) [CHECK: is this related page available at this URL?]
- [Export an agrivoltaics report](../how-to/export-an-agivoltaics-report.md) [CHECK: is this related page available at this URL?]
- [Model crop growth](../how-to/model-crop-growth.md) [CHECK: is this related page available at this URL?]
- [Run your first feasibility analysis](../getting-started/run-your-first-feasibility-analysis.md) [CHECK: is this related page available at this URL?]
- [Troubleshoot unexpected results](../troubleshooting/troubleshoot-unexpected-results.md) [CHECK: is this related page available at this URL?]
