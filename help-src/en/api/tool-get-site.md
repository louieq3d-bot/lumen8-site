---
title: "get_site: get a site with its boundary GeoJSON"
description: "Retrieve one owned utility site with its boundary GeoJSON and uploaded extra placemarks."
product: lumen8
lang: en
section: api
slug: tool-get-site
status: needs-review
check_markers: 2
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# get_site: get a site with its boundary GeoJSON
The `get_site` operation returns one utility site, including its boundary GeoJSON and any extra placemarks—lines or points—from the uploaded file.

## Method and path

**Tool:** `get_site`

**REST:** `GET /v1/sites/{site_id}`

**Generic tool endpoint:** `POST /v1/tools/get_site`

The MCP tool and `POST /v1/tools/get_site` accept the same arguments.

## Authentication and scope

Send your API key on every request:

```http
Authorization: Bearer l8_live_…
```

You can also use `X-API-Key`.

Required scope: `design:read`

Sites belong to the organisation associated with the API key. You can only retrieve a site owned by that organisation.

## Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `site_id` | Path or request body | String | Yes | Identifier of the site to retrieve. |

The REST path accepts `site_id` as `GET /v1/sites/{site_id}`. The generic tool endpoint accepts it in the JSON body.

## Request example

```bash
curl -H "Authorization: Bearer $LUMEN8_KEY" \
  "https://api.lumen8.ai/v1/sites/site_123"
```

Generic tool endpoint:

```bash
curl -X POST \
  -H "Authorization: Bearer $LUMEN8_KEY" \
  -H "Content-Type: application/json" \
  "https://api.lumen8.ai/v1/tools/get_site" \
  -d '{"site_id":"site_123"}'
```

## Response example

The response schema is not provided in full. The operation adds the site’s boundary and uploaded extra features to the site view.

```json
{
  "boundary": {
    "type": "Feature",
    "geometry": {
      "type": "Polygon",
      "coordinates": [
        [
          [110.0, -7.0],
          [110.1, -7.0],
          [110.1, -6.9],
          [110.0, -6.9],
          [110.0, -7.0]
        ]
      ]
    },
    "properties": {}
  },
  "other_features": []
}
```

[CHECK: The complete `siteView` response schema is not provided.]

## Errors

The operation does not return the site if the identifier is missing, invalid, or the site is not owned by the organisation associated with the API key. An unknown tool returns HTTP 404 with `UNKNOWN_TOOL`; requests without a valid API key return HTTP 401 with `UNAUTHORIZED`. [CHECK: The exact HTTP status and error code for a missing, invalid, or organisation-mismatched site identifier are not provided.]

API errors include a `request_id`. Responses also include `X-Request-Id`, rate-limit headers, and `X-Lumen8-Engine`.

## Related

- [list_sites](../api/tool-list-sites.md)
- [create_site](../api/tool-create-site.md)
- [update_site](../api/tool-update-site.md)
- [delete_site](../api/tool-delete-site.md)
- [Use the Lumen8 API](../api/use-the-api.md)
