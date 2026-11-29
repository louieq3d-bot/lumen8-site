---
title: "Review hydro accuracy"
description: "Review predicted-versus-observed results, validation bands and the evidence grade of a Hydro run."
product: lumen8
lang: en
section: how-to
slug: review-hydro-accuracy
status: review
check_markers: 0
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Review hydro accuracy

Hydro accuracy helps you assess how closely modelled results match published operating data. The **How accurate is the engine?** workspace shows the comparison, its method, its limits and the evidence grade for the run.

## Before you start

You need a Hydro run with available validation results. If no validation results are loaded, the panel displays **Not yet measured**.

## Interpret the predicted-versus-observed charts

1. Open the Hydro workspace and select **How accurate is the engine?**
2. Review the four small scatter charts under **Predicted vs observed (per metric)**.
3. Read each chart with the horizontal axis as the published value and the vertical axis as the predicted value.
4. Treat points on the dashed 1:1 line as agreement between the predicted and published values.
5. Review the shaded **±25 %** band around the 1:1 line. A point inside this band is within the hydrology validation tolerance.
6. Use **Per-plant comparison** to see each plant's predicted values, observed values and errors.
7. Read **Method and limits** for the validation method and its limitations.
8. Check the accuracy chip on the answer card for the run's one-line accuracy summary.

Each plotted point represents one operating plant. A prediction with no published value is not assessable and should not be treated as an agreement or disagreement.

## Understand the evidence grade

The flow grade describes the evidence behind the run's flow estimate:

- **Grade A**: at least 12 continuous months of on-site gauge records.
- **Grade B**: a donor record from the same river.
- **Grade C**: a calibrated ensemble.
- **Grade D**: a model-only run with `spreadRel ≤ 0.30`.
- **Grade E**: model disagreement or RiverATLAS data only.

A lower grade means the flow evidence is less complete. Grade E is the default starting point. A staff-gauge record is the next step for improving the evidence.

## Check the golden-run results

The **Golden runs · power at the PDD design point** workspace shows measured power at design points for the available validation plants.

1. Open **How accurate is the engine?**
2. Select **Golden runs · power at the PDD design point**.
3. Review the design-point table.
4. Check the H4 gate status shown below the table.

The energy, NPV and BOQ legs may still be marked **NOT RUN**. This means that the displayed design-point check does not by itself confirm those outputs.

## If something goes wrong

- **Not yet measured**: validation results are unavailable for the current run.
- **Golden runs not loaded**: the golden-run data could not be read, so no design-point check is shown.
- **Some probes did not answer**: unknown results remain not assessable. They are not treated as clear results.
- A small validation sample indicates limited confidence in the displayed tolerance. Review the method and limits before using the result to support a decision.

## Tips

- Compare the number of assessable plants, not only the number of plotted points.
- Read the accuracy limits before relying on the ±25 % band.
- Treat the grade as an evidence statement, not a guarantee of project performance.
- Check the per-plant table when a chart appears to show disagreement. It identifies which plants contribute to the pattern.

## Related

- [Review hydro accuracy](../how-to/review-hydro-accuracy.md)
- [Screen a hydroelectric site](../how-to/screen-a-hydroelectric-site.md)
- [Design a hydroelectric scheme](../how-to/design-a-hydroelectric-scheme.md)
- [Troubleshoot unexpected results](../troubleshooting/troubleshoot-unexpected-results.md)
- [Glossary](../reference/glossary.md)
