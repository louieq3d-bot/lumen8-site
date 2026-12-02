---
title: "changelog: see the engine version and what changed"
description: "Reference page for the `changelog` tool, which returns the running engine version, runnable releases and what changed in each release."
product: lumen8
lang: en
section: api
slug: tool-changelog
status: needs-review
check_markers: 2
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# changelog: see the engine version and what changed
The `changelog` tool reports the engine that is running now and what changed in each release that moves results. Every design records the release that produced it, so you can compare a stored design against the current engine.

## What it does

- Returns the **running** engine release and its commit.
- Lists the releases that can still be run on the server, each with its release name and commit.
- Returns the full **changelog**: what changed in each release.
- Returns the replay rule: pass `engine_version` set to one of `runnable_releases` to run on that release's own code. The deploy keeps the last few releases on disk.

## Method and path

`changelog` is a tool operation. Call it over either interface:

- **MCP**: `POST https://api.lumen8.ai/mcp`
- **REST**: `POST /v1/tools/changelog`

The REST route `GET /v1/changelog` also returns the running engine and the releases.

## Authentication and scope

- **Auth**: `Authorization: Bearer l8_live_…` on every call, or `X-API-Key` as an alternative.
- **Scope**: the operation's scope is `null`, so no specific scope is required. [CHECK: what is unknown — whether a key without tool access can call this operation.]

## Parameters

The operation takes no arguments.

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| — | — | — | — | The operation has no input fields. |

## Request example

```bash
curl -H "Authorization: Bearer $LUMEN8_KEY" \
     https://api.lumen8.ai/v1/tools/changelog
```

## Response example

Built from the response shape only:

```json
{
  "running": { "release": "v19", "commit": "41ed660e" },
  "runnable_releases": [
    { "release": "v19", "commit": "41ed660e" }
  ],
  "releases": [],
  "replay": "pass engine_version = one of runnable_releases to run on that release's own code; the deploy keeps the last few releases on disk"
}
```

## Errors

- A request the engine would refuse is validated before queuing and returns HTTP 400.
- Every response carries `X-Request-Id`, `X-RateLimit-Limit`, `X-RateLimit-Remaining` and `X-RateLimit-Reset`, plus `X-Lumen8-Engine`.
- Errors carry `request_id`.
- [CHECK: what is unknown — the specific error codes this operation can return. The operation declares no input, so the only documented failure paths are authentication, rate limiting and transport errors.]

## Related

- [get_schema](../api/tool-get-schema.md)
- [whoami](../api/tool-whoami.md)
- [run_design](../api/tool-run-design.md)
- [rerun_design](../api/tool-rerun-design.md)
- [/v1 (meta routes)](../api/rest-v1-meta-routes.md)
