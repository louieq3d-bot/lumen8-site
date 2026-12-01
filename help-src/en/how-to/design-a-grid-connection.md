---
title: "Design a grid connection"
description: "Route a gen-tie to the point of interconnection and select conductors using electrical and grid-code checks."
product: lumen8
lang: en
section: how-to
slug: design-a-grid-connection
status: needs-review
check_markers: 1
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# Design a grid connection

## What this does

The electrical design sizes the connection from the substation to the point of interconnection (POI). It evaluates overhead or underground routes, selects suitable conductors, and checks thermal capacity, voltage drop and losses against the applicable electrical and loss limits.

## Before you start

Complete the utility electrical inputs. The design needs:

- A resolved site and POI.
- Route geometry with segment lengths.
- Terrain data.
- A grid-code profile.
- Export capacity and connection-voltage information derived from the design, or stated where supported.

The route is supplied to the electrical stage. This stage does not determine waypoints or pole positions.

> The live interface does not provide a dedicated grid-connection procedure. The available flow is to configure the utility project and run the electrical stage as part of **RUN DESIGN**.

## Choose the grid-code profile

1. Open the utility workspace.
2. In **SITE**, set **Grid code / jurisdiction**.
3. Use the profile that matches the required connection standard:
   - Indonesia — PLN
   - European Union — RfG
   - United States — IEEE 1547
   - United States — ERCOT
   - United Kingdom — NGESO ECC
   - Australia — AEMO NER
   - India — CEA
   - Brazil — ONS
4. Check the profile status before using its results.

Only the Indonesia — PLN profile is verified. The other profiles are engineering approximations and are marked unverified. A profile that is missing or unavailable causes the electrical checks to report that no profile is registered.

## Define the route and POI

1. Place the site pin with **DROP PIN**.
2. Draw the site boundary with **DRAW SITE**, or use a quick box.
3. Provide the route geometry and POI through the electrical design inputs. Route segments must include a length in kilometres or metres.
4. Confirm that the POI and route represent the required connection from the substation.

The gen-tie route to the POI is not surveyed by the 3D rendering. Any rendered route or indicative siting must not be treated as a surveyed alignment.

## Select the connection voltage

1. Review the export capacity and the voltage of the nearest network.
2. Review the connection voltage selected for the project.
3. Allow the design to assess the required connection arrangement, including whether a switching and metering station, MV collector or transmission-level connection is appropriate.
4. Check that the selected voltage can carry the plant export.

[CHECK: Is there a customer-visible control or input for setting the connection voltage and circuit count? The supported facts describe voltage and circuit optimisation, but do not establish the exact UI workflow.]

## Run the electrical design

1. Select the fidelity tier for the run: **INTERACTIVE**, **STANDARD** or **BANKABLE**.
2. Select **RUN DESIGN**.
3. Wait for the electrical stage to complete.
4. Open **ENGINEERING PACK**.
5. Review the electrical findings and the applicable warnings.

The grid-code checks include an hourly ramp-rate check. Minute-level cloud transients cannot be assessed from hourly data, so this compliance is reported as **NOT CHECKED**. A site-specific ramp-rate assessment requires one-minute irradiance data or a measured variability index.

Fault ride-through is listed as an inverter capability requirement. Compliance is proven through inverter type testing and a validated plant model, not by the hourly series alone.

## Select the conductor

The gen-tie design considers ACSR, ACCC and AAAC for overhead routes. It optimises the conductor and corridor against thermal, voltage-drop and loss limits. Where applicable, a stated connection voltage is used in the design.

For land and submarine cable routes, the catalogue includes copper and aluminium options. The cable selection assesses:

- Current, including charging current.
- Voltage drop.
- The loss budget.
- Planning cost.

The cheapest option that passes the applicable checks is selected. The electrical design also reports when the input data needed for a check is absent rather than assuming a value.

MV collector selection is a separate part of the electrical design. For the MV collector, the design applies temperature, grouping, soil resistivity, burial-depth and ambient-temperature derating. The complete MV route must remain within 1.5% voltage drop of the connection voltage. Short-circuit withstand is checked using the calculated fault duty and the selected cable's thermal characteristics.

## Review the grid connection

In **ENGINEERING PACK**, review the electrical design together with:

- The connection voltage.
- The selected route and conductor.
- Thermal and voltage-drop results.
- Loss results.
- Grid-code checks.
- Any unset inputs, assumptions and warnings.
- The protection study under **PROTECTION · TCC**.

A protection study requires the relevant short-circuit, transformer and cable data. If those inputs are missing, the electrical stage reports them clearly rather than presenting a zero result.

## If something goes wrong

### The route is rejected

Check that every route segment has `from_id`, `to_id` and a length. The electrical design cannot size a gen-tie without measurable route geometry.

### Grid-code results are unavailable

Check that a grid-code profile is selected and supplied to the electrical stage as a profile object. Also check that the plant has the export-capacity and connection information needed by the selected checks.

### The voltage-drop check cannot be completed

Review the route lengths, conductor current rating, connection voltage and any missing cable data. The MV check also needs the derating information for the installation.

### Short-circuit results are missing

Run the electrical stage so that the MV short-circuit and collector-cable results are available. These results are also needed for protection settings.

### Ramp-rate compliance is not checked

This is expected with hourly data. Use one-minute irradiance data or a measured variability index to assess minute-level variability.

### The grid-code profile is unverified

Treat the associated values as indicative. Reconcile them with the applicable national implementation and current connection requirements before relying on them.

## Related

- [Configure a utility project](../how-to/configure-a-utility-project.md)
- [Design a utility layout](../how-to/design-a-utility-layout.md)
- [Model utility energy yield](../how-to/model-utility-energy-yield.md)
- [Export a utility engineering package](../how-to/export-a-utility-engineering-package.md)
- [Review utility metrics](../how-to/review-utility-metrics.md)
