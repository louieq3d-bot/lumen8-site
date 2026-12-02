---
title: "list_sites: list the sites your organisation created"
description: "Lists the sites created by your organisation, newest first, with an optional limit for the number returned."
product: lumen8
lang: en
section: api
slug: tool-list-sites
status: needs-review
check_markers: 1
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# list_sites: list the sites your organisation created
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

The route requires a valid API key; no additional scope is stated for this operation.

## Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `limit` | Query | Integer | No | Maximum number of sites to return. [CHECK: the validation range and default value are unknown.] |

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

- Authentication failures return HTTP 401 with the error code `UNAUTHORIZED` and a message stating that the API key is missing or invalid.

## Related

- [Use the Lumen8 API](../api/use-the-api.md)
- [create_site](../api/tool-create-site.md)
- [get_site](../api/tool-get-site.md)
- [update_site](../api/tool-update-site.md)
- [delete_site](../api/tool-delete-site.md)
