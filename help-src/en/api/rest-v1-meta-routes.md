---
title: "/v1 (meta routes)"
description: "Reference for five authenticated Lumen8 Utility API meta routes for health, status, releases, tools and OpenAPI."
product: lumen8
lang: en
section: api
slug: rest-v1-meta-routes
status: needs-review
check_markers: 0
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# /v1 (meta routes)

The live service exposes five `GET` routes under `/v1`, plus `GET /v1` itself. These routes describe the running Lumen8 utility engine, its service status, release history, available tools and OpenAPI definition. They do not take a request body.

## Method and path

Most `/v1` routes require authentication. Use `Authorization: Bearer l8_live_…` or the `X-API-Key` header. `GET /v1/health`, `GET /v1/status` and `GET /v1/changelog` do not require a key.

| Route | Method | Authentication | Purpose |
|---|---|---|---|
| `/v1/health` | `GET` | Not required | Liveness, engine version, job statistics, boot time and current server time |
| `/v1/status` | `GET` | Not required | Service status report: uptime, starts and the job failure rate over 24 hours. This public route does not include the rate-limit headers. |
| `/v1/changelog` | `GET` | Not required | The running engine version and release history. This public route does not include the rate-limit headers. |
| `/v1/tools` | `GET` | Required | Available tools with their descriptions, scopes and JSON input schemas |
| `/v1/openapi.json` | `GET` | Required | The generated OpenAPI document |

## Response fields

### `GET /v1/health`

Returns the live state of the service.

| Field | Type | Description |
|---|---|---|
| `ok` | boolean | Whether the service is responding |
| `version` | string | Service version |
| `engine` | string | Running engine version |
| `jobs` | object | Job statistics |
| `booted_at` | string | Service boot time |
| `time` | string | Current server time |

### `GET /v1/status`

Returns the status report. It covers uptime, service starts and the job failure rate over the last 24 hours.

### `GET /v1/changelog`

Returns the running engine version and release history.

| Field | Type | Description |
|---|---|---|
| `running` | string | Engine version currently running |
| `releases` | array | Release history |

Use this route to identify the running release and review release notes.

### `GET /v1/tools`

Returns the tool registry. Each entry in `tools` carries:

| Field | Type | Description |
|---|---|---|
| `name` | string | Tool name used in the request path |
| `title` | string | Short human-readable name |
| `description` | string | Description of what the tool does |
| `scope` | string | Scope of the tool |
| `input_schema` | object | JSON schema for the tool arguments |
| `endpoint` | string | REST endpoint in the form `POST /v1/tools/<name>` |

The same tools are available over MCP at `https://api.lumen8.ai/mcp`. Both interfaces accept identical arguments.

### `GET /v1/openapi.json`

Returns the OpenAPI document generated from the tool registry and the public URL of the service.

## Request examples

```bash
K="Authorization: Bearer $LUMEN8_KEY"

# Liveness, engine version and job statistics
curl -H "$K" https://api.lumen8.ai/v1/health

# Uptime, starts and 24-hour job failure rate
curl -H "$K" https://api.lumen8.ai/v1/status

# Running engine version and release notes
curl -H "$K" https://api.lumen8.ai/v1/changelog

# Tool registry with input schemas
curl -H "$K" https://api.lumen8.ai/v1/tools

# OpenAPI document
curl -H "$K" https://api.lumen8.ai/v1/openapi.json
```

## Response examples

### Health

```json
{
  "ok": true,
  "version": "1.0.0",
  "engine": "engine-version-here",
  "jobs": {},
  "booted_at": "2026-11-27T00:00:00.000Z",
  "time": "2026-11-27T09:30:00.000Z"
}
```

### Changelog

```json
{
  "running": "engine-version-here",
  "releases": []
}
```

### Tools

```json
{
  "tools": [
    {
      "name": "tool-name",
      "title": "Tool title",
      "description": "What the tool does.",
      "scope": "tool-scope",
      "input_schema": {
        "type": "object",
        "properties": {}
      },
      "endpoint": "POST /v1/tools/tool-name"
    }
  ]
}
```

## Errors

- An unsupported path beginning with `/v1/` returns HTTP 404 with error code `NOT_FOUND`.
- Errors carry a `request_id`.
- Every response carries `X-Request-Id` and `X-Lumen8-Engine`. Responses that pass through the rate limiter also carry `X-RateLimit-Limit`, `X-RateLimit-Remaining` and `X-RateLimit-Reset`. The public `/v1/status` and `/v1/changelog` routes do not include the rate-limit headers.
- A missing or invalid API key returns HTTP 401 with error code `UNAUTHORIZED`.

## Tips

- Call `/v1/health` first when a run fails unexpectedly. It shows the engine version the service is actually running.
- Call `/v1/changelog` when you need to review the running engine release or identify changes between releases.
- `/v1/tools` shows the argument names, required fields and allowed values defined by each tool.
- A request that the engine would refuse is rejected before it is queued. Use `POST /v1/tools/validate_design` or the equivalent MCP tool to check the inputs before starting a run.

## Related

- [Use the Lumen8 API](../api/use-the-api.md)
- [Manage API jobs](../api/manage-api-jobs.md)
- [Handle API errors](../api/handle-api-errors.md)
- [Utility agent API overview](../api/api-overview.md)
- [Troubleshoot API connectivity](../troubleshooting/troubleshoot-api-connectivity.md)
