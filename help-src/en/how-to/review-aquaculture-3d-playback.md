---
title: "Review aquaculture 3D playback"
description: "Learn to open, inspect and replay the 3D farm in Aqua, including hourly conditions and the harvest sequence."
product: lumen8
lang: en
section: how-to
slug: review-aquaculture-3d-playback
status: needs-review
check_markers: 3
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# Review aquaculture 3D playback

The Aqua 3D playback presents a simulated farm in an interactive results stage. You can review the farm layout, change available views, move through a 24-hour cycle and replay the harvest sequence.

## Before you start

Run the aquaculture simulation before opening the 3D playback. If the run is unavailable, open the **3D** tab to see the 2D farm plan instead. The full playback requires WebGL.

## Open the 3D farm

1. Open Aqua from the **AQUA** rail button.
2. Complete the required project steps and run the simulation.
3. Open step 5 **Results**.
4. Select **3D** in the **Farm** tab group, select **3D Build** in the header to open the 3D tab on the **Results** step, or select **Full screen** to open the full-bleed stage.

The playback provides a full-bleed stage through **Full screen**.

The available farm view depends on the selected system. It may show a pond, tank or biofloc farm, cage, seaweed farm, raceway, recirculating aquaculture system, rack, or bivalve longline.

## Select playback views

1. Select **View ▾** in the playback stage.
2. Use the popover to choose a camera preset.
3. Use the popover to show or hide stage layers.
4. Select **Collapse the chart rail** or **Expand the chart rail** to resize the results area.
5. Select **Enter full screen** to open the expanded in-app theatre stage.

The chart rail contains the playback charts and current cycle information.

## Scrub the 24-hour cycle

1. Select **Diel 24 h** in the player dock. The cycle pauses and the hourly scrubber appears.
2. Move the scrubber to an hour.
3. Review the displayed dissolved oxygen, water temperature, sunlight, aerator duty and animal behaviour for that hour.
4. Use the main playback controls to resume or continue through the cycle.

The 24-hour scrubber reads the cycle’s existing hourly series. It does not run a separate simulation.

## Review the harvest replay

1. Play the cycle to its harvest event, or select **Replay harvest**.
2. Review the harvest animation for the farm type.
3. Review the harvest ticker for collection progress, biomass, harvest grades, prices and the revenue waterfall.
4. Select **Skip the harvest sequence** to end the sequence early.
5. Select **Replay the harvest sequence** to run it again.

If your browser has reduced motion enabled, the 3D harvest effect is skipped and the ticker is shown in its final state.

## Tips

- Use **View ▾** to change the camera without leaving the playback.
- Use the popover to focus on the farm structures and environmental context relevant to your review.
- The **Diel 24 h** scrubber is useful for checking hourly conditions without running another simulation.
- Select **Replay the harvest sequence** when you want to review the harvest presentation again.

## If something goes wrong

- If the stage shows a 2D plan, WebGL is unavailable. The 2D view still shows the farm layout.
- If the playback shows **Loading…**, wait for the stage to finish loading. [CHECK: how long the stage may take to load is unknown.]
- If **Run hourly sim** is unavailable, complete the required Aqua project steps and run the simulation first.
- If the harvest sequence does not appear, confirm that the run reached its harvest event. [CHECK: additional recovery steps are unknown.]
- If a farm view is missing, confirm that the selected farm type supports a 3D layout. [CHECK: the supported layout for each system is not shown.]

## Related

- [Run an aquaculture simulation](../how-to/run-an-aquaculture-simulation.md)
- [Design an aquaculture farm](../how-to/design-an-aquaculture-farm.md)
- [Export aquaculture results](../how-to/export-aquaculture-results.md)
- [Troubleshoot generation and 3D errors](../troubleshooting/troubleshoot-generation-and-3d-errors.md)
