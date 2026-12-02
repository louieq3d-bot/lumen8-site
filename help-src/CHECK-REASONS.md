# lumen8: [CHECK] resolution

12 of 83 hidden EN pages are clean now.

## api/api-overview: still hidden
verdicts: {"fixed": 4, "dropped": 1, "confirmed": 46}
- fact check: "Every call needs your key. Send it as a bearer token, or as the API key header:": The page says every call requires a key, but the code exposes GET /v1/status without a key. It also allows signed export links without a key.
- fact check: "Per key, `daily_runs` counts billable `run_design` and `optimise_plant` calls per UTC day (default 200), and `rate_per_min` is the default 60.": The default daily_runs value and the rate_per_min default are not present in the supplied production evidence; only `rate_per_min` is confirmed as a parameter.
- fact check: "Every response carries `X-Request-Id` (your value is echoed), `X-RateLimit-Limit`, `X-RateLimit-Remaining`, `X-RateLimit-Reset` and `X-Lumen8-Engine`. Errors ca": The code supports the request-id, rate-limit and engine headers and adds request_id to errors, but the supplied evidence does not establish the exact capitalization used by all response headers. This conflicts with the requirement to use the code's exact English/header strings.
- fact check: "**Jobs.** A design run is asynchronous. A job ends `succeeded`, `partial`, `failed` or `cancelled`, and `done` is true for all four, so loop on `done`. `failed_": The production README says `failed_stage` names a stage the results depend on failed or could not run, while `partial` specifically covers missing drawings or an allowed degraded input such as `terrain.allow_flat`. The page generalizes these outcomes without preserving those distinctions.
- fact check: "**Memory.** Each job runs in its own process with a memory limit sized to the plant. A run that exceeds it fails on its own with `OUT_OF_MEMORY`.": The memory behaviour is supported, but the page omits the documented admission condition that jobs only start while they fit the shared memory budget and therefore very large runs can wait for each other.
- fact check: "**Versioning.** Every design records `engine.release` and `engine.commit`. Pass `engine_version` to refuse a silent change; the request returns HTTP 409 if the ": The production evidence says a request naming an engine release kept on the server can run on that release's own code, while the masterplan states that old-engine replay was not implemented. The page presents version pinning only as a mismatch refusal and does not expose this version-dependent behaviour.
- fact check: "`optimise_plant` | Searches up to six axes (gcr, dc_ac, target_mwp, structure, bess_mw, bess_h, tariff, wacc, debt_frac) for lcoe, irr, npv or dscr, then runs t": The page says “up to six axes” but immediately lists nine possible axes, and the supplied code evidence does not establish the exact axis count or that every listed axis is searchable.
- fact check: "`run_batch` | Runs 2–20 variants on one site in one job through one pipeline; unchanged stages are reused, so storage and finance variants cost seconds each. `r": The variant count and reuse behavior are supported, but the absolute claim that storage and finance variants “cost seconds each” is not supported by the supplied evidence.
- fact check: "`validate_design` | Dry run: every check a job would make, in under a second. Returns the resolved inputs, notes and the expected run time. Not billable.": The tool and its outputs are documented, but the exact “in under a second” performance guarantee is not supported by the production code evidence supplied.
- fact check: "`size_storage` | Sizes a battery against the design inputs.": The exact tool description is not present in the supplied production code evidence. The masterplan mentions `size_storage` as a frontier with indicative CAPEX, but not the page's simplified behavior.
- fact check: "`report_html` / `report_html_id` | Design report, in English or Indonesian, printable to PDF.": The evidence supports English `report_html` and Indonesian `report_html_id`, but also states that there is no server-side PDF; printability is inferred rather than an explicit export guarantee.
- fact check: "`module_id`, `inverter_id`, `structure_id` | Catalogue selection.": These exact design-input field names are not supported by the supplied production API code evidence. The evidence instead documents catalogue selection through `list_catalog` and design defaults, but does not establish these three API fields.
- fact check: "`module`, `inverter`, `structure` | Custom datasheets instead of a catalogue id.": The supplied production API evidence does not establish these exact custom-datasheet field names or this replacement behavior.
- fact check: "`dc_ac_ratio` | DC to AC ratio, 0.8 to 2.0.": The numerical range 0.8 to 2.0 is not supported by the supplied production code evidence.
- fact check: "`mv_voltage_kv` | MV collection voltage. PLN distribution is 20 kV.": The production API evidence says the chosen voltage depends on plant size and lists 20, 70, 150 or 275 kV; it does not support the flat statement that PLN distribution is 20 kV.
- fact check: "`losses` | Soiling, far horizon, albedo, DC model, mismatch, wiring, transformer and availability settings.": The evidence places `far_horizon`, `albedo`, `dc_model`, mismatch and wiring at the top-level design level rather than showing that all of these are fields under `losses`; transformer settings and availability are also described separately.
- fact check: "**Queue limits.** At most 20 queued jobs per organisation and 100 in total. Beyond that you get HTTP 429 with `QUEUE_FULL` and a `Retry-After` header.": These limits and the `QUEUE_FULL` response are documented in the production README, but the supplied code evidence does not independently show the queue-limit implementation. The claim is not contradicted and is supported by production documentation included in the evidence.

## api/handle-api-errors: CLEAN
verdicts: {"dropped": 14, "confirmed": 3, "fixed": 4}

## api/manage-api-jobs: still hidden
verdicts: {"confirmed": 4, "uncertain": 33}
- open: [CHECK: required API authentication method and scopes are not provided in the facts.]
- open: [CHECK: verify the job identifier field and the status, result, and cancellation requests in the API documentation.]
- open: [CHECK: accepted job types and submission fields are not provided in the facts.]
- open: [CHECK: verify the submission endpoint in the API documentation.]
- open: [CHECK: verify the job identifier field in the API documentation.]
- open: [CHECK: verify what the submission response contains beyond the identifier.]
- open: [CHECK: verify the status values the job can report.]
- open: [CHECK: verify the recommended polling behaviour and interval.]
- open: [CHECK: verify whether status and result are retrieved through one operation or separate operations.]
- open: [CHECK: verify the result retrieval operation and completed-state condition.]
- open: [CHECK: verify the result field and response schema.]
- open: [CHECK: verify how a completed job with no result is represented and handled.]
- open: [CHECK: verify the failure states and error response format.]
- open: [CHECK: verify the supported recovery procedure for each failure state.]
- open: [CHECK: verify whether resubmission is supported and any retry rules.]
- open: [CHECK: verify whether job-stage information is available and how it should guide retries.]
- open: [CHECK: verify whether concurrent duplicate submissions are prevented or discouraged.]

## api/rest-v1-meta-routes: still hidden
verdicts: {"confirmed": 7, "fixed": 10}
- fact check: "The live service exposes five `GET` routes under `/v1`, plus `GET /v1` itself.": The production code does not expose `GET /v1`; it exposes `GET /` as the meta route. It also exposes five relevant `/v1/*` routes here, but not the claimed `GET /v1`.
- fact check: "`GET /v1/status` and `GET /v1/changelog` do not require a key.": The page omits `GET /v1/health` from the authentication exception in the opening paragraph and later states that health does not require a key. This is internally inconsistent, although the table and code correctly say health is public.
- fact check: "This public route does not include the rate-limit headers.": The code's `limited()` helper is not called for the public status route, but the generic response headers are still applied. The page gives this as an absolute statement about rate-limit headers; however, the code does not attach rate-limit headers to status, so this claim is supported for that route.
- fact check: "`engine` | `string` | Running engine version": The production code returns `engine: engineVersion()`, which is an object containing the running engine metadata, not a string.
- fact check: "`running` | `string` | Engine version currently running": The production code returns `running: engineVersion()`, so this field is an engine-version object rather than a string.
- fact check: "```bash
K="Authorization: Bearer $LUMEN8_KEY"

# Liveness, engine version and job statistics
curl -H "$K" https://api.lumen8.ai/v1/health

