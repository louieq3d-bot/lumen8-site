---
title: "Investigate a maritime port"
description: "Learn how to filter ports, inspect traffic and infrastructure evidence, and assemble a shore-power investigation dossier in Lumen8."
product: lumen8
lang: en
section: how-to
slug: investigate-a-maritime-port
status: review
check_markers: 0
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Investigate a maritime port

Maritime investigation helps you assess a port’s shore-power opportunity. You can filter the port registry, review traffic and AIS evidence, inspect infrastructure, and assemble a dossier for economic, emissions and grid analysis.

## Before you start

Open **⚓ Maritime** from the module rail. Lumen8 opens the maritime map with the **PORTS** list, the **PORT INTELLIGENCE** panel and a statistics bar.

Check the **FEED** indicator before using vessel figures. It shows whether the data is **LIVE**, **REPLAY**, **SIMULATED**, **STARVING**, **CONNECTING**, **UNCONFIGURED** or **ERROR**.

## Filter the port list

1. In the **PORTS** panel, enter a port name, city, province or UN/LOCODE in **Search port, city or province…**.
2. To show only ports with shore power installed, select **OPS** in the panel header.
3. Choose a significance tier:
   - **MAJOR** for scores from 70.
   - **COMMERCIAL** for scores from 45. This is the default.
   - **LOCAL** for scores from 22.
   - **ALL** to include facilities screened out as not callable. These are marked **not a callable port**.
4. Use the facility type menu to narrow results by OPS status, industrial or private terminal, ferry or passenger, fishing port, commercial cargo or marina.
5. Review the count beside **PORTS**. The list displays up to 300 rows at a time. If more results are available, it shows **Showing 300 of N — search or narrow the filters to reach the rest**.
6. Select a port row. Lumen8 selects the port, fills the **PORT INTELLIGENCE** panel and moves the map to the location.

## Review the opportunity

The selected port’s panel provides:

- **OPS OPPORTUNITY**, with a score from 0 to 100, grade and priority.
- **HOTEL LOAD**, showing average call load by vessel mix.
- **REVENUE SCREEN**, which is an initial screen rather than a forecast.
- **FUELEU EXPOSURE**, which is a score rather than a traffic share.
- **PLN DISTANCE**, showing distance to the nearest substation where researched.

The panel also provides up to four rationale lines. These may identify vessel traffic, route exposure and other factors affecting the score.

## Inspect traffic evidence

In **VESSEL TRAFFIC**, review:

- **ANNUAL CALLS**.
- **MAX DRAFT**.
- **TEU CAPACITY**, where available for container ports.
- **OPS ELIGIBLE**, based on the container and tanker share of the vessel mix.
- The vessel mix for Container, Bulk, Tanker, RoRo and Passenger vessels.

Use the dossier traffic badge to establish provenance:

- **OBSERVED TRAFFIC** means calls were observed from IMF PortWatch AIS-derived data.
- **PART-OBSERVED** combines observed cargo calls with modelled passenger traffic.
- **MODELLED TRAFFIC** uses desk estimates from port research and source datasets.
- **NO TRAFFIC DATA** means no traffic figure is available for the facility.

Registry traffic is separate from the current AIS feed. The AIS feed does not establish annual call counts.

## Inspect live AIS evidence

Read the AIS section before interpreting current vessel activity. Its title and badge identify the feed as **LIVE AIS**, **RECORDED AIS**, **SIMULATED AIS** or **AIS BASELINE**.

The section can show:

- **AT BERTH** for vessels within 3 km that are moored or stopped.
- **ANCHORED** for vessels at anchor within 30 km.
- **WATERS** for tracked vessels in Indonesian waters.

Under **LIVE AIS**, these figures represent current or recently received positions. **RECORDED AIS** replays recorded traffic. **SIMULATED AIS** contains generated demo vessels that do not represent real ships.

To inspect one vessel, select it on the map. The **VESSEL INTELLIGENCE** card shows its identity, MMSI, type, position, speed, course, draught, destination, flag, dimensions, estimated deadweight, hotel load and connection type.

## Review infrastructure evidence

In **FACILITIES**, review tags such as container, roro, bulk, liquid bulk, pilotage and vts. The port identity above this section gives the port name, LOCODE, city, coordinates, class and quay length.

Open the dossier and review the **Evidence** tab to inspect the inputs, sources and provenance behind the investigation. Pay particular attention to:

- Observed, part-observed or modelled traffic.
- Registry and research provenance for annual calls and vessel mix.
- Whether dwell time comes from observed relay calls or a desk prior.
- Quay length and berth structures.
- PLN substation distance.
- Grid assumptions and known data gaps.

For ports without researched substation distance, the dossier uses a placeholder. The **Grid** tab identifies this as a material unpriced item.

## Assemble the port investigation

1. Select the port in the **PORTS** list or on the map.
2. Select **INVESTIGATE OPS BUSINESS CASE**.
3. Read the traffic badge before using the results.
4. Choose a scenario:
   - **Baseline** for fleet turnover only.
   - **FuelEU-driven** for the stated retrofit trajectory.
   - **IMO mandate** for the stated shore-power requirement.
5. Review the KPI strip for **ENERGY YR 1**, **DESIGN PEAK**, **CAPEX**, **NPV @ 11.0%**, **IRR** and **PAYBACK**.
6. Review the dossier tabs:
   - **Traffic** for calls, vessel mix and dwell assumptions.
   - **Load** for hourly demand, load shape and peak demand.
   - **Money** for cash flow and sensitivity.
   - **Emissions** for the net carbon balance and local pollutants.
   - **Grid** for connection requirements and the solar and BESS option.
   - **Evidence** for sources, assumptions and provenance.
7. Select **EXPORT PDF** to export the investor dossier.

The dossier’s **EXPORT PDF** button is disabled when the port has no traffic figure. In that case, only **Grid** and **Evidence** contain investigation content.

## Interpret the results carefully

- The port programme covers all berths over the dossier horizon. It differs from a single-berth case in the Berth Twin.
- **UNIT CAPEX** remains blank until a value is entered because the equipment catalogue does not publish unit prices.
- The revenue screen assumes a fixed operating arrangement and is not a forecast.
- Most registry call figures are modelled. Read the traffic badge and **Evidence** tab before quoting them.
- On the present Indonesian grid, shore power can increase carbon emissions while removing NOx, SOx and particulates at the berth. Use **Emissions** and **Grid** to review the effect of cleaner supply.
- A low utilisation in an early simulation year can reflect low fleet fitting rather than unsuitable equipment.

## If something goes wrong

### No ports match the filter

Clear or change the search text and tier. Select **ALL** if the facility was screened out as not callable.

### No traffic data is available

The dossier cannot calculate the traffic-led business case. Review **Grid** and **Evidence** for the available site information.

### The AIS feed is stale or silent

Read the bottom badge or **FEED** indicator:

- **AIS STALE** means vessels shown have last-known positions.
- **FEED STARVING** means the relay connected but received no frames.
- **NO AIS** means no vessel data is arriving.

Do not present stale or generated positions as live traffic.

## Related

- [Draw a berth layout](../how-to/draw-a-berth-layout.md)
- [Simulate berth operations](../how-to/simulate-berth-operations.md)
- [Build a berth business case](../how-to/build-a-berth-business-case.md)
- [Run the berth operations demo](../how-to/run-the-berth-operations-demo.md)
- [Troubleshoot missing or stale data](../troubleshooting/troubleshoot-missing-or-stale-data.md)
