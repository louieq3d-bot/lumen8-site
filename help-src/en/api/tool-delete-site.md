---
title: "delete_site: delete a solar site from your organisation"
description: "Delete a Lumen8 utility site with its designs, job records and uploaded weather, refused while a job on it is queued or running."
product: lumen8
lang: en
section: api
slug: tool-delete-site
status: review
check_markers: 0
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
I'll rewrite the page, removing the unsupported `get_site` link and keeping everything else intact.

DESCRIPTION: Delete a utility site with its designs, job records and uploaded weather, refused while a job on it is queued or running.

# delete_site: delete a solar site from your organisation
The `delete_site` operation removes a utility site from your organisation, together with its designs (their stored stage results and export files), its job records and its uploaded weather. It is refused while a job for the site is queued or running. With `keep_designs: true` it removes the site only, and its designs stay readable through `get_design` and `export_design`. Export what you need first: a deleted design cannot be restored. The site's job records are deleted with it.

## Method and path

**DELETE** `/v1/sites/{site_id}`

The same operation is available as the tool:

**POST** `/v1/tools/delete_site`

## Authentication and scope

Include your API key on every request:

```http
Authorization: Bearer l8_live_…
```

You can also use:

```http
X-API-Key: l8_live_…
```

Required scope: `design:write`

## Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `site_id` | Path | String | Yes | Identifier of the site to delete. |
| `keep_designs` | Body | Boolean | No | `true` removes the site only and keeps its designs readable. Default `false`. |

For the tool endpoint, send `site_id` in the JSON request body.

## Request example

```bash
curl -X DELETE \
  -H "Authorization: Bearer $LUMEN8_KEY" \
  "https://api.lumen8.ai/v1/sites/site_123"
```

Using the tool endpoint:

```bash
curl -X POST \
  -H "Authorization: Bearer $LUMEN8_KEY" \
  -H "Content-Type: application/json" \
  -d '{"site_id":"site_123"}' \
  "https://api.lumen8.ai/v1/tools/delete_site"
```

## Response example

```json
{
  "site_id": "site_123",
  "deleted": true
}
```

## Errors

| Code | Status | Meaning |
|---|---:|---|
| `SITE_BUSY` | 409 | A job for the site is queued or running. Cancel the listed jobs before deleting the site. |

The `SITE_BUSY` message identifies the queued or running job IDs and asks you to cancel them first.

## Related

- [cancel_job](../api/tool-cancel-job.md)
- [list_jobs](../api/tool-list-jobs.md)
- [Manage API jobs](../api/manage-api-jobs.md)
- [Handle API errors](../api/handle-api-errors.md)
