---
title: "Import a site boundary"
description: "Import Polygon or MultiPolygon site boundaries from GeoJSON, KML, KMZ or zipped Shapefile data into the Utility workspace."
product: lumen8
lang: en
section: how-to
slug: import-a-site-boundary
status: review
check_markers: 0
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Import a site boundary

The Utility workspace accepts a boundary file so you do not have to draw the site by hand. Use **IMPORT** in the map toolbar, or drag the file onto the map. The importer supports Polygon and MultiPolygon boundaries from GeoJSON, KML, KMZ and zipped Shapefile files.

## Before you start

- Prepare a **GeoJSON**, **KML**, **KMZ**, zipped **Shapefile** or vertex **CSV** file.
- KMZ and zipped Shapefile imports need the archive library loaded by Lumen8. If it is unavailable, the import returns a structured **JSZip is not loaded** error.
- DXF is not supported by this importer.
- Imported geometry is checked for ring closure, winding order and self-intersection before it is accepted.

## Import a boundary

1. Open the Utility workspace.
2. Select **IMPORT** in the map toolbar.
3. Choose the boundary file, or drag it onto the map.
4. Wait for the import to finish.
5. Review the boundary on the map and check the area in hectares in the **BOUNDARY** section.
6. Confirm that the boundary lands where you expect before you run a design.

## Supported geometry

| Format | Supported content |
|---|---|
| GeoJSON | Polygon or MultiPolygon geometry |
| KML | Polygon or MultiPolygon geometry |
| KMZ | A zipped archive containing a `.kml` entry |
| Shapefile | A zipped archive containing a `.shp` entry with Polygon, PolygonZ or PolygonM geometry |
| CSV | A vertex list imported as a single ring |

Only Polygon and MultiPolygon geometry is adopted. A boundary with fewer than three distinct corners is refused. Ring edges that cross themselves are also refused.

## Geometry checks

The importer checks:

- **Ring closure**: each ring must close.
- **Winding order**: ring winding must be consistent.
- **Self-intersection**: ring edges must not cross.
- **Hole placement**: a hole must lie inside the site boundary.

MultiPolygon boundaries are accepted. Hole punching is only valid for a Polygon AOI, not a MultiPolygon.

## If the import fails

Each import returns either a success result or a structured error containing a code and message. Common messages include:

- **A boundary needs at least 3 distinct corners**
- **Ring contains a non-numeric coordinate**
- **Ring edges self-intersect**
- **A hole must lie inside the site boundary**
- **No Polygon/MultiPolygon geometry found**
- **KML failed to parse as XML**
- **No .kml entry found inside the KMZ archive**
- **No .shp entry found inside the zip archive**
- **Not a valid .shp file (bad file code)**
- **Shapefile is not a Polygon/PolygonZ/PolygonM type**
- **Shapefile contains no polygon geometry**
- **JSZip is not loaded**
- **CSV has no rows**

If a draft ring crosses itself, undo a vertex or finish the ring elsewhere.

### Coordinate and datum notes

Some imports include a note about how coordinates were interpreted:

- If the file declares a datum, its coordinates are read as written. Check that the boundary lands where you expect before running a design.
- If a Shapefile has no `.prj` file, it declares no coordinate system. Coordinates in the longitude and latitude range are read as WGS84 longitude and latitude, but the file does not confirm this. Check the boundary before running a design.

## After the import

- The site area in hectares appears in the **BOUNDARY** section, alongside any no-build zones.
- If you import a boundary after a run has finished, the displayed results still describe the last solved parcel.
- Use **EDIT LAYOUT** to adjust the solved layout. A re-run discards those edits.
- Use **CLEAR** to remove the pin, boundary and results.

## Tips

- Check the boundary position and area before running the design.
- Add no-build zones separately after importing the main boundary.
- Re-run the design after importing or changing the boundary so the results reflect the new site area.

## Related

- [Add an exclusion zone](../how-to/add-an-exclusion-zone.md)
- [Configure a utility project](../how-to/configure-a-utility-project.md)
- [Design a utility layout](../how-to/design-a-utility-layout.md)
- [Troubleshoot design validation failures](../troubleshooting/troubleshoot-design-validation-failures.md)
