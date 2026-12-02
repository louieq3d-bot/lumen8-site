---
title: "list_jobs: list your design jobs by status or site"
description: "Reference page for the list_jobs API operation, which returns your organisation's jobs newest first with optional status and site filters."
product: lumen8
lang: en
section: api
slug: tool-list-jobs
status: needs-review
check_markers: 0
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# list_jobs: list your design jobs by status or site
`list_jobs` returns the jobs that belong to your organisation, newest first. Use it to find a job whose ID you have lost, check which jobs are still queued or running, and locate a job you may need to cancel.

## What it does

The operation returns a list of jobs. You can narrow the list by job status or by site, and control how many jobs come back.

Only jobs belonging to the organisation tied to your API key are returned. Keys from other organisations cannot see them.

## Method and path

- **MCP tool:** `list_jobs`
- **REST:** `GET /v1/jobs`

The MCP tool and `GET /v1/jobs` accept the same `status`, `site_id` and `limit` arguments.

## Authentication and scope

- **Authentication:** send `Authorization: Bearer l8_live_…` on every call, or use the `X-API-Key` header.
- **Scope:** `design:read`

## Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `status` | Query | String | No | Filters by status: `queued`, `running`, `active`, `succeeded`, `partial`, `failed` or `cancelled`. `active` means `queued` or `running`. |
| `site_id` | Query | String | No | Returns only jobs tied to this site. |
| `limit` | Query | Integer | No | Number of jobs to return. |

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
      "site_id": "site_…"
    },
    {
      "id": "job_…",
      "org": "…",
      "status": "queued",
      "site_id": "site_…"
    }
  ]
}
```

### Response fields

- `jobs` holds the matching jobs, newest first.

## Errors

Error responses carry a `request_id`.

- **400** — the request is malformed or fails validation.
- **401** — the API key is missing or invalid.

## Tips

- Use `status=active` to return only jobs that are queued or running.
- Set `limit` to 200 or less when you need a longer history.
- Pass a job's `id` to `get_job` to inspect one job in full.
- Pass a job's `id` to `cancel_job` to stop a job that needs stopping.

## Related

- [Manage API jobs](../api/manage-api-jobs.md)
- [get_job](../api/tool-get-job.md)
- [cancel_job](../api/tool-cancel-job.md)
- [whoami](../api/tool-whoami.md)
- [Handle API errors](../api/handle-api-errors.md)
