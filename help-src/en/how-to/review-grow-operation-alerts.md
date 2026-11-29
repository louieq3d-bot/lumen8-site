---
title: "Review grow operation alerts"
description: "Learn to interpret optimum and critical alert bands, compare sensor readings with the design, and review harvest logs in Grow."
product: lumen8
lang: en
section: how-to
slug: review-grow-operation-alerts
status: needs-review
check_markers: 5
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Review grow operation alerts

Grow compares operating measurements with the optimum and critical bands defined for each crop. This helps you identify conditions that are acceptable, conditions that need attention, and conditions that may affect the crop.

This guide explains how to read alert bands, compare a sensor log with the modelled design, and review a harvest log in the **Operate** tab.

## Before you start

Build the farm and open the **Operate** tab. You can review a file without uploading it. The file is read in your browser.

Grow accepts sensor logs in CSV or JSON format. A CSV file must include a timestamp column. A JSON file must include a timestamp field.

> **Indicative — every number is computed in your browser on one weather year. Not a permit-grade result.**

## Understand optimum and critical bands

Each monitored value carries two bands:

- **Optimum band**: the lower and upper values that represent the preferred operating range for the crop or recipe.
- **Critical band**: the outer operating range defined for each monitored value.

A measurement can sit inside the optimum band, inside the critical band, or outside the critical band. The **Operate** tab lists alerts with the most severe first.

Alert severity can include:

- **info**: the measurement is inside the optimum band but is worth recording.
- **warn**: the measurement has left the optimum band but remains within the critical band.
- **crit**: the measurement is outside the critical band. [CHECK: the exact severity label and full guidance for a measurement outside the critical band are not shown in the supplied facts.]

The limits are built from the crop's thermal, humidity, carbon dioxide and light values, together with the recipe's electrical conductivity and pH. Where a crop value is unavailable, Grow fills the band from a frozen default and marks the limit's provenance accordingly.

[CHECK: are each alert's sensor, measured value, and applicable band visible to customers?]

A warning does not mean the crop has already suffered loss. It means the measurement has left the optimum band.

## Review a sensor log

1. Open **Operate**.
2. Add your sensor log using the file input, or drag and drop it into the panel.
3. Wait for Grow to read and parse the file.
4. Review the alerts. They are ordered from most severe to least severe.
5. Review **hours in band** for the operating-band summary reported from the log.
6. Review the actual-versus-design charts to compare logged conditions with the modelled climate trace.
7. Use the dosing helper to review the suggested adjustment to electrical conductivity, pH and water.

The parser accepts:

- CSV with an automatically detected comma or semicolon delimiter.
- JSON containing an array of objects, or an object with a `readings` array.
- A byte-order mark, Windows line endings, blank lines, and comment lines beginning with `#`.
- Quoted CSV fields, where a doubled quote represents one quote.

Grow reports input errors rather than silently accepting malformed data. Common messages include:

- **parseSensorLog: empty input**
- **parseSensorLog: empty CSV header**
- **parseSensorLog: CSV header has no timestamp column**
- **parseSensorLog: JSON has no timestamp field**
- **parseSensorLog: JSON parse failed**
- **row length mismatch**
- **unparseable timestamp**

### Use the synthetic demo and template

If you have no sensor log, choose **SYNTHETIC DEMO** to open a labelled synthetic CSV based on the modelled design trace. It exposes three simulated faults:

- A pump flow fault with zero flow for a three-hour block.
- Electrical-conductivity drift of 0.05 dS m⁻¹ per day.
- An afternoon temperature increase of 6 °C.

You can also choose the sensor CSV template to obtain the canonical column headers.

## Compare actual measurements with the design

Grow aligns the sensor log with the modelled climate trace by hour of the year. For each sensor present in both records, it reports:

- The bias between actual and design values.
- The mean absolute error.
- The fraction of matching hours inside the optimum band.

Missing hours are dropped from the comparison. Check how many hours are represented before drawing a conclusion from the result.

## Interpret dosing advice

The dosing helper uses a linear mixing model for two-part nutrient stock.

1. Enter the current and target electrical conductivity.
2. Review the calculated two-part stock addition.
3. Review the water needed to reach the target.
4. Review the suggested acid correction for pH.

The acid amount is assumed, so Grow attaches a note to that part of the advice. Treat the result as operational guidance rather than a final application instruction.

## Review a harvest log

The harvest-log review uses a separate log with one row per harvest. It identifies the crop, date and harvested weight, then compares the recorded harvest with the production plan.

1. Open the harvest-log review area. [CHECK: the exact UI label and its position within the **Operate** tab are not shown in the supplied facts.]
2. Select or drop in a CSV or JSON harvest log.
3. Review the parsed harvest entries and any errors.
4. Check that each entry carries a date, a crop and a weight.
5. Check the harvest date against the log year.
6. Compare the recorded weights with the plan's expected weekly kilograms.

The harvest parser reports errors such as:

- **parseHarvestLog: empty input**
- **parseHarvestLog: empty CSV header**
- **parseHarvestLog: CSV header is missing one of date | crop | kg (or lb)**
- **parseHarvestLog: JSON parse failed**
- **missing one of date | crop | kg**
- **unparseable date**
- **weight is not a non-negative number**
- **harvest date outside the log year (epoch + 365 d)**

[CHECK: is a weekly yield factor always required for harvest-log review?] The parser can also report:

- **farmFactor: rows is empty**
- **farmFactor: expected_weekly_kg missing**
- **farmFactor: epoch_ms is not finite**

If the crop is not present in the crop library, Grow reports **crop name not in library**. [CHECK: are these crop names accepted aliases by the harvest-log parser?] The names seen in the interface include **bok choy**, **hot pepper**, **pak choi**, **sweet pepper** and **water spinach**.

## If something goes wrong

### The file is rejected

Check that the file is not empty. For CSV, confirm that it has a header and a timestamp column. For JSON, confirm that it parses and contains a timestamp field.

### The alert bands look incomplete

An unavailable crop value is filled from a frozen default, but its provenance is marked. Review the **Evidence** tab for assumed values and design defaults before relying on a borderline reading.

### The log and the design cover different periods

The actual-versus-design comparison only uses sensors and hours present in both records. Confirm that the log timestamps fall within the modelled log year.

### The dosing result carries an assumption

The acid correction is assumed. Read the attached note and confirm the target pH before acting.

## Related

- [Model crop growth](../how-to/model-crop-growth.md)
- [Compare crop performance](../how-to/compare-crop-performance.md)
- [Size a Grow farm system](../how-to/size-a-grow-farm-system.md)
- [Design a controlled-environment farm](../how-to/design-a-controlled-environment-farm.md)
- [Export a Grow feasibility dossier](../how-to/export-a-grow-feasibility-dossier.md)
