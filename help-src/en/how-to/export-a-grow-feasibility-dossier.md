---
title: "Export a grow feasibility dossier"
description: "Export a completed Grow run as a technical dossier, workbook, bill of materials, methods document or RFQ workbook."
product: lumen8
lang: en
section: how-to
slug: export-a-grow-feasibility-dossier
status: needs-review
check_markers: 0
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# Export a grow feasibility dossier

The **Export** view turns a completed Grow run into files for review or sharing. The files are written in your browser. Nothing is uploaded, and unknown numbers remain empty rather than becoming zero.

## What this does

Export offers these downloadable outputs from the same run:

- **Feasibility dossier (PDF)** — the technical study. It covers the design, climate and light, water and nutrients, energy, production, yield accuracy, grower losses, costs, assumptions and sources.
- **Full workbook (XLSX)** — all KPIs with their units and basis, monthly climate and light, hourly energy, bill of materials, operating costs, nutrients, yield and losses, assumptions and sources.
- **Lender pack (PDF)** — debt sizing, DSCR, downside case and risks for a bank or fund.
- **Lender pack (XLSX)** — cash flow, debt schedule and downside case as a workbook.
- **Energy 8,760 hours (CSV)** — hourly load by class, supply by source, photovoltaic generation and battery state of charge.
- **Bill of materials (CSV)** — the priced bill of materials as a CSV file.
- **Project file (JSON)** — the whole run, to reopen or reproduce it elsewhere.

The methods document is available separately as Markdown, JSON or PDF.

## Before you start

- You need a completed run. If the run has not finished, the export options remain unavailable and the panel shows **No completed run yet**.
- The page address contains a serialised representation of the design, so a copied link can reopen the same farm.
- Grow shows this disclaimer: **Indicative — every number is computed in your browser on one weather year. Not a permit-grade result.**

## Export the files

1. Open **Grow** on the rail to reach the studio.
2. Complete the setup steps: **Place**, **Crops**, **Environment**, **System**, **Add-ons** and **Build**.
3. After the build finishes, open **Results**.
4. After opening **Results**, press **Export** in the stepper to open the **Export** view.
5. Select **Feasibility dossier (PDF)** to create the technical dossier. The file is named `lumen8-grow-dossier-<input_hash 8>.pdf`.
6. Select **Full workbook (XLSX)** to create the spreadsheet. The file is named `lumen8-grow-workbook-<input_hash 8>.xlsx`.
7. Select **Bill of materials (CSV)** to save the priced bill of materials as a CSV file.
8. For procurement documents, select **Download RFQ (XLSX)** to download the request for quotation as a workbook.
9. Open the downloaded files and review the **Assumptions** and **Sources** sections before sharing them.

## Workbook structure

The full workbook contains these sheets in order:

1. **Summary**
2. **Monthly**
3. **Energy 8760**
4. **BOM**
5. **OPEX**
6. **Nutrients**
7. **Yield & losses**
8. **Assumptions**
9. **Sources**

The **Energy 8760** sheet contains hourly load by class, supply by source, photovoltaic generation and battery data.

## Technical model

The PDF and workbook draw from the same technical model. It includes monthly climate and light, water and nutrients, energy, yields, accuracy, assumptions and sources.

A value absent from the run remains unknown. It appears as a dash in the PDF and an empty cell in the workbook. It is never treated as zero.

## Methods document

The methods document explains how the model produced its results. It includes:

- the engine version
- the input hash
- assumed values
- the validation summary, including raw and corrected results and the within-25-percent check
- the climate benchmark table
- the equations used by each stage
- how to reproduce the run
- the review status, shown as **not yet independently reviewed** when applicable

You can export it as Markdown, JSON or PDF. A methods JSON file contains the full input. Load the same `GrowInput` or its URL-state serialisation and run `js/grow/core/pipeline.js#runGrow(input, host)` to reproduce the run.

## If something goes wrong

- **jsPDF is required to write the dossier PDF** — the PDF/ZIP library is not loaded on this page.
- **window.JSZip missing** — the PDF/ZIP library is not loaded on this page.
- **Buku kerja tidak dapat disusun** — the workbook could not be built. Run **Build** again, then export it.
- **Paket pemberi pinjaman tidak dapat disusun** — the lender pack could not be built. The lender analysis needs cash flow with positive revenue and an interest rate. Enter an interest rate or select an available programme, apply it and build again.
- **A run must complete before its methods can be exported** — finish the build before exporting the methods document.
- **Choose a methods JSON file first** — select the methods JSON before using the methods export option.

## Tips

- Use the dossier PDF for a reader who needs the technical study.
- Use the full workbook for a reviewer who needs to trace each KPI to its unit and basis.
- Use the methods document when someone asks how a figure was produced.
- Money in the dossier and full workbook appears in US dollars.
- The first eight characters of the input hash identify the inputs used for the run in the file name. The full input hash also appears in the methods document.

## Related

- [Design a controlled-environment farm](../how-to/design-a-controlled-environment-farm.md)
- [Model crop growth](../how-to/model-crop-growth.md)
- [Compare crop performance](../how-to/compare-crop-performance.md)
- [Size a grow farm system](../how-to/size-a-grow-farm-system.md)
- [Review grow operation alerts](../how-to/review-grow-operation-alerts.md)
