---
title: "Add an exclusion zone"
description: "Learn how to draw, classify and validate a typed no-build zone within a utility site in Lumen8."
product: lumen8
lang: en
section: how-to
slug: add-an-exclusion-zone
status: review
check_markers: 5
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Add an exclusion zone

An exclusion zone marks an area inside a utility site as unavailable for the design. You select a no-build zone type, draw the zone within the site boundary and check its geometry before applying it. The zone is checked against the site boundary before it can be applied.

## Before you start

1. [CHECK: is “Open the Utility workspace” the exact customer-facing instruction?]
2. Place a site pin or select an existing site.
3. Draw or import the site boundary. [CHECK: whether an existing boundary is required before the exclusion tool becomes available]
4. In **BOUNDARY**, check the **No-build zone type**. You can use wetland, protected, archaeological, easement, watercourse, road, dwelling, powerline, steep, flood or custom.

## Draw a typed exclusion zone

1. Select **DRAW NO-BUILD**.
2. Select points inside the site boundary to outline the exclusion zone.
3. Complete the ring. [CHECK: the exact command for completing a typed exclusion zone]
4. Review the zone type and its setback in **BOUNDARY**.

The no-build type defines the required setback. For example, the wetland setback is 30 m and the dwelling setback is 50 m.

## Validate the geometry

Lumen8 checks the exclusion zone against the site boundary. If a move would place a hole outside the boundary or make the boundary cross itself, the move is rejected with a message such as:

- **That move would leave a hole outside the site boundary**
- **That move would make the boundary cross itself**

You can correct the geometry with **MOVE CORNERS**, **UNDO** and **REDO**.

Hole punching is only available for a **Polygon** AOI. It is not valid for a **MultiPolygon** AOI.

## Review the design state

1. Check the exclusion zone under **BOUNDARY**.
2. Confirm that the zone type, setback and area are shown correctly. [CHECK: whether the exclusion-zone area is displayed in the interface]
3. Select **RUN DESIGN**.

If you edit the boundary or exclusion zone after a run, the displayed design results remain provisional until the design is run again. [CHECK: the exact stale or provisional status shown for an edited exclusion zone]

## If something goes wrong

- **A boundary needs at least 3 distinct corners**: add another distinct point before completing the boundary.
- **A hole must lie inside the site boundary**: move the hole or change the affected corners.
- **Draft ring edges cross — undo a vertex or finish elsewhere**: use **UNDO** and redraw the affected ring.
- **Hole punching is only valid on a Polygon AOI (not MultiPolygon)**: remove the existing holes or use a Polygon boundary.
- **Ring contains a non-numeric coordinate**: correct the imported or drawn coordinate.
- **Ring needs at least 3 distinct positions**: add more points to the ring.

## Related

- [Import a site boundary](../how-to/import-a-site-boundary.md)
- [Configure a utility project](../how-to/configure-a-utility-project.md)
- [Design a utility layout](../how-to/design-a-utility-layout.md)
- [Troubleshoot design validation failures](../troubleshooting/troubleshoot-design-validation-failures.md)
