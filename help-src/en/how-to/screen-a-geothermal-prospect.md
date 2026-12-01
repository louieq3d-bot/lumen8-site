---
title: "Screen a geothermal prospect"
description: "How to screen a geothermal work area in Lumen8: assemble evidence, classify the system and rank prospect segments for follow-up."
product: lumen8
lang: en
section: how-to
slug: screen-a-geothermal-prospect
status: needs-review
check_markers: 1
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# Screen a geothermal prospect

Use this guide to screen a geothermal work area in Lumen8. The screening process combines heat, permeability and fluid evidence into one favourability map, then cuts that map into ranked prospect segments.

The results are screening estimates, not reserve statements. Current data coverage may prevent screening outside Tangkuban Perahu.

## Before you start

- Open the Geothermal workspace through **GEO**.
- Confirm the **AREAS** count. The registry lists 64 WKP work areas.
- Review the **PROSPECTS** pill. It remains **NOT RUN** until a screening run completes.
- Check whether the work area has thermal evidence. In the current build, only Tangkuban Perahu can complete the run.

## 1. Define the prospect area

The unit of screening is a WKP work area.

Before a successful run, the **PROSPECTS** panel lists the published work areas. Each row shows:

- The work-area name.
- Its province code.
- Its area in km².
- Its status, such as **thermal ready**.
- A symbol showing whether thermal evidence covers it (**◉**) or whether it has an approximate envelope (**◈**). A row with no footprint (**○**) is greyed out and cannot be clicked.

Select a work area to start screening. The interface does not offer a way to draw a custom prospect polygon, so a prospect can only be screened inside a published work area.

## 2. Assemble expression and alteration evidence

A screening run builds evidence from the available baked data. The evidence is grouped into three components:

- **Heat**: thermal anomaly and thermal persistence from ECOSTRESS.
- **Permeability**: structural indicators, optical alteration ratios and deformation indicators when available.
- **Fluid**: recharge, drainage density and manifestation proximity when available.

The optical alteration evidence includes:

- **ASTER SWIR argillic alteration (B5+B7)/B6**
- **ASTER SWIR propylitic alteration (B5+B9)/(B6+B8)**
- **Compound iron-oxide index (B4/B2)·(B11/B8)**

Every evidence layer is converted into a membership value and a quality value. Both use a 0-to-1 scale. The quality value accounts for factors such as canopy, cloud and acquisition age, so older, cloudier and more vegetated scenes score lower.

For each component, Lumen8 applies a quality-weighted fuzzy aggregation:

`CRS = Σ(layer weight × quality × membership) ÷ Σ(layer weight × quality)`

If no layer is trusted at a location, the result is treated as unknown rather than zero.

### Thermal evidence

The thermal layer uses night-time land-surface-temperature anomalies and persistence across scenes. The persistence layer measures the proportion of scenes in which a location remains anomalously warm.

The current thermal coverage contains 32 clear ECOSTRESS scenes for Tangkuban Perahu.

### Alteration evidence

The **ALTERATION** tab shows each optical layer with its acquisition date, age, cloud and quality. ASTER scenes carry an archive-age warning because the SWIR detectors failed on 2008-04-23.

### Deformation evidence

The **DEFORMATION** tab uses Sentinel-1 line-of-sight velocity and coherence when available. Its figures are unitless 0-to-1 memberships, never millimetres per year.

### Fluid and structural evidence

The fluid evidence includes:

- **Recharge rate (precipitation × slope-bounded topographic factor)**
- **Drainage density (DEM-curvature stream proxy)**
- **Manifestation proximity (exp-decay to hot springs / fumaroles / craters)**

The structural evidence includes:

- **Lineament density (DEM edge response, moving-window fraction)**
- **Intersection density (minority-azimuth pixels / total lineaments in window)**
- **Dilation tendency under regional SHmax**
- **Slope break magnitude**

Missing input data is never replaced with fabricated values. The current run does not supply a hot-spring or fumarole list, so the manifestation-proximity layer is empty.

## 3. Run the screening

Select an available work area. A run banner appears under **PROSPECTS** and reports the current stage:

1. **Resolving work area**
2. **Reading satellite evidence**
3. **Building favourability composite**
4. **Extracting prospects**
5. **Deriving conceptual model**
6. **Monte Carlo resource (SNI 13-6171)**
7. **Techno-economics**
8. **Drill targeting**

The run stops at the first failed stage and names the stage and error code. Results computed before the failure remain available.

Only one run can proceed at a time.

### Review the run result

A successful run shows:

- The number of prospects and evidence layers.
- The top prospect's score and confidence band.
- **P90**, **P50** and **P10** in MWe.
- **LCOE**, the plant type and **p(success)**.
- The statement: "Modelled from ECOSTRESS night LST + Copernicus GLO-30. Screening estimate, not a reserve statement."

