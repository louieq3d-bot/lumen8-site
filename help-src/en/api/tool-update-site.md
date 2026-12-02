---
title: "update_site: rename a site or change its currency"
description: "Rename a utility site or change its project currency without changing its boundary or existing design inputs."
product: lumen8
lang: en
section: api
slug: tool-update-site
status: review
check_markers: 0
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# update_site: rename a site or change its currency
The `update_site` operation changes a site's **name** or project **currency**. It requires the `design:write` scope.

The operation does not change the site boundary. To change the boundary, upload a new site. Designs that have already run keep their existing inputs.

## Method and path

Use either of these routes:

```http
POST /v1/tools/update_site
```

```http
PATCH /v1/sites/{site_id}
```

## Authentication

Send your API key with every request:

```http
Authorization: Bearer l8_live_…
```

You can also use the `X-API-Key` header.

The key must have the `design:write` scope and must belong to the organisation that owns the site.

## Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `site_id` | Body or path | String | Yes | Identifier of the site to update. |
| `name` | Body | String | No | New site name. Maximum 120 characters. Leading and trailing spaces are removed. |
| `currency` | Body | String | No | Project currency. Allowed values: `USD` or `IDR`. |

Pass `name`, `currency`, or both. If neither is supplied, the operation returns `NOTHING_TO_UPDATE`.

## Request example

```bash
curl -X POST "https://api.lumen8.ai/v1/tools/update_site" \
  -H "Authorization: Bearer $LUMEN8_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "site_id": "site_abc123",
    "name": "North Ridge Solar Project",
    "currency": "IDR"
  }'
```

Using the resource route:

```bash
curl -X PATCH "https://api.lumen8.ai/v1/sites/site_abc123" \
  -H "Authorization: Bearer $LUMEN8_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "currency": "IDR"
  }'
```

## Response example

The response returns the updated site view:

```json
{
  "id": "site_abc123",
  "name": "North Ridge Solar Project",
  "currency": "IDR"
}
```

## Notes

- Changing the currency updates the site's geometry hash to reflect the organisation and new currency.
- The operation does not rerun existing designs.
- It does not alter the site boundary.

## Errors

| Code | Meaning |
|---|---|
| `NOTHING_TO_UPDATE` | Neither `name` nor `currency` was supplied. |

Validation errors also apply to unknown fields, invalid currency values, and names longer than 120 characters.

## Related

- [get_site](../api/tool-get-site.md)
- [list_sites](../api/tool-list-sites.md)
- [delete_site](../api/tool-delete-site.md)
- [Use the Lumen8 API](../api/use-the-api.md)
- [Handle API errors](../api/handle-api-errors.md)
