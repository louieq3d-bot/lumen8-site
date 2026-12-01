---
title: "Use the Lumen8 API"
description: "Overview of Lumen8 utility API access, MCP access, documented operations and route availability."
product: lumen8
lang: en
section: api
slug: use-the-api
status: needs-review
check_markers: 1
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# Use the Lumen8 API

## What this does

Lumen8 exposes an MCP server over Streamable HTTP at `/mcp`. The utility API also provides documented site, design, job, weather, storage, optimisation and export operations.

## Before you start

- The live app runs at `app.lumen8.ai`.
- The live API host is `api.lumen8.ai`.
- The utility API uses organisation-scoped API keys. The available facts do not establish that every external request to `api.lumen8.ai` uses a key.
- `api.lumen8.ai` exposes the documented utility API tools and the MCP server. The available facts do not confirm whether it also exposes the Jarvis, status, health and business-overlay routes listed here.
- Rate limits, request timeouts and request-size limits are not documented in the available facts.

## Authentication

The utility API supports API-key authentication. Confirm how your key is issued, rotated and revoked before using it.

## Documented server routes

### Jarvis routes

### Status and health routes

| Route | Documented purpose |
| --- | --- |
| `/api/system/status` | Returns the server's own system status. The response supports status lines and offline-state checks. |

### Business console route

## Request formats

The available facts do not give a common request format for the documented routes.

## Choosing REST or MCP access

### REST access

The live utility API documents site, design, job, weather, storage, optimisation and export operations. These include `create_site`, `update_site`, `delete_site`, `list_sites`, `get_site`, `grid_context`, `list_catalog`, `run_design`, `rerun_design`, `validate_design`, `compare_designs`, `list_designs`, `get_design`, `optimise_plant`, `size_storage`, `export_design`, `upload_weather`, `run_batch`, `get_job`, `list_jobs` and `cancel_job`.

### MCP access

The utility API includes an MCP server over Streamable HTTP. Each POST to `/mcp` carries one JSON-RPC message, or a batch, and receives one JSON reply. The server does not use an SSE stream or session ID. Long-running work is handled as a job.

## Unsupported API areas

The utility API documents site, design, job, weather, storage, optimisation, export, catalogue, schema and version operations. `whoami` is also documented in the API sitemap. The supplied evidence does not confirm `/v1` meta routes or `shading_report`.

## Errors

The utility API documents error codes and HTTP statuses. It also supports idempotency conflicts and unavailable responses with `retry_after_s`. The available facts do not document a complete error-body schema or general retry policy.

## Tips

- Use `/api/system/status` when you need the server's own status. [CHECK: which data feeds and services does this route report?]

## If something goes wrong

- If Jarvis cannot hear you, check the voice and listening services before changing product settings.
- If Jarvis cannot answer from the language model, check `/api/twin/health`.

## Related

- [Use JARVIS voice and commands](../how-to/use-jarvis-voice-and-commands.md)
- [Handle API errors](../api/handle-api-errors.md)
- [Troubleshoot API connectivity](../troubleshooting/troubleshoot-api-connectivity.md)
- [Manage API jobs](../api/manage-api-jobs.md)
- [Utility agent API overview](../api/api-overview.md)
