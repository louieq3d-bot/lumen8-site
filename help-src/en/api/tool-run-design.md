---
title: "Tool: run_design"
description: "Run a complete utility-scale PV and battery design for an existing site through an asynchronous Lumen8 API job."
product: lumen8
lang: en
section: api
slug: tool-run-design
status: review
check_markers: 2
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Tool: run_design

The `run_design` operation runs the complete utility-scale design workflow for one site. It covers site resolution, weather, terrain, layout, electrical design, energy yield, storage, cost, finance and drawings.

The operation is asynchronous. It returns a job immediately, or waits for the job inline when you set `wait_s`. An interactive-tier run typically takes about 15–40 seconds.

## Method and path

**MCP**

`POST https://api.lumen8.ai/mcp`

**REST**

`POST /v1/tools/run_design`

The REST resource route uses a site identifier beginning with `site_` followed by one or more letters or numbers:

`POST /v1/sites/site_[A-Za-z0-9]+/designs`

## Authentication and scope

Authenticate every call with one of these headers:

```http
Authorization: Bearer l8_live_…
```

or:

```http
X-API-Key: l8_live_…
```

The required scope is `design:write`.

This operation is billable.

## Parameters

| Name | In | Type | Required | Description |
|---|---|---:|---:|---|
| `site_id` | body | string | Yes | Identifier of an existing site. |
| `design` | body | object | No | Design choices. Omitted fields use engine defaults. |
| `tier` | body | string | No | Fidelity tier for the run. |
| `name` | body | string | No | Name for the design, up to 120 characters. |
| `wait_s` | body | number | No | Seconds to wait inline for the job. The maximum is 55. |
| `engine_version` | body | string | No | Engine release to use. The request fails with `ENGINE_VERSION_UNAVAILABLE` if that release is not available. |
| `callback_url` | body | string | No | Public HTTPS endpoint that receives the finished job. |
| `webhook_url` | body | string | No | Alias accepted for `callback_url`. |
| `idempotency_key` | body | string | No | Idempotency key accepted in the body. You can also use the `Idempotency-Key` header. |

### Design object

The `design` object accepts these fields:

| Name | Type | Required | Description |
|---|---|---:|---|
| `module_id` | string | No | Catalogue module identifier. |
| `inverter_id` | string | No | Catalogue inverter identifier. |
| `structure_id` | string | No | Catalogue structure identifier. |
| `module` | object | No | Custom module datasheet. |
| `inverter` | object | No | Custom inverter datasheet. |
| `structure` | object | No | Custom mounting structure. |
| `dc_target_mwp` | number | No | Cap on installed DC capacity in MW. If omitted, the design packs the land. |
| `ac_capacity_mw` | number | No | Inverter AC capacity target in MW. |
| `dc_ac_ratio` | number | No | DC-to-AC ratio. |
| `gcr` | number | No | Ground coverage ratio used to set row pitch. |
| `export_limit_mw` | number | No | Grid export or point-of-interconnection limit in MW. |
| `mv_voltage_kv` | number | No | MV collection voltage. |
| `string_min_temp_c` | number | No | Coldest ambient temperature used for string sizing. |
| `allow_invalid_strings` | boolean | No | Allows a design whose strings fall outside the module or inverter voltage window. |
| `lv_station_kva` | number | No | String-inverter LV/MV transformer station rating ceiling. |
| `bess` | object | No | Battery settings. `power_mw: 0` means solar only. |
| `firm` | object | No | Firm grid-delivery commitment. Requires `mw`. |
| `load` | object | No | Captive or contracted on-site load. It needs a battery. [CHECK: does the API explicitly require `bess.power_mw > 0` when `load` is supplied?] |
| `grid_connection` | object | No | Grid connection, route and high-voltage substation settings. |
| `cost` | object | No | Land, rates, lump sums, regional factors and other cost settings. |
| `resource` | object | No | Weather source, annual irradiance targets and scaling settings. |
| `finance` | object | No | Tariff, PPA, debt, tax, operating and risk settings. |
| `terrain` | object | No | Survey terrain, exclusions and fallback settings. |
| `layout_options` | object | No | Row rotation, facilities and related layout settings. |
| `site_hazards` | object | No | Flood, wind, soil, seismic and lightning checks. |

## Request example

```bash
curl -X POST "https://api.lumen8.ai/v1/tools/run_design" \
  -H "Authorization: Bearer $LUMEN8_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "site_id": "site_abc123",
    "name": "Utility design",
    "tier": "interactive",
    "design": {
      "dc_target_mwp": 20,
      "export_limit_mw": 20,
      "bess": {
        "power_mw": 10,
        "duration_h": 4
      }
    },
    "wait_s": 50
  }'
```

## Response example

[CHECK: The complete job-response schema and exact field names for each summary metric are not included in the supplied facts.]

A successful result includes a design identifier and a summary containing MWp, MWac, P50 MWh, performance ratio, losses, battery throughput, CAPEX, LCOE, IRR and warnings. Read the warnings because they identify inputs that remain indicative.

## Job outcomes

A finished job has one of these statuses:

- `succeeded`: the run completed.
- `partial`: the numerical results stand, but an output or accepted fallback is missing.
- `failed`: a required stage failed or could not run.
- `cancelled`: the job was stopped.

`done` is `true` for all four outcomes. Poll until `done` is `true`. The `failed_stage` field identifies the failed stage.

## Errors

- `INVALID_DESIGN`: the design contains invalid inputs. The request is rejected before it is queued.
- `ENGINE_VERSION_UNAVAILABLE`: the requested engine release is not available on the server. This is an HTTP 409 conflict.
- `IDEMPOTENCY_CONFLICT`: the idempotency key was used for a different request during the previous 24 hours. This is an HTTP 409 conflict.
- `OUT_OF_MEMORY`: the job exceeded its process memory limit.
- `STALLED`: the job made no progress for 8 minutes and failed after one retry.
- `QUEUE_FULL`: the queue limit was reached. The response is HTTP 429 and includes `Retry-After`.
- `UNAVAILABLE`: the job could not be submitted. A `retry_after_s` value may be included.
- `ENGINE_ERROR`: validation failed inside the engine. This is an HTTP 500 response.

Validation errors are returned as HTTP 400 and are not queued.

## Idempotency and callbacks

Send an `Idempotency-Key` header or an `idempotency_key` body field to make retries safe. The same key and request return the same job within 24 hours. Reusing the key with a different request returns `IDEMPOTENCY_CONFLICT`.

When a job finishes, Lumen8 posts it to `callback_url`. The request includes:

```http
X-Lumen8-Signature: t=<unix>,v1=<hex HMAC-SHA256 of "<t>.<body>">
```

The signature is keyed with the webhook secret returned by `whoami`.

## Related

- [Tool: create_site](../api/tool-create-site.md)
- [Tool: validate_design](../api/tool-validate-design.md)
- [Tool: get_job](../api/tool-get-job.md)
- [Tool: cancel_job](../api/tool-cancel-job.md)
- [Tool: get_design](../api/tool-get-design.md)
