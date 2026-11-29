---
title: "Compare agrivoltaics designs"
description: "Compare agrivoltaics array configurations using area-weighted crop-light impact and other exported metrics with their assumptions and provenance."
product: lumen8
lang: en
section: how-to
slug: compare-agrivoltaics-designs
status: needs-review
check_markers: 0
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Compare agrivoltaics designs

Use this guide to compare agrivoltaics designs with different array configurations. It covers crop-light impact, supporting light results and other exported metrics while preserving each result’s basis, assumptions and missing-data reasons.

## Before you start

- Run each agrivoltaics model before comparing its results.
- Use comparable site, weather and crop inputs where possible. Otherwise, differences may reflect the inputs rather than the array configuration.
- Check the light engine used by each run. The available engines are **T0** and **T1**, and their assumptions should be reviewed before treating their results as equivalent.
- Check the crop-light impact metric and relevant model provenance.
- Note whether each layout provides an array/open-area split. If it does not, the whole cropped area is assigned to the array zones.

## Compare crop-light impact

1. Open the agrivoltaics workspace.
2. Run the first design and record its area-weighted crop-light impact.
3. Run the second design with the same site, weather and crop inputs. Change only the array configuration you want to test.
4. Compare the **Area-weighted annual PAR reduction over the array zones (reference excluded)** value for each run.
5. Check whether each result is based on the **T0 interior** model or the **T1** light model.
6. Review the result notes for limits that affect interpretation. These may include:
   - **No `edge` zone: T0 cannot resolve finite-parcel edges and no validated correction exists.**
   - **No rows: every cell is open field.**
   - **The layout carried no array/open area split, so the whole cropped area was assigned to the array zones.**
   - **The layout gives the under-array zone no area, so the under-array count is n/a.**
   - **The layout has no rows: array zones carry no area and the whole cropped parcel is open field.**
   - **T1 needs pitch, table slant width, clearance and a row length.**
   - **T1 with no rows needs a receiver window.**

## Review the supporting light metrics

For each design, review the light outputs that help explain the crop-light impact:

- **Mean daily DLI over the zone**
- **Under the modules**
- **Open field: the reference by definition**
- **Outer rows / row ends**
- **Inter-row gap**
- The monthly light profile
- Representative-day light, where calculated
- The hourly zone profile

Check the modelling basis shown with each value. It can be **Measured**, **Modelled**, **Derived**, **Prior**, **Literature**, **Assumed** or **Input**. Missing values appear as **n/a** with their reason and are not treated as zero.

## Compare other exported metrics

1. Export the agrivoltaics results for each design.
2. Open the exports and compare the same metrics in both files.
3. Review the metric groups included in the agrivoltaics export, including:
   - Crop light and energy results
   - Water and nutrient results
   - Energy results
   - Yield results
   - Accuracy results
   - Assumptions
4. Confirm that each metric has a recorded basis and unit.
5. For any missing metric, use **n/a** and the stated reason. Do not treat missing data as zero or as a failed design.
6. Review the provenance in each export. It records the tier stamp, run hash, computation time, engine versions, sources and attribution.
7. Review the tier stamp recorded in each export; exports are available at the interactive tier.

## Interpret the comparison

- Treat the crop-light result as an area-weighted annual comparison over the array zones, with the open-field reference excluded.
- Use **Mean daily DLI over the zone** to understand typical daily light exposure.
- Use **Under the modules** and **Open field** to distinguish modelled light within the array from the unshaded reference.
- Use monthly and representative-day results to identify seasonal differences between configurations.
- Review energy, water, nutrient and yield metrics alongside crop light. A change in crop-light impact may also affect wider system results.
- Record the modelling basis, assumptions, engine version and missing-data reasons with the comparison.

## Tips

- Change one design variable at a time where possible.
- Keep the modelled weather year and crop specification consistent.
- Review the tier stamp recorded in each export; exports are available at the interactive tier.
- If one design has no rows, compare it with open field rather than interpreting its array-zone value as a conventional row layout.
- If T0 reports no `edge` zone, do not interpret it as evidence that finite-parcel edge effects are zero.
- The export is generated software output. It is not a certification, valuation or professional engineering advice.

## If something goes wrong

- **No crop-light impact is shown:** confirm that the run completed. Check the export and model notes for missing inputs or unsupported engine conditions, and verify that the layout and design contain the inputs required by the selected T0 or T1 engine.
- **An array-zone result is n/a:** check whether the layout gives that zone an area and whether the layout contains rows.
- **The designs use different crop-light engines:** compare them cautiously and label the T0 and T1 results separately.
- **A value differs from the source model:** check the export provenance, engine versions and assumptions. Do not replace a missing export value with zero.
- **The comparison appears inconsistent:** verify that both runs used the same crop, site and weather inputs.

## Related

- [Run an agrivoltaics model](../how-to/run-an-agrivoltaics-model.md)
- [Export an agrivoltaics report](../how-to/export-an-agrivoltaics-report.md)
- [Review unexpected results](../troubleshooting/troubleshoot-unexpected-results.md)
- [Compare project scenarios](../how-to/compare-project-scenarios.md)
