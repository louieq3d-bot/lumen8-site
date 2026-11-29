---
title: "Export an agrivoltaics report"
description: "Export agrivoltaics results with provenance, assumptions, sources and model notes included in the report."
product: lumen8
lang: en
section: how-to
slug: export-an-agrivoltaics-report
status: review
check_markers: 5
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Export an agrivoltaics report

Export an agrivoltaics run as a report that records what produced its numbers, which evidence it used, and what remains uncertain.

## Before you start

1. Run an agrivoltaics model so there are results to export. [CHECK: how to select the export format is not stated.]
2. Make sure the run has completed. [CHECK: whether partial runs can be exported is not stated.]

## Export the report

1. Open the agrivoltaics workspace for the completed run.
2. Select **Export**.
3. Choose the report format. [CHECK: available formats and exact labels are not stated.]
4. Review the model note before downloading. The report states: **“This file is generated software output. It is not a certification, a valuation or professional engineering advice.”**
5. Download the report.

## What the report records

### Provenance

Each export includes a shared provenance record. It contains:

- the tier stamp;
- the run hash;
- the computed-at time;
- engine versions;
- sources;
- attribution.

The export is labelled **“Indicative — interactive tier (T0)”**. The tier stamp is included in the file rather than used to block the export.

### Assumptions and missing data

Every number keeps its basis. A recorded basis can be:

- **Measured**
- **Modelled**
- **Derived**
- **Prior**
- **Literature**
- **Assumed**
- **Input**

A missing value appears as **“n/a”** with its reason. It is not shown as zero. If the reason is unavailable, the report shows **“not recorded”**. A value that was not calculated in the run appears as **“not computed in this run”**.

### Sources and attribution

The report identifies the sources and attribution associated with the run. If source information is missing, it shows **“Source head unknown”**.

### Model notes

The report includes a model note and records values that cannot be treated as established facts. Examples include:

- **Crop not recorded**
- **basis not recorded**
- **licence not recorded**
- **structure not recorded**
- **version not recorded**
- **Source head unknown**
- **not computed in this run**

The report also identifies the **Solar engine** and **PV rain-shelter** where these apply.

## Report content

Agrivoltaics exports can include:

- monthly results;
- climate and light data;
- water and nutrient data;
- energy data;
- yields;
- accuracy information;
- assumptions;
- net cashflow;
- vector charts;
- provenance and model notes.

PDF charts use vector graphics rather than canvas screenshots. They remain sharp when printed and zoomed.

## If something goes wrong

### The `.xlsx` export cannot be written

**“JSZip is required to write .xlsx”** means that JSZip is not available to the export writer. [CHECK: the supported way to install or load JSZip in the live browser is not stated.]

### A value is missing

Check the basis and model note. A missing value should remain **“n/a”** with its reason rather than being treated as zero.

### The export does not reflect the expected run

Check the run hash, computed-at time, engine versions, tier stamp, sources and attribution in the export’s provenance section. [CHECK: the procedure for rerunning a stale agrivoltaics model is not stated.]

## Related

- [Run an agrivoltaics model](../how-to/run-an-agrivoltaics-model.md)
- [Compare agrivoltaics designs](../how-to/compare-agrivoltaics-designs.md)
- [Design a controlled-environment farm](../how-to/design-a-controlled-environment-farm.md)
- [Review unexpected results](../troubleshooting/troubleshoot-unexpected-results.md)
- [Troubleshoot missing exports](../troubleshooting/troubleshoot-missing-exports.md)
