---
title: "create_site: create a solar site from a boundary file"
description: "Create an Indonesian solar and battery site from a KMZ, KML or GeoJSON land boundary."
product: lumen8
lang: en
section: api
slug: tool-create-site
status: review
check_markers: 0
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# create_site: create a solar site from a boundary file
Creates a site from a land boundary for a solar project with optional battery storage. The operation returns a `site_id`, site area, administrative location, boundary details and the nearest grid context.

The site centre must be inside Indonesia. The boundary area must be between 0.5 and 5,000 hectares.

## Method and path

**Method:** `POST`

**Path:** `/v1/sites`

The same operation is also available as an MCP tool named `create_site`.

## Authentication and scope

Send a bearer token or API key with every request:

```http
Authorization: Bearer l8_live_…
```

You can also use:

```http
X-API-Key: l8_live_…
```

Required scope: `design:write`

## Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | Body | String | No | Site name. Maximum 120 characters. If omitted, the engine uses a boundary feature name or generates one. |
| `kmz_base64` | Body | String | No | The `.kmz` file encoded as base64. |
| `kml` | Body | String | No | KML text. |
| `geojson` | Body | Object or string | No | GeoJSON boundary data. |
| `merge_polygons` | Body | Boolean | No | Set to `true` to design across every polygon in the file instead of only the largest polygon. |
| `feature_index` | Body | Integer | No | Zero-based index of the placemark to use as the boundary. Minimum: `0`. |
| `currency` | Body | String | No | Project currency: `USD` or `IDR`. The default is `USD`. |

Provide one boundary format: `kmz_base64`, `kml` or `geojson`.

## Request example

```bash
curl -X POST "https://api.lumen8.ai/v1/sites" \
  -H "Authorization: Bearer $LUMEN8_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Solar project",
    "geojson": {
      "type": "FeatureCollection",
      "features": [
        {
          "type": "Feature",
          "properties": {
            "name": "Solar project"
          },
          "geometry": {
            "type": "Polygon",
            "coordinates": [
              [
                [109.0, -6.0],
                [109.1, -6.0],
                [109.1, -6.1],
                [109.0, -6.1],
                [109.0, -6.0]
              ]
            ]
          }
        }
      ]
    },
    "currency": "USD"
  }'
```

## Response example

```json
{
  "site_id": "site_abc123",
  "name": "Solar project",
  "area_ha": 123.45,
  "center": [
    109.05,
    -6.05
  ],
  "bbox": [
    109.0,
    -6.1,
    109.1,
    -6.0
  ],
  "admin": {
    "country": "ID",
    "province": "32",
    "kabupaten": "Jawa Barat"
  },
  "currency": "USD",
  "jurisdiction": "ID-PLN",
  "boundary_choice": "largest",
  "polygons_in_file": 1,
  "other_features": 0,
  "created_at": "2026-11-27T10:00:00.000Z",
  "grid_nearest": {
    "substation": {},
    "gridfinder_mv_line": {}
  },
  "next": "grid_context, run_design or optimise_plant"
}
```

The response includes `boundary_fixes` when the engine corrects issues in the supplied boundary. If the same boundary is submitted again for the same organisation and currency, the response includes `deduplicated: true` and returns the existing site.

## Boundary selection

By default, the operation uses the largest polygon. Use `merge_polygons` to design across every polygon. Alternatively, use `feature_index` to select a specific placemark.

Features other than the selected boundary are retained as possible design exclusions. This includes lines, points and unselected polygons whose names or folder names identify features such as rivers, roads, graves or setbacks.

## Errors

| Code | Meaning |
|---|---|
| `BAD_BOUNDARY` | The boundary input is malformed or cannot be used to select a boundary. |
| `AREA_OUT_OF_RANGE` | The selected boundary is outside the accepted area range of 0.5–5,000 hectares. |
| `OUT_OF_MARKET` | The site centre is outside Indonesia. |

## Related

- [Use the Lumen8 API](../api/use-the-api.md)
- [Import a site boundary](../how-to/import-a-site-boundary.md)
- [grid_context](../api/tool-grid-context.md)
- [run_design](../api/tool-run-design.md)
- [optimise_plant](../api/tool-optimise-plant.md)
