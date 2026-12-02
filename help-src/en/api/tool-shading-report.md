---
title: "shading_report: get a design's shading losses"
description: "Reference page for the shading_report tool, which returns a design's loss chain, horizon profile and near-shading method."
product: lumen8
lang: en
section: api
slug: tool-shading-report
status: review
check_markers: 0
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# shading_report: get a design's shading losses
The `shading_report` tool returns the loss chain from irradiance to grid for a completed utility design. It also reports the applied far-horizon skyline, the local terrain horizon, tracking information, and the method used to model near shading.

## Method and path

- **MCP tool:** `shading_report`
- **REST method:** `GET`
- **REST path:** `/v1/designs/{design_id}/shading`
- **Tool endpoint:** `POST /v1/tools/shading_report`

## Authentication and scope

Authenticate every request with either:

```http
Authorization: Bearer l8_live_…
```

or:

```http
X-API-Key: l8_live_…
```

Required scope: `design:read`

The design must belong to the organisation associated with the API key.

## Parameters

| Name | In | Type | Required | Description |
|---|---|---|---|---|
| `design_id` | Path or JSON body | String | Yes | Identifier of the design to inspect. The REST route accepts a design ID beginning with `des_`. |

## Request example

```bash
curl -H "Authorization: Bearer $L8_API_KEY" \
  "https://api.lumen8.ai/v1/designs/des_example/shading"
```

MCP and direct tool calls use the same argument:

```json
{
  "design_id": "des_example"
}
```

## Response example

```json
{
  "design_id": "des_example",
  "tier": "standard",
  "losses": [
    {
      "id": "horizon",
      "loss_pct": 0.8
    }
  ],
  "pr": 82.4,
  "near_shading": {
    "basis": "row-aware view-factor model",
    "linear_shading_pct": 1.2,
    "electrical_effect_applied": true,
    "note": "Near shading is applied to the yield calculation."
  },
  "tracking": null,
  "horizon": {
    "source": "…",
    "applied": true,
    "max_deg": 10,
    "azimuth_convention": "compass, 0 = north, 90 = east",
    "step_deg": 7.5,
    "profile_deg": [0, 1, 2],
    "energy_loss_pct": 0.8
  },
  "local_terrain_horizon": {
    "step_deg": 1,
    "max_deg": 8,
    "profile_deg": [0, 1, 2]
  },
  "three_d_scene": "export_design format pvsyst_dae gives the 3D table + terrain scene for an independent ray-traced check (PVsyst near-shading, Blender)"
}
```

The actual response depends on the stored design. Optional sections can be `null` or report that a profile was unavailable.

## Returned information

### Loss chain

`losses` contains the design’s reported energy losses. The report can cover transposition, horizon, near shading, incident-angle modifier, soiling, temperature, mismatch, wiring, inverter efficiency, clipping, transformer losses and availability.

`pr` is the design’s performance ratio.

### Near shading

`near_shading` reports:

- the modelling basis;
- the linear shading percentage;
- whether the electrical effect was applied;
- an explanatory note.

When ray tracing is available, its beam shadow replaces the view-factor beam. Otherwise, the design can report `SHADING_LOCAL`.

### Far-horizon profile

`horizon` describes the terrain skyline applied during yield modelling:

- the data source;
- whether it was applied;
- its maximum horizon angle;
- the compass azimuth convention;
- the profile step;
- sampled horizon angles;
- the associated energy loss.

If no far horizon was fetched, the response can state that the far horizon was not fetched because the horizon service was unavailable or the design predates it.

### Local terrain horizon

`local_terrain_horizon` contains the local horizon profile when terrain data is available. It includes the angular step, maximum angle and sampled profile.

### Tracking and independent checking

`tracking` contains the tracking-related yield data when available.

The `pvsyst_dae` export provides the 3D table and terrain scene for an independent ray-traced check in PVsyst or Blender.

## Errors

- A request without a valid API key is refused by authentication.
- A request without the `design:read` scope is refused by authorisation.
- A design that does not exist or does not belong to the key’s organisation is not returned.
- A malformed or missing `design_id` is rejected as an invalid request.

## Related

- [export_design](../api/tool-export-design.md)
- [get_design](../api/tool-get-design.md)
- [Use the Lumen8 API](../api/use-the-api.md)
- [Handle API errors](../api/handle-api-errors.md)
