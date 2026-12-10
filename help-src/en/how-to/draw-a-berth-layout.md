---
title: "Draw a berth layout"
description: "Draw a berth boundary, orient the quay, place equipment and connection pits, and route shore-power cables in Lumen8."
product: lumen8
lang: en
section: how-to
slug: draw-a-berth-layout
status: review
check_markers: 0
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Draw a berth layout

The berth layout defines the land-side area used to design shore power. It includes the berth boundary, quay orientation, connection pits, shore-power equipment and cable routes. Connection pits serve as the documented access points for the berth design.

## Before you start

1. Open **⚓ Maritime** from the module rail.
2. Select a port from the **PORTS** list or map.
3. Press **INVESTIGATE OPS BUSINESS CASE**.
4. In the port dossier, press **DESIGN A BERTH**.

The map must be at zoom 13 or closer. A berth side must measure between 200 metres and 2 kilometres.

## Place the berth boundary

1. Choose **RECTANGLE** or **FREE POLYGON** in the drawing bar.
2. For a rectangle, drag the boundary across the berth.
3. For a free polygon, click each corner. Double-click or press Enter to close the shape. Press Escape to cancel.
4. Press **SNAP —** if open map data provides the quay bearing. The rectangle will then be square to the quay.
5. Press **CLEAR** to remove the current drawing.
6. Accept the boundary to open the 3D berth twin.

A free polygon accepts up to eleven corners. The tool refuses a boundary that falls outside the permitted size range and explains the failed measurement.

## Check the quay orientation

Review the quay face, quay bearing, quay elevation and water side in the berth twin.

- **OBSERVED** means the orientation came from open map coastline or quay geometry.
- **INFERRED** means no suitable quay outline was available in the open map data.
- If the scene shows buildings in the water or the ship on land, use **FLIP WATER SIDE** and place the ship again.

A berth AOI requires the WebGL map. The Leaflet fallback cannot draw it.

## Place equipment

1. In section 2 · **Equipment**, select a **Series**.
2. Set **Peak kW**, **Ship inlet** and **Headroom %**.
3. Press **SUGGEST A MODEL** or select a model from the catalogue.
4. Press **PLACE UNIT**.
5. Click on the apron to place the unit.
6. Select the placed unit to **ROTATE 15°** or **REMOVE** it.

The system refuses placements that extend over open water, foul a crane rail or gantry travel path, sit on a roadway, or fall inside the flood envelope. A refused placement is not silently moved.

## Add connection pits

1. Select **ADD PIT**.
2. Click on the apron to add a connection pit.
3. Review its reach circle and the distance to the quay.

A pit is used as the cable destination and must reach the ship inlet. If the manifold is missed, move the pit or add another one.

## Route the cable

1. In section 3 · **Cable**, set the **Ship inlet** voltage, **Current A** and **Install** method.
2. Press **TAKE DUTY FROM PLACED UNIT** to use the placed unit’s electrical values.
3. Press **ROUTE CABLE**.
4. Click the placed unit.
5. Click each bend along the apron.
6. Click a connection pit to finish the route. Press Escape to cancel.

The readout shows routed length, conductor arrangement, voltage drop, I²R loss, the limiting factor and the sizing verdict. A very high current may return **BUSBAR: no cable answer**.

Cable and trench dimensions are shown at true scale. The displayed cable thickness can be exaggerated for visibility.

## Check access points

Place connection pits where crews and equipment can access them, and check the reach circles before berthing a ship. The layout does not provide a separate access-point layer; pits are the documented access points for the berth design.

## Add and connect a ship

1. In section 4 · **Ships**, press **BERTH A SHIP**.
2. Click alongside the quay to moor the selected ship.
3. Press **CONNECT** on its ship card.

The connection must reach the ship inlet. A successful connection animates the cable to the vessel and changes the funnel display.

## Tips

- Keep the boundary on the land side of the quay.
- Check that **Show reach circles** is enabled before testing ship connections.
- Use **SIZE AGAINST THE WHOLE YEAR** after a year run to size the unit against annual demand.
- Use the **Cable drawing exaggeration** slider only for visual clarity. It does not change cable dimensions.
- Treat values marked **ASSUMED** as design assumptions, not measurements.

## If something goes wrong

- **Berth AOI needs the WebGL map**: use a browser with WebGL support.
- **Too far out to draw a berth**: zoom to level 13 or closer.
- **Every ground cell in this AOI is seaward of the quay face**: redraw the boundary or correct the water side.
- **No quay outline in the open map data for this area**: the quay orientation may remain **INFERRED**.
- **The footprint sits on a roadway** or fouls crane infrastructure: choose a different placement.
- **The base sits below quay deck level**: move the equipment above the flood envelope.
- **MISSES THE MANIFOLD**: move the pit or add another pit.
- **No cable routed yet**: place equipment and a connection pit before routing the cable.

## Related

- [Investigate a maritime port](../how-to/investigate-a-maritime-port.md)
- [Simulate berth operations](../how-to/simulate-berth-operations.md)
- [Build a berth business case](../how-to/build-a-berth-business-case.md)
- [Run the berth operations demo](../how-to/run-the-berth-operations-demo.md)
- [Troubleshoot design validation failures](../troubleshooting/troubleshoot-design-validation-failures.md)
