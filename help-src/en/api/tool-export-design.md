---
title: "export_design: export drawings, 3D models and data files"
description: "Export drawings, 3D models and data files from a finished utility-scale design through the Lumen8 API."
product: lumen8
lang: en
section: api
slug: tool-export-design
status: review
check_markers: 0
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# export_design: export drawings, 3D models and data files
Use `export_design` to download files from a finished design. It returns engineering drawings, layout data, a 3D scene, bills of quantities, cash-flow data and reports.

## Method and path

**MCP tool:** `export_design`

**REST:** `POST /v1/tools/export_design`

The MCP and REST interfaces accept identical arguments.

## Authentication and scope

Send one of these headers on every call:

```http
Authorization: Bearer l8_live_…
```

or:

```http
X-API-Key: l8_live_…
```

Required scope: `design:read`

## Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `design_id` | body | string | Yes | Identifier of the finished design. The design must belong to the authenticated organisation. |
| `format` | body | string | Yes | Export format. The accepted values are listed by `list_catalog`. |
| `inline` | body | boolean | No | Set to `true` to request the file content in the response when the file is under 1 MB. Binary container files are not returned inline. |

Unknown fields are rejected.

### Available formats

- `layout_geojson`
- `layout_kmz` — Google Earth
- `layout_svg` — a map for a chat reply
- `layout_shp` — zipped shapefiles, WGS84
- `dxf`
- `sld_svg`
- `pvsyst_dae` — 3D scene
- `pvsyst_met`
- `sam_json`
- `sam_case_json`
- `landxml`
- `boq_csv`
- `boq_xlsx`
- `cashflow_xlsx` — with live formulas
- `cashflow_csv`
- `hourly_csv` — 8,760 hourly values covering weather, plane-of-array irradiance, cell temperature, DC and AC power, clipping, battery flows and state of charge, export at the connection point, firm shortfall, price and revenue
- `report_html` and `report_html_id` — design report in English or Indonesian, printable to PDF
- `summary_json`

## Request example

```bash
curl -X POST "https://api.lumen8.ai/v1/tools/export_design" \
  -H "Authorization: Bearer $LUMEN8_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "design_id": "des_123",
    "format": "layout_geojson",
    "inline": false
  }'
```

For an inline request:

```bash
curl -X POST "https://api.lumen8.ai/v1/tools/export_design" \
  -H "Authorization: Bearer $LUMEN8_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "design_id": "des_123",
    "format": "report_html",
    "inline": true
  }'
```

## Response example

```json
{
  "design_id": "des_123",
  "format": "layout_geojson",
  "download_url": "https://api.lumen8.ai/v1/designs/des_123/export/layout_geojson?exp=1764326400&sig=example",
  "expires_at": "2026-11-27T16:00:00.000Z",
  "description": "Plant layout as GeoJSON"
}
```

With `inline: true`, the response can also include:

```json
{
  "filename": "layout_geojson",
  "mime": "application/geo+json",
  "bytes": 24576,
  "content": "{\"type\":\"FeatureCollection\",\"features\":[]}"
}
```

`notes` may also be included when the export carries notes.

## Download behaviour

The `download_url` is valid for 1 hour. It does not need an authorisation header.

When `inline` is `true`:

- Files under 1 MB may include their content in the response.
- Files over 1 MB return `inline_skipped` with `file is over 1 MB — use download_url`.
- Binary files in a ZIP container return `inline_skipped` with `binary file (zip container) — use download_url`.

## Errors

The operation returns an error if:

- The request is not authenticated.
- The key does not hold the `design:read` scope.
- `design_id` or `format` is missing.
- `format` is not supported.
- The design does not exist or does not belong to the authenticated organisation.
- The request contains unknown fields.
- Inline content cannot be produced. Use `download_url` in that case.

## Related

- [get_design](../api/tool-get-design.md)
- [list_catalog](../api/tool-list-catalog.md)
- [list_designs](../api/tool-list-designs.md)
- [Use the Lumen8 API](../api/use-the-api.md)
- [Handle API errors](../api/handle-api-errors.md)
