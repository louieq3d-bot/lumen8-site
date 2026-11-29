---
title: "Utility agent API overview"
description: "REST and MCP endpoints for designing utility-scale solar plants, with bearer-key authentication, async jobs and signed export links."
product: lumen8
lang: en
section: api
slug: api-overview
status: review
check_markers: 1
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Utility agent API overview

The Lumen8 Utility API lets an outside agent design utility-scale PV and BESS plants. You send a site boundary, and the engine returns the plant layout, energy results, financial results, drawings and the grid context around the site.

Two interfaces share one tool registry. Every tool is available through both, and the arguments are identical.

- **MCP** — Streamable HTTP, stateless JSON: `POST https://api.lumen8.ai/mcp`
- **REST** — `https://api.lumen8.ai/v1/...`

## Base URL and authentication

| Item | Value |
| --- | --- |
| REST base | `https://api.lumen8.ai/v1` |
| MCP endpoint | `https://api.lumen8.ai/mcp` |
| Status (no key) | `GET /v1/status` |
| Tool list | `GET /v1/tools` |
| OpenAPI document | `GET /v1/openapi.json` |
| Changelog | `GET /v1/changelog` |

Every call needs your key. Send it as a bearer token, or as the API key header:

```
Authorization: Bearer l8_live_…
```

or

```
X-API-Key: …
```

`whoami` returns your key, scopes, limits, today's usage, your webhook secret and the engine version. Keys are stored as SHA-256 hashes. Sites, designs and jobs belong to the key's organisation: keys in one organisation share the work, and other organisations cannot see it.

Per key, `daily_runs` counts billable `run_design` and `optimise_plant` calls per UTC day (default 200), and `rate_per_min` is the default 60.

## Scopes and organisation

[CHECK: the API facts do not list the named scopes returned by `whoami`.]

Each key belongs to an organisation. Jobs, sites and designs are scoped to that organisation, and keys from another organisation cannot see them.

## Conventions

**Response headers.** Every response carries `X-Request-Id` (your value is echoed), `X-RateLimit-Limit`, `X-RateLimit-Remaining`, `X-RateLimit-Reset` and `X-Lumen8-Engine`. Errors carry `request_id`.

**Unknown fields are rejected.** A request containing a field the schema does not define is refused.

**Validation before queuing.** A request the engine would refuse returns HTTP 400 immediately and is never queued.

**Jobs.** A design run is asynchronous. A job ends `succeeded`, `partial`, `failed` or `cancelled`, and `done` is true for all four, so loop on `done`. `failed_stage` names the stage that failed. `partial` means the numbers stand but something is missing, such as a failed drawing export or a degraded input.

**Timeouts and retries.** Each job's time limit is five times its expected run time (`expected_run_s`: 4–20 minutes, optimiser 10–120 minutes). A job with no progress for eight minutes is retried once, then fails with `STALLED`.

**Memory.** Each job runs in its own process with a memory limit sized to the plant. A run that exceeds it fails on its own with `OUT_OF_MEMORY`.

**Queue limits.** At most 20 queued jobs per organisation and 100 in total. Beyond that you get HTTP 429 with `QUEUE_FULL` and a `Retry-After` header.

**Idempotency.** An `Idempotency-Key` header returns the same job for the same request within 24 hours, and returns 409 if the key was reused with a different body.

**Callbacks.** A `callback_url` (https, public host) receives the finished job as a POST, signed with `X-Lumen8-Signature: t=<unix>,v1=<hex HMAC-SHA256 of "<t>.<body>">`, keyed with the `whoami.webhook_secret`.

**Versioning.** Every design records `engine.release` and `engine.commit`. Pass `engine_version` to refuse a silent change; the request returns HTTP 409 if the server runs another engine.

**Limits.** Indonesia (PLN) only — a boundary outside Indonesia is refused. Site area is accepted between 0.5 and 5,000 hectares.

## Operations

### Site and grid

| Tool | What it does |
| --- | --- |
| `create_site` | Accepts a KMZ (`kmz_base64`), KML or GeoJSON boundary and returns a `site_id`, area, province and kabupaten, and the nearest grid. |
| `update_site` | Renames a site or changes its currency. |
| `delete_site` | Deletes a site; refused while a job on it is active. |
| `list_sites` | Lists the sites you have. |
| `get_site` | Returns one site. |
| `grid_context` | Returns the Gridfinder MV network, OSM substations, plants and HV lines, WRI plants as a GeoJSON overlay, distances to the nearest of each, and PLN RUPTL plans for the province. |