# Uptime, starts and ": The examples send an Authorization header to public health, status, and changelog routes even though the page correctly says those routes do not require authentication. The examples are not wrong in the API's behavior, but they unnecessarily imply that a key is needed.
- fact check: "```json
{
  "ok": true,
  "version": "1.0.0",
  "engine": "engine-version-here",
  "jobs": {},
  "booted_at": "2026-11-27T00:00:00.000Z",
  "time": "2026-11-27T": The production code returns `engine: engineVersion()` as an object, and the page's placeholder `engine-version-here` is not a production value. The supplied timestamps and version are also not established by the code evidence.
- fact check: "```json
{
  "running": "engine-version-here",
  "releases": []
}
```": The production code returns `running: engineVersion()` as an object, and the placeholder `engine-version-here` is not a production value.
- fact check: "```json
{
  "tools": [
    {
      "name": "tool-name",
      "title": "Tool title",
      "description": "What the tool does.",
      "scope": "tool-scope",
  ": The response example uses invented tool registry values. The code supports the shape and endpoint template, but the placeholder names and scope are not established production values.
- fact check: "Every response carries `X-Request-Id` and `X-Lumen8-Engine`. Responses that pass through the rate limiter also carry `X-RateLimit-Limit`, `X-RateLimit-Remaining": `X-Lumen8-Engine` is set in the response header object before route handling, so the claim is supported for responses using `send`, but the public `/v1/health` route also does not pass through the rate limiter and should be included in the exception. As written, the sentence implies only status and changelog lack the rate-limit headers.
- fact check: "Use `POST /v1/tools/validate_design` or the equivalent MCP tool to check the inputs before starting a run.": The production code supports the dynamic route `POST /v1/tools/<tool-name>` and the tool registry includes `validate_design`, so this endpoint is supported even though the literal search term `/v1/tools/validate_design` is absent. The claim is supported by the dynamic route and tool registry.
- fact check: "- [Utility agent API overview](../api/api-overview.md)": This link is not in the allowed sitemap, which lists `../api/api-overview.md` under API but not `../api/api-overview.md` relative to this page's location; the page is a `/v1` API page, so the relative target is not an allowed internal link as written.

## api/tool-cancel-job: still hidden
verdicts: {"dropped": 4, "uncertain": 4}
- open: [CHECK: what error is returned for an unknown job ID?]
- open: [CHECK: what does `cancel_job` return when the job is already in a terminal state?]

## api/tool-changelog: still hidden
verdicts: {"uncertain": 4}
- open: [CHECK: what is unknown — whether a key without tool access can call this operation.]
- open: [CHECK: what is unknown — the specific error codes this operation can return. The operation declares no input, so the only documented failure paths are authentication, rate limiting and transport errors.]

## api/tool-compare-designs: still hidden
verdicts: {"dropped": 6, "fixed": 6, "confirmed": 1}
- fact check: "The `compare_designs` operation returns headline KPIs for stored utility-scale designs in one table. It compares specific yield, PR, CAPEX per Wp, project IRR, ": The provided evidence supports compare_designs and its side-by-side KPI table, but does not show the exact complete KPI set or the response field names claimed here.
- fact check: "**REST method and path:** `POST /v1/compare`": This endpoint is supported by services/utility-api/server.mjs, but the production evidence search explicitly reports that https://api.lumen8.ai/v1/compare was not found. The host is therefore not established by the evidence.
- fact check: "**MCP path:** `POST /mcp`": The evidence search explicitly says “MCP path” was not found. The README identifies a complete MCP endpoint at https://api.lumen8.ai/mcp, but does not establish that POST /mcp is the tool-specific MCP path as stated here.
- fact check: "**Tool path:** `POST /v1/tools/compare_designs` (generic tool route; the dedicated endpoint is `POST /v1/compare`)": The generic POST /v1/tools/<name> route is supported in code, so POST /v1/tools/compare_designs is valid; however, the evidence search explicitly reports that this literal path was not found anywhere in the code. The dedicated POST /v1/compare endpoint is directly supported.
- fact check: "A missing NPV amount is returned as `null`. A missing BESS annual discharge is also returned as `null`.": The response behavior for missing NPV and BESS annual-discharge values is not shown in the supplied production code or facts.
- fact check: "```json
{
  "designs": [
    {
      "specific_yield": 1420.5,
      "pr": 0.81,
      "capex_per_wp": 0.62,
      "project_irr": 0.12,
      "npv": 850000,
   ": The supplied evidence confirms compare_designs and some related field names, but does not show that the response is wrapped in a `designs` array or that the rows use exactly these field names. The sample IDs are also unsupported placeholders, while the evidence specifically did not find des_example_one or des_example_two.

## api/tool-get-design: still hidden
verdicts: {"uncertain": 4}
- open: [CHECK: unsourced figure]
- open: [CHECK: unsourced figure]
- open: [CHECK: unsourced figure]

## api/tool-get-job: still hidden
verdicts: {"fixed": 6, "dropped": 1}
- open: [CHECK: what status value does the live job response use while it is running?]
- open: [CHECK: what is the maximum wait for `get_job`?]

## api/tool-get-schema: still hidden
verdicts: {"dropped": 8, "uncertain": 9, "fixed": 1}
- fact check: "**REST:** `POST /v1/tools/get_schema`": The production-code search found no `/v1/tools/get_schema` or `POST /v1/tools/get_schema` endpoint. Although `get_schema` is supported, this exact REST method and path are not evidenced.
- fact check: "curl -X POST "https://api.lumen8.ai/v1/tools/get_schema" \": The production-code search found no `https://api.lumen8.ai/v1/tools/get_schema` endpoint, so this request URL and POST method are unsupported.
- fact check: "| `part` | body | string | No | One sub-object only, such as `bess` or `finance`. Valid values are the property names in the design schema. Omit it to return th": The supplied evidence confirms the `get_schema` tool and design schema, but does not show a `part` parameter or any sub-schema selection behavior. The exact parameter definition is unsupported.

## api/tool-get-site: still hidden
verdicts: {"uncertain": 3, "fixed": 1}
- open: [CHECK: The complete `siteView` response schema is not provided.]
- open: [CHECK: The exact HTTP status and error code for a missing, invalid, or organisation-mismatched site identifier are not provided.]

## api/tool-grid-context: still hidden
verdicts: {"uncertain": 5, "confirmed": 1}
- open: [CHECK: exact layer names are not listed in the supplied operation facts.]
- open: [CHECK: unsourced figure]
- open: [CHECK: What is the complete response schema, including all top-level field names and feature properties?]

## api/tool-list-catalog: still hidden
verdicts: {"uncertain": 3, "dropped": 1}
- open: [CHECK: what HTTP status codes and error body are returned for an invalid `section`?]

## api/tool-list-designs: still hidden
verdicts: {"confirmed": 3, "dropped": 20, "fixed": 7}
- fact check: "Each entry carries the design identifier, its site, tier, creation time, run outcome and headline plant, energy and finance figures.": The response example shows no run-outcome field, and the response-fields list does not include one. The only fields the code shows for list_designs are design_id/site_id/tier/limit style identifiers; there is no evidence of a 'run outcome' (status) field in the list_designs summary.
- fact check: "**Tool endpoint:** `POST /v1/tools/list_designs`": The searched evidence explicitly lists '/v1/tools/list_designs' and 'POST /v1/tools/list_designs' as NOT FOUND ANYWHERE IN THE CODE; no tool registry entry for list_designs is shown, and the server only routes POST /v1/tools/<name> for registered tools.
- fact check: "**REST:** `GET /v1/designs`": The evidence marks 'GET /v1/designs' as not found (only the resource-style route list in server.mjs shows /v1/designs in one place, but the searched-term summary lists it under NOT FOUND ANYWHERE IN THE CODE). The supported form in the code is the tool endpoint; the page's REST path as stated cannot be confirmed.
- fact check: "| `site_id` | query | string | No | Return only designs for this site. Omit it to list designs for every site. |": Parameter support for site_id filtering is not evidenced: the code shows site_id/limit being forwarded for list_sites and list_jobs, but the searched terms do not show site_id as a list_designs argument.
- fact check: "curl -H "$K" "https://api.lumen8.ai/v1/designs?site_id=site_abc123&limit=10"": Depends on the unconfirmed GET /v1/designs resource route and on site_id filtering for list_designs.
- fact check: ""design_id": "des_9f21c4",": 'des_9f21c4' is listed in the evidence as not found anywhere in the code; the real design id format in the code is des_… with a variable suffix.
- fact check: ""site_id": "site_abc123",": 'site_abc123' is listed as not found anywhere in the code; the code only shows the pattern site_[A-Za-z0-9]+.
- fact check: ""name": "Lombok West",": 'Lombok West' is listed as not found anywhere in the code; the only Lombok reference in code is a diffuse-fraction example. A design name of this kind is not evidenced.
- fact check: ""created_at": "2026-11-27T09:14:22.000Z",": The exact timestamp is listed as not found anywhere in the code; it is an unsourced figure that also coincides with the live-build date, which could read as a real record.
- fact check: ""lcoe": 0.0694,
      "equity_irr": 0.118,
      "capex": 12400000": lcoe and capex are not among the searched/evidenced list_designs fields; the code evidence names equity_irr, dc_mwp, ac_mw, bess_mw, bess_mwh, p50_pv_mwh_yr and delivered_mwh_yr, but no lcoe or capex summary field is evidenced. These numbers are unsourced figures presented as a real response.
- fact check: "- **HTTP 400** — the request contains invalid arguments.": The evidence explicitly marks 'HTTP 400 [CHECK: unsourced figure]' and 'HTTP 401 [CHECK: unsourced figure]' as not found, and the openapi() response map in the code does list 400/401/409/429 for tool routes, but the page asserts these as list_designs-specific behaviours with error codes that are not shown for this tool.
- fact check: "- **HTTP 401** — the API key is missing or invalid (`UNAUTHORIZED`).": 'HTTP 401 [CHECK: unsourced figure]' is flagged as not found in the evidence; the code does return 401 UNAUTHORIZED for missing/invalid keys on /v1 routes and /mcp, but the searched terms mark the 401 figure as unsourced here.

## api/tool-list-jobs: still hidden
verdicts: {"confirmed": 3, "dropped": 10, "fixed": 11, "uncertain": 3}
- fact check: "- **Scope:** `design:read`": The code evidence does not confirm a `design:read` scope for list_jobs. The README says `whoami` returns key scopes, and /v1/tools exposes each tool's `scope`, but the specific scope string `design:read` for list_jobs is not supported by the evidence shown.
- fact check: "Set `limit` to 200 or less when you need a longer history.": No maximum limit of 200 for list_jobs appears in the code evidence; the only numeric limits stated are 20 queued jobs per organisation and 100 in total (queue limits), and `limit` is passed straight through with no documented cap.
- fact check: ""id": "job_…",
      "org": "…",
      "status": "running",
      "site_id": "site_…"": The code evidence does not show the shape of the list_jobs response. The job record shown in jobs.mjs carries `id`, `org`, `key_id`, `kind`, `input`, `site_id`, `status`, `attempts`, `progress`, `created_at`, `expected_run_s` and optional `request_id`/`idempotency_key`, but there is no evidence that the tool result wraps them in a `jobs` array, nor of an `org` field being exposed to the caller.

## api/tool-list-sites: still hidden
verdicts: {"fixed": 3, "dropped": 3}
- open: [CHECK: the validation range and default value are unknown.]

## api/tool-optimise-plant: still hidden
verdicts: {"dropped": 7, "fixed": 18, "confirmed": 14}
- fact check: "**REST:** `POST /v1/tools/optimise_plant`": The documented REST tool route is not supported by the production evidence; the searched route `/v1/tools/optimise_plant` was not found anywhere in the code.
- fact check: "`axes[].axis` | Body | String | Yes | One of `gcr`, `dc_ac`, `target_mwp`, `structure`, `bess_mw`, `bess_h`, `tariff`, `wacc` or `debt_frac`. `row_rotation` is ": The production code does support these axis names, but the page states the route and parameter documentation without evidence that the full request schema, including the listed `site_id`, `axes`, and optional fields, is exposed as documented.
- fact check: "`callback_url` | Body | String | No | HTTPS callback URL for the finished job.": The code supports `callback_url` and `webhook_url` as job arguments, but the production evidence does not establish that both are accepted by the `optimise_plant` tool request schema as documented.
- fact check: "`wait_s` | Body | Number | No | Time to wait inline before returning the job.": The evidence confirms `wait_s` is accepted by the optimiser worker, but does not confirm it as a documented `optimise_plant` request parameter.
- fact check: "The final response includes `best_design_id` and `best_summary`.": The worker returns `best_design_id` and `best_summary` in the successful optimiser result, but the page does not establish that these are exposed in the final response through the documented API operation.

## api/tool-rerun-design: still hidden
verdicts: {"dropped": 12, "fixed": 7, "confirmed": 2, "uncertain": 9}
- fact check: "This operation is asynchronous, like `run_design`. It is billable and requires the `design:write` scope.": The code confirms rerun_design and run_design are asynchronous tools, but the supplied evidence does not establish that rerun_design is billable or requires the `design:write` scope. The route forwards the request to rerun_design without showing its scope, and no shown code states billability.
- fact check: "The key must have the `design:write` scope.": No shown production code or API documentation supports a specific `design:write` scope for rerun_design. The shown `GET /v1/tools` response exposes tool scopes, but the actual rerun_design scope is not included in the evidence.
- fact check: "`wait_s` | Body | number | No | Waits inline for the asynchronous job to finish. The shared wait schema accepts up to 55.": The 55-second limit is supported for run_design, but the evidence does not show that rerun_design accepts `wait_s`. The shown rerun route forwards the body without documenting its rerun_design schema.

## api/tool-run-batch: still hidden
verdicts: {"dropped": 8, "confirmed": 2, "fixed": 12, "uncertain": 3}
- open: [CHECK: How this parameter applies to run_batch is not shown.]

## api/tool-run-design: still hidden
verdicts: {"confirmed": 2, "dropped": 9, "fixed": 5}
- fact check: "**REST**

`POST /v1/tools/run_design`": The documented REST path conflicts with the code evidence: the README shows REST tool calls as `POST /v1/tools/<name>`, but the requested path was explicitly not found in the supplied production search evidence, which found `/v1/tools/run_design` and `https://api.lumen8.ai/v1/tools/run_design` nowhere. The supported site-design endpoint shown in the code is `POST /v1/sites/site_[A-Za-z0-9]+/designs`.
- fact check: "The required scope is `design:write`.": No `design:write` scope is supported by the supplied code evidence; `whoami` returns key scopes, but the actual scope names and required scope for `run_design` are not shown. The claim is unsupported.
- fact check: "This operation is billable.": The code says `validate_design` is not billable, but the supplied evidence does not explicitly establish that `run_design` is billable.
- fact check: "`name` | body | string | No | Name for the design, up to 120 characters.": The 120-character limit is not supported by the supplied production code or facts.
- fact check: "`allow_invalid_strings` | boolean | No | Allows a design whose strings fall outside the module or inverter voltage window.": The code only shows that this option permits a design whose strings are invalid and otherwise fails with `STRING_LENGTH_OUT_OF_RANGE`; it does not support the broader characterization that the strings may fall outside the module or inverter voltage window.
- fact check: "`bess` | object | No | Battery settings. `power_mw: 0` means solar only.": The code supports `power_mw: 0` for no battery, but the surrounding facts state that the UI storage panel keeps BESS disabled until requested and that the storage stage returns `configured: false` with `reason: 'no BESS requested'`. The page's absolute “solar only” wording is not established by the supplied evidence.
- fact check: "`firm` | object | No | Firm grid-delivery commitment. Requires `mw`.": The code supports `firm` with `mw`, `start_h`, and `end_h`, but the supplied evidence does not establish that only `mw` is required or identify the exact required-field behavior. It also states that a firm block and load are different contracts.
- fact check: "`load` | object | No | Captive or contracted on-site load. It needs a battery.": The code explicitly says load needs a battery and that load and firm are different contracts. The term “contracted on-site load” is not supported by the evidence.
- fact check: "`site_hazards` | object | No | Separate hazard checks and warnings for flood depth, basic wind speed, soil class, peak ground acceleration and lightning density": The code documents `site_hazards` as checks and warnings, not costs, with the listed fields; the page's wording is mostly supported, but it omits the explicit code fact that these are checks and warnings rather than costs. This is not itself an unsupported feature, so no issue is required for this claim.

## api/tool-size-storage: still hidden
verdicts: {"dropped": 1, "uncertain": 2}
- open: [CHECK: unsourced figure]
- open: [CHECK: unsourced figure]

## api/tool-whoami: still hidden
verdicts: {"uncertain": 6, "confirmed": 5, "fixed": 3}
- open: [CHECK: is `whoami` exempt from scope requirements?]
- open: [CHECK: what exact fields are returned in the `jobs` object?]
- open: [CHECK: exact HTTP status and error code for authentication failures.]

## api/use-the-api: still hidden
verdicts: {"fixed": 12, "dropped": 38, "uncertain": 14}
- open: [CHECK: which data feeds and services does this route report?]

## getting-started/choose-and-compare-villages: still hidden
verdicts: {"dropped": 7, "fixed": 6, "confirmed": 2}
- open: [CHECK: which cards the OVERVIEW tab shows]

## getting-started/get-started-with-lumen8: still hidden
verdicts: {"dropped": 5, "fixed": 5, "confirmed": 6, "uncertain": 1}
- fact check: "Lumen8 is a browser-first decision platform for rural electrification across 8,493 unelectrified Indonesian villages.": The page overgeneralizes Lumen8 as a rural-electrification platform, while the supported product catalogue includes many other workspaces, including Portfolio operations, Telco towers, Maritime ports, Agri intelligence, Behavioural Twin, Utility, Wind, Hydro, Aqua, Geothermal, Supply Chain, Finance, Grow and Business.
- fact check: "A strip below the wheel shows continue, health and numbers. Every product also appears as a card.": The supported UI strings and Home module evidence describe the strip as showing “Continue”, “Health” and “Numbers”; the page lowercases these labels, which differs from the code’s English UI labels.
- fact check: "Village search matches village names. Province names are also matched, so entering a province name is the quickest way to filter the screen.": The code supports searching by village name, regency or province, but does not support the claim that entering a province name is the quickest way to filter the screen.

## getting-started/run-your-first-feasibility-analysis: CLEAN
verdicts: {"dropped": 9, "fixed": 22, "uncertain": 2, "confirmed": 15}

## how-to/add-an-exclusion-zone: still hidden
verdicts: {"fixed": 5, "confirmed": 4, "uncertain": 1}
- fact check: "The zone is checked against the site boundary before it can be applied.": The code checks that a hole lies inside the site boundary, but the page overstates this as a general zone-versus-boundary validation before application.
- fact check: "Select **CLOSE RING**. You can also double-click or press **Enter** to close the ring.": The UI code supports closing with double-click or Enter, but CLOSE RING is explicitly shown as a button in the BOUNDARY panel. The evidence does not support the page presenting CLOSE RING as an implicit selectable action after selecting DRAW NO-BUILD.
- fact check: "Confirm that the zone type, setback and area are shown correctly.": The BOUNDARY panel shows the number and total area of no-build zones and provides a No-build zone type selector, but the provided evidence does not show an individual zone's setback being displayed in the panel.
- fact check: "If a move would place a hole outside the boundary or make the boundary cross itself, the move is rejected with a message such as:": The cross-self error applies to the editable boundary ring, while the outside-boundary error applies to a hole. The wording "make the boundary cross itself" is supported, but "a move" is only supported for corner edits, not every operation.
- fact check: "**Hole punching is only valid on a Polygon AOI (not MultiPolygon)**: remove the existing holes or use a Polygon boundary.": The code error only rejects hole punching when the existing AOI is not a Polygon. It does not support the suggested remedy of removing existing holes, and the page does not establish that changing to a Polygon boundary is available as an in-context fix.

## how-to/ask-a-village-question: still hidden
verdicts: {"uncertain": 2, "fixed": 2, "dropped": 4}
- open: [CHECK: what is the exact tab or button label for opening the Insights panel?]

## how-to/assess-geothermal-economics: CLEAN
verdicts: {"confirmed": 4, "dropped": 7, "fixed": 6}

## how-to/assimilate-aquaculture-operations-data: CLEAN
verdicts: {"fixed": 8, "dropped": 1}

## how-to/back-up-and-restore-browser-data: still hidden
verdicts: {"uncertain": 8, "fixed": 1, "dropped": 4}
- open: [CHECK: how the customer opens the Backup & snapshot panel is unknown]
- open: [CHECK: the exact control label is unknown.]
- open: [CHECK: the exact control label, file-selection method and restore confirmation step are unknown.]

## how-to/build-a-berth-business-case: still hidden
verdicts: {"confirmed": 3, "dropped": 11, "fixed": 14}
- fact check: "**No connection pit to connect to — add one on section 3.**": This exact string is listed as NOT FOUND ANYWHERE IN THE CODE. The code's cable-section strings include 'Add a connection pit first' and 'Click the apron to drop a connection pit with a reach circle', but no such refusal message with this wording exists, so the quoted UI string cannot be a literal on-screen message.
- fact check: "**“No case computed.”**": This exact string is listed as NOT FOUND ANYWHERE IN THE CODE, so it cannot be presented as the literal message shown on screen.

## how-to/build-a-hydro-cost-model: still hidden
verdicts: {"uncertain": 3, "confirmed": 9, "fixed": 3, "dropped": 3}
- code: looks like a price: '$ 2'

## how-to/build-a-utility-digital-twin: still hidden
verdicts: {"confirmed": 7, "fixed": 3, "dropped": 7}
- open: [CHECK: does **EDIT LAYOUT** support selecting, moving and deleting rows, and do capacity, cabling, yield and cost remain unchanged?]

## how-to/compare-agrivoltaics-designs: still hidden
verdicts: {"dropped": 14, "confirmed": 7, "fixed": 9}
- fact check: "Check the light engine used by each run. The default engine is **T0**; **T1** is available only when its host capability and design requirements are met. Review": The code supports T0 as the default and T1 as a separate engine, but the evidence does not support the claim that T1 is generally available to customers; T1 is reached through a host capability and may be an operator/internal path. [CHECK: is this module visible to customers?]
- fact check: "Check whether each result is based on the **T0 interior** model or on a **T1** run that completed.": The production evidence supports T0's T0-interior note and a T1 engine, but does not establish that a customer can run or access T1. [CHECK: is this module visible to customers?]
- fact check: "**Outer rows / row ends** (a defined zone label; T0 does not form this zone)": The code defines this as a zone label, but the production evidence says the edge zone is deliberately not formed and T0 cannot resolve finite-parcel edges. Presenting it among supporting light outputs without making clear that it is not an actual T0 result could mislead.
- fact check: "If T0 reports no `edge` zone, do not interpret it as evidence that finite-parcel edge effects are zero.": This is supported by the code, but the page's stronger, customer-facing T1 comparison guidance and claims about completed T1 runs are not established for customer visibility. [CHECK: is this module visible to customers?]

## how-to/compare-project-scenarios: still hidden
verdicts: {"uncertain": 8, "dropped": 1, "fixed": 2, "confirmed": 1}
- open: [CHECK: What exact controls and steps open the utility-design comparison view?]
- open: [CHECK: How are alternative designs selected in the live interface?]
- open: [CHECK: Which fields and bankability labels are displayed in the utility-design comparison?]
- open: [CHECK: Does the utility project comparison support exporting the comparison, and what file format does it use?]

## how-to/design-a-grid-connection: still hidden
verdicts: {"confirmed": 2, "uncertain": 2, "fixed": 4}
- open: [CHECK: Is there a customer-visible control or input for setting the connection voltage and circuit count? The supported facts describe voltage and circuit optimisation, but do not establish the exact UI workflow.]

## how-to/design-a-hydroelectric-scheme: still hidden
verdicts: {"dropped": 4, "fixed": 12, "confirmed": 1}
- fact check: "The studio is the **BUILD** stage of the hydro stepper.": The code evidence identifies the feature as the Hydro BUILD studio and supports its use inside the hydro workflow, but the supplied evidence does not show that BUILD is a distinct hydro-stepper stage.

## how-to/design-an-aquaculture-farm: still hidden
verdicts: {"uncertain": 1, "fixed": 5, "dropped": 5}
- fact check: "For that, continue to **RESULTS** and select **Run**.": The code evidence says the **Run** button is on the Operations step; the Results step is opened after a run finishes and has no documented Run action.
- fact check: "1. Open **OPS**.
2. Select **Aeration type**. Available types include paddlewheel, aspirator, diffused-air and none.": The procedures place the aeration controls in step 4 **Operations**, while the screen inventory lists Aeration type and the other design inputs under the **Design** step. The page inconsistently assigns these controls to OPS.
- fact check: "## 7. Configure power and solar": The code's screen inventory places PV mode, PV capacity, Battery and FPV cover fraction on the Design step. The page places them after Operations without identifying their screen.
- fact check: "If the chosen cycle cannot fit the available calendar, Aqua returns **NO FEASIBLE CYCLE**.": The exact string **NO FEASIBLE CYCLE** is not present anywhere in the code evidence. The supported missing-value behavior is **NOT ASSESSED**, and no evidence supports this exact UI error label.
- fact check: "Select **Save project**.": The code documents **Save project** in the Operations procedure, but the supplied screen inventory identifies Save project as a left-dock control. The page should make clear that it is the left-dock action rather than imply a standalone OPS-stage choice.
- fact check: "- The default interactive tier is not bankable. A bankable run uses Monte Carlo analysis and reports P10 and P90.": The code evidence supports the bankable tier running Monte Carlo at n=200 and reporting P10/P90, but the page omits the supported run count while presenting a potentially material implementation detail.

## how-to/draw-a-roof-outline: still hidden
verdicts: {"dropped": 1, "fixed": 2}
- fact check: "3. Double-click or press **Enter** to close the ring.": Only one of the two closing gestures is backed by the code's English strings. The map editor's close gesture is the **CLOSE RING** button (and the draw title says "double-click or Enter to close"), but the page presents the Enter keypress without noting CLOSE RING; the toolbar-level control the user actually presses is missing from the procedure.
- fact check: "7. If the site contains an area that cannot be built on, select **EXCLUSION** and draw the no-build zone inside the boundary.": The code has two separate, differently-named controls for this: the map toolbar button **EXCLUSION** and the **BOUNDARY** panel button **DRAW NO-BUILD**. The page names only the toolbar one, omitting the panel control the user is told to use under **BOUNDARY**.
- fact check: "Confirm that boundary edges do not cross.": The code's UI string for this condition is **Draft ring edges cross — undo a vertex or finish elsewhere**. The page paraphrases the label as "boundary edges do not cross", and the exact label is what a user sees in the error panel. Also the page's troubleshooting section omits this string entirely.
- fact check: "- **A boundary needs at least 3 distinct corners**: add more points before closing it.": This quoted label is not the string the code shows. The code's English strings are "A boundary needs at least 3 distinct corners" and "Ring needs at least 3 distinct positions"; the page presents the label as a bare headline without the code's wording, which is acceptable only if quoted exactly — here the quote is truncated/altered relative to the code string set and duplicates the earlier claim without the code's phrasing.
- fact check: "- **That move would make the boundary cross itself**: undo the move or adjust the boundary before running the design.": The code string is **That move would make the boundary cross itself** — this matches — but the code's other refusal string for a hole moved outside is **That move would leave a hole outside the site boundary**, which the page omits even though it says "If a move would cross the boundary or leave a hole outside it, the edit is refused" without naming the message.
- fact check: "If a KMZ or zipped Shapefile import reports that JSZip is unavailable, return to the workspace after it has loaded.": The code's error is **JSZip is not loaded** and its meaning is that the vendor library is absent so KMZ/Shapefile parsing fails with a structured JSZIP_UNAVAILABLE error. "Reports that JSZip is unavailable" is not the string the user sees, and "return to the workspace after it has loaded" invents a recovery behaviour (a reload/fix) that the code does not provide.
- fact check: "- [Import a site boundary](../how-to/import-a-site-boundary.md)": This page is itself the boundary-drawing/import guide, and the sitemap entry for import-a-site-boundary.md is present, but the page also links to a sibling import guide that duplicates it; more importantly the Related list contains no link to the drawing guide's own neighbours in the sitemap that exist, e.g. **Configure a utility project** is listed and fine. This link itself is permitted by the sitemap, so it is not an error.

## how-to/evaluate-hydro-finance: still hidden
verdicts: {"fixed": 11, "confirmed": 1, "uncertain": 3, "dropped": 1}
- fact check: "**Debt sizing**": The cited production code does not expose a customer-facing finance input or result labeled exactly "Debt sizing". The closest code string is "Debt sizing", but the page presents it as a central finance result and later as a value to check in the Lender view, while the evidence does not establish that it is a customer-visible result or lender-view field.
- fact check: "In **Lender view**, review the least-cost check and funding stack.": The production evidence shows Least-cost check and funding-stack outputs as finance add-on cards/dossier rows, but does not establish that both are shown within the Lender view. The code describes Least-cost check as a separate HYD.20 add-on, while fundingStack is associated with the off-grid DAK Energi add-on.
- fact check: "In **Lender view**, check **Debt sizing** and confirm that it is consistent with **Debt tenor**, **Debt share of CAPEX**, and the target DSCR.": The evidence does not establish "Debt sizing" as a Lender-view result, nor that the page may direct users to adjust debt tenor, debt share of CAPEX, or target DSCR there. The lender adapter is described as a read-only adapter over the finance model.
- fact check: "If **Debt sculpting** is shown, confirm that the selected structure is consistent with the project cash flow.": The finance input's exact UI label is **Sculpted DSCR target**, not "Debt sculpting".
- fact check: "3. Review the **fundingStack** entries, including any grant.": The code uses fundingStack as an internal data field and the production UI string "fundingStack + DAK Energi"; it does not support a customer-visible result called **fundingStack**.
- fact check: "5. If the estimate is below the typical minimum award, consider the screen's stated response: bundle the village with other villages in one kabupaten proposal.": The evidence supports a conditional statement tied to the award range, but it does not establish that the production screen itself states a response to bundle villages. The exact code string concerns a below-range condition, while the product evidence does not show it as a customer-visible recommendation.

## how-to/explore-village-map-layers: still hidden
verdicts: {"uncertain": 1, "fixed": 4, "dropped": 5}
- fact check: "Its address is **Analyst** in the customer navigation.": The code/UI string is `nav.analyst` = "Analyst", but the page states the address as "Analyst" rather than the actual URL/route `#/analyst`. The route is a hash URL; describing the address as the word "Analyst" misstates it. Code evidence shows the route as `#/analyst`.
- fact check: "Select one of these basemaps: - **Satellite** - **Dark** - **Streets** - **Topo** - **Light**": The basemap enum in action-schemas.js is ['satellite', 'terrain', 'streets', 'dark', 'blank'] — there is no 'light' basemap; the docs list the map's BASEMAP options as Satellite, Dark, Streets, Topo, Light, but the code schema does not support 'light', so asserting it as a selectable basemap is unsupported. Also 'Topo' corresponds to 'terrain' in the code.
- fact check: "Select **Street overlay** to show roads on satellite imagery.": The code's layer id is `roads` ('Street overlay' UI text exists) but the toggleLayer schema in action-schemas.js exposes basemaps and layer ids that include 'roads' — however the evidence for the overlay being visible on satellite only comes from the docs, not the code. More concretely, the page presents it as a step inside the BASEMAP section without noting it is an overlay entry, and the 'roads' layer word list in jarvis-intents.js matches 'street overlay'. This claim is only weakly supported; it should be attributed to the overlay list rather than presented as a basemap action.
- fact check: "**T** switches to topography.": Code evidence shows the terrain/topography basemap is exposed as `terrain` (action-schemas.js enum and BASEMAP_WORDS mapping topo/topographic → terrain); the shortcut list in the product docs uses 'topo' as a basemap name but the code UI string is 'Topo'/'Topography' for a different control (filter.topo = "Topography"). The page conflates the Topo basemap with the T shortcut; the documented shortcut set is S/M/T/D for satellite/streets/topo/dark, so this is borderline — however 'T' is documented as topography basemap in README, so this claim is supported.
- fact check: "**G** toggles the composite electrification score.": The README and product docs support G = composite electrification, and 'Gridfinder MV · plants · composite score' appears in code UI text, so this is supported; no change needed — but the page also asserts the basemap list, which was already fixed above.
- fact check: "Select a village while holding **Shift** to show the inline 3D village extrusion.": The module summary for ui/_core/map confirms 'When a village is selected (with Shift held, or via the "3D" button)' renders an inline 3D extrusion, so this is supported.
- fact check: "Select **Esc** to close the village profile.": The product docs say Escape closes the dossier / selected village; the page's 'Esc' shortlabel is fine, but the UI action is documented as closing the selected village and panel. This is supported by code docs.
- fact check: "If WebGL is unavailable, avoid the inline 3D view.": The code evidence mentions WebGL only indirectly via 'Map GPU context lost — recovering…'; there is no WebGL-unavailable string in the code, so this troubleshooting step is not evidenced.

## how-to/export-a-geothermal-prospect-dossier: CLEAN
verdicts: {"confirmed": 3, "fixed": 10, "uncertain": 1}

## how-to/export-a-grow-feasibility-dossier: still hidden
verdicts: {"uncertain": 3, "confirmed": 3, "dropped": 1, "fixed": 9}
- fact check: "The methods document is available separately as Markdown, JSON or PDF.": The code supports methods-document generation as a Markdown string and PDF, but does not provide a methods JSON export. The JSON option appears to refer to choosing a methods JSON file for methods export, not exporting the methods document as JSON.
- fact check: "Open **Grow** on the rail to reach the studio.": The documented Grow rail entry is **Studio**; the procedures identify **Studio** as the rail button that opens the Grow studio.
- fact check: "Complete the setup steps: **Place**, **Crops**, **Environment**, **System**, **Add-ons** and **Build**.": The code's UI label is singular **Crop**, not **Crops**. The header-menu documentation also uses **Crops**, but the actual step label shown in the Studio is **Crop**.
- fact check: "**Energy 8,760 hours (CSV)** — hourly load by class, supply by source, photovoltaic generation and battery state of charge.": The production English UI label is **Energy 8,760 hours (CSV)**, but the code's export sheet and the procedures use **Energy 8760**. The page later switches to a different label, **Energy 8760**, so the output name is inconsistent with the code's English UI string.
- fact check: "**jsPDF is required to write the dossier PDF** — the PDF/ZIP library is not loaded on this page.": The production string says **the PDF/ZIP library is not loaded on this page**, but this claim describes a PDF-only failure as a PDF/ZIP library problem. The ZIP library is a separate jsPDF dependency and has its own error message.
- fact check: "**Buku kerja tidak dapat disusun** — the workbook could not be built. Run **Build** again, then export it.": The code evidence only establishes that this Indonesian UI string exists and that the export step shows **No completed run yet** when no run exists. It does not support this specific instruction to rerun **Build** as the remedy for a workbook-assembly failure.

## how-to/export-a-hydro-executive-brief: still hidden
verdicts: {"dropped": 2, "fixed": 4, "confirmed": 1, "uncertain": 2}
- open: [CHECK: the exact file-extension spelling for the executive brief is not shown in the available facts.]
- open: [CHECK: how the missing terms affect DAK eligibility is not shown in the available facts.]

## how-to/export-a-utility-engineering-package: CLEAN
verdicts: {"dropped": 5, "fixed": 7, "uncertain": 1, "confirmed": 2}

## how-to/export-an-agrivoltaics-report: CLEAN
verdicts: {"dropped": 5, "confirmed": 1, "uncertain": 2}

## how-to/export-aquaculture-results: still hidden
verdicts: {"uncertain": 9, "fixed": 13, "confirmed": 4, "dropped": 3}
- open: [CHECK: verify the customer-facing daily trace CSV option and selection path]
- open: [CHECK: verify the customer-facing lender-pack PDF selection path]
- open: [CHECK: verify the customer-facing lender-pack XLSX selection path]

## how-to/issue-a-purchase-order: still hidden
verdicts: {"fixed": 22, "dropped": 8, "confirmed": 4}
- fact check: "The purchase gate checks 11 conditions: signed commercial agreements, document status, payment milestones and instruments, payment schedule validity, customs da": The page omits the separate draft-document and unresolved-template-variable checks from the 11 conditions, so the summary does not accurately describe the full gate.
- fact check: "Supported milestone instruments and conditions include:": The evidence supports only TT, sight draft, usance draft, and documentary credit as payment instruments. The remaining entries are release conditions or descriptions, not supported milestone instruments.
- fact check: "**TT — the most common payment method**": The code contains both "TT — the most common payment method" and "TT — the most common payment method in trade"; the page does not establish which exact UI label is rendered in the relevant milestone context.
- fact check: "**Against B/L telex release / shipping documents**": This string is not presented by the evidence as a supported payment instrument.
- fact check: "Review **LANDED COST**. Without an order, the surface states that no landed cost has been assembled.": The exact production UI string is **NO LANDED COST HAS BEEN ASSEMBLED**, not the lowercase prose shown on the page.
- fact check: "When the gate is open, Lumen8 assigns the computed PO serial, stamps a PO number and changes the order state from `draft` to `issued`.": The evidence says issuePO computes and stamps a PO number and changes the order to `issued`; it does not establish that the serial is assigned through a separate customer-visible action or that the state value is literally `draft` before issuance.
- fact check: "Before issuance, a draft may be labelled **DRAFT — not reviewed** or **DRAFT v2 — not reviewed**.": The supplied production code supports **DRAFT — not reviewed** as the contract-renderer watermark, but the evidence for **DRAFT v2 — not reviewed** is only a found string with no shown context establishing that it labels an order draft before PO issuance.
- fact check: "**not yet signed — strict render refused**": The exact code string is "not yet signed — strict render refused". The page changes the label to uppercase and therefore does not match the production English string.

## how-to/manage-a-business-account: still hidden
verdicts: {"confirmed": 4, "uncertain": 9, "dropped": 6, "fixed": 3}
- open: [CHECK: what fields are available in the **New account** form?]
- open: [CHECK: can an account be opened directly from the **Accounts** list?]
- open: [CHECK: what account details and note controls are available in the customer-facing console?]
- open: [CHECK: is contact management visible to customers?]
- open: [CHECK: is per-account service activity visible to customers?]
- open: [CHECK: is account history visible to customers?]
- open: [CHECK: is service-activity history included in account briefs?]
- open: [CHECK: what information does the account brief include?]

## how-to/model-utility-energy-yield: still hidden
verdicts: {"dropped": 8, "fixed": 15, "confirmed": 4}
- open: [CHECK: whether the documented tier-to-sampling mapping is exposed in the live customer interface.]

## how-to/navigate-in-three-dimensions: CLEAN
verdicts: {"dropped": 1, "fixed": 2}

## how-to/optimize-a-utility-design: still hidden
verdicts: {"fixed": 5, "dropped": 2}
- fact check: "Use **OPTIMISE DESIGN** to explore alternative utility-scale solar and battery designs. You can vary technical assumptions, test external drivers, search for a ": The page conflates the separate **OPTIMISE DESIGN** and **COMPARE DESIGNS** workflows and suggests that external-driver sensitivity testing is available through these two tabs. The documented engineering-pack tabs and controls support design-variable sweeps and design searches; external-driver sensitivity is implemented in a separate utility optimisation module, but no customer-facing sensitivity control or tab is evidenced on these screens.
- fact check: "The design space includes:

- **DC/AC ratio**
- **Ground coverage ratio**
- **Tilt (fixed-tilt only)**
- **Mounting / tracker type**
- **Module catalogue id**
-": This lists the utility optimisation design space as the content of the customer-facing **OPTIMISE DESIGN** search. The evidenced engineering-pack **OPTIMISE DESIGN** control exposes only Ground coverage ratio, DC/AC ratio, Mounting structure, BESS power and BESS duration. The broader internal design space also includes module and inverter catalogue IDs, string length, tilt, orientation and row length, but those are not evidenced as selectable variables in this customer-facing tab.
- fact check: "You can test external drivers around a baseline design. These include:": The customer-facing page claims that external drivers can be tested around a baseline through the described optimisation screens, but no customer-facing sensitivity screen or command is evidenced. The external-driver list and tornado UI exist in utility/optimise, while the documented engineering pack exposes design sweeps and design searches only.
- fact check: "A sensitivity run produces a tornado chart — the low, baseline and high deltas on the chosen primary objective — and the full grid of perturbations, so each ext": This is presented as an available customer workflow, but the evidence does not establish a customer-facing sensitivity run, tornado chart, or per-driver what-if toggle. The related string also warns that joint perturbations are not clean one-driver effects.
- fact check: "For deeper commercial inputs, open **COMMERCIAL** in the engineering pack. It holds the PPA price and tenure, price escalation, merchant tail after PPA, curtail": The summary is broadly evidenced, but the documented field is **Discount rate**, while the code’s optimisation terminology distinguishes **Discount rate (WACC)** and **WACC (real)**. Calling it simply “discount rate” may obscure that the commercial value is real WACC. “Rate overrides” is also broader than the evidence, which names specific overrides such as PV module, BESS energy, BESS power, inverter, structure and grid connection.
- fact check: "5. Set the run budget, **Minimum DSCR**, and any plant AC limit if required.": The documented control is labelled **MINIMUM DSCR — 0 = NO COVENANT**, and the AC limit is labelled **PLANT AC RATING LIMIT (MW) — 0 = UNCONSTRAINED**. The shortened labels do not preserve the important meanings of zero.
- fact check: "A verdict is reported as **no single change improves it** when no single change improved the best design.": The exact code string is **no single change improves it**, but it is a search outcome/status, not a verdict in the PASS/WARN/FAIL sense used by the Business Case. The page incorrectly calls it a verdict.

## how-to/prepare-a-carbon-credit-pdd: still hidden
verdicts: {"fixed": 15, "dropped": 10, "uncertain": 2, "confirmed": 2}
- open: [CHECK: what boundary is stated in the draft?]

## how-to/price-a-utility-project: still hidden
verdicts: {"confirmed": 6, "fixed": 10, "dropped": 1, "uncertain": 1}
- fact check: "Some electrical and storage inputs do not have a fixed contract shape. The pricing stage therefore uses only the field names it can identify confidently. If it ": This is an internal implementation caveat exposed in customer help-centre content. The underlying behavior is supported, but the explanation of contract shapes and defensive field parsing is internal and should not be presented as customer-facing documentation.
- fact check: "The BoQ builder owns quantities. The rate-side completion only adds a line when:": This exposes internal module ownership and implementation architecture rather than describing the customer workflow. The duplicate-prevention behavior is supported, but the internal architecture should not appear in the help centre.
- fact check: "Owner's permitting (environmental permit, licences, grid studies) is an Owner-category BoQ line priced through its own rate. The development benchmark already i": The code supports this BoQ line and its note, but the page overstates customer control by implying users can use it for quoted extras without describing how to configure that rate. The evidence only establishes that the line exists for quoted extras.
- fact check: "Check the BoQ for lines without an assigned rate and review any quoted explanations for those lines.": The code supports warnings and notes for unpriced lines, but the phrase 'quoted explanations' is not a supported code string or defined artifact; the relevant artifacts are warnings and explanatory notes.
- fact check: "Use COMPARE DESIGNS to compare estimates with other completed designs.": The code shows that COMPARE DESIGNS runs design variants through the pipeline and ranks the results; it does not establish that it compares against other completed design runs.

## how-to/review-a-solar-dossier: still hidden
verdicts: {"uncertain": 4, "fixed": 5, "dropped": 1}
- open: [CHECK: are both “evidence grade” and “data confidence” displayed in the solar dossier UI?]
- open: [CHECK: are both labels available in the solar dossier UI?]

## how-to/review-a-twin-access-log: still hidden
verdicts: {"uncertain": 17, "dropped": 15, "fixed": 10, "confirmed": 2}
- open: [CHECK: What access level is required to use **view as**?]
- open: [CHECK: What choices are available in the live **view as** control?]
- open: [CHECK: Is the previous hash-chain link displayed in each customer-visible access-log entry?]
- open: [CHECK: Does each access-log entry show when the view was recorded?]
- open: [CHECK: Does selecting the same **view as** scope again create a new access record?]
- open: [CHECK: Does the access log visibly verify its own sequence, or is that only an internal property?]

## how-to/review-aquaculture-3d-playback: still hidden
verdicts: {"uncertain": 6, "fixed": 5, "dropped": 1}
- open: [CHECK: how long the stage may take to load is unknown.]
- open: [CHECK: additional recovery steps are unknown.]
- open: [CHECK: the supported layout for each system is not shown.]

## how-to/review-business-performance: still hidden
verdicts: {"fixed": 26, "dropped": 4, "confirmed": 1}
- fact check: "Every integration is shown as **Not connected**": The settings code defines a distinct “same-platform” status for Lumen8 app usage, while other integrations are available but not connected; the code does not support the blanket claim that every integration is shown as “Not connected”.

## how-to/review-grow-operation-alerts: still hidden
verdicts: {"fixed": 2, "dropped": 1, "uncertain": 2, "confirmed": 4}
- open: [CHECK: the exact UI label and its position within the **Operate** tab are not shown in the supplied facts.]
- open: [CHECK: is a weekly yield factor always required for harvest-log review?]

## how-to/review-supply-chain-evidence: still hidden
verdicts: {"fixed": 14, "confirmed": 2, "dropped": 2}
- fact check: "Agreement, tariff, tracking and shipment records each live in their own surface": The code evidence does not support a separate shipment-record surface. Shipment information is shown within CONTROL TOWER; tracking is a connector/status section rather than its own pipeline surface.
- fact check: "The RFQ, quote, order and in-transit counts reflect the worked example when it is on.": The pipeline counts are stated to read the seed files only. The evidence confirms the worked example populates sourcing, order-room, and control-tower states, but does not establish that all four pipeline count labels dynamically reflect those example states.
- fact check: "These counts are live. The worked example changes the RFQ, quote, order and in-transit states.": The code evidence says the pipeline counts read the seed files only, so this directly contradicts the implementation.
- fact check: "a dot for each manufacturer's published headquarters city": The map is based on manufacturer headquarters cities, but the code evidence does not establish that those city locations are published by the manufacturer.
- fact check: "Note what an agreement would contain once signed: benchmark plus spread, with any adjustments, and the countersigned document behind every term.": The agreement model supports a benchmark plus spread and adjustments, but the code evidence does not support a countersigned document being stored behind every agreement term.
- fact check: "The gate checks eleven conditions before a purchase can proceed. Today it shows six blockers.": The code evidence describes eleven gate conditions and six blockers, but it does not establish that eleven conditions are checked before proceeding or that the blocker list represents eleven conditions.
- fact check: "When every check has cleared, issuing the order assigns the purchase order number and moves the order to issued.": The code supports issuing an order after all checks clear and deriving a PO number, but the available UI evidence does not establish that the order state is moved to “issued”.
- fact check: "The same toggle appears as **EXAMPLE** in the header.": The header group is labelled **EXAMPLE**, but the button within it is labelled **Example**. The page incorrectly calls the button itself **EXAMPLE**.

## how-to/run-an-agrivoltaics-model: still hidden
verdicts: {"confirmed": 13, "uncertain": 34, "dropped": 1, "fixed": 2}
- open: [CHECK: what are the default weather source and alternatives in the customer UI?]
- open: [CHECK: is this combined selection step exposed in the customer UI?]
- open: [CHECK: which site-entry options are visible to customers?]
- open: [CHECK: is this combined resolution result exposed in the customer UI?]
- open: [CHECK: are all these design fields available in the customer UI?]
- open: [CHECK: is module transmittance exposed in the customer UI?]
- open: [CHECK: are all listed zones visible in customer results?]
- open: [CHECK: is this customer-facing rule documented in the UI?]
- open: [CHECK: is this weather stage visible to customers?]
- open: [CHECK: is this light stage visible to customers?]
- open: [CHECK: is commercial-use status visible to customers?]
- open: [CHECK: is the default T0 result available after a T1 failure?]
- open: [CHECK: is this exact customer-facing label shown?]
- open: [CHECK: does the customer UI mark changed designs as stale?]
- open: [CHECK: is commercial-use status visible to customers?]

## how-to/run-an-aquaculture-simulation: still hidden
verdicts: {"fixed": 20, "confirmed": 7, "dropped": 2}
- fact check: "Number keys 1 to 9 open the corresponding farm tab. Shift+1 opens the corresponding deal tab.": The code evidence does not support these keyboard shortcuts. Shift+1 exists elsewhere, but no evidence supports 1–9 opening farm tabs or Shift+1 opening a deal tab.
- fact check: "The run stops at a stage": This exact troubleshooting heading is not supported by the production UI strings; the evidence supports a failing stage stopping the run, but not this label or its status wording.
- fact check: "A demo refuses to load": This exact troubleshooting heading is not supported by the production UI strings; the evidence supports a warning and refusal when required demo data is unavailable.
- fact check: "The run reports `not assessed`": The exact status string `not assessed` is not found in production code; the supported English UI string is `NOT ASSESSED`.
- fact check: "The run reports `aborted before start`": The exact status string is not found in production code; the supported pipeline string is `aborted before start` without the reported sentence construction.
- fact check: "A compliance result lacks a screening date": The code supports the compliance warning about a missing screening date, but not this exact wording as a displayed result.
- fact check: "A cost result is unknown": The code supports “No cost book: capex, opex and the running cost are unknown”, but not this exact wording.
- fact check: "Results appear unexpected": The code evidence does not support this exact troubleshooting heading; the page’s validation-based explanation is supported, but this label is not found.

## how-to/run-the-berth-operations-demo: still hidden
verdicts: {"fixed": 10, "confirmed": 3, "dropped": 8}
- fact check: "The equipment catalogue publishes no unit price for any of its 17 models, so the panel shows a dash until you type a price.": The code states that BOS publishes no CAPEX for its 17 models, but the catalog may still have a price input. The supported claim is that the unit CAPEX field is blank by default and renders as a dash until an override is supplied; saying the panel shows a dash until a price is typed is not supported as a general statement.
- fact check: "The rest carry a placeholder that the dossier's **Grid** tab flags as the largest unpriced item, with a **GAP** block.": The code supports an 8 km placeholder and a GAP block for ports without researched substation distance, but does not establish that the placeholder is always the largest unpriced item.
- fact check: "On today's grid, shore power adds carbon and removes local NOx, SOx and particulates at the quay.": The code supports the carbon increase on Indonesia’s current grid and the reduction of NOx, SOx and fine particulates at the berth, but it qualifies the carbon result by grid carbon intensity: it is not true for every grid and is not a universal claim about “today's grid.”

## how-to/save-and-share-a-village-view: still hidden
verdicts: {"fixed": 2, "uncertain": 3, "dropped": 2}
- open: [CHECK: The exact save controls and confirmation steps are not specified.]

## how-to/screen-a-geothermal-prospect: still hidden
verdicts: {"confirmed": 3}
- open: [CHECK: unsourced figure]

## how-to/screen-a-hydroelectric-site: still hidden
verdicts: {"uncertain": 4, "fixed": 2, "dropped": 1}
- open: [CHECK: the exact menu path to the hydro workspace is not stated in the available interface text.]
- open: [CHECK: the exact control label that starts the run from the pin is not stated in the available interface text.]

## how-to/simulate-berth-operations: still hidden
verdicts: {"dropped": 6, "confirmed": 2, "fixed": 30}
- fact check: "If no design ship is available, add a vessel or use a design ship derived from the fleet.": The code evidence supports adding a vessel and selecting a design ship, but does not support the specific claim that a design ship is automatically derived from the fleet as an available fallback.
- fact check: "Review the connectable fleet in the shared-substation and policy comparison sections.": The code supports connectable-share and fleet-fitting information in the policy section, but does not identify a 'connectable fleet' result in the shared-substation comparison section.
- fact check: "If you change the scenario, run the year again so the business case uses the new results.": The scenario dropdown in the port dossier recomputes the dossier automatically, and the evidence does not establish that changing a Berth Twin scenario requires rerunning the year or that this updates the berth business case.
- fact check: "**Calls served** — the number of calls served by the simulated berth.": The production code uses the UI label 'CALLS CONNECTED'; 'Calls served' is not supported as the displayed result label for this simulation.
- fact check: "**Energy capture** — the energy capture result shown in the simulation.": The simulation results use the displayed label 'ENERGY CAPTURED', not 'Energy capture'.
- fact check: "**What-if rule year**, **What-if target share percent**, and **What-if vessel type** — the policy what-if inputs.": The code's English UI strings are 'What-if rule year', 'What-if target share percent', and 'What-if vessel type' according to the evidence, but the documented policy controls use 'Effective year' and 'Target share %'. The page also presents these as simulation results rather than policy inputs, and the evidence does not support all three exact labels as a single set of visible what-if inputs.
- fact check: "**the equipment and cable layers did not attach — see the SCENE warnings** indicates that the equipment and cable layers did not attach.": This is an error/warning message, not a simulation result, and its exact production wording differs from the page's quoted label: the code uses 'the equipment and cable layers did not attach — see the SCENE warnings' as an error message in the Maritime UI, while the page presents it with a lowercase initial and as a troubleshooting condition.

## how-to/size-a-battery-storage-system: CLEAN
verdicts: {"fixed": 1}

## how-to/size-a-grow-farm-system: CLEAN
verdicts: {"confirmed": 3, "fixed": 6, "uncertain": 1, "dropped": 1}

## how-to/source-equipment-for-a-project: still hidden
verdicts: {"uncertain": 13, "fixed": 4, "dropped": 15, "confirmed": 1}
- fact check: "2. Create an RFQ.": The production UI evidence does not show an RFQ creation form or a button labelled “Create an RFQ”. It documents the RFQ packet builder and its required fields, but not an on-screen creation control.
- fact check: "9. Save the RFQ in the **draft** state.": No evidence shows a Save RFQ button or a draft-save action. The code evidence only establishes the draft state and the RFQ state machine.
- fact check: "Select an award candidate only after the review is complete.": The matrix and award-recommendation UI are evidenced, but there is no evidence of an award-candidate selection control or action on the screen.
- fact check: "Click the family card that matches the required equipment and specification.": The evidence supports opening COMPONENT DETAIL by clicking a family card and selecting the family for the Suppliers tab, but it does not establish that the click persists a catalogue selection for subsequently building the RFQ.
- fact check: "7. Use the selected family when building the RFQ.": The code supports an RFQ family_id field, but the evidence does not show that the family selected in CATALOGUE is carried into the RFQ-building flow.
- fact check: "No eligible candidate: Check quote validity, low-confidence values and missing required cells.": The underlying quote/matrix code contains this condition, but the production UI strings evidenced for sourcing do not show a customer-facing “No eligible candidate” state or troubleshooting control.

## how-to/track-an-equipment-shipment: CLEAN
verdicts: {"fixed": 15, "dropped": 12, "confirmed": 1}

## how-to/use-ai-assisted-business-drafts: still hidden
verdicts: {"fixed": 10, "dropped": 3, "confirmed": 3}
- fact check: "### **AI model unavailable**

If the copilot cannot reach the **AI model**, it answers from the **Rules engine**. Try the request again.": Duplicate heading. The page has two identical sections titled 'AI model unavailable', and the second section's content ('The chat response identifies the source as AI model or Rules engine') does not match its heading.
- fact check: "### **Could not open AI copilot**": The heading has no accompanying explanation, and the exact code string is 'Could not open AI copilot' — but there is no evidence this is a state shown to a customer/operator in the AI copilot workspace beyond the toast string. The bare heading with no body reads as an unsupported claim.
- fact check: "**AI unavailable — wrote a placeholder reply**": This exact UI string does not exist in the code; the code contains 'AI unavailable — keep your draft', 'AI unavailable — try again' and 'AI unavailable — wrote a placeholder reply' only as non-shown matches, while the searched terms confirm 'AI unavailable' is NOT FOUND ANYWHERE IN THE CODE.
- fact check: "### **AI unavailable — wrote a placeholder reply**

Replace the placeholder with your own response. The copilot has not produced a usable reply.": Same as above: 'AI unavailable' strings are not present in the code evidence.
- fact check: "Select **Ask AI ›** next to an insight in the AI copilot feed": The 'Ask AI ›' label appears in views such as finance/retention insight strips, but the copilot insights feed in the AI copilot workspace uses an 'Ask' action (per copilot.js: 'Open section → ctx.nav, Ask → send to chat'). Claiming the copilot feed shows 'Ask AI ›' is unsupported for that feed.
- fact check: "3. Press Enter to send. Use Shift+Enter for a new line. The input is labelled **Ask AI… (Enter)**.": The code string is 'Ask AI… (Enter)' but the searchable evidence also shows 'Ask AI… (Enter)' only as a not-shown match, while the shell UI text lists 'Ask AI… (Enter)'. This is minor and supported; however the placeholder as shown also says 'Ask anything about this business — Enter to send, Shift+Enter for a new line', so labelling the field separately is inconsistent with the single placeholder in the code.

## how-to/use-jarvis-voice-and-commands: still hidden
verdicts: {"confirmed": 2, "fixed": 13, "dropped": 7}
- fact check: "Choose the offline recognition option when you want local transcription through the laptop microphone route.": The production UI exposes three English options: “Self-hosted · Parakeet on VPS6 (fastest)”, “Self-hosted · Whisper turbo on VPS6 (knows the names on screen, ~1.5 s slower)”, and “Browser recognition (sends audio to the browser vendor)”. No offline Vosk option is shown in that settings UI; the evidence describes Vosk only as a runtime fallback behind /api/jarvis/listen.
- fact check: "Say **Stop**, **Shut up**, **Be quiet**, **Enough**, **Hold on**, **Wait**, **Pause** or **Cancel** to stop it.": The production code treats these as stop words that put JARVIS into a hard hold; the next response resumes or replaces it rather than necessarily ending or closing the assistant. The page's “stop it” wording overstates their effect.
- fact check: "A deterministic command that directly expresses your instruction can run without a separate model-generated confirmation.": This is an internal implementation distinction rather than a supported customer workflow, and the customer-facing evidence only establishes that proposed actions can require confirmation.

## reference/faq: still hidden
verdicts: {"confirmed": 7, "dropped": 8, "fixed": 14}
- open: [CHECK: shipping guidance, classification and carrier requirements are unknown.]

## reference/glossary: still hidden
verdicts: {"fixed": 10, "dropped": 5, "confirmed": 4}
- fact check: "**Counterfactual**: A comparison showing what would have happened in the same village without the microgrid.": The code evidence mentions Counterfactual but does not support this specific comparison or define it as what would have happened without the microgrid.
- fact check: "**EPW**: A weather data file used for building energy simulation. It contains the weather conditions needed for a simulation run.": EPW is not supported by the provided code evidence, UI strings, or facts.
- fact check: "**Hail**: A form of ice that can damage solar panels and other equipment.": Hail is not supported by the provided code evidence, UI strings, or facts.
- fact check: "Lumen8 includes an 8,760-hour × 25-year photovoltaic simulation.": The factual README supports an 8,760-hour × 25-year PV simulation, but no production-code or UI evidence is provided for this claim. The code evidence also says that 'Hourly simulation' appears in code but the implementation is not shown.
- fact check: "**Microgrid**: A local electricity system.": The code evidence mentions Microgrid but does not provide a definition supporting this wording.
- fact check: "**Module**: A distinct group of Lumen8 functionality organised around a particular product, model or workflow.": The evidence describes modules and the module rail, but does not support this product-wide definition or imply that every module corresponds to a product, model, or workflow.
- fact check: "**POI**: A point of interface where an electrical system connects to a wider network or adjacent electrical infrastructure.": POI is not supported by the provided code evidence, UI strings, or facts.
- fact check: "**Prior**: An evidence basis for a value carried from a prior source or model input.": The code establishes Prior as an evidence basis, but does not support the explanation that it means a value carried from a prior source or model input.
- fact check: "**RFQ**: **RFQ** means Request for Quotation. It asks suppliers to provide a price and commercial terms for specified equipment or work.": RFQ is not supported by the provided code evidence, UI strings, or facts, despite related supply-chain RFQ functionality being mentioned only in error text.
- fact check: "**Site**: The physical location being assessed or modelled.": Site is not supported by the provided code evidence, UI strings, or facts.
- fact check: "**Topology**: The arrangement and connection of equipment, such as cables, inverters, batteries and grid assets.": Topology is found in code, but the provided evidence does not support this specific list or definition.

## troubleshooting/troubleshoot-api-connectivity: still hidden
verdicts: {"uncertain": 8}
- open: [CHECK: the required authentication scheme and header name for this endpoint]
- open: [CHECK: endpoint scopes are not listed in the available facts]
- open: [CHECK: supported pagination, batching and request-size limits]
- open: [CHECK: whether this route requires authentication when opened directly]

## troubleshooting/troubleshoot-design-validation-failures: still hidden
verdicts: {"fixed": 25, "dropped": 7, "confirmed": 4}
- fact check: "A stage failure stops all stages that depend on it.": This is too broad. The code evidence says a failed stage stops everything downstream of it, but not every later stage necessarily depends directly on the failed stage; the exact dependency graph determines which stages are blocked.
- fact check: "The resource stage cannot obtain usable weather data, fix the reported fetch or coverage problem and run again.": The page presents a generic fetch or coverage failure, but the code evidence specifically shows that the resource stage can fail for other reasons, including a missing horizon or invalid/insufficient resource data. The supported troubleshooting wording should stay tied to the reported stage error.
- fact check: "The yield result contains `ac_kw` or `hourly_ac_kw`.": The code evidence supports the field names `ac_kw` and `hourly_ac_kw`, but the page presents them as an either/or requirement without clarifying that the storage stage consumes an hourly AC series. This could lead users to provide only an unsuitable value.

## troubleshooting/troubleshoot-generation-and-3d-errors: still hidden
verdicts: {"uncertain": 3, "dropped": 13, "confirmed": 3, "fixed": 11}
- fact check: "If the same source data continues to fail, use **🗑 CLEAR RENDER CACHE**. This clears Genesis data in the browser and asks the server to delete cached road and e": The page describes this as a troubleshooting action for failed source data, but the code indicates that clearing the cache wipes browser and server-side Genesis caches. The code also labels the UI string "Clear render cache" and states "Wipe browser + server-side genesis caches. Next run is fully from scratch." The page's narrower wording about cached road and elevation downloads is not supported by the shown evidence.
- fact check: "If the browser fallback was used, note that synthesised buildings are not a real spatial extraction. The resulting twin may display **PARTIAL — synthetic buildi": The code evidence states that Genesis has no synthesised fallback under the GOB-first contract, and the production UI includes "GOB ground truth has been corrupted upstream — refusing to render." The documented browser fallback string is an older/legacy path, not an applicable customer-facing troubleshooting outcome for the current production flow.

## troubleshooting/troubleshoot-missing-exports: still hidden
verdicts: {"fixed": 4, "uncertain": 3}
- open: [CHECK: the exact menu path to the DXF control is not stated.]
- open: [CHECK: the specific export action and the supported remedy are not stated.]
- open: [CHECK: whether this message indicates that an export completed and whether it is specifically about a provenance trail is not stated.]

## troubleshooting/troubleshoot-missing-or-stale-data: CLEAN
verdicts: {"confirmed": 7, "fixed": 8}

## troubleshooting/troubleshoot-unexpected-results: still hidden
verdicts: {"uncertain": 1, "dropped": 3, "fixed": 2}
- fact check: "Review the **ASSUMPTION REGISTER** for utility results or the **Evidence** tab for Grow results.": The code evidence supports **ASSUMPTION REGISTER** in Utility, but no customer-facing **Evidence** tab is supported for Grow. The Grow UI evidence describes an Accuracy tab, not an Evidence tab.
- fact check: "Look for values marked **ASSUMED** or **NO BASIS**.": **ASSUMED** is supported as a quantity basis, but the searched code evidence does not support **NO BASIS** as a shown value label.
- fact check: "Treat **ASSUMED**, **VERIFY**, **NO BASIS** and **NOT CITABLE** as evidence statements, not minor labels.": The code evidence supports **ASSUMED** and **NOT CITABLE**; it does not support **VERIFY** or **NO BASIS** as shown evidence labels.

## workspace/navigate-lumen8-workspaces: still hidden
verdicts: {"confirmed": 16, "fixed": 9, "dropped": 15}
- fact check: "Open **Home** using the **HOME** rail button, the header **SYSTEMS** chip or the **go home** command.": The searched code evidence contains **SYSTEMS OK** and **go home**, but no evidence of a header chip labeled **SYSTEMS** as a Home-opening control. The code evidence only establishes **Command palette**, **Skip to map**, **Skip to detail panel**, and the **Home** rail entry.
- fact check: "Open **Home** and select **System** to review:": The page presents **System** as a user-facing Home tab, but the code evidence shows **System status**, **System Map**, and **My work** as Home sections. The searched navigation strings do not include **Home → System** or a standalone **System** tab label.
- fact check: "Check **DATA** before interpreting data in the Agri workspace.": The code evidence supports a **DATA** status concept in the Village header, but does not establish a **DATA** control in the Agri workspace. The header-menu evidence for Agri only confirms that Agri has its own menu rows.
- fact check: "If figures or layers look stale, check **Home → System**, then review the source freshness shown by the relevant workspace.": The exact navigation **Home → System** is not supported by the code evidence; **Home → My work** was explicitly not found, while the evidence supports the labels **System status** and **System Map** but not this exact tab path.
