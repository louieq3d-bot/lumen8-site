---
title: "validate_design: validate design inputs before a run"
description: ""
product: lumen8
lang: en
section: api
slug: tool-validate-design
status: review
check_markers: 0
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# validate_design: validate design inputs before a run
DESCRIPTION: Check a design request without running it — resolves every input, notes, expected run time and engine version in under a second.

## What it does

`validate_design` performs a dry run of `run_design` (or of `optimise_plant` when you pass `axes`). Every check the job would make is performed now, so you find out whether a request would be accepted before you queue it. The call returns the fully resolved inputs the engine would use with defaults filled in, any notes, the expected run time and the engine version. If the request would fail, the call returns the error the job would have failed with. The operation is not billable.

## Method and path

- Tool: `POST /v1/tools/validate_design`
- REST resource route: `POST /v1/sites/{site_id}/validate`

Both accept identical arguments. The same tool is exposed over MCP at `https://api.lumen8.ai/mcp`.

## Authentication and scope

- Auth: `Authorization: Bearer l8_live_…` on every call, or the `X-API-Key` header.
- Scope: `design:read`.

## Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `site_id` | body | string | Yes | The site the design is for. The site must belong to your organisation. |
| `design` | body | object | No | Design choices. Every field is optional; omitted fields take the engine defaults. |
| `tier` | body | string | No | Fidelity tier for the check. Defaults to `interactive`. |
| `axes` | body | array of objects | No | Up to 6 items. When present, the check runs against an `optimise_plant` search and `design` becomes its `base_design`. |

Unknown fields are rejected.

## Request example

```bash
K="Authorization: Bearer $L8_LIVE_KEY"
curl -H "$K" -H "Content-Type: application/json" -X POST \
  https://api.lumen8.ai/v1/tools/validate_design \
  -d '{
    "site_id": "site_abc123",
    "design": {
      "export_limit_mw": 20,
      "bess": { "power_mw": 10, "duration_h": 4 },
      "finance": { "tariff_per_kwh": 0.0695 }
    },
    "tier": "standard"
  }'
```

The same request on the resource route:

```bash
curl -H "$K" -H "Content-Type: application/json" -X POST \
  https://api.lumen8.ai/v1/sites/site_abc123/validate \
  -d '{ "design": { "dc_target_mwp": 50 }, "tier": "interactive" }'
```

## Response example

Built from the response schema only.

```json
{
  "valid": true,
  "kind": "run_design",
  "applied": {
    "tier": "standard",
    "design": { "export_limit_mw": 20, "bess": { "power_mw": 10, "duration_h": 4 } }
  },
  "notes": [],
  "expected_run_s": 18,
  "engine_version": "4.20.58"
}
```

A request the engine would refuse returns the same envelope with `valid` set to `false` and an `error` object:

```json
{
  "valid": false,
  "kind": "run_design",
  "error": {
    "code": "INVALID_DESIGN",
    "message": "..."
  },
  "engine_version": "4.20.58"
}
```

## Errors

| Code | Meaning |
|---|---|
| `INVALID_DESIGN` | The design failed a check the engine would apply. The message states which check failed. |
| `ENGINE_ERROR` | The engine could not check the design. HTTP 500. |
| `QUEUE_FULL` | HTTP 429 with `Retry-After`. Applies to queued work, not to this check. |

## Tips

- Run `validate_design` first on a new site or a changed design. It is faster than a full run and shows the resolved inputs, so you can see which defaults were applied.
- Add `axes` to check an optimiser search instead of a single run. The response then reports `kind` as `optimise_plant`.
- The site currency, area and administrative province come from the site record and are applied during the check, so the same design can resolve differently on two sites.

## Related

- [run_design](../api/tool-run-design.md)
- [optimise_plant](../api/tool-optimise-plant.md)
- [Use the Lumen8 API](../api/use-the-api.md)
- [Handle API errors](../api/handle-api-errors.md)
- [Troubleshoot design validation failures](../troubleshooting/troubleshoot-design-validation-failures.md)
