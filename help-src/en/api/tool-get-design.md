---
title: "get_design: read a finished solar design and its inputs"
description: "Reference for reading a finished utility design, its applied inputs, or raw stage output through the Lumen8 API."
product: lumen8
lang: en
section: api
slug: tool-get-design
status: needs-review
check_markers: 3
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# get_design: read a finished solar design and its inputs
`get_design` reads a finished design. It returns the KPI sheet by default, the inputs that were applied, or the raw engine output of a single stage.

## What it does

Use this operation after a design run has finished. The tool resolves the design against your key's organisation, so a design owned by another organisation is not visible.

The response carries a header block with the design's identity, the stages that failed, any notes, and the engine version when one was recorded. The remaining fields depend on the `section` you request.

## Method and path

- Tool: `POST /v1/tools/get_design`
- REST resource route: `GET /v1/designs/{design_id}`
- MCP endpoint: `POST https://api.lumen8.ai/mcp`

The MCP and tool endpoints accept the same arguments.

## Authentication and scope

- Required scope: `design:read`
- Authentication: Send `Authorization: Bearer l8_live_…` or the `X-API-Key` header.

## Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `design_id` | body, path | string | yes | Identifies the design to read. The REST route expects it in the path. |
| `section` | body, query | string | no | `summary` returns the KPI sheet by default. `inputs` returns what was applied. `stage` returns one stage's raw engine output. |
| `stage` | body, query | string | No | Identifies the stage to return. Required when `section` is `stage`. Allowed values: `site`, `resource`, `terrain`, `layout`, `electrical`, `yield`, `storage`, `cost`, `finance`, `docs`. |
| `max_bytes` | body | integer | no | Truncates a stage dump beyond this size. Minimum 1000 [CHECK: unsourced figure], maximum 5000000 [CHECK: unsourced figure]. Default 200000 [CHECK: unsourced figure]. |

## Request example

Read the default summary through the REST resource route:

```bash
curl -H "Authorization: Bearer $LUMEN8_KEY" \
  "https://api.lumen8.ai/v1/designs/des_…"
```

Read the raw finance stage through the tool endpoint:

```bash
curl -H "Authorization: Bearer $LUMEN8_KEY" \
  -H "Content-Type: application/json" \
  -X POST https://api.lumen8.ai/v1/tools/get_design \
  -d '{"design_id":"des_…","section":"stage","stage":"finance","max_bytes":50000}'
```

## Response example

The default `summary` section returns the header block, KPI sheet, and optimisation result when one is present:

```json
{
  "design_id": "des_…",
  "failed_stages": [],
  "notes": null,
  "engine": {
    "release": "…",
    "commit": "…"
  },
  "summary": {
    "…": "KPI sheet"
  },
  "optimisation": null
}
```

The `engine` value can be `null` when no engine version was recorded.

The `inputs` section returns the original request and the inputs applied by the engine:

```json
{
  "design_id": "des_…",
  "failed_stages": [],
  "notes": null,
  "engine": {
    "release": "…",
    "commit": "…"
  },
  "request": {
    "…": "design request as sent"
  },
  "applied": {
    "…": "inputs used by the engine"
  }
}
```

The `stage` section returns the requested stage, the size of its serialised output, whether it was truncated, and its data:

```json
{
  "design_id": "des_…",
  "failed_stages": [],
  "notes": null,
  "engine": {
    "release": "…",
    "commit": "…"
  },
  "stage": "finance",
  "bytes": 4210,
  "truncated": false,
  "data": {
    "…": "raw engine output for this stage"
  }
}
```

When the serialised stage dump is longer than `max_bytes`, `truncated` is `true` and `data` is a string containing the first `max_bytes` units of the serialised output instead of the parsed object. Large arrays within a stage are replaced with a marker that directs you to `export_design` for files.

## Errors

- `MISSING_STAGE` — `section` is `stage`, but no `stage` was supplied. Provide one of the allowed stage names.
- `TOOL_NOT_FOUND` — The requested tool is not registered.
- `UNKNOWN_DESIGN` — No design with the supplied ID exists for your key.
- `FORBIDDEN` — The design belongs to another organisation.

API error responses carry a `request_id`.

## Tips

- Use the default `summary` when you only need the headline results.
- Use `inputs` when you need to check which inputs the engine applied.
- Request a stage only when you need its raw engine output.
- The `layout` and `electrical` stage dumps can be several megabytes. Use `export_design` for files and `max_bytes` when you only need to inspect part of a stage.
- Use `changelog` to check changes to the engine version recorded for a design.

## Related

- [list_designs](../api/tool-list-designs.md)
- [export_design](../api/tool-export-design.md)
- [compare_designs](../api/tool-compare-designs.md)
- [Use the Lumen8 API](../api/use-the-api.md)
- [Handle API errors](../api/handle-api-errors.md)
