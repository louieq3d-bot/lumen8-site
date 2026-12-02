---
title: "optimise_plant: search design options for the best solar plant"
description: "Reference for optimise_plant, which searches design axes and returns an asynchronous job for the winning design."
product: lumen8
lang: en
section: api
slug: tool-optimise-plant
status: needs-review
check_markers: 0
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# optimise_plant: search design options for the best solar plant
The `optimise_plant` operation searches design axes for the best value of one objective. It uses a stratified screen, surrogate refinement and a neighbourhood polish. Each evaluation is a full engine run.

The operation returns a job that you can poll with `get_job`. Its progress includes `evaluated_so_far`, which contains the designs measured so far. If the search fails, these partial results remain available.

## Method and path

- **Tool name:** `optimise_plant`
- **MCP:** `POST https://api.lumen8.ai/mcp`
- **REST:** `POST /v1/tools/optimise_plant`

## Authentication and scope

Include an API key on every request:

```http
Authorization: Bearer l8_live_…
```

You can use `X-API-Key` instead.

## Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `site_id` | Body | String | Yes | Identifier of the site to optimise. |
| `base_design` | Body | Object | No | Base design used for the search. |
| `axes` | Body | Array | Yes | Design axes to search. Provide between 1 and 6 items. |
| `axes[].axis` | Body | String | Yes | One of `gcr`, `dc_ac`, `target_mwp`, `structure`, `bess_mw`, `bess_h`, `tariff`, `wacc` or `debt_frac`. `row_rotation` is also searchable. |
| `axes[].min` | Body | Number | No | Lower value for the axis range. |
| `axes[].max` | Body | Number | No | Upper value for the axis range. |
| `axes[].step` | Body | Number | No | Step used within the axis range. |
| `axes[].values` | Body | Array | No | Levels to search for a categorical axis such as `structure`. Only these levels are evaluated. |
| `axes[].levels` | Body | Array | No | Alias of `values`. |
| `objective` | Body | String | No | One of `lcoe`, `project_irr`, `equity_irr`, `npv`, `dscr_min`, `mwp`, `specific_yield` or `capex_per_wp`. |
| `budget` | Body | Integer | No | Number of engine evaluations to spend. Default: 24. |
| `ac_limit_mw` | Body | Number | No | Reject designs above this AC capacity. |
| `dscr_min` | Body | Number | No | Reject designs whose minimum DSCR is below this value. |
| `firm_availability_min` | Body | Number | No | Reject designs whose firm-block availability is below this value. This requires `base_design.firm`. |
| `tier` | Body | Enum | No | Design tier. The operation uses `interactive` when this is omitted. |
| `name` | Body | String | No | Name for the optimisation run. |
| `engine_version` | Body | String | No | Engine release to use. |
| `callback_url` | Body | String | No | HTTPS callback URL for the finished job. |
| `webhook_url` | Body | String | No | HTTPS webhook URL for the finished job. |
| `idempotency_key` | Body | String | No | Idempotency key for the request. |
| `wait_s` | Body | Number | No | Time to wait inline before returning the job. |

Axis ranges default to the optimiser catalogue.

## Request example

```bash
curl -X POST "https://api.lumen8.ai/v1/tools/optimise_plant" \
  -H "Authorization: Bearer $LUMEN8_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "site_id": "site_…",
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
    "id": "job_…",
    "status": "queued",
    "done": false,
    "progress": {
      "evaluated_so_far": 0
    }
  }
}
```

Poll the job with `get_job`. The operation runs the winning design in full and saves it as a design. The final response includes `best_design_id` and `best_summary`.

## Errors

The request is validated before it is queued. A request the engine would refuse returns HTTP 400 and is not queued.

Relevant documented error codes include:

- `OUT_OF_MEMORY`: the run used more memory than this job's allowance.
- `STALLED`: the job made no progress for 8 minutes.

Other API errors include:

- HTTP 409 when `engine_version` does not match the running engine, or when an idempotency key is reused with a different request body.
- HTTP 429 with `QUEUE_FULL` when queue limits are exceeded.

## Tips

- Use `objective` to define the result to optimise. For example, use `lcoe` or `equity_irr`.
- For a categorical axis such as `structure`, use `values` or `levels` to limit evaluation to known catalogue structures.
- Each evaluation is a full engine run.
- Searches using only `bess_mw`, `bess_h`, `tariff`, `wacc` or `debt_frac` have a reduced expected run time.
- Set `ac_limit_mw` to reject designs above an AC capacity limit.
- Set `dscr_min` to reject designs below a minimum DSCR.
- Set `firm_availability_min` only when the base design includes `firm` and the search must meet the firm block.

## Related

- [Use the Lumen8 API](../api/use-the-api.md)
- [Manage API jobs](../api/manage-api-jobs.md)
- [Handle API errors](../api/handle-api-errors.md)
- [get_job](../api/tool-get-job.md)
- [list_catalog](../api/tool-list-catalog.md)
