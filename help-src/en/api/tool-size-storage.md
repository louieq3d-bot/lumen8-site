---
title: "Tool: size_storage"
description: ""
product: lumen8
lang: en
section: api
slug: tool-size-storage
status: review
check_markers: 1
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Tool: size_storage

DESCRIPTION: Find the smallest battery that meets a firm block at a target availability, using a finished design's own hourly PV yield.

## What it does

`size_storage` works on a design that has already finished its run. It takes the design's own hourly PV output and, for each PV oversize factor you list, finds the smallest battery — expressed as MWh at the given power — that meets a firm block at the availability you ask for. It adds indicative CAPEX drawn from the design's cost lines and returns the cheapest point.

The call returns in seconds. It is not a job and it is not billable. The result is a sizing proposal only: confirm the point you choose by running the design again with `run_design`.

## Method and path

The tool is exposed through the shared tool registry. Both surfaces take identical arguments.

- **MCP**: `POST https://api.lumen8.ai/mcp`
- **REST**: `POST https://api.lumen8.ai/v1/tools/size_storage`

`GET https://api.lumen8.ai/v1/tools` lists every tool with its JSON schema. `GET https://api.lumen8.ai/v1/openapi.json` returns the full specification.

## Authentication and scope

Every call carries your key:

```
Authorization: Bearer l8_live_…
```

The `X-API-Key` header is accepted as an alternative.

The scope for this tool is `design:read`. It reads a design that belongs to your organisation's key.

## Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `design_id` | body | string | yes | The finished design to size against. Its own hourly PV and cost lines are used. |
| `firm` | body | object | yes | Firm-delivery commitment: the MW the plant must put on the grid, and the window it must do it in. See the fields below. |
| `target_availability` | body | number | yes | Availability to hit, between 0.5 and 1. For example 0.95. |
| `power_mw` | body | number | no | Battery power. Default is 1.1 × the firm MW, so the battery's own auxiliaries come off its output. Minimum 0.1. |
| `pv_scales` | body | array of numbers | no | PV oversize factors to test. Defaults to 1, 1.25, 1.5 and 2. Between 1 and 6 items, each between 0.5 and 4. |
| `max_mwh` | body | number | no | Largest battery to consider. Minimum 1. Default is 24 hours at the given power. |
| `export_limit_mw` | body | number | no | Grid export limit in MW. Minimum 0.1. |
| `round_trip_eff_pct` | body | number | no | AC-to-AC round trip efficiency at the battery MV terminals. Between 50 and 100. |

### `firm` fields

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `mw` | body | number | yes | Committed MW at the grid connection. Minimum 0.1. |
| `start_h` | body | integer | no | Window start, local clock hour. Between 0 and 23. |
| `end_h` | body | integer | no | Window end, exclusive. Between 1 and 24. |
| `hours` | body | string | no | Alternative to `start_h` and `end_h`: inclusive hour-start ranges, for example `"18-21"` or `"5-7, 18-21"`. |
| `foresight` | body | string | no | `persistence` (default) or `perfect`. What the dispatcher knows of future PV. |
| `soc_reserve_pct` | body | number | no | Share of the usable window the battery keeps topped up from surplus PV. Between 0 and 100. |
| `horizon_h` | body | number | no | Look-ahead of the charging plan in hours. Between 1 and 168. |
| `capacity_payment_per_kw_month` | body | number | no | Payment for the firm MW, site currency per kW per month. |
| `capacity_payment_availability_based` | body | boolean | no | Whether the capacity payment scales with availability. |
| `penalty_per_kwh` | body | number | no | Penalty per kWh of shortfall in the window. |

Unknown fields are rejected.

## Request example

```bash
curl -X POST https://api.lumen8.ai/v1/tools/size_storage \
  -H "Authorization: Bearer $LUMEN8_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "design_id": "des_…",
    "firm": { "mw": 10, "start_h": 18, "end_h": 22 },
    "target_availability": 0.95,
    "pv_scales": [1, 1.25, 1.5, 2],
    "export_limit_mw": 20
  }'
```

## Response example

The response is built from the tool's own fields. The exact row keys the engine returns are not published in the schema, so treat the shape below as illustrative and check the live response.

```json
{
  "design_id": "des_…",
  "points": [
    {
      "pv_scale": 1,
      "battery_mwh": 12.5,
      "power_mw": 11,
      "availability": 0.96,
      "indicative_capex": 0,
      "capex_per_mwh": 0
    }
  ],
  "cheapest": {
    "pv_scale": 1,
    "battery_mwh": 12.5,
    "power_mw": 11
  }
}
```

## Errors

- **400 `INVALID_DESIGN`** — the design could not be sized against. The engine's own code and message are returned.
- **400** on schema failure: a missing required field, an unknown field, or a value outside the stated minimum and maximum.
- **404** if the `design_id` is not found in your organisation.
- **409** if `engine_version` names a release the server is not running. [CHECK: whether `engine_version` is accepted by this tool's request schema.]

A design that has not finished its run cannot be sized against. Run it first with `run_design` and confirm the job has finished.

## Related

- [Tool: run_design](../api/tool-run-design.md)
- [Tool: get_design](../api/tool-get-design.md)
- [Tool: validate_design](../api/tool-validate-design.md)
- [Use the Lumen8 API](../api/use-the-api.md)
- [Handle API errors](../api/handle-api-errors.md)
