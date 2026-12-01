---
title: "Draw a roof outline"
description: "Draw, edit, close and validate a site boundary for a utility-scale project in the Lumen8 Utility workspace."
product: lumen8
lang: en
section: how-to
slug: draw-a-roof-outline
status: needs-review
check_markers: 0
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# Draw a site boundary

A site boundary defines the project area for a utility-scale design. In Lumen8, you can draw the boundary directly on the map or import it from a supported file. You can also add no-build zones and correct boundary geometry before running the design.

## Before you start

- Open the **UTILITY** workspace.
- Place the site pin with **DROP PIN**, or select an offline known site.
- Confirm that the boundary area is within the accepted site-size range. A site under 1 hectare or over 20,000 hectares is refused. Sites over 2,000 hectares receive a large-site note.
- Use coordinates in longitude and latitude. Check that imported geometry lands in the expected location before running a design.

## Draw the boundary

1. Select **DRAW SITE** on the map toolbar.
2. Click each corner of the site boundary.
3. Double-click or press **Enter** to close the ring.
4. Press **Backspace** to remove the last corner if needed.
5. Press **Escape** to cancel the drawing.
6. Review the area shown under **BOUNDARY**.
7. If the site contains an area that cannot be built on, select **EXCLUSION** and draw the no-build zone inside the boundary.
8. Select the required **No-build zone type**. Available types include wetland, protected, archaeological, easement, watercourse, road, dwelling, powerline, steep, flood and custom. Each type has its own setback.

## Edit the boundary

1. Select **MOVE CORNERS**.
2. Drag a boundary corner to its corrected position.
3. Select **UNDO** to reverse the last change.
4. Select **REDO** to apply the undone change again.
5. If a move would cross the boundary or leave a hole outside it, the edit is refused.

Boundary changes are checked for ring closure, winding order, self-intersection, and holes outside the outer boundary. A draft boundary must contain at least three distinct corners.

## Import a boundary

1. Select **IMPORT** on the map toolbar.
2. Choose a GeoJSON, KML, KMZ, zipped Shapefile or vertex CSV file.
3. Alternatively, drag the file onto the map.
4. Review the imported boundary and its area.
5. Correct the boundary with **MOVE CORNERS** if required.

Every import is validated before it is accepted. Imported boundaries must use polygon geometry and valid coordinate values. Shapefiles must contain supported polygon geometry and should include coordinate-system information.

If a KMZ or zipped Shapefile import reports that JSZip is unavailable, return to the workspace after it has loaded.

## Close and validate the boundary

1. Ensure the outer ring is closed and contains at least three distinct corners.
2. Check that any holes are fully inside the site boundary.
3. Confirm that boundary edges do not cross.
4. Check the boundary area and any no-build zones under **BOUNDARY**.
5. If required, use **CLEAR** to remove the current pin, boundary and results before starting again.
6. Run the design with **RUN DESIGN**. The utility run applies ten stages: Site, Resource, Terrain, Layout, Electrical, Yield, Storage, Cost, Finance and Docs.

A valid boundary does not guarantee that a design will run. The design can still be rejected if required inputs are missing, the site is outside the accepted size range, or the selected tier refuses the available input.

## If something goes wrong

- **A boundary needs at least 3 distinct corners**: add more points before closing it.
- **A hole must lie inside the site boundary**: move the hole or undo the change that moved it outside.
- **That move would make the boundary cross itself**: undo the move or adjust the boundary before running the design.
- **Ring edges self-intersect**: correct the crossed edges before running the design.
- **No Polygon/MultiPolygon geometry found**: choose a file containing supported polygon geometry.
- **This shapefile has no .prj, so it declares no coordinate system.**: confirm the imported coordinates are in the expected longitude and latitude range before using the boundary.
- **Its coordinates are degrees and have been read as-is, but they may sit a few hundred**: check the file's declared datum and coordinate system, then verify the site on the map.

## Related

- [Import a site boundary](../how-to/import-a-site-boundary.md)
- [Add an exclusion zone](../how-to/add-an-exclusion-zone.md)
- [Configure a utility project](../how-to/configure-a-utility-project.md)
- [Design a utility layout](../how-to/design-a-utility-layout.md)
- [Troubleshoot design validation failures](../troubleshooting/troubleshoot-design-validation-failures.md)