### Catalogue and schema

| Tool | What it does |
| --- | --- |
| `list_catalog` | Modules, inverters, structures, optimiser axes, objectives and export formats. |
| `get_schema` | The full design schema, with each field's full description. The MCP `tools/list` carries a short form. |
| `changelog` | The engine version and what changed per release. |

### Running a design

| Tool | What it does |
| --- | --- |
| `run_design` | Runs the full 10-stage engine run as an async job. `wait_s` of 55 or less waits inline; a run takes about 15–40 seconds at interactive tier. |
| `optimise_plant` | Searches up to six axes (gcr, dc_ac, target_mwp, structure, bess_mw, bess_h, tariff, wacc, debt_frac) for lcoe, irr, npv or dscr, then runs the winner in full. |
| `run_batch` | Runs 2–20 variants on one site in one job through one pipeline; unchanged stages are reused, so storage and finance variants cost seconds each. `result.variants` is the comparison table. |
| `rerun_design` | Runs a stored design's request again on the current engine. `result.diff` shows how each headline number moved. |
| `validate_design` | Dry run: every check a job would make, in under a second. Returns the resolved inputs, notes and the expected run time. Not billable. |

### Jobs

| Tool | What it does |
| --- | --- |
| `get_job` | Polls a job. `wait_s` long-polls. |
| `cancel_job` | Stops a job. |
| `list_jobs` | Lists your jobs, newest first. `status: "active"` means queued or running — use it to find a lost job id and cancel it. |

### Results and exports

| Tool | What it does |
| --- | --- |
| `get_design` | Returns a design with its KPI sheet and raw stage output. |
| `list_designs` | Lists your designs. |
| `compare_designs` | Returns a side-by-side table of designs. |
| `shading_report` | Returns the loss chain, the horizon profile and how near shading was modelled. |
| `export_design` | Returns signed one-hour download links for the export formats below. |
| `upload_weather` | Uploads your own hourly weather file (TMY3, SAM CSV, Solargis CSV, PVsyst CSV or MET), parsed and validated. Run on it with `design.resource.weather_id`. |
| `size_storage` | Sizes a battery against the design inputs. |

### Account

| Tool | What it does |
| --- | --- |
| `whoami` | Key, scopes, limits, today's usage, webhook secret and engine version. |

## Export formats

`export_design` returns signed one-hour download links in these formats.

| Format | Content |
| --- | --- |
| `layout_geojson` | Layout as GeoJSON. |
| `layout_kmz` | Layout as KMZ for Google Earth. |
| `layout_svg` | A map for a chat reply. |
| `dxf` | Drawing exchange file. |
| `sld_svg` | Single-line diagram. |
| `pvsyst_dae` | 3D scene, Z-up ENU and georeferenced. |
| `pvsyst_met` | PVsyst meteorological file. |
| `sam_json` | SAM case. |
| `landxml` | LandXML layout. |
| `boq_csv` | Bill of materials as CSV. |
| `boq_xlsx` | Bill of materials as XLSX. |
| `cashflow_xlsx` | Cash flow with live formulas. |
| `hourly_csv` | 8,760 hours: weather, POA, cell temperature, DC/AC, clipping, battery flows and state of charge, export at the connection point, firm shortfall, price and revenue. |
| `cashflow_csv` | Cash flow as CSV. |
| `report_html` / `report_html_id` | Design report, in English or Indonesian, printable to PDF. |
| `summary_json` | Summary of the design. |

## Request example

```bash
K="Authorization: Bearer $LUMEN8_KEY"
curl -H "$K" https://api.lumen8.ai/v1/sites/site_…/grid?radius_km=20
```

```bash
curl -H "$K" -H "Content-Type: application/json" -X POST https://api.lumen8.ai/v1/sites/site_…/designs \
     -d '{"design":{"export_limit_mw":20,"bess":{"power_mw":10,"duration_h":4},"finance":{"tariff_per_kwh":0.0695}},"wait_s":50}'
```

```bash
curl -H "$K" "https://api.lumen8.ai/v1/jobs/job_…?wait_s=50"
```

```bash
curl -H "$K" https://api.lumen8.ai/v1/designs/des_…
```

## Errors

