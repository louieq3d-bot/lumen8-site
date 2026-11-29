---
title: "Tool: optimise_plant"
description: "Reference for the optimise_plant operation, which searches plant designs and returns an asynchronous job for the winning design."
product: lumen8
lang: en
section: api
slug: tool-optimise-plant
status: needs-review
check_markers: 2
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Tool: optimise_plant

The `optimise_plant` operation searches design axes for the best value of one objective. It uses a stratified screen, surrogate refinement and a neighbourhood polish. Each evaluation is a full engine run.

The operation returns a job that you can poll with `get_job`. Its progress includes `evaluated_so_far`, so designs measured before a failed search remain available.

## Method and path

- **Tool name:** `optimise_plant`
- **MCP:** `POST https://api.lumen8.ai/mcp`
- **REST:** `POST /v1/tools/optimise_plant`
- **REST resource route:** `POST /v1/sites/{site_id}/optimise`

## Authentication and scope

Include an API key on every request:

```http
Authorization: Bearer l8_live_…
```

You can use `X-API-Key` instead.

The tool metadata lists the scope as `design:write`. [CHECK: is this scope visible to customers?]

The operation is billable.

## Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `site_id` | Body | String | Yes | Identifier of the site to optimise. |
| `base_design` | Body | Object | No | Base design used for the search. |
| `axes` | Body | Array | Yes | Design axes to search. Provide between 1 and 6 items. |
| `axes[].axis` | Body | String | Yes | One of `gcr`, `dc_ac`, `target_mwp`, `structure`, `bess_mw`, `bess_h`, `tariff`, `wacc`, `debt_frac` or `row_rotation`. |
| `axes[].min` | Body | Number | No | Lower value for the axis range. |
| `axes[].max` | Body | Number | No | Upper value for the axis range. |
| `axes[].step` | Body | Number | No | Step used within the axis range. |
| `axes[].values` | Body | Array | No | Levels to search for a categorical axis such as `structure`. Only these levels are evaluated. |
| `axes[].levels` | Body | Array | No | Alias of `values`. |
| `objective` | Body | String | No | One of `lcoe`, `project_irr`, `equity_irr`, `npv`, `dscr_min`, `mwp`, `specific_yield` or `capex_per_wp`. |
| `budget` | Body | Integer | No | Number of engine evaluations to spend. Minimum 8, maximum 120. Default: 24. |
| `ac_limit_mw` | Body | Number | No | Reject designs above this AC capacity. Minimum: 0.1. |
| `dscr_min` | Body | Number | No | Reject designs whose minimum DSCR is below this value. Minimum: 0.5. |
| `firm_availability_min` | Body | Number | No | Reject designs whose firm-block availability is below this value. Range: 0–1. This requires `base_design.firm`; without it, the search may apply a shortfall penalty instead of meeting the block. |
| `tier` | Body | Enum | No | Design tier. The operation uses `interactive` when this is omitted. |
| `name` | Body | String | No | Name for the optimisation run. Maximum length: 120 characters. |
| `engine_version` | Body | String | No | Engine release to use. |
| `callback_url` | Body | String | No | HTTPS callback URL for the finished job. |
| `webhook_url` | Body | String | No | HTTPS webhook URL for the finished job. |
| `idempotency_key` | Body | String | No | Idempotency key for the request. |
| `wait_s` | Body | Number | No | Time to wait inline before returning the job. |

Axis ranges default to the optimiser catalogue, except:

- `target_mwp` scales to the site area or to 0.5–1.5 times the base design's `dc_target_mwp`.
- `bess_mw` ranges up to the export limit.

## Request example

```bash
curl -X POST "https://api.lumen8.ai/v1/tools/optimise_plant" \
  -H "Authorization: Bearer $LUMEN8_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "site_id": "site_abc123",
    "axes": [
      { "axis": "gcr" },
      { "axis": "dc_ac" },
      { "axis": "bess_mw", "min": 0, "max": 50, "step": 10 },
      { "axis": "bess_h", "min": 2, "max": 6 }
    ],
    "objective": "lcoe",
    "budget": 24
  }'
```

## Response example

The operation returns a job. Its progress includes the number of designs evaluated so far.

```json
{
  "job": {
    "id": "job_abc123",
    "status": "queued",
    "done": false,
    "progress": {
      "evaluated_so_far": 0
    }
  }
}
```

Poll the job with `get_job`. The operation runs the winning design in full and saves it as a design.

[CHECK: does the final optimise_plant response expose the winning design and saved design identifier? The available schema does not specify those response fields.]

## Errors

The request is validated before it is queued. A request the engine would refuse returns HTTP 400 and is not queued.

Relevant documented error codes include:

- `OUT_OF_MEMORY`: the job exceeded its memory limit.
- `STALLED`: the job made no progress for 8 minutes after one retry.

Other API errors include:

- HTTP 409 when `engine_version` does not match the running engine, or when an idempotency key is reused with a different request body.
- HTTP 429 with `QUEUE_FULL` when queue limits are exceeded.

## Tips

- Use `objective` to define the result to optimise. For example, use `lcoe` or `equity_irr`.
- For a categorical axis such as `structure`, use `values` or `levels` to limit evaluation to known catalogue structures.
- Each evaluation is a full engine run. On a 50 MWp site, expect about 10–40 seconds per evaluation. On a 500 MWp site, expect 1–3 minutes. Storage-only and finance-only axes are cheaper because the layout is reused.
- Set `ac_limit_mw` to reject designs above an AC capacity limit.
- Set `dscr_min` to reject designs below a minimum DSCR.
- Set `firm_availability_min` only when the base design includes `firm` and the search must meet the firm block.

## Related

- [Use the Lumen8 API](../api/use-the-api.md)
- [Manage API jobs](../api/manage-api-jobs.md)
- [Handle API errors](../api/handle-api-errors.md)
- [Tool: get_job](../api/tool-get-job.md)
- [Tool: list_catalog](../api/tool-list-catalog.md)
