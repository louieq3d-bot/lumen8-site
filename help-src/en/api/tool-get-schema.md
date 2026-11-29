---
title: "Tool: get_schema"
description: "Reference for the get_schema tool, which returns the complete Lumen8 utility design schema or one design sub-object."
product: lumen8
lang: en
section: api
slug: tool-get-schema
status: review
check_markers: 4
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Tool: get_schema

## What it does

`get_schema` returns the JSON schema for the design object accepted by `run_design`, `optimise_plant` and `validate_design`.

You can request the complete schema or one sub-object. This is useful when the tool listing carries only a short form of the design fields.

## Method and path

**REST:** `POST /v1/tools/get_schema`

**MCP:** Exposed through the Lumen8 MCP tool registry; invoke the `get_schema` tool.

## Authentication and scope

Send your API key in the `Authorization` header:

```text
Authorization: Bearer l8_live_…
```

You can also use the `X-API-Key` header.

[CHECK: the required scope for this operation is not stated.]

## Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `part` | body | string | No | One sub-object only, such as `bess` or `finance`. Valid values are the property names in the design schema. Omit it to return the complete schema. |

Unknown fields are rejected.

## Request example

```bash
curl -X POST "https://api.lumen8.ai/v1/tools/get_schema" \
  -H "Authorization: Bearer $LUMEN8_KEY" \
  -H "Content-Type: application/json" \
  -d '{"part":"bess"}'
```

## Response example

When `part` is supplied, the response contains the selected sub-object:

```json
{
  "part": "bess",
  "schema": {
    "type": "object",
    "additionalProperties": false,
    "description": "Battery. power_mw 0 = solar only.",
    "properties": {
      "power_mw": {
        "type": "number",
        "minimum": 0,
        "maximum": 2000,
        "description": "discharge (inverter) power, MW"
      },
      "duration_h": {
        "type": "number",
        "minimum": 0.25,
        "maximum": 12,
        "description": "hours at full discharge power (energy = power × duration)"
      }
    }
  }
}
```

This example shows the response structure. It does not reproduce every field in the `bess` schema. [CHECK: use the live response for the complete selected sub-object.]

When `part` is omitted, the response contains the complete design schema:

```json
{
  "schema": {
    "type": "object",
    "additionalProperties": false,
    "description": "Design choices. Everything is optional — omitted fields take the engine defaults.",
    "properties": {
      "module_id": {
        "type": "string",
        "description": "catalogue module id (list_catalog → modules)"
      },
      "inverter_id": {
        "type": "string",
        "description": "catalogue inverter id (list_catalog → inverters)"
      },
      "structure_id": {
        "type": "string",
        "description": "catalogue structure id"
      },
      "dc_target_mwp": {
        "type": "number",
        "minimum": 0.1,
        "maximum": 5000,
        "description": "cap on installed DC; omit to pack the land"
      }
    }
  }
}
```

The `properties` object above is a representative selection, not the complete design schema. [CHECK: retrieve the complete schema without `part` for every supported field and description.]

## Errors

Errors include a `request_id`.

[CHECK: confirm the exact status and response body for an invalid `part`.]

## Related

- [Tool: run_design](../api/tool-run-design.md)
- [Tool: optimise_plant](../api/tool-optimise-plant.md)
- [Tool: validate_design](../api/tool-validate-design.md)
- [Use the Lumen8 API](../api/use-the-api.md)
