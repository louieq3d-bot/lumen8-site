---
title: "Use the Lumen8 API"
description: "Overview of the documented Lumen8 server routes, with unsupported public API and MCP details marked for confirmation."
product: lumen8
lang: en
section: api
slug: use-the-api
status: review
check_markers: 26
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Use the Lumen8 API

## What this does

Lumen8 exposes several server routes for Jarvis, system status, model health and shared business-console changes. The available facts do not confirm a public API-key scheme, a general REST API or an MCP server.

## Before you start

- The live app runs at `app.lumen8.ai`.
- The live API host is `api.lumen8.ai`.
- The available facts do not document how an external client authenticates to `api.lumen8.ai`. [CHECK: what authentication scheme applies to external API requests?]
- The available facts do not confirm whether `api.lumen8.ai` exposes every documented route in this guide. [CHECK: which routes are available on the live API host?]
- Rate limits, request timeouts and request-size limits are not documented in the available facts. [CHECK: what are the limits?]

## Authentication

The available facts do not document API-key issuance, bearer tokens, API-key headers or another external authentication method. [CHECK: how do external clients authenticate, and how are credentials rotated or revoked?]

Do not send a credential until the authentication method has been confirmed.

## Documented server routes

### Jarvis routes

| Route | Documented purpose |
| --- | --- |
| `/api/jarvis/listen` | Receives audio for the self-hosted recogniser. [CHECK: request format, required fields and response format] |
| `/api/jarvis/log` | Receives Jarvis-related logging data. [CHECK: request format and access controls] |
| `/api/jarvis/research` | Supports Jarvis web research. [CHECK: request format, authentication and response format] |
| `/api/jarvis/route` | Routes a request using the Jarvis routing flow. [CHECK: request and response schemas] |
| `/api/jarvis/speak` | Returns speech audio from the Kokoro voice service. [CHECK: request format and response headers] |
| `/api/jarvis/transcribe` | Returns a speech transcript. [CHECK: request format and response schema] |
| `/api/jarvis/voice/health` | Checks the status of the Jarvis voice service. [CHECK: response schema] |

### Status and health routes

| Route | Documented purpose |
| --- | --- |
| `/api/system/status` | Returns the server's own system status. The response supports status lines and offline-state checks. [CHECK: full response schema and authentication requirements] |
| `/api/twin/health` | Checks the health of the language-model service. Jarvis uses this while checking its engine. [CHECK: full response schema and authentication requirements] |

### Business console route

| Route | Documented purpose |
| --- | --- |
| `/api/mothership/overlay` | Stores and retrieves shared changes to the business owner's console. The newer `updatedAt` record wins for each record. If the route is absent or refused, the console continues with local storage. [CHECK: request methods, authentication, schemas and conflict behaviour] |

## Request formats

The available facts do not give a common request format for the documented routes. [CHECK: for each route, what HTTP methods, media types, headers, request bodies and query parameters are accepted?]

The business overlay route is described as accepting shared records for individual collections. [CHECK: what is the exact request body for reading and writing overlay records?]

The speech route is described as returning raw 24 kHz, 16-bit PCM. [CHECK: which `Content-Type` header accompanies this response?]

## Choosing REST or MCP access

### REST access

[CHECK: is a public REST API documented? The available facts list only the Jarvis, status, health and business-overlay routes above. They do not confirm paths such as `/v1`, site or design CRUD, batch jobs, storage sizing, optimisation, weather upload or design export.]

The live host `api.lumen8.ai` runs `services/utility-api`. [CHECK: does this service expose the documented routes above, or is it limited to another API surface?]

### MCP access

[CHECK: is an MCP server exposed, and how is it configured? The in-app agent tool registry is not documented as an MCP service for external clients.]

No MCP transport, server path or client configuration is confirmed in the available facts.

## Unsupported API areas

The available facts do not confirm the following proposed tools or endpoint groups:

- `/v1` meta routes.
- `whoami`, `changelog` or `get_schema`.
- Site operations such as `create_site`, `update_site`, `delete_site`, `list_sites` or `get_site`.
- `grid_context` or `list_catalog`.
- Design operations such as `run_design`, `rerun_design`, `validate_design`, `compare_designs`, `list_designs` or `get_design`.
- `optimise_plant`, `size_storage`, `shading_report`, `export_design` or `upload_weather`.
- Batch and job operations such as `run_batch`, `get_job`, `list_jobs` or `cancel_job`.

[CHECK: are any of these supported by a public API that is not described in the available facts?]

## Errors

The available facts do not document an error-body schema, error-code list or retry policy. [CHECK: what does each route return for an invalid request, missing authentication, unavailable upstream service or internal error?]

One Jarvis message reports a web-lookup failure with HTTP 502. [CHECK: which documented route returned this response and whether it is safe to retry?]

The business overlay sync quietly stops when the route is absent or refused. [CHECK: how is this absence or refusal represented in the response?]

## Tips

- Use `/api/system/status` when you need the server's own status. The available facts show that Jarvis uses it to report whether data feeds and other services are available.
- Use `/api/twin/health` when checking the language-model service before relying on a Jarvis answer.
- Check `/api/jarvis/voice/health` when troubleshooting Jarvis speech output.
- For business-console changes, preserve the `updatedAt` value on each record because the newer record wins when records are merged.

## If something goes wrong

- If Jarvis cannot hear you, check the voice and listening services before changing product settings. [CHECK: the exact health checks and expected responses for each service]
- If Jarvis cannot answer from the language model, check `/api/twin/health`. [CHECK: the statuses that indicate an unavailable model]
- If the business console cannot synchronise changes, check whether `/api/mothership/overlay` is absent or refused. The console continues with local storage when that happens.

## Related

- [Use JARVIS voice and commands](../how-to/use-jarvis-voice-and-commands.md)
- [Handle API errors](../api/handle-api-errors.md)
- [Troubleshoot API connectivity](../troubleshooting/troubleshoot-api-connectivity.md)
- [Manage API jobs](../api/manage-api-jobs.md)
- [Utility agent API overview](../api/api-overview.md)
