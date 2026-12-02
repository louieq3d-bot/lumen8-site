---
title: "Export a geothermal prospect dossier"
description: "Learn how to review and export available geothermal screening results, with clear limits on data, drill targets and exports."
product: lumen8
lang: en
section: how-to
slug: export-a-geothermal-prospect-dossier
status: review
check_markers: 0
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# Review and export a geothermal prospect dossier

Geothermal screening helps you assess a work area and review a ranked prospect. You can inspect geological evidence, resource estimates, economics, confidence and provenance in the prospect dossier.

> [!IMPORTANT]
> Geothermal results are screening estimates, not reserve statements. In the current build, only Tangkuban Perahu has the thermal evidence needed to complete a screening run. Other work areas will usually stop with `EVIDENCE_UNAVAILABLE`.

## Before you start

1. Open the Geothermal workspace.
2. In the **PROSPECTS** panel, select **Tangkuban Perahu**.
3. Wait for the screening run to finish.
4. Read the run banner. It contains the prospect count, evidence-layer count, top score and confidence band, **P90**, **P50**, **P10**, **LCOE**, plant type and **p(success)**.

Only one run can run at a time. If you select another area while a run is active, it is queued behind the current run.

## Generate the screening result

The run passes through eight stages:

1. Resolving work area
2. Reading satellite evidence
3. Building favourability composite
4. Extracting prospects
5. Deriving conceptual model
6. Monte Carlo resource (SNI 13-6171)
7. Techno-economics
8. Drill targeting

The result states that it is modelled from satellite night-time land-surface temperature and a global elevation model, and that it is a screening estimate, not a reserve statement.

### Resource estimates

The **RESOURCE** tab presents:

- **P90 (CONSERVATIVE)** in MWe
- **P50 (PROBABLE)** in MWe
- **P10 (OPTIMISTIC)** in MWe
- A **Monte Carlo MWe histogram** with dashed P lines
- The SNI 13-6171-1999 parameter set
- A **Tornado** chart showing which input moves the result most; it may be empty after a screening run

P90 is the conservative case and P10 is the optimistic case under the product’s stated Indonesian convention. These are modelled capacities, not proven reserves.

## Review the prospect dossier

Open the dossier in either of these ways:

1. Select the highest-ranked row in the **PROSPECTS** list.
2. Select **Best prospect** in the header.

The **PROSPECT DOSSIER** shows the prospect identity, work area, province, area, data mode and screening verdict. Its headline boxes are **SCORE**, **P50**, **CONFIDENCE** and **DATA MODE**.

The dossier contains these tabs:

- **OVERVIEW**
- **THERMAL**
- **STRUCTURE**
- **ALTERATION**
- **DEFORMATION**
- **CROSS-SECTION**
- **RESOURCE**
- **ECONOMICS**
- **PROVENANCE**

### Geological evidence

Review the available evidence under the relevant tabs:

- **THERMAL** shows per-scene thermal persistence and acquisition details; heat-flow points are unavailable because there is no IHFC registry.
- **STRUCTURE** shows a 16-bin lineament rose diagram and density statistics; the rose groups pixels by direction from the grid centre and does not show a measured fault strike.
- **ALTERATION** shows optical evidence layers with acquisition, cloud and quality information.
- **DEFORMATION** usually shows no deformation evidence because satellite radar (InSAR) evidence is absent; any displayed figures are unitless 0-to-1 memberships, not deformation measurements.

The **CROSS-SECTION** tab presents the conceptual reservoir top, thickness, temperature and area. A section line is not drawn in the available build, so the visible section remains unavailable.

### Drill targets, sections and polygons

Drill targeting is calculated in the eighth screening stage. In the current build, the computed drill targets and value-of-information results are not surfaced in the dossier.

A combined export containing drill targets, sections, polygons and accompanying documentation is not reachable in the current build, although the code for it exists.

### Economics and confidence

The **ECONOMICS** tab presents:

- **CAPEX**, **LCOE** and **NPV**, with deterministic and risked figures
- **IRR**
- **PAYBACK (YR)**
- **CAPACITY**
- **P(SUCCESS)**
- Plant selection based on resource temperature
- Exploration, production and injection well counts

The risked **NPV** weights the P90, P50 and P10 cases, then multiplies the result by the prospect’s **p(success)**. A confidence band of C corresponds to a `p(success)` of 0.45. This is a modelled confidence value, not a measured drilling-success rate.

Use the run banner as the source of truth for the run’s headline result. In the current build, every prospect dossier can show the first prospect’s resource and economics because the run keeps one result of each for the dossier.

## Export the available data

1. Open the **PROSPECT DOSSIER** for the prospect.
2. Select **PROVENANCE**.
3. Review the **Provenance ledger** and **Source registry**.
4. Select **EXPORT LEDGER**.

The **PROVENANCE** tab provides **EXPORT LEDGER**, which downloads the provenance ledger as JSON. It is the only reachable export in this build.

A reachable PDF dossier export control is not exposed in the current build. Do not use a generic **Export** action unless it appears beside the relevant document in your live interface.

## Review the caveats

Before relying on the results, confirm that the live output states that:

- It is a screening estimate, not a reserve statement.
- The exported PDF dossier describes itself as a desk study built from open data and modelled assumptions.
- The exported PDF dossier states that it is not a survey, not an engineering design and not a quotation.
- **BLIND** means the build has no supplied manifestation data. It is not a confirmed surface-expression finding.
- The available map does not draw geothermal prospect markers, work-area outlines or composite rasters.
- The cross-section line is not drawn in the current build.
- The visible dossier may reuse the first prospect’s resource and economics after a run.
- The **Tornado** may be empty after a screening run.

## If something goes wrong

### The run stops at the evidence stage

Other work areas usually stop with `EVIDENCE_UNAVAILABLE` because they fall outside the available thermal evidence. Choose **Tangkuban Perahu** for the complete demonstration run.

### No map layers or prospect markers appear

The Geothermal map draws no product-specific layers in this build. The **COMPOSITE**, **DISAGREEMENT** and **QUALITY** controls change no visible map content. The **EVIDENCE STACK** controls are also unavailable.

### The dossier does not show a section

The conceptual model is available under **CROSS-SECTION**, but no section line is drawn. There is no working map control for drawing one in this build.

### The drill targets are missing

Drill targeting runs, but its results are not surfaced in the current dossier interface.

### The PDF or Leapfrog export does not appear

The dossier PDF and Leapfrog export are not reachable in the current build. Use **EXPORT LEDGER** under **PROVENANCE** for the available JSON export.

## Related

- [Screen a geothermal prospect](../how-to/screen-a-geothermal-prospect.md)
- [Assess geothermal economics](../how-to/assess-geothermal-economics.md)
- [Navigate Lumen8 workspaces](../workspace/navigate-lumen8-workspaces.md)
- [Troubleshoot missing exports](../troubleshooting/troubleshoot-missing-exports.md)
- [Frequently asked questions](../reference/faq.md)
