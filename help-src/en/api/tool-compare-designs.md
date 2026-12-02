---
title: "compare_designs: compare KPIs of stored solar designs"
description: "Compare headline KPIs for stored utility-scale designs in one table."
product: lumen8
lang: en
section: api
slug: tool-compare-designs
status: needs-review
check_markers: 0
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# compare_designs: compare KPIs of stored solar designs
The `compare_designs` operation returns headline KPIs for stored utility-scale designs in one table. It compares specific yield, PR, CAPEX per Wp, project IRR, NPV, minimum DSCR, BESS discharge, structure, GCR and DC/AC in one table.

## Method and path

**Tool name:** `compare_designs`

**REST method and path:** `POST /v1/compare`

**MCP path:** `POST /mcp`

**Tool path:** `POST /v1/tools/compare_designs` (generic tool route; the dedicated endpoint is `POST /v1/compare`)

## Authentication and scope

Send your API key on every call:

```http
Authorization: Bearer l8_live_…
```

You can also use:

```http
X-API-Key: l8_live_…
```

## Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `design_ids` | Body | Array of strings | Yes | Identifiers for the designs to compare. |

## Request example

```bash
curl -X POST "https://api.lumen8.ai/v1/compare" \
  -H "Authorization: Bearer $LUMEN8_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "design_ids": [
      "des_example_one",
      "des_example_two"
    ]
  }'
```

## Response example

The response contains a `designs` array. Each row includes the design headline fields and available KPI values:

```json
{
  "designs": [
    {
      "specific_yield": 1420.5,
      "pr": 0.81,
      "capex_per_wp": 0.62,
      "project_irr": 0.12,
      "npv": 850000,
      "dscr_min": 1.45,
      "bess_discharge_mwh": 0,
      "structure": "sat-1p-standard",
      "gcr": 0.4,
      "dc_ac": 1.3
    },
    {
      "specific_yield": 1495.2,
      "pr": 0.83,
      "capex_per_wp": 0.65,
      "project_irr": 0.14,
      "npv": 1020000,
      "dscr_min": 1.52,
      "bess_discharge_mwh": 1200,
      "structure": "sat-1p-standard",
      "gcr": 0.45,
      "dc_ac": 1.35
    }
  ]
}
```

A missing NPV amount is returned as `null`. A missing BESS annual discharge is also returned as `null`.

## Errors

- An invalid request returns HTTP 400 and is not queued.
- Errors include a `request_id`.

## Related

- [compare_designs](../api/tool-compare-designs.md)
- [Tool: list designs](../api/tool-list-designs.md)
- [Tool: get design](../api/tool-get-design.md)
- [Use the Lumen8 API](../api/use-the-api.md)
- [Handle API errors](../api/handle-api-errors.md)
