---
title: "Troubleshoot missing or stale data"
description: "Diagnose empty, outdated or failed panels caused by missing results, source errors, stale data, or service limits."
product: lumen8
lang: en
section: troubleshooting
slug: troubleshoot-missing-or-stale-data
status: review
check_markers: 7
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Troubleshoot missing or stale data

## What this guide covers

An empty or outdated panel can mean that the requested run did not produce a result, a source failed, cached data is stale, or a service reached a cache or quota limit. Check the panel warnings, provenance and service information before rerunning a model.

## Before you start

- Confirm that the expected result or data load has completed.
- Keep the warning text visible. It often identifies the failed stage or source.
- Check the **System status** view for degraded or unavailable services. [CHECK: is the System status view visible to customers in this context?]

## 1. Check whether the panel has a result

1. Look for a run-state or completion message in the panel.
2. Review any warnings above the empty content.
3. Check for messages such as **Run failed**, **Stage missing**, **Simulation not available** or **No data**.
4. If the panel depends on an earlier stage, return to that stage and confirm that it completed.
5. Rerun the failed stage if the required inputs are available.

A missing result remains a missing result even when the application and data services are operating normally.

## 2. Identify a failed source

A failed source is not the same as an area with no data. Lumen8 distinguishes these cases with messages such as **SOURCE FAILED**, **failed source, not an empty panel** or a named provider warning.

1. Check the panel’s source or provenance information.
2. Read the source status and any retry message.
3. Look for **Overpass did not answer**, **NASA POWER returned no data**, **SST unavailable and no climatology prior** or **Map data not available**.
4. Confirm that the source has returned usable rows. A successful connection with no usable rows may still be treated as a failed source.
5. Try again after the indicated retry or cooldown period.
6. If the same source fails repeatedly, use the **System status** view to check the relevant service. [CHECK: does System status list this individual data source?]

Do not interpret an empty panel as evidence that the location has no roads, weather data or other features when the source status reports a failure.

## 3. Check for stale or fallback data

Lumen8 can use fallback data when a preferred source is unavailable. Check the provenance, tier and warning shown with the result.

1. Look for **Serving stale data forever is the same silent failure as a rate** or a warning that a fallback was used.
2. Check whether the panel identifies the value as modelled, derived, prior, literature, assumed or input.
3. Check whether a note identifies the source age or a missing source.
4. Review messages such as **Records loaded, but no bake date is recorded — freshness cannot be proven**, **FALLBACK**, **CLIMATOLOGY_FALLBACK** or **FLAT GROUND ASSUMED**.
5. If freshness cannot be established, do not rely on the value as current source evidence.
6. Refresh the relevant source or rerun the model when current data is required.

Fallback values may support screening, but they do not establish the same evidential basis as current source data.

## 4. Check cache and quota limits

Some services fail because a cache or quota has been reached rather than because the data itself is missing.

1. Read the warning for terms such as **daily quota is used up**, **hourly quota is used up**, **Minutely / Hourly / Daily API request limit exceeded** or **rate limit**.
2. Note the stated reset period or retry time.
3. Wait until the quota resets before making repeated requests.
4. If an alternate source is named in the warning, rerun using that source where the product automatically supports it.
5. Avoid repeatedly retrying the same request while the quota is exhausted.

## 5. Check the platform and external services

1. Open **System status**. [CHECK: is the System status view available from this product?]
2. Review the browser, app server, Genesis/GOB sidecar, AI services and outside data APIs.
3. Check for **All systems operational**, **Partially broken** or a message that a data source is unavailable. [CHECK: are the exact labels `Partially broken` and `Engineering server not reachable` shown in the System status view?]
4. Review the last checks and the request log when available.
5. If the request log is unavailable, note the message and continue with the service status shown.

A service outage can leave several product panels empty at the same time.

## If something goes wrong

### The panel is empty, but no warning is shown

- Confirm that the relevant run completed.
- Check whether an earlier stage failed.
- Use **System status** to rule out a service outage. [CHECK: is the System status view reachable from this panel?]
- If the product supports a rerun, rerun the failed stage.

### The source failed

- Do not interpret the empty panel as a genuine no-data result.
- Wait for the retry period shown in the warning.
- Check the same source in **System status**. [CHECK: does System status list this individual data source?]
- If the failure persists, record the source name and warning before requesting help.

### The data may be stale

- Check the source provenance and any freshness warning.
- Treat values with no freshness evidence as unverified for currency.
- Refresh the source and rerun the calculation if the result must use current data.

### A quota is exhausted

- Stop repeated requests.
- Wait for the stated reset period.
- Rerun using an alternate source where the product automatically supports it.

### A run cannot be rerun

- Keep the warning message.
- Check whether the shell exposes a rerun action. If it does not, the panel reports **Re-run is unavailable in this shell**.
- Check the panel’s source status and **System status** before trying again later. [CHECK: is the System status view reachable from this panel?]

## Related

- [Troubleshoot generation and 3D errors](../troubleshooting/troubleshoot-generation-and-3d-errors.md)
- [Troubleshoot missing exports](../troubleshooting/troubleshoot-missing-exports.md)
- [Troubleshoot API connectivity](../troubleshooting/troubleshoot-api-connectivity.md)
- [Troubleshoot unexpected results](../troubleshooting/troubleshoot-unexpected-results.md)
