---
title: "Troubleshoot design validation failures"
description: "Diagnose utility design validation failures, including incomplete inputs, malformed boundaries and blocked pipeline stages."
product: lumen8
lang: en
section: troubleshooting
slug: troubleshoot-design-validation-failures
status: needs-review
check_markers: 0
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Troubleshoot design validation failures

## What this does

A utility design can fail validation before it reaches the results. The failure usually means that a required input is empty, malformed or missing, or that an earlier pipeline stage did not complete. Lumen8 reports the failed stage and its reason so you can correct the input and run the design again.

## Diagnose empty or invalid designs

1. Open the **Pipeline** view.
2. Select the failed stage. Failed stages appear before the warnings and completed stages.
3. Read the error shown for that stage. The result column names the stage and the reason.
4. Check any fields or files connected to that stage. Correct the reported issue rather than replacing the whole design.
5. Select **RUN DESIGN** again.

A stage failure stops all stages that depend on it. Results are not cached against an incomplete run.

## Missing module or inverter

The electrical stage requires an explicit module and inverter. If either choice is missing, Lumen8 does not substitute a hidden default.

Check the following:

- **Mounting structure** is selected.
- **PV module** is selected.
- **Inverter** is selected.
- The inverter specification includes the DC input ceiling required by the layout stage.

If the module is missing, select a module in **DESIGN**. If the inverter is missing, select one in **DESIGN**. If the selected structure cannot use the selected inverter, choose a compatible catalogue structure or a valid inverter. Custom structures also require valid string information such as `modulesPerString`.

## Malformed or missing boundary

The site stage requires a valid polygon boundary and resolved site information.

1. Check that the site boundary contains a **Polygon** or **MultiPolygon**.
2. Check that the ring has at least three distinct positions and that it is closed.
3. Check that ring edges do not cross.
4. For a Polygon with holes, check that each hole lies inside the outer boundary.
5. Check that all coordinates are numeric.
6. Reopen the boundary in the map and confirm that it surrounds the intended site.

For imported files, Lumen8 validates ring closure, winding order and self-intersection. An invalid import is rejected with a structured error. A hole outside the outer boundary, a self-crossing ring or a non-numeric coordinate must be corrected before the design can run.

Hole punching applies to a Polygon AOI only, not a MultiPolygon.

## Missing country, currency or jurisdiction

The site must have a country, currency and jurisdiction. These values are not inferred silently.

- If reverse geocoding fails, supply the country as an ISO 3166 alpha-2 code.
- If offline country inference is enabled, the result is marked `confidence: 'approximate'`.
- If the country cannot be resolved, supply it explicitly.
- The currency must be a three-letter ISO 4217 code.
- The jurisdiction and grid code must also be available for the electrical stage.

## Missing prerequisites for a pipeline stage

The utility pipeline runs these stages in order:

1. **Site**
2. **Resource**
3. **Terrain**
4. **Layout**
5. **Electrical**
6. **Yield**
7. **Storage**
8. **Cost**
9. **Finance**
10. **Docs**

Stages depend on the upstream results they require. A stage reports an upstream error when its required input is absent.

| Stage | Common prerequisites |
|---|---|
| **Site** | A valid boundary, coordinates, country, currency and jurisdiction |
| **Resource** | A resolved site and available weather data |
| **Terrain** | Resource results and terrain data; otherwise supply surveyed terrain or explicitly allow flat ground |
| **Layout** | Terrain results, a mounting structure, a module, an inverter and its DC input ceiling |
| **Electrical** | A completed layout, an inverter, a grid-code profile and the required electrical inputs |
| **Yield** | Resource and layout results |
| **Storage** | Yield results with an hourly AC series; no battery is analysed when storage is not configured |
| **Cost** | A completed layout, electrical design and resolved cost template |
| **Finance** | Cost results with CAPEX and complete finance parameters |
| **Docs** | Electrical results |

Repair each failed stage and any invalid inputs it identifies, starting with upstream dependencies. Later stages may not be able to run until their required upstream results are available.

## Terrain cannot be obtained

Lumen8 does not silently treat unavailable elevation as surveyed terrain.

- Supply `terrain.surface` as GeoTIFF, LandXML or XYZ data.
- Or set `terrain.allow_flat: true` to accept flat ground.

Flat-ground results are clearly marked as **FLAT GROUND ASSUMED**. Slope limits, earthworks and pile lengths may then be unknown rather than calculated.

## Weather or resource data is missing

If the resource stage cannot obtain usable weather data, fix the reported fetch or coverage problem and run again. The stage must provide hourly weather before terrain, layout and yield can proceed.

Where the archive does not support the requested analysis, Lumen8 distinguishes a single simulated year from a real multi-year exceedance result. Do not treat a single-year result as a P90.

## Storage cannot run

Storage requires an hourly AC series from the yield stage. Check that:

- Yield completed successfully.
- The yield result contains `ac_kw` or `hourly_ac_kw`.
- A battery has been configured if battery analysis is required.

A solar-only design can legitimately report **No BESS requested**. Storage warnings are not automatically propagated into cost or finance.

## Cost or finance inputs are incomplete

### Cost

The cost stage requires a resolved cost template and upstream layout and electrical results. Missing wind or other component rates remain unpriced and are not treated as zero.

### Finance

The finance stage requires cost results with CAPEX and explicit finance parameters. Missing project currency, discount rate, tariff, operating cost or other inputs can prevent IRR, NPV, DSCR, payback or LCOE from being calculated.

If a value is not available, Lumen8 reports it as missing rather than replacing it with zero.

## If something goes wrong

- **AOI polygon ring has fewer than 4 points**: close or redraw the boundary.
- **Exclusion geometry must be a GeoJSON Polygon or MultiPolygon**: replace the exclusion geometry.
- **Could not resolve a country for this location**: supply the country code explicitly.
- **cost stage requires design.costTemplate**: resolve and select a valid cost template.
- **finance stage requires design.financeParams**: complete the finance inputs.
- **layout stage: inverterSpec.pdc_max_kw ... is required**: select an inverter with a valid DC input ceiling.
- **No BESS requested**: configure storage if battery analysis is required.
- **Utility project not saved: browser storage is full**: free browser storage or use an export before reloading.
- **This browser blocks IndexedDB**: projects remain in the current session only and are lost on reload.
- **Failed to parse URL from /relay/utility/jobs**: check the utility service connection, then retry.

## Related

- [Configure a utility project](../how-to/configure-a-utility-project.md)
- [Design a utility layout](../how-to/design-a-utility-layout.md)
- [Import a site boundary](../how-to/import-a-site-boundary.md)
- [Troubleshoot unexpected results](../troubleshooting/troubleshoot-unexpected-results.md)
- [Troubleshoot missing or stale data](../troubleshooting/troubleshoot-missing-or-stale-data.md)
