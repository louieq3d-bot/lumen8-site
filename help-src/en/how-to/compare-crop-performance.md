---
title: "Compare crop performance"
description: "Review crop yields, compare designs, and assess accuracy and validation evidence in Grow Studio."
product: lumen8
lang: en
section: how-to
slug: compare-crop-performance
status: review
check_markers: 0
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Compare crop performance

Use Grow Studio to review results at crop level, compare candidate designs, and assess the evidence behind the figures. The results are indicative design estimates, not quotes or permit-grade results.

## Before you start

Complete the setup steps and select **Build** to calculate the farm. You need a completed run before the crop and comparison results are available.

## Review crop-level results

1. Open **Grow** from the workspace rail.
2. Complete or review these steps:
   - **Place**
   - **Crop**
   - **Environment**
   - **System**
   - **Add-ons**
3. Select **Build**.
4. Wait for the model to finish. The build runs in your browser using one weather year.
5. Open **Results**, then select **Crop**.
6. Review each selected crop’s:
   - cycle timeline
   - yield per cycle
   - stress flags
   - growth curve
   - annual yield KPI
7. Read **Grower losses** below the crop results. It shows whether a loss has been modelled, the main cause, applied and mitigated losses, and the estimated loss in kilograms and currency.
8. Review the **Overview** for the farm-level headline. Yield per square metre per year is the main result, with the annual total below it.

The Evidence tab states the basis for each input. Treat any result marked **assumed** as provisional.

## Review benchmark comparisons

1. Open the **Science Explorer** from the Grow menu.
2. Select a site:
   - **Jakarta**
   - **Lembang (Bandung highland)**
   - **Surabaya**
   - **Cape Town**
   - **Johannesburg**
3. Select the crops to compare.
4. Compare the matrix. Each crop is a row, and each enclosure is a column:
   - open
   - net
   - gh
   - vf
5. Review each cell’s:
   - suitability verdict
   - yield
   - energy use
   - water use
   - cost per kilogram
   - limiting factor
6. Interpret the verdict:
   - **feasible**: the modelled yield is at least 60% of the crop’s reference yield
   - **marginal**: the modelled yield is 20% to 60% of the reference yield
   - **infeasible**: the modelled yield is below 20% of the reference yield
   - **not-recommended**: the crop and enclosure combination has a hard data restriction
7. Select a cell to open that crop and enclosure combination in **Grow Studio** for detailed review.

To compare full farm designs, use **Compare**. It lists the four most recently pinned runs, lets you select a baseline, and shows measures as deltas.

## Review accuracy evidence

1. Open **Results**, then select **Accuracy**.
2. Review the headline accuracy figures for:
   - the raw model
   - the bias-corrected out-of-sample result
   - the held-out test result
3. Review the predicted-versus-observed scatter.
4. Use the unit picker to change the plotted measure.
5. Review the per-crop table for crop-specific results.
6. Read the climate and energy benchmark sheet.
7. Check the independent-review status.

Validation report version 1 contains raw-model results only. In that case, corrected results are not yet available.

## Review validation status

1. Open **Results**, then select **Evidence**.
2. Review the sources used by the model.
3. Review leaves with **VERIFY** status. These are presented to you as assumed.
4. Review the design defaults applied by the model.
5. Review the published trials used to check the crop models.

Lettuce, basil and tomato are anchored against published field trials. The other seven crops use parameters calibrated to canopy type and remain marked as assumed until further sources are available.

## Tips

- Check **Confidence** for the outcome range, P10, P50 and P90 NPV, and the chance of a positive NPV.
- Use **Business** for NPV, IRR, payback and cost per kilogram.
- Use **Cost** for capital cost, operating cost and the priced bill of materials.
- If you change the design, the run becomes stale. Select **Build again** before relying on updated results.
- A missing market price does not become zero. The cost result covers the priced items only and names the missing prices.
- A retail price can be an upper-bound estimate when no farm-gate price is available.

## If something goes wrong

- If a result is marked **Stale**, return to the **Build** step and run **Build again**.
- If **Climate** or **Light** says the stage has not produced a result, complete **Build**.
- If **Crop** says that no crops are in the input, return to the **Crop** step and select at least one crop.
- If a result is unavailable, check **Evidence** for missing assumptions, source limitations or validation status.

## Related

- [Model crop growth](../how-to/model-crop-growth.md)
- [Design a controlled-environment farm](../how-to/design-a-controlled-environment-farm.md)
- [Size a grow farm system](../how-to/size-a-grow-farm-system.md)
- [Review grow operation alerts](../how-to/review-grow-operation-alerts.md)
- [Export a grow feasibility dossier](../how-to/export-a-grow-feasibility-dossier.md)
