---
title: "Model utility energy yield"
description: "Learn how Lumen8 combines hourly resource data, surface albedo, bifacial assumptions and system losses to estimate utility-scale generation."
product: lumen8
lang: en
section: how-to
slug: model-utility-energy-yield
status: needs-review
check_markers: 1
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Model utility energy yield

The Yield stage estimates annual generation for a utility-scale solar design. It combines hourly resource data with the selected module, mounting structure, terrain, electrical design and loss assumptions. It then transposes irradiance onto the module plane and applies the modelled losses.

The built-in Utility yield path does not currently wire the separate bifacial rear-irradiance model into production runs, so bifacial rear gain is not expected in the result.

## Before you start

Complete the Site, Resource, Terrain, Layout and Electrical stages. The yield calculation needs a site, hourly weather, a solved layout and the electrical design.

Choose the fidelity tier before running the design:

- **INTERACTIVE** uses a 3-year archive, a coarse terrain lattice and an analytic shading factor.
- **STANDARD** uses a 10-year archive, a finer terrain lattice and ray-cast near shading when the solver fleet is reachable.
- **BANKABLE** uses a 25-year archive, ray-cast near shading and simulated annual exceedance. It does not accept a flat-ground terrain fallback.

Changing a tier does not recompute the design. Select **RUN DESIGN** again.

## Run the yield calculation

1. Open the Utility workspace and choose **INTERACTIVE**, **STANDARD** or **BANKABLE**.
2. Resolve the site and complete the design through the Electrical stage.
3. Select the mounting structure, PV module, inverter and ground coverage ratio.
4. Select **RUN DESIGN**.
5. Review **Yield** in **PIPELINE STAGES**.
6. Review the generation results under **ENERGY** and the calculation under **LOSS CHAIN**.

The stage simulates one year, hour by hour. If an earlier stage fails, Yield does not run. The result records the failing stage and its error rather than showing a zero output.

## Understand the hourly weather input

The Resource stage supplies an hourly record containing global horizontal irradiance, direct normal irradiance, diffuse horizontal irradiance, air temperature and wind.

The primary archive is Open-Meteo ERA5. PVGIS can provide the same reanalysis through another provider when the primary archive refuses the request. This is an availability fallback, not independent corroboration. Known offline sites use a baked weather record.

For each hour, the yield calculation:

1. Checks that the irradiance components are complete and finite.
2. Converts the weather timestamps into the site’s standard time.
3. Evaluates solar position using longitude and equation-of-time corrections.
4. Transposes global horizontal irradiance onto the tilted or tracking module plane.
5. The separate bifacial model calculates direct, diffuse and ground-reflected irradiance at the rear plane when invoked for integration or validation; it is not currently wired into the built-in production yield path.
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

A separate bifacial model estimates the irradiance reaching the rear face of a tilted collector above a diffusely reflecting ground using an infinite-row view-factor approach. This model is not currently wired into production runs, so bifacial rear gain is not expected in the built-in yield result.

The calculation combines:

- The selected surface albedo.
- Monthly surface variation.
- Module tilt and orientation.
- Row geometry.
- Direct, diffuse and reflected-light components.
- The module’s bifaciality and rear irradiance mismatch assumptions.

For a tracker, the separate model applies the equivalent-angle approach to the direct, sky and ground components. It supports caller-supplied front-plane-of-array and rear-irradiance functions for integration and validation. [CHECK: are these integration and validation functions exposed in the customer workflow?]

The published validation cases are separate from production runs and do not currently pass, so the bifacial result should not be treated as validated.

## Review the ordered loss chain

The loss chain applies the modelled stages in sequence. A rising bar indicates a gain; the other bars show losses. The stage order includes:

- **GHI to POA transposition**
- **Horizon (far-field obstruction)**
- **Near shading (row-to-row + obstacles)**
- **Shading electrical loss per strings**
- **Incidence angle modifier (ASHRAE)**
- **Soiling derate**
- **Spectral mismatch**
- **Low-irradiance DC inefficiency**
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

Near shading uses a ray-cast result on **STANDARD** and **BANKABLE** when available. It falls back to an analytic infinite-row factor and identifies that method.

Shading can affect the beam component, while the separate electrical effect represents the mismatch caused by unequal string current. The product may use a cited band for the electrical fraction when a full substring electrical calculation is unavailable.

The default cell-temperature model uses the validated Faiman model. Its treatment of cell temperature is separate from the bifacial rear-irradiance model.

## Check the generation metrics

Under **ENERGY**, review:

- **Annual energy (MWh/yr)**: AC energy delivered over the simulated year.
- **Specific yield (kWh/kWp)**: annual AC energy divided by installed DC capacity.
- **Performance ratio (%)**: annual AC energy divided by annual plane-of-array irradiation multiplied by DC nameplate capacity at standard test conditions.

The performance ratio does not include the transposition gain.

The metrics dock shows **P90 GENERATION** only when a multi-year exceedance was produced. Otherwise, it shows **ANNUAL GENERATION** with the note **P50 · single year**.

On **INTERACTIVE**, the exceedance values equal the single simulated year and must not be presented as a real P90. On **STANDARD**, P90 is estimated from annual sunshine variation. On **BANKABLE**, each archive year is simulated and the exceedance quantile is calculated from those results.

## If something goes wrong

### The yield stage does not run

Check the status of every earlier stage in **PIPELINE STAGES**. Yield requires successful Site, Resource, Terrain, Layout and Electrical stages. A failed stage stops the pipeline and prevents downstream caching.

### The resource stage cannot retrieve weather

The primary archive may be unavailable because its daily quota has been reached. The product can try the fallback provider and can use a baked site record. If every live archive refuses the run, it may reuse a provisional or pinned record and identify that source.

### The result has zero yield

Check that the weather file contains finite GHI, DNI and DHI values. Also check whether the selected layout or shading calculation leaves the array without usable irradiance. The product distinguishes an energy result of zero from a stage that did not run.

### The resource grade is D

A D resource means that a lender-grade P90 should not be quoted from that resource. A single-source dimension, poor cross-source agreement or an implausible diffuse fraction can cause this result.

### Bifacial gain is absent

The built-in Utility yield path does not currently wire the separate bifacial rear-irradiance model into production runs, so bifacial rear gain is not expected in the result.

## Related

- [Configure a utility project](../how-to/configure-a-utility-project.md)
- [Design a utility layout](../how-to/design-a-utility-layout.md)
- [Review utility metrics](../how-to/review-utility-metrics.md)
- [Design a grid connection](../how-to/design-a-grid-connection.md)
- [Size a battery storage system](../how-to/size-a-battery-storage-system.md)
