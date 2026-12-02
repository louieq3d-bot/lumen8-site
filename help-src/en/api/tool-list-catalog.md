---
title: "list_catalog: list modules, inverters and other catalogue data"
description: "Retrieve Lumen8 utility design catalogue data by section or as one assembled object."
product: lumen8
lang: en
section: api
slug: tool-list-catalog
status: needs-review
check_markers: 1
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# list_catalog: list modules, inverters and other catalogue data
This operation returns catalogue data used by the Lumen8 utility design engine. It provides sections for modules, inverters, structures, optimiser axes, objectives, tiers, battery storage strategies, defaults and export formats.

You can request one catalogue section or omit `section` to receive all catalogue sections returned by the service. Use the returned identifiers when calling `run_design` or `optimise_plant`.

## Method and path

**GET** `/v1/catalog`

The same operation is available as the `list_catalog` tool through **POST** `/v1/tools/list_catalog`.

## Authentication and scope

Send a bearer token or API key with every request:

```http
Authorization: Bearer l8_live_…
```

You can also use:

```http
X-API-Key: l8_live_…
```

Required scope: `design:read`

## Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `section` | Query | String | No | Return one catalogue section. Allowed values: `modules`, `inverters`, `structures`, `optimiser_axes`, `objectives`, `tiers`, `bess_strategies`, `defaults`, `export_formats`. |

If `section` is omitted, the operation returns all catalogue sections returned by the service.

## Request example

Retrieve the inverter catalogue:

```bash
curl -H "Authorization: Bearer $LUMEN8_KEY" \
  "https://api.lumen8.ai/v1/catalog?section=inverters"
```

Retrieve the module catalogue through the tool endpoint:

```bash
curl -X POST \
  -H "Authorization: Bearer $LUMEN8_KEY" \
  -H "Content-Type: application/json" \
  -d '{"section":"modules"}' \
  "https://api.lumen8.ai/v1/tools/list_catalog"
```

## Response example

The operation returns an object containing the requested section. If `section` is omitted, it returns the assembled catalogue object.

## Errors

The shared validation rules apply. If `section` is not one of the documented values, the request is rejected as invalid. Unknown fields are not accepted.

Every response includes an `X-Request-Id` header. Errors also include `request_id`.

[CHECK: what HTTP status codes and error body are returned for an invalid `section`?]

## Related

- [run_design](../api/tool-run-design.md)
- [optimise_plant](../api/tool-optimise-plant.md)
- [Use the Lumen8 API](../api/use-the-api.md)
- [Handle API errors](../api/handle-api-errors.md)
