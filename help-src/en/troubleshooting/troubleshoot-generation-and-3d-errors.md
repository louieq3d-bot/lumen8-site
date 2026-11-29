---
title: "Troubleshoot generation and 3D errors"
description: "Recovery steps for failed digital-twin generation, missing buildings or terrain, unavailable 3D views, and lost graphics contexts."
product: lumen8
lang: en
section: troubleshooting
slug: troubleshoot-generation-and-3d-errors
status: needs-review
check_markers: 4
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Troubleshoot generation and 3D errors

Use these steps when Genesis cannot build a digital twin, the review map has missing buildings or terrain, a 3D view is unavailable, or the graphics context is lost.

## Before you start

- Keep the **Genesis** tab open while a run completes.
- Check that the Genesis server is online. The opening screen reports **GOB SERVER ONLINE** or **GOB SERVER OFFLINE · start with launch-genesis-server.bat**.
- If the server is offline, start it with `launch-genesis-server.bat` or `python scripts/bake-genesis/server.py`, then reopen Genesis.
- Do not switch tabs while the generation pipeline is running.

## Recover a failed digital-twin generation

1. Read the error shown by Genesis. Common messages include **Genesis failed**, **Engineering generation failed**, **3D Twin failed**, and **GOB fetch failed**.
2. If the message says **Genesis server offline**, start the server and retry.
3. If the message says **GOB server offline**, confirm that the server is reachable on port 8613, then retry.
4. If the message says **The GOB SQLite index needs a rebuild**, run `scripts/bake-genesis` to regenerate the index.
5. If the run has halted, use **RETRY**. Use **CANCEL** to close the halted run.
6. If the same source data continues to fail, use **🗑 CLEAR RENDER CACHE**. This clears Genesis data in the browser and asks the server to delete cached road and elevation downloads. Then retry and check the reported number of removed entries.
7. If the screen still shows an error, check the browser console for the preceding **genesis.sat** error. Use **Hard-reload (Ctrl+Shift+R) and retry** if the render module did not load.

## Resolve missing building data

1. Confirm that the Genesis server was online before the run started. Without it, there are no building footprints and no digital twin.
2. Check whether the review screen shows **GOB UNAVAILABLE**. This means the layout did not come from Google Open Buildings.
3. Check the warning **no GOB here** or **village unmapped**. The selected village may not have usable building footprints.
4. If the data was read but became invalid during the run, clear the render cache and retry.
5. If the warning says **GOB returned no buildings after pre-check passed**, the fetch passed its pre-check but returned no buildings, which the application flags as a possible race condition. [CHECK: confirm whether rebuilding the GOB index is the intended remedy for this race-condition warning.]
6. If the warning says **Genesis building centroids are invalid** or **Genesis layout has no buildings to bound**, the layout does not contain the building geometry required for the operation. Check the available GOB data and warnings, then retry; if an AOI selection was used, restore the full village area with **⟲ FULL AREA**.
7. If the browser fallback was used, note that synthesised buildings are not a real spatial extraction. The resulting twin may display **PARTIAL — synthetic buildings**.

## Resolve missing terrain or imagery data

1. Check for **2D preview failed — 3D terrain will use the procedural fallback**.
2. Check for **DEM asset decode failed: no GeoTIFF library on the page**. Check that the page has the required GeoTIFF library support; if it is missing, update or serve the application with the required terrain support.
3. If the satellite image has not loaded, wait while the status shows **Preparing imagery…**. Genesis also reports **Preview not ready yet — wait for the satellite to finish loading.**
4. If there is no usable imagery at any zoom, the warning is **No usable imagery found at any zoom — village may be outside satellite coverage**.
5. If **Satellite: imagery source not stamped** appears, clear the render cache and run Genesis again.
6. If the review stage cannot obtain a terrain model, check for **FLAT GROUND ASSUMED**. The facts describe this as a fallback when no elevation model can be obtained, with slope limits, earthworks and pile lengths no longer supported by terrain data.
7. If roads cannot be routed, check for **Internal roads could not be routed at the requested geometry**. The layout is otherwise complete. [CHECK: confirm whether restoring the full area or selecting an area containing the road network is a supported remedy for this routing warning.]
8. For a message such as **Esri tile fetch failed**, check the network connection and retry after clearing the render cache.

## Recover an unavailable 3D view

1. Check the message:
   - **3D view unavailable: WebGL renderer could not be created**
   - **3D view unavailable: this browser could not create a WebGL context**
   - **3D view unavailable**
2. Enable hardware acceleration in your browser, then reload the page. [CHECK: confirm whether enabling browser hardware acceleration is a supported remedy in the deployed environment.]
3. Use **Hard-reload (Ctrl+Shift+R) and retry** if the message says **3D Twin: Three.js not loaded** or **3D Twin: render module failed to load**.
4. If the message says **3D Twin: cockpit not mounted (re-open Generate Twin first)**, close and reopen **GENERATE TWIN** before entering the 3D view.
5. If the message says **3D Twin: review stage not present**, return to the 2D review stage and start the 3D twin again.
6. If the message says **render module failed to load**, check the browser console for the earlier load failure, then hard-reload.
7. If the message says **Three.js missing ShaderMaterial**, hard-reload and retry. If the problem persists, check the server logs.
8. If only the 2D review is available, review the village there. The application reports **WebGL unavailable — showing 2D plan** when a 3D view cannot be created.

## Recover a lost graphics context

1. Read the message **Graphics context lost. The 3D view resumes when the browser restores it.**
2. Wait for the browser to restore the graphics context; the 3D view can resume when the browser restores it.
3. If the context does not recover, use **Rebuild 3D view**.
4. If the browser remains in the lost state, reload the page and open the 3D view again.
5. Reduce other graphics-heavy browser activity if the browser repeatedly loses the context. [CHECK: specific browser guidance is not provided in the available facts.]

## Restore the review stage

1. If the selection has fewer than three distinct corners, Genesis reports **Selection needs at least three distinct corners**.
2. Use **SELECT AREA** to draw a rectangle, or use **POLYGON** and click at least three points.
3. Close a polygon by clicking the first point or pressing Enter.
4. Choose **✓ BUILD TWIN FROM SELECTION** to rebuild the network, bill and checks for that area.
5. Use **✕ CLEAR** to remove the selection.
6. Use **⟲ FULL AREA** to restore the whole village.

## Tips

- Keep **Do not switch tabs** visible during generation. The action is part of the running pipeline.
- Only one Genesis run can be in progress at a time.
- A crop changes the modelled area but does not resize the solar, battery or inverter ratings.
- **2D preview failed** does not necessarily block the twin. The application can use a procedural terrain fallback.
- If the selected village has no usable footprints, a larger selection may help, but it cannot create source data that is unavailable.

## Related

- [Troubleshoot missing or stale data](../troubleshooting/troubleshoot-missing-or-stale-data.md)
- [Build a utility digital twin](../how-to/build-a-utility-digital-twin.md)
- [Navigate in three dimensions](../how-to/navigate-in-three-dimensions.md)
- [Export a utility engineering package](../how-to/export-a-utility-engineering-package.md)
