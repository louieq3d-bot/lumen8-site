---
title: "Navigate in three dimensions"
description: "Learn how to enter, navigate, leave and recover 3D visualisations across Lumen8 workspaces."
product: lumen8
lang: en
section: how-to
slug: navigate-in-three-dimensions
status: review
check_markers: 2
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Navigate in three dimensions

Lumen8 includes 3D views for village twins, utility plants, controlled-environment farms and aquaculture results. Controls and available full-screen actions vary by workspace.

## Before you start

Make sure your browser can create a WebGL context. If a 3D view is unavailable, try a current browser and confirm that graphics acceleration is enabled.

## Enter a 3D view

1. Select the relevant project or village.
2. Open its 3D view. Available controls include **3D** for an inline village extrusion and **ENTER 3D TWIN →** for a Genesis village twin.
3. For Grow, open **Results**, then select **3D farm**.
4. For an aquaculture result, select **3D view**.

A selected village can also open its inline 3D extrusion while **Shift** is held. This view appears directly on the map without opening a full-screen panel.

## Exit a 3D view

- In the Genesis twin, select **BACK TO 2D ←**.
- Close the 3D panel with its close control.
- Use **Esc** to close the open panel.
- To leave an inline map view, return to the standard map view. [CHECK: what is the exact control for leaving the inline 3D village extrusion?]

## Orbit and zoom

### Genesis village twin

- Drag with the left or right mouse button to slide the view across the ground.
- Hold **Ctrl** and drag, or use the middle mouse button, to orbit around the target.
- Scroll the mouse wheel to zoom towards the point under the pointer.
- Press **W**, **A**, **S** or **D** to move forward, left, backwards or right.
- Press **Q** or **E** to move down or up.
- Press **F** to frame the whole village area.
- Hold **Shift** while moving to increase the speed.

### Other 3D workspaces

Use the available mouse or touch controls to orbit and zoom. Some views also provide camera and time controls.

## Open a full-screen visualisation

- For an aquaculture result, select **Full screen** to open the full-bleed playback.
- For a Genesis village twin, select **ENTER 3D TWIN →** from the review stage.
- For Grow, open **Results**, then select **3D farm** and use its available full-screen control. [CHECK: what is the exact label and entry path for the Grow full-screen control?]

## Recover from graphics failures

### If the 3D view is unavailable

Grow shows **3D view unavailable** or **Rebuild 3D view**. Aquaculture shows a 2D plan fallback when WebGL is unavailable.

1. Select **Rebuild 3D view**, where available.
2. Check that your browser can create a WebGL context.
3. If the issue persists, refresh the page and reopen the relevant 3D view.

### If the graphics context is lost

The affected view may show **Graphics context lost. The 3D view resumes when the browser restores it.**

1. Wait for the browser to restore the graphics context.
2. Select **Rebuild 3D view**, if it appears.
3. If the view does not recover, follow the troubleshooting guidance.

### If a Genesis render module fails

1. Select **Hard-reload (Ctrl+Shift+R) and retry** when the message is shown.
2. Confirm that the Genesis service is online before starting another run.
3. If the message says that the 3D preview failed, note that the terrain may use the procedural fallback.

## If something goes wrong

- If the map says **Map GPU context lost — recovering…**, wait for the recovery message **Map recovered**.
- If the 3D scene cannot load, reopen the relevant project and select the 3D view again.
- If a full-screen view is unavailable, continue in the compact view. Aquaculture provides a 2D plan fallback.
- For further help, review [Troubleshoot generation and 3D errors](../troubleshooting/troubleshoot-generation-and-3d-errors.md).

## Related

- [Explore village map layers](../how-to/explore-village-map-layers.md)
- [Build a utility digital twin](../how-to/build-a-utility-digital-twin.md)
- [Design a controlled-environment farm](../how-to/design-a-controlled-environment-farm.md)
- [Review aquaculture 3D playback](../how-to/review-aquaculture-3d-playback.md)
