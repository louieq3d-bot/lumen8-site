---
title: "Design a hydroelectric scheme"
description: "How to configure the intake, powerhouse, headrace, penstock and other scheme elements in the Hydro 3D build studio, then read the design checks."
product: lumen8
lang: en
section: how-to
slug: design-a-hydroelectric-scheme
status: review
check_markers: 2
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Design a hydroelectric scheme

The Hydro **Build studio** is the 3D workspace for a hydroelectric scheme. You place the scheme on the terrain, drag the main structures into position, read the design checks and the dimensioned weir, and watch the construction programme and a typical operating year play back against the design.

This page covers the design controls in the studio. For the wider method — catchment, flow, scheme composition, energy, cost and finance — see the related pages at the end.

## What this does

The studio shows your designed scheme in true scale on the terrain of the catchment. Each structure sits on the frame anchored at the site origin, the intake. The river channel, canal bench, structure pads and roads are carved into the terrain so the works read as built rather than floating.

Four drag handles ride over the scheme: **intake**, **powerhouse**, **forebay** and **weir**.

## Before you start

- The scheme must have solved the design stages. If the studio shows **Site not solved yet** or **No run bound to the studio yet**, the run has no site or scheme to draw yet. [CHECK: what the user must do to bind a run to the studio is not stated in the source.]
- The run needs a digital elevation model for the terrain. Without one, the studio draws parts on a straight line with flat ground and flags the world as **indicative: true**.
- Access roads are not designed yet. They are drawn along the valley and up to the forebay.

## Configure the scheme

### 1. Open the build studio

The studio is the **BUILD** stage of the hydro stepper. It builds the world in the background while you work, showing progress such as **Sampling terrain…**, **Carving the river, pads and canal bench…**, **Planting the valley…** and **Building the scheme…**.

### 2. Place the intake and the powerhouse

- Drag the **intake** handle. It snaps to the nearest river vertex, and to points interpolated along the closest river segment while you drag, so you can set a chainage that does not land on a vertex.
- Drag the **powerhouse** handle. It snaps to the river in the same way.
- The two handles report their distance along the river as a chainage.

The design requires the intake and the powerhouse to sit between 200 m and 6 km apart, measured along the river, with the powerhouse downstream of the intake. If the studio cannot reach the powerhouse side with a contour route, it reports that no usable route exists.

### 3. Place the forebay

The **forebay** handle moves freely on the terrain. It is the regulating tank between the headrace and the penstock: it settles and stores water so the penstock sees a near-steady head, and gives the penstock inlet the submergence that keeps air out of the steel.

Its volume is sized from the design flow over 120 seconds, and its footprint is a simple rectangle with length and width in roughly a 3:1 ratio. The final geometry follows the routed headrace and the excavation cutters.

### 4. Set the weir

The **weir** handle is a vertical drag: a pixel movement is converted to metres. It is clamped to the 0.5 m to 15 m range, which is the same hard cap the design validation enforces.

The weir inspector shows the dimensioned section, the stability table and the water profile. You can nudge three rows from the inspector and each edit is forwarded to the design controller:

- **weir height**
- **weir crest** elevation
- **weir type**

The three weir types are **ogee**, **broad-crested** and **gabion**.

### 5. Read the design checks

Every component carries a status and a set of checks. A check passes or fails against the rule set that owns the numeric limits, so the same limit reads identically on the answer card, the evidence drawer and the construction pack.

Things the checks watch include:

- penstock velocity, held between 1.5 m/s and 5 m/s
- headrace slope, held between 1/2000 and 1/500
- MV line voltage drop, against a 5 % ceiling with a warning above 3 %
- powerhouse floor, held above the Q100 tailwater
- weir height and reservoir volume, both refused above their large-dam thresholds

### 6. Work with the labels and the section board

Floating labels pin one pill per structure to its world anchor with a leader line, projected every frame. Labels behind the camera or off screen hide, and distant ones fade so the closest structure reads first. Click a label to select that structure.

The section board at the bottom of the studio shows the longitudinal section. You can drag the intake and powerhouse handles directly on it. Collapse it to free up space, and expand it again when you need to read the profile.

### 7. Review the construction programme and a year of operation

The time dock gives the world one clock with two modes.

**CONSTRUCTION** shows the programme as a five-lane chart with a playhead. You can play, pause, change speed, and drag or click to scrub to a month. The world rebuilds to that month, and each structure appears as its build progress advances. Tasks include mobilisation and site camp, river diversion and cofferdam, weir, sluice and fish pass, intake and desander, headrace canal, penstock pipe erection, penstock anchors and saddles, powerhouse civil works, turbines and generators, switchyard and grid line, access roads and clearing, notice to proceed, wet commissioning and first power, grid connection and commercial operation.

**OPERATION** runs the assumed typical year, with the flow ordered by season. It shows the flow area, the design-flow line, the turbine share and spill, with a day playhead. Turn on **Day/night** and the sun runs a day per step, so village lights come on at night.

Keyboard control works while the stage or the dock has focus: Space plays and pauses, `[` and `]` step, Home goes to the start and End goes to the end.

### 8. Set the terrain look

The terrain tile has three looks: **landcover** using land-cover classes, **satellite** with imagery draped over the model, and **relief** as neutral clay for reading the landform. Imagery and the higher-resolution terrain are optional upgrades; if they cannot be fetched, the studio keeps the catchment DEM and says so on screen.

## Tips

- Give the studio a run with a solved site first. A run with no plan layout places parts on a straight line with flat ground, and the labels flag the headrace section as indicative.
- Read the scheme on the section board before you drag in 3D. The section drag moves the same handles as the 3D handles.
- Leave the river handles near the river. Free movement of the intake or powerhouse breaks the chainage that the design and the energy stage read.

## If something goes wrong

- **Site not solved yet** — the run has no site. Complete the earlier stages before opening the studio.
- **No run bound to the studio yet** — the studio has no run to draw. [CHECK: the binding action is not described in the source.]
- **the scheme could not be laid out in 3D** — the world could not be built for this run. Check the stage status and the error the design returned.
- **Headrace section not solved: drawn at an indicative size** — the headrace has not been solved, so the canal or pipe is drawn at an indicative size.
- **access roads are not designed yet — drawn along the valley and up to the forebay** — roads are drawn, not designed.
- **design/weir-stability.js not yet landed** — the weir stability table is unavailable, so the inspector shows the section without it.

## Related

- [Screen a hydroelectric site](../how-to/screen-a-hydroelectric-site.md)
- [Review hydro accuracy](../how-to/review-hydro-accuracy.md)
- [Build a hydro cost model](../how-to/build-a-hydro-cost-model.md)
- [Evaluate hydro finance](../how-to/evaluate-hydro-finance.md)
- [Troubleshoot unexpected results](../troubleshooting/troubleshoot-unexpected-results.md)
