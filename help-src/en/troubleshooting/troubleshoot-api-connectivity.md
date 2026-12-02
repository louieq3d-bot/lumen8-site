---
title: "Troubleshoot API connectivity"
description: "Diagnose API, server, quota, browser network and JARVIS voice failures in Lumen8."
product: lumen8
lang: en
section: troubleshooting
slug: troubleshoot-api-connectivity
status: needs-review
check_markers: 4
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# Troubleshoot API connectivity

Use this guide when an API request fails, a service is unavailable, or JARVIS cannot access its voice or web-search services.

## Before you start

Identify the failing request and record:

- The endpoint or tool you called.
- The HTTP status code, if one was returned.
- The response body or visible error message.
- Whether the failure affects every request or only one product.
- Whether JARVIS is affected as well as typed API requests.

Lumen8 provides system health information through `GET /api/system/status`. When available from the app server, `GET /api/system/requests` provides recent request information.

The system status check reports the app server, the Genesis/GOB sidecar, AI services and outside data APIs. It also indicates which products are affected by a failure.

## Diagnose an unavailable API service

1. Open the Home page and select **System status**.
2. Check the overall state and the affected service.
3. Review **Map of servers and data sources** to identify the failed connection.
4. Review **Last checks** for the service response time and recent checks.
5. Check whether the failure affects only one product or several.

Common service-specific messages include:

- **Engineering server not reachable**: the engineering or Genesis-backed functions are unavailable.
- **Genesis server offline**: building footprints, the 3D world and some engineering exports are unavailable.
- **GOB fetch failed** or **GOB server offline**: Google Open Buildings data could not be loaded.
- **Solver: offline**: the relevant solver cannot run.
- **App server offline**: browser requests to the app server cannot complete.

If the system status reports that an outside API is down, wait for that service to recover before retrying. Repeated requests can consume daily or hourly quotas.

## Check failed authentication

1. Confirm that the request includes the authentication required by the endpoint. [CHECK: the required authentication scheme and header name for this endpoint]
2. Check that the credential has not expired or been revoked.
3. Retry once with a freshly issued credential.
4. Call `GET /api/system/status` to confirm that authentication is not being rejected by the app server as a whole.
5. If authentication succeeds for one endpoint but fails for another, check that endpoint's required scope. [CHECK: endpoint scopes are not listed in the available facts]

## Check server health

1. Run `GET /api/system/status`.
2. Review the overall state, affected services and response times.
3. If the app server is healthy but one dependent service is down, treat the failure as service-specific.
4. If the app server is down, retry the API request after its status changes.
5. Use `GET /api/system/requests` to inspect recent app-server requests, including 4xx and 5xx responses and response times.

A recent request log is only available when the app server provides it. The message **The request log is not available from this app server** means that this diagnostic view is unavailable.

## Resolve request limits

1. Read the error response for the relevant quota message.
2. Stop repeated submissions to the affected service.
3. Wait until the stated quota resets.
4. Retry with a smaller or more focused request where supported. [CHECK: supported pagination, batching and request-size limits]
5. Use the alternative source named in the error, when one is provided.

Examples of limit messages include:

- **The daily quota is used up: try again tomorrow, or use NASA POWER / PVGIS.**
- **The hourly quota is used up: try again within the hour.**
- **Minutely / Hourly / Daily API request limit exceeded.**

Do not treat a quota response as a server outage. The service may remain available for other request types.

## Troubleshoot browser-side voice problems

### Microphone access is blocked

1. Open the browser's site permissions.
2. Allow microphone access for `127.0.0.1`.
3. Reload Lumen8.
4. Start the microphone again.

### No microphone was detected

1. Connect or enable the microphone in the operating system's sound settings.
2. Check that the browser is allowed to use it.
3. Return to Lumen8 and start the microphone again.

### Speech recognition is unavailable

If the message **Speech recognition is not available in this browser** appears, typed commands and spoken responses remain active. Use the **Send command** field for typed commands.

JARVIS also supports these browser-side paths:

- **Self-hosted · Parakeet on VPS6 (fastest)**
- **Self-hosted · Whisper turbo on VPS6**
- **Embedded-browser fallback · Vosk offline**
- **Vosk · default Windows microphone**

If no microphone is detected, connect the microphone before trying again.

### Voice is not audible

If **Kokoro on VPS6 is not answering — replies stay on screen until it is back** appears, the reply remains visible on screen. Check the service status and retry when the voice service recovers.

JARVIS checks voice health through:

- `GET /api/jarvis/voice/health`

## Troubleshoot browser-side network problems

1. Check the browser's connection to the app server.
2. Open `GET /api/system/status` in the browser. [CHECK: whether this route requires authentication when opened directly]
3. Check whether satellite imagery, weather data or other outside APIs are degraded.
4. If a route returns a 4xx or 5xx response, use `GET /api/system/requests` to review the request and response time.
5. Retry after the affected service recovers.

If the message **I couldn't reach the web just now (HTTP 502)** appears, the web-search path did not return usable results. JARVIS can answer from web results only when the search succeeds, and it must ask before searching.

## Interpret common errors

| Message | Meaning | Next step |
|---|---|---|
| **Connection failed** | The browser could not complete the request. | Check the system status and browser network connection. |
| **Failed to fetch** | The request failed before a usable response was returned. | Check connectivity and the affected service. |
| **AI model unavailable - answered from the rules engine** | The language model was unavailable, so a deterministic answer was used. | Check the AI service status. |
| **AI model unavailable - drafted from templates** | The language model was unavailable, so a template draft was used. | Check the AI service status. |
| **Could not parse model response · try again** | The model response did not match the expected format. | Retry once. |
| **The daily quota is used up** | A daily service limit has been reached. | Wait for the daily reset. |
| **The hourly quota is used up** | An hourly service limit has been reached. | Wait for the hourly reset. |
| **Minutely / Hourly / Daily API request limit exceeded** | The request exceeded the service's allowance. | Stop retries and wait for the applicable reset. |
| **Solver: offline** | The solver service is unavailable. | Check the system status. |
| **Genesis server offline** | Genesis-backed building and 3D functions are unavailable. | Check the system status and start the required server. |
| **GOB fetch failed** | Building footprint data could not be fetched. | Check the Genesis and network status. |
| **I couldn't reach the web just now (HTTP 502)** | The web-search path returned an unavailable response. | Check system status and retry later. |
| **Microphone access is blocked** | The browser denied microphone permission. | Allow microphone access for `127.0.0.1`. |
| **No microphone was detected** | The operating system or browser could not access a microphone. | Connect or enable the microphone. |
| **Speech recognition is not available in this browser** | Browser speech recognition is unavailable. | Use typed commands or a supported self-hosted/offline input path. |
| **Kokoro on VPS6 is not answering** | Spoken output is unavailable. | Read the on-screen reply and check voice health. |

## If something still goes wrong

- Record the endpoint, request time, status code and response body.
- Compare the service state with the time of the failed request.
- Try a typed command to separate browser input problems from API failures.
- Check whether another product using the same service works.
- Check whether the failure persists after the affected service recovers.

## Related

- [Handle API errors](../api/handle-api-errors.md)
- [Use the Lumen8 API](../api/use-the-api.md)
- [Troubleshoot missing or stale data](../troubleshooting/troubleshoot-missing-or-stale-data.md)
- [Use JARVIS voice and commands](../how-to/use-jarvis-voice-and-commands.md)
- [Troubleshoot generation and 3D errors](../troubleshooting/troubleshoot-generation-and-3d-errors.md)
