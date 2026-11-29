---
title: "Simulate berth operations"
description: "Learn how to add ships, run an annual berth simulation, and review occupancy, capacity factor, and energy capture."
product: lumen8
lang: en
section: how-to
slug: simulate-berth-operations
status: review
check_markers: 8
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Simulate berth operations

The Berth Twin simulates a year of vessel calls against your berth design and placed shore-power unit. It reports how often the berth was occupied, how much of its rated capacity it used, and how much energy it captured.

This guide covers section 5 of the Berth Twin rail. You need a berth layout, a placed shore-power unit, and a design ship before you can run a year.

## Before you start

- Draw a berth area of interest (AOI) with a quay face and a ring. See [Draw a berth layout](../how-to/draw-a-berth-layout.md).
- Place a shore-power unit on the apron. The simulation needs the unit's rating. If none is placed, the twin reports **No unit on the apron yet — place one first.**
- Add a vessel or use a design ship derived from the fleet. Otherwise, the panel reports **No design ship. Add a vessel, or run a year, so the**.
- [CHECK: is berth length required before simulation? The interface includes the warning **Type the berth length first — socket spacing is a statement**, but the facts do not establish that berth length is a prerequisite for running the year.]

## Add ships and calls

1. Open the Berth Twin for the port and AOI you want to study.
2. In the **SHIPS** section, add a vessel specification built from the same module used to dimension vessels on the maritime map.
3. Set the scenario for each vessel, including berth dwell, hotel load, vessel type, and whether the vessel can connect to shore power.
4. Review the connectable fleet. The percentage of the calling fleet able to connect is shown as the average over the horizon.
5. Review the terminal comparison panel, which compares terminal performance.
6. Check the fleet fitting and connected-share figures. Fleet fitting binds the programme case, not the hardware.

## Run the annual simulation

1. Open the **SIMULATION** section.
2. Select **RUN YEAR**.
3. Wait for the simulation to finish. The twin runs a year against the placed unit and the current scenario.
4. Review the results. The simulated calendar becomes available for inspection after the run.
5. Use the **WEEK** and **HOUR** controls to inspect a selected week of the simulated year. [CHECK: what do the simulated-calendar controls look like and how do you move through the hours?]
6. If you change the scenario, run the year again so the business case uses the new results.

## Review occupancy and capacity

The simulation reports:

- **Berth occupancy** — how much of the year the berth was working.
- **Berth workability** — the share of calls the berth could physically serve.
- **Calls served** — calls accepted by the berth.
- **Calls connected** — calls that drew shore power.
- **Capacity factor** — the share of the unit's rated capacity used.
- **Energy capture** — energy delivered, including monthly and annual values in MWh.
- **Peak vs rated** — the largest draw compared with the unit's rating.
- **Coincident peak** and **Sum of peaks** — whether vessel peaks coincide.
- **Load duration curve** — hours at or above each kW, shown in descending order.
- **Energy captured**, **Lost — cable**, **Lost — conversion**, and **Saved by sharing** — where the energy goes.
- **Share of in-scope calls able to connect, by year** — the connection share with milestones marked.
- **Berths modelled** and **One unit per berth** — the configuration used in the run.
- **What-if rule year**, **What-if target share percent**, and **What-if vessel type** — the scenario rules in use.
- **Week of the simulated year** — the week currently being reviewed.
- [CHECK: are Design peak and Load duration displayed in section 5?]
- [CHECK: are Load factor and Diversity factor displayed in section 5?]
- [CHECK: are End share, Start share, Volume ramp, and Retrofit ramp displayed in section 5?]
- [CHECK: are Fleet covered and Dedicated berth displayed in section 5?]
- [CHECK: is Model year displayed in section 5?]

## Size the unit against the full year

Use **SIZE AGAINST THE WHOLE YEAR** after the simulation when selecting the shore-power unit. It uses the annual load rather than a single vessel's hotel load.

If **SUGGEST A MODEL** cannot make a recommendation, it needs a peak kW. Run a year or enter a peak value. If the unit is too small, the simulation may produce refusals.

## Read the energy losses

- **Lost — cable** indicates losses or refusals associated with the cable.
- **Lost — conversion** indicates losses or refusals associated with conversion.
- **Saved by sharing** shows energy saved when calls share capacity.
- A **BUSBAR** verdict means the current is too large for the cable arrangement. The connection needs review before the conductor can be assessed.
- [CHECK: is the 95th percentile shown in the load analysis, and what does it represent?]

## If something goes wrong

- **No simulated year yet — run one on section 5.** Select **RUN YEAR** before reviewing the results.
- **Place a BOS unit first — the year is simulated against a real rating.** Place the shore-power unit on the apron.
- **No design ship. Add a vessel, or run a year, so the** — add a vessel or use a design ship derived from the fleet.
- **No cable routed yet — there is nothing to schedule.** Route a cable before the simulation can build a schedule.
- **No connection pit to connect to — add one on section 3.** Add a connection pit so vessels can connect.
- Missing vessel-mix or facility call-count data can result in **NO TRAFFIC DATA**, in which case the business case is not computed.
- **Cable layer unavailable — see the warning chip.** indicates that the cable layer did not load.
- **Equipment layer unavailable — see the warning chip.** indicates that the equipment layer did not load.
- **The berth twin did not finish booting in 60 s** means the workspace closed before it finished loading.

## Related

- [Draw a berth layout](../how-to/draw-a-berth-layout.md)
- [Build a berth business case](../how-to/build-a-berth-business-case.md)
- [Run the berth operations demo](../how-to/run-the-berth-operations-demo.md)
- [Investigate a maritime port](../how-to/investigate-a-maritime-port.md)
