---
title: "Tool: list_sites"
description: "Lists the sites created by your organisation, newest first, with an optional limit for the number returned."
product: lumen8
lang: en
section: api
slug: tool-list-sites
status: review
check_markers: 1
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Tool: list_sites

## What it does

`list_sites` returns the sites created by the organisation associated with your API key. The results are ordered newest first.

This operation is available through the tool registry and the REST route.

## Method and path

- **Tool:** `list_sites`
- **REST:** `GET /v1/sites`
- **Tool endpoint:** `POST /v1/tools/list_sites`

## Authentication and scope

Authentication is required for every API call. Use either:

- `Authorization: Bearer l8_live_…`
- `X-API-Key`

The required scope is `design:read`.

## Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `limit` | Query | Integer | No | Maximum number of sites to return. Allowed range: 1–200. When omitted, the service uses 50. |

Unknown query parameters are not defined for this operation.

## Request example

### REST

```bash
curl -H "Authorization: Bearer $LUMEN8_KEY" \
  "https://api.lumen8.ai/v1/sites?limit=50"
```

### Tool endpoint

```bash
curl -X POST "https://api.lumen8.ai/v1/tools/list_sites" \
  -H "Authorization: Bearer $LUMEN8_KEY" \
  -H "Content-Type: application/json" \
  -d '{"limit":50}'
```

## Response example

The operation returns a `sites` array. Each item is a site view. The schema does not define the individual fields of `siteView` in the supplied facts.

```json
{
  "sites": [
    {
      "site_id": "site_…"
    }
  ]
}
```

## Errors

- An invalid `limit` returns a validation error because the value must be an integer from 1 to 200.
- Authentication failures and requests without the `design:read` scope are refused. [CHECK: exact error codes and response bodies are not specified.]

## Related

- [Use the Lumen8 API](../api/use-the-api.md)
- [Tool: create_site](../api/tool-create-site.md)
- [Tool: get_site](../api/tool-get-site.md)
- [Tool: update_site](../api/tool-update-site.md)
- [Tool: delete_site](../api/tool-delete-site.md)
