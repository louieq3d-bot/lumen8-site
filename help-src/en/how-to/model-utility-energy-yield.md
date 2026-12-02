---
title: "Model utility energy yield"
description: "Learn how Lumen8 combines hourly resource data, surface albedo, bifacial assumptions and system losses to estimate utility-scale generation."
product: lumen8
lang: en
section: how-to
slug: model-utility-energy-yield
status: needs-review
check_markers: 1
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# Model utility energy yield

The Yield stage estimates annual generation for a utility-scale solar design. It combines hourly resource data with the selected module, mounting structure, terrain, electrical design and loss assumptions. It then transposes irradiance onto the module plane and applies the modelled losses.

The built-in Utility yield path enables the bifacial rear-irradiance model by default. It uses the module from `design.yield.module` when supplied, or matches the catalogue by the layout's module wattage.

## Before you start

Complete the Site, Resource, Terrain, Layout and Electrical stages. The yield calculation needs a site, hourly weather, a solved layout and the electrical design.

Choose the fidelity tier before running the design.

Changing a tier does not recompute the design. Select **RUN DESIGN** again.

## Run the yield calculation

1. Open the Utility workspace and choose **INTERACTIVE**, **STANDARD** or **BANKABLE**.
2. Resolve the site and complete the design through the Electrical stage.
3. Select the mounting structure, PV module, inverter and ground coverage ratio.
4. Select **RUN DESIGN**.
5. Review **Yield** in **PIPELINE STAGES**.
6. Review the generation results under **ENERGY** and the calculation under **LOSS CHAIN**.

The stage uses 8,760 hourly samples for **INTERACTIVE** and **STANDARD**, and 525,600 one-minute samples for **BANKABLE**. [CHECK: whether the documented tier-to-sampling mapping is exposed in the live customer interface.] If an earlier stage fails, Yield does not run. The result records the failing stage and its error rather than showing a zero output.

## Understand the hourly weather input

The Resource stage supplies an hourly weather record. The yield calculation checks that the irradiance components are complete and finite.

For live weather retrieval, PVGIS-SARAH3/TMY is the first-ranked resource source, followed by NASA POWER and Open-Meteo ERA5. The product may use a fallback provider or a baked site record when a live archive is unavailable. A refused archive may trigger a fallback to another source or a baked site record. Known offline sites use a baked weather record.

For each hour, the yield calculation:

1. Checks that the irradiance components are complete and finite.
2. Converts the weather timestamps into the site’s standard time.
3. Evaluates solar position using longitude and equation-of-time corrections.
4. Transposes global horizontal irradiance onto the tilted or tracking module plane.
5. The separate bifacial model calculates direct, diffuse and ground-reflected irradiance at the rear plane and is enabled by default in the built-in production yield path.
6. Applies module and system losses.
7. Converts the resulting DC output to AC output and checks inverter clipping.

A user-supplied weather file can replace the archive. It must contain usable GHI, DNI and DHI series. If it does not state annual GHI, the file may be scaled to the best independent reference available.

## Select the ground surface

Ground albedo is the fraction of hemispheric irradiance reflected towards the rear face of a bifacial module. The surface library provides monthly seasonal multipliers and records the source of each entry.

Choose a surface that represents the site, such as:

- **Grass (green, healthy)**
- **Grass (dry, dormant)**
- **Bare soil (light, dry)**
- **Bare soil (dark, wet)**
- **Sand (light, dry)**
- **Gravel (crushed rock, light)**
- **Concrete (weathered, light grey)**
- **Water (deep, clear)**
- **White membrane (HDPE ground cover)**
- **PV-module underside (proxy)**

If the site kind is unknown, the model defaults to dry grassland and marks the assumption. Use an explicit site kind when this would be inaccurate.

Some catalogue values are indicative rather than measured for the relevant conditions. These entries include an **INDICATIVE** label and a confidence flag.

## Understand the separate bifacial model

A separate bifacial model estimates the irradiance reaching the rear face of a tilted collector above a diffusely reflecting ground using an infinite-row view-factor approach. This model is enabled by default in production runs.

The calculation combines:

- The selected surface albedo.
- Monthly surface variation.
- Module tilt and orientation.
- Row geometry.
- Direct, diffuse and reflected-light components.
- The module’s bifaciality and rear irradiance mismatch assumptions.

For a tracker, the separate model applies the equivalent-angle approach to the direct, sky and ground components. It supports caller-supplied front-plane-of-array and rear-irradiance functions for integration and validation.

## Review the ordered loss chain

The loss chain applies the modelled stages in sequence. A rising bar indicates a gain; the other bars show losses. The stage order includes:

- **GHI → POA transposition**
- **Horizon (far-field obstruction)**
- **Near shading (row-to-row + obstacles)**
- **Shading electrical loss per strings**
- **Incidence angle modifier (ASHRAE)**
- **Soiling derate**
- **Spectral mismatch**
- **Irradiance level (low-light DC inefficiency)**
- **Cell temperature derate**
- **Module quality (flash-test binning)**
- **Light-induced degradation (year 1)**
- **LeTID**
- **Electrical mismatch**
- **DC wiring ohmic loss**
- **Inverter efficiency (load-dependent curve)**
- **Inverter clipping (Pnom)**
- **AC wiring ohmic loss**
- **MV transformer (iron + copper)**
- **Auxiliaries (tracker motors, inverter night tare)**
- **Plant availability**
- **Curtailment (operator setpoint + grid constraint)**

Shading can affect the beam component, while the separate electrical effect represents the mismatch caused by unequal string current.

The default cell-temperature model uses the Faiman model. Its treatment of cell temperature is separate from the bifacial rear-irradiance model.

## Check the generation metrics

Under **ENERGY**, review:

- **Annual energy (MWh/yr)**: AC energy delivered over the simulated year.
- **Specific yield (kWh/kWp)**: annual AC energy divided by installed DC capacity.
- **Performance ratio (%)**: uses the PVsyst PR definition based on front plane-of-array irradiation and monofacial performance.

The metrics dock shows **P90 GENERATION** only when a multi-year exceedance was produced. Otherwise, it shows **ANNUAL GENERATION** with the note **P50 · single year**.

## If something goes wrong

### The yield stage does not run

Check the status of every earlier stage in **PIPELINE STAGES**. Yield requires successful Site, Resource, Terrain, Layout and Electrical stages. A failed stage stops the pipeline and prevents downstream caching.

### The resource stage cannot retrieve weather

The primary archive may be unavailable because its daily quota has been reached. The product can try the fallback provider and can use a baked site record. If every live archive refuses the run, it may reuse a provisional or pinned record and identify that source.

### The result has zero yield

Check that the weather file contains finite GHI, DNI and DHI values. Also check whether the selected layout or shading calculation leaves the array without usable irradiance. The product distinguishes an energy result of zero from a stage that did not run.

### The resource grade is D

A single-source dimension can cap the resource grade at C. Poor cross-source agreement or an implausible diffuse fraction can also affect the grade.

### Bifacial gain is absent

The built-in Utility yield path enables the bifacial rear-irradiance model by default. It uses the module from `design.yield.module` when supplied, or matches the catalogue by the layout's module wattage.

## Related

- [Configure a utility project](../how-to/configure-a-utility-project.md)
- [Design a utility layout](../how-to/design-a-utility-layout.md)
- [Review utility metrics](../how-to/review-utility-metrics.md)
- [Design a grid connection](../how-to/design-a-grid-connection.md)
- [Size a battery storage system](../how-to/size-a-battery-storage-system.md)
