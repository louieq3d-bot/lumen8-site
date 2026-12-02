---
title: "whoami: check your API key, limits and usage"
description: "Returns the calling API key’s identity, permissions, limits, usage, webhook secret and engine version."
product: lumen8
lang: en
section: api
slug: tool-whoami
status: needs-review
check_markers: 3
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# whoami: check your API key, limits and usage
Use `whoami` to inspect the calling API key and its current activity. This operation does not run a design.

## Method and path

**REST:** `GET /v1/me`

**Tool endpoint:** `POST /v1/tools/whoami`

**MCP:** use the `whoami` tool through the MCP tools interface at `POST https://api.lumen8.ai/mcp`

## Authentication and scope

Authenticate every request with an API key:

```http
Authorization: Bearer l8_live_…
```

You can also use:

```http
X-API-Key: l8_live_…
```

The operation returns the scopes assigned to the calling key. [CHECK: is `whoami` exempt from scope requirements?]

## Parameters

This operation accepts an empty object.

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| None | — | — | No | No arguments. |

## Request example

### REST

```bash
curl https://api.lumen8.ai/v1/me \
  -H "Authorization: Bearer $LUMEN8_KEY"
```

### Generic tool endpoint

```bash
curl -X POST https://api.lumen8.ai/v1/tools/whoami \
  -H "Authorization: Bearer $LUMEN8_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

## Response example

```json
{
  "key_id": "key_<key_id>",
  "name": "<key_name>",
  "org": "<org>",
  "scopes": ["<scope>"],
  "daily_runs": "<daily_runs>",
  "rate_per_min": "<rate_per_min>",
  "today": {
    "calls": "<calls>",
    "billable_runs": "<billable_runs>"
  },
  "jobs": "<jobs>",
  "webhook_secret": "<webhook_secret>",
  "engine": "<engine_version>"
}
```

The `jobs` field is returned from the service’s job-status function. [CHECK: what exact fields are returned in the `jobs` object?]

The `daily_runs` and `rate_per_min` fields are returned for the calling key. The `daily_runs` and `rate_per_min` fields are the configured per-key limits.

## Returned information

- **Key identity:** key ID and key name.
- **Organisation:** the organisation associated with the key.
- **Permissions:** scopes assigned to the key.
- **Daily run allowance:** the `daily_runs` field.
- **Request rate:** the `rate_per_min` field.
- **Today’s usage:** total calls and successful billable runs recorded for the current day.
- **Jobs:** the value returned from the service’s job-status function.
- **Webhook secret:** the organisation’s webhook secret.
- **Engine version:** the engine version serving the request.

## Errors

- An invalid or missing API key is rejected by the authentication layer. [CHECK: exact HTTP status and error code for authentication failures.]
- Requests outside the configured service limits may return HTTP 429. The exact error code and rate-limit behaviour for this operation are not specified.

## Related

- [Use the Lumen8 API](../api/use-the-api.md)
- [Manage API jobs](../api/manage-api-jobs.md)
- [Handle API errors](../api/handle-api-errors.md)
- [Utility agent API overview](../api/api-overview.md)
