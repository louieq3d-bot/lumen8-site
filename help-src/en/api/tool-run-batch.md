---
title: "run_batch: run up to 20 design variants on one site"
description: "Run 2–20 utility design variants on one site in a single asynchronous job and compare the results."
product: lumen8
lang: en
section: api
slug: tool-run-batch
status: needs-review
check_markers: 1
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# run_batch: run up to 20 design variants on one site
Runs several design variants on one site as one job through one pipeline. Stages with identical inputs are computed once and reused. `result.variants` contains the comparison table.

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

## Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `site_id` | body | string | Yes | Identifier of the site used for every variant. |
| `variants` | body | array | Yes | Design variants to run. Each item contains a `design` object. The array must contain 2–20 items. |
| `design` | body | object | No | Design choices for the variant. Omitted fields use engine defaults. |
| `tier` | body | string | No | Fidelity tier. If omitted, the job uses `interactive`. |
| `wait_s` | body | number | No | Maximum time to wait inline for the job to finish. [CHECK: How this parameter applies to run_batch is not shown.] |
| `engine_version` | body | string | No | Engine release to run. The server refuses the request if it cannot run that version. |
| `callback_url` | body | string | No | Public HTTPS URL that receives the completed job as a POST. |
| `webhook_url` | body | string | No | Webhook URL accepted by the API. |
| `idempotency_key` | body | string | No | Idempotency key accepted by the API. |

### Design schema

Each `variants[].design` value follows the shared utility design schema. The schema supports fields for:

- Module, inverter and structure selection.
- Target DC capacity, DC/AC ratio and ground coverage ratio.
- Export limit.
- String sizing temperature and allowance for invalid strings.
- LV station rating for string inverters.
- Battery power, duration, round-trip efficiency and degradation.
- Firm delivery commitments and battery foresight.
- Captive load profiles or hourly load values.
- Grid connection and gen-tie configuration.
- Cost rate overrides, lump sums and land basis.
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
        "design": {
          "gcr": 0.4,
          "export_limit_mw": 20
        }
      },
      {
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

The response is a job submission. It includes the job state used by the API job tools.

## Job behaviour

The operation submits one job. Poll the returned job with `get_job` or use `wait_s` when supported.

A terminal job has `done: true` and one of these statuses:

- `succeeded`
- `partial`
- `failed`
- `cancelled`

For a completed batch, `result.variants` is the comparison table.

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
- Use `validate_design` to check individual design requests before running a batch.
- Use `compare_designs` to compare designs that were run separately.
- Use `list_jobs` to recover a job identifier.

## Related

- [run_batch](../api/tool-run-batch.md)
- [run_design](../api/tool-run-design.md)
- [validate_design](../api/tool-validate-design.md)
- [get_job](../api/tool-get-job.md)
- [Manage API jobs](../api/manage-api-jobs.md)
