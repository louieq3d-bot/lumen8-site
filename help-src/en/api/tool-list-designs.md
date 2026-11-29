---
title: "Tool: list_designs"
description: "Reference page for listing your organisation’s designs, with headline design, plant, energy and finance metrics."
product: lumen8
lang: en
section: api
slug: tool-list-designs
status: needs-review
check_markers: 3
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Tool: list_designs

`list_designs` returns a summary for each design your organisation has run, newest first. Each entry carries the design identifier, its site, tier, creation time, run outcome and headline plant, energy and finance figures.

Use the returned `design_id` with `get_design`, `compare_designs` or `export_design`. Designs belong to the organisation associated with your API key, so you only see designs created by your organisation.

## Method and path

- **MCP:** `list_designs`
- **REST:** `GET /v1/designs`
- **Tool endpoint:** `POST /v1/tools/list_designs`

## Authentication and scope

Send `Authorization: Bearer l8_live_…` on every call, or use the `X-API-Key` header.

Required scope: `design:read`.

Sites, designs and jobs belong to the organisation associated with the key. Keys in the same organisation share work. Other organisations cannot see that work.

## Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `site_id` | query | string | No | Return only designs for this site. Omit it to list designs for every site. |
| `limit` | query | integer | No | Maximum number of designs to return. Minimum 1, maximum 200. Defaults to 50. |

Unknown fields are rejected.

## Request example

```bash
K="Authorization: Bearer $LUMEN8_KEY"

# Every design for the organisation
curl -H "$K" "https://api.lumen8.ai/v1/designs"

# The most recent 10 designs for one site
curl -H "$K" "https://api.lumen8.ai/v1/designs?site_id=site_abc123&limit=10"
```

## Response example

```json
{
  "designs": [
    {
      "design_id": "des_9f21c4",
      "site_id": "site_abc123",
      "name": "Lombok West",
      "tier": "standard",
      "created_at": "2026-11-27T09:14:22.000Z",
      "ok": true,
      "outcome": "succeeded",
      "engine_version": null,
      "dc_mwp": 20.4,
      "ac_mw": 16,
      "bess_mw": 0,
      "bess_mwh": 0,
      "p50_pv_mwh_yr": 31280.5,
      "delivered_mwh_yr": 30410.2,
      "lcoe": 0.0694,
      "equity_irr": 0.118,
      "capex": 12400000
    }
  ]
}
```

### Response fields

- `design_id` — design identifier.
- `site_id` — identifier of the site associated with the design.
- `name` — design name.
- `tier` — tier recorded for the design.
- `created_at` — time when the design was created.
- `ok` — whether the design records a successful run.
- `outcome` — run outcome recorded for the design. It reads `succeeded` when `ok` is true and `failed` when `ok` is false, unless the design recorded another outcome.
- `engine_version` — engine release recorded for the design, or `null` if no release was recorded.
- `dc_mwp` — installed DC capacity in MWp.
- `ac_mw` — AC capacity in MW.
- `bess_mw` — battery power in MW. Reads 0 when no value is recorded.
- `bess_mwh` — battery energy in MWh. Reads 0 when no value is recorded.
- `p50_pv_mwh_yr` — median annual PV yield in MWh.
- `delivered_mwh_yr` — annual energy delivered in MWh, or `null` if no value is recorded.
- `lcoe` — levelised cost of energy in the site currency per kWh, or `null` if no value is recorded.
- `equity_irr` — equity internal rate of return, or `null` if no value is recorded.
- `capex` — total capital cost, or `null` if no value is recorded.

## Errors

- **HTTP 400** — a parameter is outside its allowed range, including a `limit` below 1 or above 200, or the request contains an unknown field.
- **HTTP 401 [CHECK: unsourced figure]** — the API key is missing or is not recognised.
- **HTTP 403 [CHECK: unsourced figure]** — the key does not have the `design:read` scope.
- **HTTP 429** — the request exceeds the per-key rate limit. The job queue can also return `QUEUE_FULL` with a `Retry-After` header when its capacity is reached.
- Every error response includes a `request_id`.

## Tips

- Use `site_id` when you need designs for one site only.
- The results are a summary. Use `get_design` for the full KPI sheet and raw stage output.
- `engine_version` names the engine release recorded for the design. Pass `engine_version` to `rerun_design` to run on a release the server still keeps.
- Interpret `outcome` carefully. The API describes `succeeded`, `partial`, `failed` and `cancelled` as job statuses, and every one of them is a finished job. [CHECK: this reference does not state which outcomes can appear in a listed design, or how to judge whether a listed design can be relied on.]

## Related

- [Tool: get_design](../api/tool-get-design.md) — Retrieve the KPI sheet and raw stage output for one design.
- [Tool: compare_designs](../api/tool-compare-designs.md) — Compare designs side by side.
- [Tool: list_sites](../api/tool-list-sites.md) — List sites registered by your organisation.
- [Use the Lumen8 API](../api/use-the-api.md) — Learn about authentication, endpoints and calling conventions.
- [Handle API errors](../api/handle-api-errors.md) — Review error codes and recovery guidance.
