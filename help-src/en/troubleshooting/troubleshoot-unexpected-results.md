---
title: "Troubleshoot unexpected results"
description: "Identify assumptions, missing stages, stale inputs, weak data and unsupported comparisons when Lumen8 results look incorrect."
product: lumen8
lang: en
section: troubleshooting
slug: troubleshoot-unexpected-results
status: review
check_markers: 1
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Troubleshoot unexpected results

Unexpected results often reflect missing evidence, a stale design or an assumption that has not been made explicit. Check the output’s status and provenance before changing the model.

## Check the run status

1. Review the stage timeline or results panel.
2. Identify any stage marked **running**, **error**, **rejected**, **stale** or **idle**.
3. Read its warning and error message. It usually names the missing input or failed stage.
4. Correct the input or resolve the upstream error, then run the affected workflow again.

A stage that did not run does not produce a valid zero. Lumen8 displays an em dash or a named gap when no result exists.

## Check for assumptions

1. Review the **ASSUMPTION REGISTER** for utility results or the **Evidence** tab for Grow results.
2. Check each value’s basis: **Measured**, **Modelled**, **Derived**, **Prior**, **Literature**, **Assumed** or **Input**.
3. Look for values marked **ASSUMED**, **VERIFY** or **NO BASIS**.
4. Confirm that the assumption is acceptable for the question you are asking.
5. Replace or verify material assumptions where applicable, then rebuild the result.

Lumen8 also distinguishes an indicative siting result from a surveyed design. A rating based on derived position and assumed values is not the same as a rating based on measured site data.

## Check for missing stages

1. Review the stage inspector and timeline.
2. Confirm that every stage required by the selected output has completed.
3. Open warnings on stages marked **idle**, **error** or **rejected**.
4. Correct the failed stage first. Later stages may depend on its output.
5. Run the pipeline again and confirm that the missing output now appears.

Examples of missing-stage warnings include:

- **COST stage produced nothing**
- **FINANCE stage did not run**
- **Finance produced numbers but no gate could be evaluated**
- **The layout stage never executed, so no cache figure here means anything**
- **Yield stage produced no data for this chart**
- **Part of the electrical data is missing, so some figures are shown as —**

A chart or table cannot compensate for absent upstream data. Lumen8 does not replace a missing result with a plausible average.

## Check for stale inputs

1. Look for the **Stale** banner in Grow results.
2. Check whether the input changed after the last build.
3. Review any warning that says edited outputs are not updated or will be discarded on the next run.
4. Select **Build again** or re-run the affected workflow.
5. Confirm that the stale warning has cleared.

In Grow, changing an input can invalidate selected stages. Until you rebuild, the displayed result may still represent the previous design.

## Check the data grade

1. Read the grade and its reason in the relevant results panel.
2. Determine whether the evidence is measured, observed, modelled, assumed or inherited from a fallback.
3. Look for warnings about a single source, missing independent evidence or a stand-in dataset.
4. Do not treat a single-source result as corroborated.
5. Use the result for screening if the grade is weak, or collect better evidence before making an investment or engineering decision.

A single dataset cannot be graded as though it were independent evidence. A fallback may preserve the screen, but it does not create independent corroboration.

## Check resource and weather inputs

For utility energy results:

1. Confirm that the weather archive or user-supplied weather file was accepted.
2. Check for missing irradiance, temperature, wind or humidity series.
3. Review whether the run used a pinned dataset, a baked cache, a provisional dataset or a fallback archive.
4. Check whether the resource was graded and whether multiple sources agree.
5. Avoid quoting a lender-grade P90 unless the run provides the required evidence.

For hydro results:

1. Read the flow grade and reason.
2. Check whether the flow is based on live data, an ensemble, a donor catchment or model-only evidence.
3. Review the environmental-flow assumption and the flow-duration-curve warnings.
4. Treat grade E as a screening result.
5. Use on-site flow evidence before relying on a firm-capacity or investment conclusion.

## Check a suspicious result

1. Compare the output with the physical and design bounds shown in the interface.
2. Look for warnings that describe an impossible or out-of-range value.
3. Check whether a required unit, flow, head, capacity or currency is missing.
4. Confirm that the reported result came from the current run rather than a cached or fallback input.
5. Correct the upstream value and run the affected stage again.

For example, a hydro scheme reporting **3,000 megawatts** is outside this module’s scope. The interface flags it as an upstream scheme error, not as a valid result.

## Check unsupported comparisons

1. Confirm that both results used the same metric definition, currency, basis and grading rules.
2. Check whether one side contains assumptions, fallback data or an indicative price.
3. Check whether one side is a screening estimate and the other has measured inputs.
4. Check whether the comparison uses the same time horizon, energy basis and financial basis.
5. Avoid ranking results when the evidence grades or calculation bases differ.

Do not compare a bankable result with an indicative one as if they were equivalent. A fallback, an assumed tariff or a single-source resource can materially change the result.

## If the result still looks wrong

1. Save the current run or export the available evidence.
2. Record the run hash, stage status, data grade and warnings.
3. Check the troubleshooting guidance for missing or stale data, validation failures and unexpected results.
4. If the issue remains, capture the visible warning and the stage that produced it before contacting support. [CHECK: the live product’s support channel and the information it requires are not specified.]

## Tips

- Read **Fidelity tier** and **Input fingerprint** before comparing headline metrics.
- Treat **ASSUMED**, **VERIFY**, **NO BASIS** and **NOT CITABLE** as evidence statements, not minor labels.
- Use the **Business Case** and **Cost & finance** views together in Utility. The business case names the binding constraint; the finance tab shows the underlying model.
- A **fallback** can keep a workflow available, but it does not open a bankable gate.
- A missing value is not zero. Fix or acknowledge the missing evidence before using the result.

## Related

- [Troubleshoot missing or stale data](../troubleshooting/troubleshoot-missing-or-stale-data.md)
- [Troubleshoot design validation failures](../troubleshooting/troubleshoot-design-validation-failures.md)
- [Troubleshoot missing exports](../troubleshooting/troubleshoot-missing-exports.md)
- [Review utility metrics](../how-to/review-utility-metrics.md)
- [Review hydro accuracy](../how-to/review-hydro-accuracy.md)
