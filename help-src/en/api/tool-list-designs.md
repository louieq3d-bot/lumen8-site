---
title: "list_designs: list your designs with headline metrics"
description: "Lists designs for your organisation with design, run and headline metric summaries."
product: lumen8
lang: en
section: api
slug: tool-list-designs
status: needs-review
check_markers: 0
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# list_designs: list your designs with headline metrics
`list_designs` returns a summary for each design your organisation has run, newest first. Each entry carries the design identifier, its site, tier, creation time, run outcome and headline plant, energy and finance figures.

Use the returned `design_id` with `get_design`, `compare_designs` or `export_design`. Designs belong to the organisation associated with your API key, so you only see designs created by your organisation.

## Method and path

- **MCP:** `list_designs`
- **REST:** `GET /v1/designs`
- **Tool endpoint:** `POST /v1/tools/list_designs`

## Authentication and scope

Send `Authorization: Bearer l8_live_…` on every call, or use the `X-API-Key` header.

## Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `site_id` | query | string | No | Return only designs for this site. Omit it to list designs for every site. |
| `limit` | query | integer | No | Maximum number of designs to return. |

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

## Errors

- **HTTP 400** — the request contains invalid arguments.
- **HTTP 401** — the API key is missing or invalid (`UNAUTHORIZED`).
- **HTTP 429** — the request exceeds the rate limit. The response includes `Retry-After`.
- Every error response includes a `request_id`.

## Tips

- Use `site_id` when you need designs for one site only.
- The results are a summary. Use `get_design` for the full KPI sheet and raw stage output.

## Related

- [get_design](../api/tool-get-design.md) — Retrieve the KPI sheet and raw stage output for one design.
- [compare_designs](../api/tool-compare-designs.md) — Compare designs side by side.
- [list_sites](../api/tool-list-sites.md) — List sites registered by your organisation.
- [Use the Lumen8 API](../api/use-the-api.md) — Learn about authentication, endpoints and calling conventions.
- [Handle API errors](../api/handle-api-errors.md) — Review error codes and recovery guidance.
