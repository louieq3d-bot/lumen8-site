---
title: "Compare agrivoltaics designs"
description: "Compare agrivoltaics designs using annual PAR reduction, supporting light outputs and exported metric provenance."
product: lumen8
lang: en
section: how-to
slug: compare-agrivoltaics-designs
status: needs-review
check_markers: 0
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# Compare agrivoltaics designs

Use this guide to compare agrivoltaics designs with different array configurations. It covers crop-light impact, supporting light results and other exported metrics while preserving each result’s basis, assumptions and missing-data reasons.

## Before you start

- Run each agrivoltaics model before comparing its results.
- Use comparable site, weather and crop inputs where possible. Otherwise, differences may reflect the inputs rather than the array configuration.
- Check the light engine used by each run. The default engine is **T0**; **T1** is available only when its host capability and design requirements are met. Review each engine’s assumptions before treating their results as equivalent.
- Check the crop-light impact metric and relevant model provenance.
- Note whether each layout provides an array/open-area split. If it does not, the whole cropped area is assigned to the array zones.

## Compare crop-light impact

1. Compare the **Area-weighted annual PAR reduction over the array zones (reference excluded)** value for each run.
2. Check the modelling basis and model notes for each result.
3. Check whether each result is based on the **T0 interior** model or on a **T1** run that completed.
4. Review the result notes for limits that affect interpretation. These may include:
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
- **Open field (reference; cropped land outside the array)**
- **Outer rows / row ends** (a defined zone label; T0 does not form this zone)
- **Inter-row gap**
- **profile_monthly**
- **rep_days**
- **hourly_zone**

Check the modelling basis shown with each value. It can be **Measured**, **Modelled**, **Derived**, **Prior**, **Literature**, **Assumed** or **Input**. Missing values appear as **n/a** with their reason and are not treated as zero.

## Compare other exported metrics

1. Review the agrivoltaics export content for each design.
2. Compare the same metrics in the exports.
3. Confirm that each metric has a recorded basis and unit.
4. For any missing metric, use **n/a** and the stated reason. Do not treat missing data as zero or as a failed design.
5. Review the provenance in each export. It records the tier stamp, run hash, computation time, engine versions, sources and attribution.
6. Review the tier stamp recorded in each export; exports are available at the interactive tier.

## Interpret the comparison

- Treat the crop-light result as an area-weighted annual comparison over the array zones, with the open-field reference excluded.
- Use **Mean daily DLI over the zone** to understand typical daily light exposure.
- Use **Under the modules** and **Open field** to distinguish modelled light within the array from the unshaded reference.
- Review energy and crop metrics alongside crop light. Review the assumptions and missing-data reasons for each metric.
- Record the modelling basis, assumptions, engine version and missing-data reasons with the comparison.

## Tips

- Change one design variable at a time where possible.
- Keep the modelled weather year and crop specification consistent.
- Review the tier stamp recorded in each export; exports are available at the interactive tier.
- If one design has no rows, compare it with open field rather than interpreting its array-zone value as a conventional row layout.
- If T0 reports no `edge` zone, do not interpret it as evidence that finite-parcel edge effects are zero.
- The export is generated software output. It is not a certification, valuation or professional engineering advice.

## Related

- [Run an agrivoltaics model](../how-to/run-an-agrivoltaics-model.md)
- [Export an agrivoltaics report](../how-to/export-an-agrivoltaics-report.md)
- [Review unexpected results](../troubleshooting/troubleshoot-unexpected-results.md)
- [Compare project scenarios](../how-to/compare-project-scenarios.md)
