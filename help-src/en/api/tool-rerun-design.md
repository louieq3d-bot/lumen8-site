---
title: "Tool: rerun_design"
description: "Reference for rerunning a stored utility design on the current engine and comparing its headline results with the original run."
product: lumen8
lang: en
section: api
slug: tool-rerun-design
status: needs-review
check_markers: 3
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Tool: rerun_design

Re-runs a finished design's request on the engine running now. The result includes `result.diff`, which shows how each headline number changed between the stored design and the new run.

This operation is asynchronous, like `run_design`. It is billable and requires the `design:write` scope.

## Method and path

### Tool call

`rerun_design`

### REST

`POST /v1/designs/{design_id}/rerun`

For the REST route, the `design_id` is taken from the path.

## Authentication and authorisation

Send an API key on every request using either:

```http
Authorization: Bearer l8_live_…
```

or:

```http
X-API-Key: l8_live_…
```

The key must have the `design:write` scope.

## Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `design_id` | Body or path | string | Yes | Identifier of the finished design to rerun. The REST path requires `des_` followed by letters and numbers. |
| `wait_s` | Body | number | No | Waits inline for the asynchronous job to finish. The maximum value accepted by the shared wait schema is not stated in the supplied facts. |
| `callback_url` | Body | string | No | Public HTTPS URL that receives the finished job as a POST. |
| `webhook_url` | Body | string | No | Accepted alias for `callback_url`. If both are supplied, `callback_url` takes precedence. |
| `idempotency_key` | Body | string | No | Makes repeated requests with the same key return the same job within the idempotency window. |

Unknown fields are rejected.

## Request example

```bash
curl -X POST \
  "https://api.lumen8.ai/v1/designs/des_example/rerun" \
  -H "Authorization: Bearer $L8_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "design_id": "des_example",
    "wait_s": 50,
    "idempotency_key": "rerun-des-example-001"
  }'
```

## Response example

The operation returns a job. The supplied facts do not define its complete response schema, so only the confirmed fields are shown.

```json
{
  "job_id": "job_…",
  "status": "active",
  "done": false
}
```

After completion, the job result includes the comparison described below. The exact response field names outside `result.diff` are [CHECK: complete job response schema].

## Result

`result.diff` reports how each headline number moved. The comparison is between:

- `before`: the stored design.
- `after`: the design produced by the rerun.

The rerun submits the stored design's request and tier, using the stored design's site, and gives the new run a name with a `(rerun)` suffix. Optimised values are not copied as a separate request field.

## Optimiser winners

A design produced as the winner of an optimiser search cannot be rerun with this operation. The request fails with:

```text
NOT_RERUNNABLE
```

To reproduce an optimiser winner, use `run_design` and pass its optimised values in `request.optimised_values`.

## Errors and job outcomes

### Immediate validation errors

- The request contains an unknown field or an invalid parameter: HTTP 400.
- The design is an optimiser winner: `NOT_RERUNNABLE`.
- The API key does not have access to the design: [CHECK: exact error code and HTTP status].
- The design identifier does not exist: [CHECK: exact error code and HTTP status].

### Asynchronous job outcomes

A completed job ends with one of these statuses:

- `succeeded`
- `partial`
- `failed`
- `cancelled`

`done` is `true` for all four terminal statuses.

For `partial`, the numbers stand, but part of the result is missing. For `failed`, a dependent stage failed or could not run; inspect `failed_stage` and the stage error.

Every error response includes `request_id`. Responses also include an `X-Request-Id` header.

## Related

- [Tool: run_design](../api/tool-run-design.md)
- [Tool: optimise_plant](../api/tool-optimise-plant.md)
- [Tool: get_job](../api/tool-get-job.md)
- [Tool: get_design](../api/tool-get-design.md)
- [Manage API jobs](../api/manage-api-jobs.md)
