---
title: "grid_context: map the power network around a site"
description: "Reference for retrieving power-network context around a Lumen8 site or coordinate as GeoJSON data for mapping and network analysis."
product: lumen8
lang: en
section: api
slug: tool-grid-context
status: needs-review
check_markers: 3
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# grid_context: map the power network around a site
The `grid_context` operation returns power-network information around a site or coordinate. It provides a GeoJSON `FeatureCollection` for map overlays, including the predicted Gridfinder medium-voltage network, OSM substations, plants and high-voltage lines, WRI power plants, and provincial PLN RUPTL plans.

It also returns:

- Distances to the nearest medium-voltage line
- Distance to the nearest substation
- Distance to the nearest high-voltage line
- The province and kabupaten
- Source and licence information for each layer

Gridfinder is a prediction based on night lights. It is not a representation of PLN as-built infrastructure.

## Method and path

**MCP:** `POST https://api.lumen8.ai/mcp`  
**REST path:** `POST /v1/tools/grid_context`

The MCP tool and REST endpoint accept identical arguments.

## Authentication and scope

Include an API key on every request:

```http
Authorization: Bearer l8_live_…
```

You can also use:

```http
X-API-Key: l8_live_…
```

Required scope: `grid:read`.

## Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `site_id` | body | string | Conditional | Existing site identifier. Use this or provide both `lon` and `lat`. |
| `lon` | body | number | Conditional | Longitude. Must be between 94 and 142. |
| `lat` | body | number | Conditional | Latitude. Must be between -12 and 7. |
| `radius_km` | body | number | No | Search radius around the site or point. Minimum 1, maximum 150. Default: 25. |
| `layers` | body | array of strings | No | Grid layers to return. The default returns all available grid layers. [CHECK: exact layer names are not listed in the supplied operation facts.] |
| `include_geometry` | body | boolean | No | Set to `false` to return only distances and counts for a smaller response. |
| `max_features` | body | integer | No | Maximum number of features to return. Minimum 1, maximum 20,000 [CHECK: unsourced figure]. |

At least one location method is required:

- `site_id`
- Both `lon` and `lat`

## Request example

Using a saved site:

```bash
curl -X POST "https://api.lumen8.ai/v1/tools/grid_context" \
  -H "Authorization: Bearer $LUMEN8_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "site_id": "site_123",
    "radius_km": 25,
    "include_geometry": true
  }'
```

Using a coordinate:

```bash
curl -X POST "https://api.lumen8.ai/v1/tools/grid_context" \
  -H "Authorization: Bearer $LUMEN8_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "lon": 116.4,
    "lat": -6.2,
    "radius_km": 25,
    "include_geometry": true
  }'
```

## Response

The response is a GeoJSON `FeatureCollection`. Each feature identifies its layer through `properties.layer`.

The response also includes distances to the nearest medium-voltage line, substation and high-voltage line. It includes the province and kabupaten, plus source and licence information for each layer.

[CHECK: What is the complete response schema, including all top-level field names and feature properties?]

## Errors

- `MISSING_LOCATION`: The request does not provide `site_id`, or it does not provide both `lon` and `lat`.
- Validation errors occur when an input falls outside its schema constraints, including the longitude, latitude, radius or feature-limit ranges.
- Unknown request fields are rejected because the input schema does not allow additional properties.

## Tips

- Set `include_geometry` to `false` when you only need nearby-network distances and counts.
- Use `site_id` when the location already belongs to your site's organisation. The response then includes `site_id`.
- Treat Gridfinder output as predicted network context rather than confirmed PLN infrastructure.

## Related

- [Use the Lumen8 API](../api/use-the-api.md)
- [Handle API errors](../api/handle-api-errors.md)
- [create_site](../api/tool-create-site.md)
- [list_sites](../api/tool-list-sites.md)
- [get_site](../api/tool-get-site.md)