Use the run banner for the run's headline results. The bottom **Prospects:**, **Blind:** and **Σ P50:** fields read a national registry that is not currently baked, so they can show "—" even after a successful run.

## 4. Classify the system

Each prospect is classified from the surface manifestation record:

- **Expressed**: a known surface manifestation lies inside the prospect or within 5 km.
- **Blind**: a complete manifestitation inventory confirms that no known surface manifestation lies inside the prospect or within 5 km.

The current build does not supply a manifestitation inventory, so a missing inventory is classified as **not assessed**, not as confirmed blind. The dossier can show **Blind system — no surface manifestation**, **Blind: not assessed (no manifestation data)** or **Unclassified (blind not assessed)**.

A **BLIND** tag therefore reflects the absence of manifestitation data, not a confirmed finding.

## 5. Rank the prospect segments

Lumen8 combines the three component maps into a composite favourability raster. It then:

1. Keeps pixels at or above the composite threshold.
2. Groups edge-connected pixels.
3. Removes groups below the minimum area.
4. Converts each remaining group into a polygon.
5. Calculates its centroid, area, component means and mean evidence quality.
6. Scores and ranks the prospects.

The prospect score considers:

- The mean composite score inside the polygon.
- The number of components present.
- The mean evidence quality.

A component is present when its mean is at least 0.3. The confidence band reflects both score and evidence quality:

- **A**: score at least 75 and quality at least 0.7 [CHECK: unsourced figure].
- **B**: score at least 60 and quality at least 0.5.
- **C**: score at least 40 and quality at least 0.3.
- **D**: all other results.

The list can show up to 300 prospects. Each row includes its rank, blind or expressed status, prospect ID, name, score, confidence band, P50 estimate and favourability indicator.

## 6. Review a ranked prospect

Select a prospect row or use **Best prospect** to open the **PROSPECT DOSSIER**.

The dossier includes:

- **OVERVIEW**
- **THERMAL**
- **STRUCTURE**
- **ALTERATION**
- **DEFORMATION**
- **CROSS-SECTION**
- **RESOURCE**
- **ECONOMICS**
- **PROVENANCE**

Review the evidence and uncertainty shown in each tab. Every headline number carries an uncertainty band or a stated confidence band. The run stores one resource result and one economics result for the dossier, so the figures shown may be the first prospect's. Confirm the selected prospect's own numbers before quoting them.

## If something goes wrong

### **EVIDENCE_UNAVAILABLE**

The selected work area has no usable evidence coverage. Other work areas usually stop at this stage in the current build.

### **STAGE_NOT_REGISTERED**

A stage dependency is unavailable. The banner names the stage that stopped.

### **UPSTREAM_FAILED**

An earlier stage did not complete. Review the first reported stage error.

### **CONCEPTUAL_MODEL_MISSING**

The conceptual-model stage produced no usable model, so the later resource and economics stages cannot run.

### The map does not show geothermal layers

The current Geothermal map does not draw prospect markers, WKP outlines or composite rasters. Selecting a work area does not move the map to it. The **COMPOSITE**, **DISAGREEMENT** and **QUALITY** controls do not change the map in this build.

### The evidence stack does not appear

The **EVIDENCE STACK** panel can keep showing "Composite engine not yet run" after a run. Its weight sliders and preset controls are not reachable in the current live interface. Runs use the **DOE PFA default** weights.

### The search or filter chips do not update the list

The **Search prospect, WKP or province…** field and the **ALL**, **BLIND ONLY** and **OUTSIDE WKP** chips do not visibly re-filter the prospect list in the current build.

### No cross-section or 3D model appears

The **CROSS-SECTION** tab may show "No section line drawn. Draw one on the map…", but the current interface does not provide a way to draw that line. The 3D cross-section is not available.

## Tips

- Use **Tangkuban Perahu** for a run that can complete in the current build.
- Read the run banner for run-level figures.
- Check the **PROVENANCE** tab for sources, vintage, method, licence and hash information.
- Use **EXPORT LEDGER** in **PROVENANCE** to download the audit ledger as JSON.
- Treat every result as a screening estimate. It does not establish a committed reserve or a drilling programme.
- For current geothermal tariffs or a published national ranking, use an external web search.

## Related

- [Assess geothermal economics](../how-to/assess-geothermal-economics.md)
- [Export a geothermal prospect dossier](../how-to/export-a-geothermal-prospect-dossier.md)
- [Explore village map layers](../how-to/explore-village-map-layers.md)
- [Troubleshoot missing or stale data](../troubleshooting/troubleshoot-missing-or-stale-data.md)
- [Troubleshoot unexpected results](../troubleshooting/troubleshoot-unexpected-results.md)
