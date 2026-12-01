---
title: "Simulate berth operations"
description: "Learn how to add ships, run an annual berth simulation, and review occupancy, capacity factor, and energy capture."
product: lumen8
lang: en
section: how-to
slug: simulate-berth-operations
status: needs-review
check_markers: 0
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# Simulate berth operations

The Berth Twin simulates a year of vessel calls against your berth design and placed shore-power unit. It reports how often the berth was occupied, how much of its rated capacity it used, and how much energy it captured.

This guide covers section 5 of the Berth Twin rail. You need a berth layout, a placed shore-power unit, and a design ship before you can run a year.

## Before you start

- Draw a berth area of interest (AOI) using **RECTANGLE** or **FREE POLYGON**. See [Draw a berth layout](../how-to/draw-a-berth-layout.md).
- Place a shore-power unit on the apron. The simulation needs the unit's rating. If none is placed, the twin reports **No unit on the apron yet — place one first.**
- If no design ship is available, add a vessel or use a design ship derived from the fleet.

## Add ships and calls

1. Open the Berth Twin for the port and AOI you want to study.
2. In the **SHIPS** section, add a vessel specification using the same vessel-dimensioning module used for vessels on the maritime map.
3. Set **Type**, **LOA m**, **Reefer slots**, and **Arrive / depart h** for each vessel.
4. Review the connectable fleet in the shared-substation and policy comparison sections.
5. Review the terminal comparison, which shows modelled sibling berths and compares shared supply with one unit per berth.
6. Check the fleet-fitting and connectable-share information in the policy section. Fleet fitting can bind the programme case, but it does not always bind rather than the hardware.

## Run the annual simulation

1. Open the **SIMULATION** section.
2. Select **RUN A YEAR**.
3. Wait for the simulation to finish. The twin runs a year against the placed unit and the current scenario.
4. Review the results. The simulated calendar becomes available for inspection after the run.
5. Use the **WEEK** slider to select a week from 1 to 52, then use the **HOUR** slider to move through hours from Mon 00:00 onwards.
6. If you change the scenario, run the year again so the business case uses the new results.

## Review occupancy and capacity

The simulation reports:

- **Berth occupancy** — the berth occupancy result for the simulated year.
- **Berth workability** — the berth workability result shown in the simulation.
- **Calls served** — the number of calls served by the simulated berth.
- **Calls connected** — the number of connected calls in the simulation results.
- **Capacity factor** — the share of the unit's rated capacity used.
- **Energy capture** — the energy capture result shown in the simulation.
- **Peak vs rated** — the peak-versus-rated result shown in the simulation.
- **Coincident peak** and **Sum of peaks** — whether vessel peaks coincide.
- **Energy captured**, **Lost — cable**, and **Lost — conversion** — the energy and loss results in the simulation. **Saved by sharing** — the kVA capacity saving from shared supply.
- **Share of in-scope calls able to connect, by year** — the connectable-share curve in the policy section.
- **Berths modelled** and **One unit per berth** — the configuration used in the run.
- **What-if rule year**, **What-if target share percent**, and **What-if vessel type** — the policy what-if inputs.
- **Week of the simulated year** — the simulated-calendar readout for the week being reviewed.
- **Diversity factor** — the terminal comparison metric relating **Sum of peaks** and **Coincident peak**.

## Size the unit against the full year

If **SUGGEST A MODEL** cannot make a recommendation, enter a peak value. Use **SIZE AGAINST THE WHOLE YEAR** after the simulation when selecting the shore-power unit. It uses the annual load rather than a single vessel's hotel load.

If the unit is too small, the simulation may produce refusals.

## Read the energy losses

- **Lost — cable** — the cable-related loss result shown in the simulation.
- **Lost — conversion** — the conversion-related loss result shown in the simulation.
- **Saved by sharing** — the kVA capacity saving from shared supply.
- A **BUSBAR** verdict means the current is too large for the cable arrangement. The connection needs review before the conductor can be assessed.

## If something goes wrong

- **No simulated year yet — run one on section 5.** Select **RUN A YEAR** before reviewing the results.
- **Place a BOS unit first — the year is simulated against a real rating.** Place the shore-power unit on the apron.
- **No connection pit to connect to — add one on section 3.** Add a connection pit so vessels can use **CONNECT** in the **SHIPS** section.
- Missing vessel-mix or facility call-count data can result in **NO TRAFFIC DATA**, in which case the business case is not computed.
- **the equipment and cable layers did not attach — see the SCENE warnings** indicates that the equipment and cable layers did not attach.
- **The berth twin did not finish booting in 60 s** means the workspace closed before it finished loading.

## Related

- [Draw a berth layout](../how-to/draw-a-berth-layout.md)
- [Build a berth business case](../how-to/build-a-berth-business-case.md)
- [Run the berth operations demo](../how-to/run-the-berth-operations-demo.md)
- [Investigate a maritime port](../how-to/investigate-a-maritime-port.md)
