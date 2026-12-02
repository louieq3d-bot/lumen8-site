---
title: "Review a twin access log"
description: "Inspect scoped fleet access, redaction status, rollups and the chained activity log in the Lumen8 twin workspace."
product: lumen8
lang: en
section: how-to
slug: review-a-twin-access-log
status: needs-review
check_markers: 6
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# Review a twin access log

The **FLEET** view includes a **view as** control. It lets you inspect a scoped fleet view, review scoped rollups and examine the access log.

> **Scope enforcement is advisory**
>
> The fleet scope is a browser-side filter. The access log is self-asserted. It does not provide authentication or access control for the underlying data.

## Before you start

- Open the twin workspace from the **Digital Twin** module.
- Open **FLEET**.
- [CHECK: What access level is required to use **view as**?]

## Inspect scoped fleet access

1. In **FLEET**, find the **view as** control.
2. Select a scope. [CHECK: What choices are available in the live **view as** control?]
3. Review the banner above the data. It identifies the active perspective and explains that scope enforcement is advisory.
4. Check which twins remain visible in the scoped view.
5. Look for **Nothing in scope.** if the selected scope has no eligible records.

The scoped fleet view is filtered in your browser.

## Check redaction status

1. Review the records shown under the selected scope.
2. Check the visible columns in the scoped FLEET rows: village name and province, households, state, ‖r‖ and months running.
3. Confirm that the advisory scope state is visible above the data rather than hidden in a tooltip.

The scoped FLEET view shows a note naming the number of twins outside the scope without naming them, and states that household identifiers, personas, memories and transcripts are redacted whatever the grant.

## Review scoped rollups

1. Review **ATTENTION** to see which twins want a human today.
2. Review **RESIDUAL DISTRIBUTION** to compare residual norms against the 0.18 trust threshold.
3. Review **PROVINCE COHORTS** for grouped twin, household, median residual norm and trust information.
4. Review **PROGRAMME ROLLUP** for the programme summary. The in-scope rollup is recomputed from the twins in scope.
5. Check the stated coverage. A rollup only covers twins within scope and does not estimate the omitted villages.

## Inspect the hash-chained activity log

1. Open **Access log**.
2. Review the recorded activity.
3. Inspect the chain information shown for each entry. [CHECK: Is the previous hash-chain link displayed in each customer-visible access-log entry?]
4. Check the recording information. [CHECK: Does each access-log entry show when the view was recorded?]
5. [CHECK: Does selecting the same **view as** scope again create a new access record?]

The log is self-asserted and records each access as a chained entry. [CHECK: Does the access log visibly verify its own sequence, or is that only an internal property?] It does not independently enforce who may access the data.

## Interpret the access state

- **Recording this view…** indicates that the access-log card is pending while the view is being recorded.
- **Not recorded.** means the view was not recorded. Treat it as unlogged.
- **Nothing in scope.** means no grant covers any twin.
- **No twins in scope, so there is no rollup to show.** indicates that no twins are available for the rollup.
- **Scope enforcement is advisory** means the visible fleet view is filtered in the browser.
- **Recording this view…** appears while the activity is being recorded.

## Tips

- Keep the advisory scope banner visible when presenting a scoped fleet view.
- Treat the access log as evidence of recorded activity, not as a security boundary.
- Check programme-rollup coverage before using a rollup to describe the full programme.
- Use **view as** to reproduce a scoped view before discussing what it shows.

## If something goes wrong

- If the access log does not show its expected chain information, record the visible state before reporting the issue.

## Related

- [Explore a behavioural twin](../how-to/explore-a-behavioural-twin.md)
- [Review business performance](../how-to/review-business-performance.md)
- [Run a portfolio analysis](../how-to/run-a-portfolio-analysis.md)
- [Navigate Lumen8 workspaces](../workspace/navigate-lumen8-workspaces.md)
