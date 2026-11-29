---
title: "Tool: run_batch"
description: "Run 2–20 utility design variants on one site in a single asynchronous job and compare the results."
product: lumen8
lang: en
section: api
slug: tool-run-batch
status: review
check_markers: 1
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Tool: run_batch

Runs several design variants on one site as one job through one pipeline. Stages with identical inputs, including weather, terrain, layout, electrical and yield, are computed once and reused. Each variant is stored as its own design, and `result.variants` contains the comparison table.

This operation is asynchronous, like `run_design`.

## Method and path

`TOOL run_batch`

For REST clients, call:

`POST https://api.lumen8.ai/v1/tools/run_batch`

The same tool is available through the MCP endpoint at `https://api.lumen8.ai/mcp`.

## Authentication and scope

Every request requires authentication:

```http
Authorization: Bearer l8_live_…
```

You can alternatively use:

```http
X-API-Key: l8_live_…
```

Required scope: `design:write`

This operation is billable.

## Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `site_id` | body | string | Yes | Identifier of the site used for every variant. |
| `variants` | body | array | Yes | Design variants to run. Each item may contain `name` and `design`. The array must contain 2–20 items. |
| `variants[].name` | body | string | No | Variant name, up to 120 characters. |
| `variants[].design` | body | object | No | Design choices for the variant. Omitted fields use engine defaults. |
| `tier` | body | string | No | Fidelity tier. If omitted, the job uses `interactive`. |
| `wait_s` | body | number | No | Maximum time to wait inline for the job to finish. |
| `engine_version` | body | string | No | Engine release to run. The server refuses the request if it cannot run that version. |
| `callback_url` | body | string | No | Public HTTPS URL that receives the completed job as a POST. |
| `webhook_url` | body | string | No | Webhook URL accepted by the API. |
| `idempotency_key` | body | string | No | Idempotency key accepted by the API. |

### Design schema

Each `variants[].design` value follows the shared utility design schema. The schema supports fields for:

- Module, inverter and structure selection, including custom specifications.
- Installed DC capacity, AC capacity, DC/AC ratio and ground coverage ratio.
- Export limit and MV collection voltage.
- String sizing temperature and allowance for invalid strings.
- LV/MV station rating for string inverters.
- Battery power, duration, energy, charging power, efficiency, strategy and degradation.
- Firm delivery commitments and battery foresight.
- Captive load profiles or hourly load values.
- Grid connection and gen-tie configuration.
- Cost assumptions, rate overrides, lump sums and land basis.
- Weather resource selection and trusted annual irradiance values.
- Loss models, terrain, layout and finance settings.

Unknown fields are rejected.

## Request example

```bash
curl -X POST "https://api.lumen8.ai/v1/tools/run_batch" \
  -H "Authorization: Bearer $LUMEN8_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "site_id": "site_…",
    "variants": [
      {
        "name": "Solar only",
        "design": {
          "gcr": 0.4,
          "export_limit_mw": 20
        }
      },
      {
        "name": "Solar and battery",
        "design": {
          "gcr": 0.4,
          "export_limit_mw": 20,
          "bess": {
            "power_mw": 10,
            "duration_h": 4
          }
        }
      }
    ],
    "tier": "standard",
    "wait_s": 50
  }'
```

## Response example

The response schema for this operation is not included in the supplied facts. The response is a job submission and is expected to include the job state used by the API job tools. [CHECK: confirm the exact run_batch response fields and response schema before using this example as an integration contract.]

## Job behaviour

The operation submits one job. Poll the returned job with `get_job` or use `wait_s` when supported.

A terminal job has `done: true` and one of these statuses:

- `succeeded`
- `partial`
- `failed`
- `cancelled`

For a completed batch, `result.variants` is the comparison table. Each variant is also stored as its own design.

## Errors

### Request errors

A request that the engine would reject returns HTTP 400 immediately and is not queued.

### Queue errors

The API accepts at most 20 queued jobs per organisation and 100 in total. A request beyond either limit returns HTTP 429 with the code `QUEUE_FULL` and a `Retry-After` header.

### Engine-version errors

If `engine_version` does not match the running engine, the API returns HTTP 409.

### Idempotency errors

Reusing an idempotency key with a different request body within 24 hours returns HTTP 409.

### Runtime errors

A failed job includes `failed_stage` when a dependent stage could not run. A job with no progress for 8 minutes is retried once and then fails with `STALLED`.

## Tips

- Reuse shared stages when comparing variants that differ mainly in storage, firm delivery or finance.
- Keep variant names short and clear so the comparison table is easy to interpret.
- Use `validate_design` to check individual design requests before running a batch.
- Use `compare_designs` to compare designs that were run separately.
- Use `list_jobs` to recover a job identifier.

## Related

- [Tool: run_batch](../api/tool-run-batch.md)
- [Tool: run_design](../api/tool-run-design.md)
- [Tool: validate_design](../api/tool-validate-design.md)
- [Tool: get_job](../api/tool-get-job.md)
- [Manage API jobs](../api/manage-api-jobs.md)
