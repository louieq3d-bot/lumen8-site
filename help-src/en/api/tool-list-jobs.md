---
title: "Tool: list_jobs"
description: "Reference page for the list_jobs API operation, which returns your organisation's jobs newest first with optional status and site filters."
product: lumen8
lang: en
section: api
slug: tool-list-jobs
status: needs-review
check_markers: 5
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Tool: list_jobs

`list_jobs` returns the jobs that belong to your organisation, newest first. Use it to find a job whose ID you have lost, check which jobs are still queued or running, and locate a job you may need to cancel.

## What it does

The operation returns a list of jobs plus a queue summary. You can narrow the list by job status or by site, and control how many jobs come back.

Only jobs belonging to the organisation tied to your API key are returned. Keys from other organisations cannot see them.

## Method and path

- **MCP tool:** `list_jobs`
- **REST:** `GET /v1/jobs`

The MCP tool and the REST route take the same arguments.

[CHECK: is POST /v1/tools/list_jobs exposed for this operation?]

## Authentication and scope

- **Authentication:** send `Authorization: Bearer l8_live_…` on every call, or use the `X-API-Key` header.
- **Scope:** `design:read`

## Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `status` | Query | String | No | Filters by status: `queued`, `running`, `active`, `succeeded`, `partial`, `failed` or `cancelled`. `active` means `queued` or `running`. |
| `site_id` | Query | String | No | Returns only jobs tied to this site. |
| `limit` | Query | Integer | No | Number of jobs to return. Minimum 1, maximum 200. Defaults to 50 when omitted. |

## Request example

```bash
curl -H "Authorization: Bearer $LUMEN8_KEY" \
  "https://api.lumen8.ai/v1/jobs?status=active&limit=20"
```

## Response example

```json
{
  "jobs": [
    {
      "id": "job_…",
      "org": "…",
      "status": "running",
      "site_id": "site_…",
      "name": "My plant",
      "tier": "interactive",
      "design_id": null
    },
    {
      "id": "job_…",
      "org": "…",
      "status": "queued",
      "site_id": "site_…",
      "name": "My plant",
      "tier": "interactive",
      "queue_position": 2,
      "design_id": null
    }
  ],
  "queue": {}
}
```

### Response fields

- `jobs` holds the matching jobs, newest first.
- `queue` holds the queue summary.
- `queue_position` appears for queued jobs.
- `design_id` comes from the job result when one is available, and is `null` otherwise.
- `name` and `tier` come from the stored job input, and are `null` when absent.
- The list omits `result` and `progress`.

[CHECK: the exact fields and values inside the `queue` summary are not specified in the available facts.]

## Errors

Error responses carry a `request_id`.

- **400** — the request is malformed or fails validation.
- **401 [CHECK: unsourced figure]** — the API key is missing or invalid.
- **500** — an unexpected server error occurred.

[CHECK: the complete set of status codes specific to `list_jobs` is not specified in the available facts.]

[CHECK: can GET /v1/jobs return 429 QUEUE_FULL?]

## Tips

- Use `status=active` to return only jobs that are queued or running.
- Set `limit` to 200 or less when you need a longer history.
- Pass a job's `id` to `get_job` to inspect one job in full.
- Pass a job's `id` to `cancel_job` to stop a job that needs stopping.

## Related

- [Manage API jobs](../api/manage-api-jobs.md)
- [Tool: get_job](../api/tool-get-job.md)
- [Tool: cancel_job](../api/tool-cancel-job.md)
- [Tool: whoami](../api/tool-whoami.md)
- [Handle API errors](../api/handle-api-errors.md)
