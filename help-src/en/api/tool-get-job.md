---
title: "get_job: check the status and result of a design job"
description: "Check the status and result of an asynchronous Lumen8 utility design or optimisation job."
product: lumen8
lang: en
section: api
slug: tool-get-job
status: needs-review
check_markers: 2
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# get_job: check the status and result of a design job
Use `get_job` to check a design job started with `run_design`, `optimise_plant` or `run_batch`. It returns the job status and its result when the job has finished. You can also ask it to wait for completion instead of polling repeatedly.

## What it does

Asynchronous engine requests return a job. The job ends in one of four states:

- `succeeded`: the job completed successfully.
- `partial`: the results stand, but something is missing, such as failed drawings or an allowed degraded input.
- `failed`: a stage that the results depend on failed or could not run.
- `cancelled`: the job was cancelled.

`done` is `true` for all four terminal states. Continue checking while `done` is `false`.

For a failed job, `failed_stage` identifies the stage. When present, `result.design_id` is kept for inspection only.

## Method and path

**MCP (Streamable HTTP):**

```text
POST https://api.lumen8.ai/mcp
```

**REST:**

```text
GET /v1/jobs/job_[A-Za-z0-9]+
POST /v1/tools/get_job
```

`GET /v1/tools` lists each tool with its JSON schema. `GET /v1/openapi.json` provides the OpenAPI description.

## Authentication and scope

Send your API key on every request using either:

```text
Authorization: Bearer l8_live_…
```

or:

```text
X-API-Key: your API key
```

A job must belong to the organisation that owns the API key. Jobs and designs are visible to keys in the same organisation and not to other organisations.

## Parameters

| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `job_id` | Tool-call body; REST path segment | string | Yes | Identifier of the job to retrieve. The REST path requires the `job_` prefix. |
| `wait_s` | Tool-call body; REST query string | number | No | Maximum time to block while waiting for the job, up to 55 seconds. |

## Request example

### REST job route

```bash
K="Authorization: Bearer $L8_KEY"

curl -H "$K" \
  "https://api.lumen8.ai/v1/jobs/job_…?wait_s=50"
```

### REST tool route

```bash
curl -H "$K" \
  -H "Content-Type: application/json" \
  -X POST "https://api.lumen8.ai/v1/tools/get_job" \
  -d '{"job_id":"job_…","wait_s":50}'
```

## Response example

A completed job may return:

```json
{
  "job_id": "job_…",
  "status": "succeeded",
  "done": true,
  "failed_stage": null,
  "result": {
    "design_id": "des_…"
  }
}
```

A job that is still running may return:

```json
{
  "job_id": "job_…",
  "status": "[CHECK: what status value does the live job response use while it is running?]",
  "done": false,
  "failed_stage": null,
  "result": null
}
```

The complete response schema for `get_job` is not stated. The available documentation identifies terminal `status` values, `done`, `failed_stage`, and `result.design_id` when present.

## Waiting efficiently

Pass `wait_s` when you want the request to wait for the job to finish or for the wait period to end. This is the efficient way to poll and avoids repeated short requests. [CHECK: what is the maximum wait for `get_job`?]

## Related

- [Manage API jobs](../api/manage-api-jobs.md)
- [run_design](../api/tool-run-design.md)
- [optimise_plant](../api/tool-optimise-plant.md)
- [list_jobs](../api/tool-list-jobs.md)
- [cancel_job](../api/tool-cancel-job.md)