| Condition | Result |
| --- | --- |
| Request the engine would refuse | HTTP 400, returned before the job is queued |
| Unknown field in a request | HTTP 400 |
| Queue limit reached | HTTP 429 `QUEUE_FULL` with `Retry-After` |
| `engine_version` does not match the running engine | HTTP 409 |
| Idempotency key reused with a different body | HTTP 409 |
| Job exceeds its memory limit | Job fails with `OUT_OF_MEMORY` |
| Job makes no progress for eight minutes | Job retried once, then fails `STALLED` |
| Design contains strings outside the module and inverter voltage window | Fails with `STRING_LENGTH_OUT_OF_RANGE` unless `allow_invalid_strings` is set |
| No terrain available | Fails with `TERRAIN_UNAVAILABLE` unless `terrain.allow_flat` is true |
| Grid connection mixes submarine and underground kilometres beyond the line length | Refused |
| Stated connection voltage far above what the plant needs | Warning `GENTIE_VOLTAGE_OVERSIZED` |
| Cluster ray-caster not reachable | The run says `SHADING_LOCAL` and falls back to the analytic view factor |
| NASA POWER unavailable | The run uses ERA5 and says `SATELLITE_UNAVAILABLE` |
| PVGIS far horizon unavailable | The run says `FAR_HORIZON_UNAVAILABLE` and models a flat horizon |
| Rain record unavailable | Soiling falls back to a flat 2 % with `RAIN_UNAVAILABLE` |
| Albedo fetch fails, or the centroid falls on water | The run reports `ALBEDO_UNAVAILABLE` and uses 0.20 |

## Design inputs

The `design` object is entirely optional. Omitted fields take the engine defaults.

| Field | Purpose |
| --- | --- |
| `module_id`, `inverter_id`, `structure_id` | Catalogue selection. |
| `module`, `inverter`, `structure` | Custom datasheets instead of a catalogue id. |
| `dc_target_mwp` | Cap on installed DC; omit to pack the land. |
| `ac_capacity_mw` | Inverter AC capacity target. |
| `dc_ac_ratio` | DC to AC ratio, 0.8 to 2.0. |
| `gcr` | Ground coverage ratio, which sets the row pitch. |
| `export_limit_mw` | Grid export limit at the point of interconnection; clipping and BESS dispatch respect it. |
| `mv_voltage_kv` | MV collection voltage. PLN distribution is 20 kV. |
| `string_min_temp_c` | Coldest ambient for string sizing. Defaults to the lowest hourly temperature in the site's weather archive less 2 K. |
| `allow_invalid_strings` | Runs a design whose strings fall outside the voltage window. Default false. |
| `lv_station_kva` | LV/MV transformer station rating ceiling for string inverters. |
| `bess` | Battery: power, duration or energy, depth of discharge, round-trip efficiency, strategy, degradation terms and coupling. |
| `firm` | Firm-delivery commitment: committed MW in a daily window, with foresight and penalty settings. |
| `load` | Captive supply the plant serves first, as 8,760 hourly values or a profile with a peak. |
| `grid_connection` | Connection voltage, route length, route type, circuits and network data. |
| `cost` | Land rate, rate overrides, lump sums, region factor, escalation, construction year and module price basis. |
| `resource` | Weather source, annual GHI, DNI and DHI targets, scaling, decomposition and a `weather_id`. |
| `losses` | Soiling, far horizon, albedo, DC model, mismatch, wiring, transformer and availability settings. |
| `terrain` | Your own survey surface, exclusions, exclusion buffers, auto exclusions and coastal setback. |
| `layout_options` | Row rotation, substation insulation, facilities and strings per combiner. |
| `finance` | Tariff, PPA terms, debt sizing, tax regime, Monte Carlo and other finance inputs. |

## If something goes wrong

- **A design fails at a stage.** Read `failed_stage` and the error code on the job. Stages after the failure carry no numbers.
- **A run reports `SHADING_LOCAL`.** The cluster ray-caster was not reachable, so near shading used the analytic view factor.
- **A run reports `SATELLITE_UNAVAILABLE`.** The weather fell back to ERA5. Set `resource.ghi_kwh_m2_yr` if you have a trusted annual figure.
- **A job returns `partial`.** The numbers stand but something is missing. Check `summary.cost.unpriced_scope` and the job warnings.
- **A design refuses to start.** Run `validate_design` to see every check the engine would make, with the resolved inputs.

## Related

- [Use the Lumen8 API](../api/use-the-api.md)
- [Manage API jobs](../api/manage-api-jobs.md)
- [Handle API errors](../api/handle-api-errors.md)
- [Tool: create_site](../api/tool-create-site.md)
- [Tool: run_design](../api/tool-run-design.md)
