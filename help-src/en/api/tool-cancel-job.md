---
title: "Tool: cancel_job"
description: "Cancel a queued or running utility design job owned by your organisation through MCP or REST."
product: lumen8
lang: en
section: api
slug: tool-cancel-job
status: needs-review
check_markers: 4
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Tool: cancel_job

Stop a queued or running utility design job that is no longer needed. The job must belong to the organisation associated with the API key used for the request.

## What it does

`cancel_job` cancels a queued or running job. It returns the full job view after the cancellation is applied.

## Method and path

| Interface | Method and path |
|---|---|
| MCP | `POST https://api.lumen8.ai/mcp` with tool name `cancel_job` |
| REST tool | `POST /v1/tools/cancel_job` |
| REST alias | `DELETE /v1/jobs/{job_id}` |

## Authentication and scope

- Send `Authorization: Bearer l8_live_…` on every call, or use the `X-API-Key` header.
- The required scope is `design:write`.
- Sites, designs and jobs belong to the organisation associated with the key. Keys in one organisation share work. Other organisations cannot see it.

## Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `job_id` | body | string | Yes | Identifier of the job to cancel. |

No other fields are accepted. Unknown fields are rejected.

## Request example

```bash
curl -X POST "https://api.lumen8.ai/v1/tools/cancel_job" \
  -H "Authorization: Bearer $LUMEN8_KEY" \
  -H "Content-Type: application/json" \
  -d '{"job_id":"job_…"}'
```

## Response example

The response contains the full cancelled job view. The following is an abbreviated illustration: [CHECK: is this response example abbreviated from the full cancelled job view?]

```json
{
  "job_id": "job_…",
  "status": "cancelled",
  "done": true
}
```

## Errors

| Condition | What happens |
|---|---|
| The job ID is unknown to your organisation | [CHECK: what error is returned for an unknown job ID?] |
| The job has already finished | [CHECK: what does `cancel_job` return when the job is already in a terminal state?] |
| The organisation has no capacity for another queued job | [CHECK: can `cancel_job` return `QUEUE_FULL`?] |

General API errors apply to every call. Errors carry `request_id`, and every response carries `X-Request-Id`. A request that the service refuses before queuing returns HTTP 400. A version or idempotency conflict returns HTTP 409.

## Related

- [Tool: get_job](../api/tool-get-job.md)
- [Tool: list_jobs](../api/tool-list-jobs.md)
- [Manage API jobs](../api/manage-api-jobs.md)
- [Handle API errors](../api/handle-api-errors.md)
- [Use the Lumen8 API](../api/use-the-api.md)
