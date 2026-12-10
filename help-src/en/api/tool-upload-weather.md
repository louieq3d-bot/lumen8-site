---
title: "upload_weather: upload a custom hourly weather file"
description: "Reference page for uploading, validating and using a custom hourly weather file in a Lumen8 utility design."
product: lumen8
lang: en
section: api
slug: tool-upload-weather
status: review
check_markers: 0
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# upload_weather: upload a custom hourly weather file
## What it does

`upload_weather` accepts an hourly weather file for a site. It supports TMY3, SAM CSV, PVsyst CSV, PVsyst MET, generic CSV files and the CSV export of a common commercial irradiance service (format `solargis`).

The service parses the file, places its timestamps on the site's local clock, and validates the weather data. The response reports what was read, any warnings and the issues found. You can then run a design against the uploaded file by setting `design.resource.weather_id` to the returned `weather_id`.

## Method and path

**Tool:** `upload_weather`

**REST method and path:**

```http
POST /v1/tools/upload_weather
```

The same operation is available through the MCP tool registry.

## Authentication and scope

Authenticate every API call with one of these headers:

```http
Authorization: Bearer l8_live_…
```

or:

```http
X-API-Key: …
```

Required scope: `design:write`

The site named by `site_id` must belong to the organisation associated with the API key.

## Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `site_id` | body | string | Yes | Identifier of the site that owns the weather file. |
| `text` | body | string | No | The file content as text. Send either `text` or `base64`. |
| `base64` | body | string | No | The file content encoded as base64. Send either `text` or `base64`. |
| `format` | body | string | No | File format: `tmy3`, `sam`, `solargis`, `pvsyst`, `met` or `csv`. The format is detected by default. |
| `time_label` | body | string | No | What a timestamp marks within its interval: `begin`, `end` or `center`. The default depends on the format. |
| `utc_offset_h` | body | number | No | Offset of the file timestamps when the file does not state one. Minimum: `-12`. Maximum: `14`. |
| `name` | body | string | No | Name for the uploaded weather file. Maximum length: `120` characters. |

## Request example

```bash
curl -X POST "https://api.lumen8.ai/v1/tools/upload_weather" \
  -H "Authorization: Bearer $LUMEN8_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "site_id": "site_123",
    "format": "tmy3",
    "utc_offset_h": 7,
    "name": "Site hourly weather",
    "text": "TMY3 file content"
  }'
```

The service accepts the file as `text` or `base64`. If both are supplied, `text` takes precedence.

## Response example

```json
{
  "weather_id": "wx_123",
  "site_id": "site_123",
  "format": "tmy3",
  "meta": {
    "columns": [],
    "rows": 8760,
    "first_timestamp": "2020-01-01 00:00",
    "last_timestamp": "2020-12-31 23:00"
  },
  "utc_offset_h": 7,
  "annual": {
    "ghi_kwh_m2": 1800
  },
  "years": 1,
  "validation": {
    "ok": true,
    "issues": []
  },
  "warnings": [],
  "next": "run_design with design.resource.weather_id = \"wx_123\""
}
```

This example shows the response structure only. The actual metadata, annual values, validation issues and warnings depend on the uploaded file.

## Validation performed

The service checks:

- GHI closure using `DNI cos z + DHI`.
- Light values at night.
- Timestamp steps.
- Data coverage.
- Value ranges.

The validation result identifies what appears wrong with the file. Warnings are returned separately from validation issues.

## Use the uploaded weather in a design

Set `design.resource.weather_id` to the returned `weather_id` when you call `run_design`.

```json
{
  "design": {
    "resource": {
      "weather_id": "wx_123"
    }
  }
}
```

The design will then simulate with the uploaded weather instead of the site's archive or satellite weather.

## Errors

| Code | Meaning |
|---|---|
| `NO_FILE` | Neither `text` nor `base64` was supplied. |
| `FILE_TOO_LARGE` | The weather file is over 40 MB. |
| `BAD_WEATHER_FILE` | The file could not be read or validated. The service may return a more specific code and message. |

Unknown fields are rejected by the request validator.

## Related

- [run_design](../api/tool-run-design.md)
- [validate_design](../api/tool-validate-design.md)
- [get_schema](../api/tool-get-schema.md)
- [Use the API](../api/use-the-api.md)
- [Handle API errors](../api/handle-api-errors.md)
