---
title: "Assimilate aquaculture operations data"
description: "Add daily aquaculture observations, update the Aqua Digital Twin and use the resulting state for harvest and oxygen forecasts."
product: lumen8
lang: en
section: how-to
slug: assimilate-aquaculture-operations-data
status: review
check_markers: 0
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# Assimilate aquaculture operations data

The Aqua **Digital Twin** uses daily farm logs to correct its model. You can upload a CSV, paste CSV text, or add a row manually. The updated state supports harvest forecasts and a **Peringatan DO 48 jam** alert.

## Before you start

You need:

- A saved Aqua project.
- A selected farm and pond.
- The stocking date, number stocked, and seed weight.
- At least one daily log row with a date.

The current CSV columns are:

```csv
date, abw_g, abw_n, mort_n, feed_kg, do_am_mgl, do_pm_mgl, t_c, ph, sal_ppt, tan_mgl, partial_kg, note
```

Use **Download template** to obtain the template.

Supported log fields include the date, ABW weight and count, mortality, feed, morning and afternoon dissolved oxygen, water temperature, pH, salinity, TAN, partial harvest, and note. Every field except the date may be absent.

## Add daily observations

### Upload a CSV

1. Open the Aqua studio and select **Digital Twin**.
2. Select the saved **Farm** and the pond that received the observations.
3. Select **Choose CSV**, then choose the farm log file.
4. Check that the file contains a `date` column and at least one data row.
5. Review the measured values and daily residual indicators.

Legacy monitor headers are accepted. In particular, `do_mgl` is treated as the morning dissolved oxygen measurement.

### Paste CSV text

1. Select **Paste CSV text**.
2. Paste the CSV content.
3. Select **Read pasted CSV**.
4. Review the imported observations.

The parser reports when the pasted text is empty, lacks a `date` column, or has no usable data rows.

### Add a row manually

1. Select **Add row**.
2. Enter the observation date.
3. Add any available measurements, such as:
   - **ABW sample (g)**
   - **DO morning (mg/L)**
   - **DO afternoon (mg/L)**
   - **Water temp (°C)**
   - **Feed (kg)**
   - **Dead counted**
   - **Partial harvest (kg)**
4. Select **Add row** to save the row.

Every row requires a date. If your project already contains stocking density and pond area, the number stocked and seed weight can be prefilled. Check these values before saving.

## Update the digital twin

The twin updates its current state from the saved farm log. Measurements are assimilated into the model to correct the estimated weight and biomass.

1. Save at least one log row for the selected pond.
2. Wait for the model and stored log to load.
3. Review **Measured, assimilated and modelled weight**.
4. Review **Growth vs the model** and **Mortality vs the model**.
5. Check **Data quality** and the per-day residual indicators.

The log is stored in your browser. When IndexedDB is available, it remains after a refresh. If IndexedDB is unavailable, it lasts only until you leave the page.

If the selected pond has no log, the twin remains unavailable because there is no state to update.

## Use the updated state

### Review harvest timing

1. Open **Kapan panen**.
2. Review **Revenue P50**, **Margin P50**, **Margin P10**, and the harvest-day chart.
3. Review the error range before using the forecast.
4. Compare the forecast with the current biomass shown in the twin.

The forecast starts from the assimilated state. It cannot produce a harvest forecast before a log has established that state.

The forecast also needs suitable market information. If there is no price curve for the selected species and country, revenue and margin cannot be forecast. A missing feed price means the cost of waiting is counted as zero.

### Review the oxygen alert

1. Open **Peringatan DO 48 jam**.
2. Review **Oksigen terlarut, 48 jam ke depan**.
3. Review the dissolved oxygen warning for the selected pond.
4. Select **Refresh forecast** when you need current weather data.

The alert uses the pond’s oxygen budget for each particle. It starts from the biomass in the updated twin, so it does not run before a log has established the state.

The alert uses Open-Meteo’s free tier for forecast weather and pauses when forecast weather is unavailable. It also needs the pond depth and area to calculate the oxygen budget. If the project has no site coordinates, the alert cannot run.

## Handle missing observations

The twin adjusts its assumptions when fields are absent:

- Without ABW samples, the growth multiplier keeps its prior value.
- Without dissolved oxygen readings, growth is assumed not to be oxygen-limited.
- Without salinity readings, growth is assumed not to be salinity-limited.
- If pond area or carrying capacity are unknown, growth does not slow as the pond fills.
- If the species has no baseline mortality, counted deaths do not inform the mortality multiplier.
- If the species has no feed table, growth is stepped at full ration.
- If minimum water temperature or species energetics are missing, growth cannot be stepped.

These conditions are shown in **Data quality** and the forecast warnings.

## If something goes wrong

### The CSV cannot be read

Check that:

- The file is not empty.
- The header includes a `date` column.
- There is at least one data row.
- The date values use `YYYY-MM-DD` format.

Use **Download template** to obtain the current CSV template.

### The twin needs a project

Save the project and select it in the **Farm (saved project)** picker.

### The forecast has not started

Add a log first. The harvest forecast and oxygen alert both begin from the updated twin state.

### The forecast cannot calculate revenue or margin

Check that market information is available for the selected species and country. Without it, the forecast does not invent a price.

### The oxygen alert is paused

Check that forecast weather is available and that the project has:

- Site coordinates.
- Pond depth.
- Pond area.
- A log that has established the twin state.

## Related

- [Design an aquaculture farm](../how-to/design-an-aquaculture-farm.md)
- [Run an aquaculture simulation](../how-to/run-an-aquaculture-simulation.md)
- [Review aquaculture 3D playback](../how-to/review-aquaculture-3d-playback.md)
- [Export aquaculture results](../how-to/export-aquaculture-results.md)
