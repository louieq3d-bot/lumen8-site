---
title: "Review a twin access log"
description: "Inspect scoped fleet access, redaction status, rollups and the hash-chained activity log in the Lumen8 twin workspace."
product: lumen8
lang: en
section: how-to
slug: review-a-twin-access-log
status: needs-review
check_markers: 19
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Review a twin access log

The **FLEET** view includes a **view as** control. It lets you inspect a scoped fleet view, review scoped rollups and examine the access log.

> **Scope enforcement is advisory**
>
> The fleet scope is a browser-side filter. The access log is self-asserted. It does not provide authentication or access control for the underlying data.

## Before you start

- Open the Behavioural Twin workspace from the **TWIN** module. [CHECK: Is the customer-visible workspace label “Digital Twin,” “Behavioural Twin,” or “TWIN”?]
- Open **FLEET**.
- [CHECK: What access level is required to use **view as**?]

## Inspect scoped fleet access

1. In **FLEET**, find the **view as** control.
2. Select a scope. [CHECK: What choices are available in the live **view as** control?]
3. Review the banner above the data. It identifies the active perspective and explains that scope enforcement is advisory.
4. Check which twins remain visible in the scoped view.
5. Look for **Nothing in scope.** if the selected scope has no eligible records.

The underlying fleet data is served as static files.

## Check redaction status

1. Review the records shown under the selected scope. [CHECK: Does the scoped FLEET view support side-by-side comparison with the operator view?]
2. [CHECK: Which household-level or restricted fields are visible in the scoped FLEET records?]
3. Confirm that the advisory scope state is visible above the data rather than hidden in a tooltip.

The product does not state the exact field-level redaction rules in the available guidance. [CHECK: Which fields are redacted for each scope?]

## Review scoped rollups

1. Review **ATTENTION** to see which twins want a human today.
2. Review **RESIDUAL DISTRIBUTION** to compare residual norms against the 0.18 trust threshold.
3. Review **PROVINCE COHORTS** for grouped twin, household, median residual norm and trust information.
4. Review **PROGRAMME ROLLUP** for the programme summary. [CHECK: Does the **view as** scope also apply to **PROGRAMME ROLLUP**?]
5. Check the stated coverage. A rollup only covers twins within scope and does not estimate the omitted villages.

## Inspect the hash-chained activity log

1. Open **Access log**.
2. Review the recorded activity. [CHECK: Does each access-log entry display its associated scope?]
3. Inspect the chain information shown for each entry. [CHECK: Is the previous hash-chain link displayed in each customer-visible access-log entry?]
4. Check the recording information. [CHECK: Does each access-log entry show when the view was recorded?]
5. [CHECK: Does selecting the same **view as** scope again create a new access record?]

The log is self-asserted and hash-chained. [CHECK: Does the access log visibly verify its own sequence, or is that only an internal property?] It does not independently enforce who may access the data.

## Interpret the access state

- **Recording this view…** and **Recording…** indicate the recording state. [CHECK: Do they specifically indicate that an access entry is being written?]
- **Not recorded.** is the visible status when an entry has not been recorded. [CHECK: Does it mean no access record was created?]
- **Nothing in scope.** is the visible status for an empty scope. [CHECK: Does it mean the selected scope has no eligible records?]
- **No twins in scope, so there is no rollup to show.** indicates that no twins are available for the rollup.
- **Scope enforcement is advisory** means the visible fleet view is filtered in the browser.
- **Recording this view…** appears while the activity is being recorded.

## Tips

- Keep the advisory scope banner visible when presenting a scoped fleet view.
- Treat the access log as evidence of recorded activity, not as a security boundary.
- Check programme-rollup coverage before using a rollup to describe the full programme.
- Use **view as** to reproduce a scoped view before discussing what it shows.

## If something goes wrong

- If the view says **Not recorded.**, repeat the scoped view and check the **Access log** again. [CHECK: What should you do if the entry is still absent?]
- If the scoped view contains no records, check the selected scope. [CHECK: What causes the scoped view to contain no records?]
- If a restricted field appears to be missing, do not assume it was redacted. Check the visible redaction state. [CHECK: Where is the field-level redaction status shown?]
- If the access log does not show its expected chain information, record the visible state before reporting the issue. [CHECK: What does it mean when the access log does not verify, and what recovery steps should be taken?]

## Related

- [Explore a behavioural twin](../how-to/explore-a-behavioural-twin.md)
- [Review business performance](../how-to/review-business-performance.md)
- [Run a portfolio analysis](../how-to/run-a-portfolio-analysis.md)
- [Navigate Lumen8 workspaces](../workspace/navigate-lumen8-workspaces.md)
