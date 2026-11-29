---
title: "Export aquaculture results"
description: "Export Aqua simulation results as a lender pack or other supporting files for technical, financial, risk and source review."
product: lumen8
lang: en
section: how-to
slug: export-aquaculture-results
status: needs-review
check_markers: 10
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Export aquaculture results

Export the results of an aquaculture simulation for analysis in a spreadsheet or lender review. Aqua Studio can produce a lender pack in PDF or XLSX format. It can also produce supporting exports for the Aqua dossier, site screening certificate, parametric cover, project workbook and site layout.

The lender pack follows the nine components of a feasibility study. It places debt analysis in the financial chapter and stress, failed-crop and downside analysis in the risk and de-risking chapter.

It is intended for screening and design conversations, not for financing, procurement, construction or permitting decisions.

## Before you start

1. Run the aquaculture project before exporting.
2. Add the information needed by the exports:
   - site and project details;
   - species and system;
   - design and layout;
   - revenue and offtake price;
   - loan terms;
   - environmental sources and licences.
3. Check that the run has completed its assessment. Missing values remain **not assessed** with a reason. They are not replaced with zero.
4. Review the source attribution. Each source row records its licence and commercial-use status.
5. Check that any source used for revenue is commercially permitted. A source marked `commercial_ok:false` prevents the result from being stamped bankable.

## Export the daily trace CSV

[CHECK: verify that the Export menu exposes a daily trace CSV option and label]

1. Open the completed aquaculture project.
2. Use **Export**.
3. [CHECK: verify the customer-facing daily trace CSV option and selection path]
4. Save the generated file.

The CSV uses UTF-8 encoding and RFC 4180 formatting. It contains:

- one row for each cycle and day;
- the trace series supplied by Aqua Studio;
- a metadata block at the top so the file identifies itself;
- empty cells where a value is unavailable.

`NaN` values are exported as empty cells. This keeps the file usable for pivot tables and statistical software.

## Export the lender pack PDF

[CHECK: verify the lender-pack PDF option and label in the Export menu]

1. Open the completed aquaculture project.
2. Use **Export**.
3. [CHECK: verify the customer-facing lender-pack PDF selection path]
4. Save the generated PDF.

The lender pack follows nine feasibility-study components. The debt analysis is in the financial chapter. Stress tests, failed-crop analysis and downside analysis are in the risk and de-risking chapter.

Every value retains its basis. Unknown values are shown as **—** with a reason rather than as zero.

[CHECK: verify the lender-pack chapter titles and contents against the exported PDF]

## Export the lender pack XLSX

[CHECK: verify the lender-pack XLSX option and label in the Export menu]

1. Open the completed aquaculture project.
2. Use **Export**.
3. [CHECK: verify the customer-facing lender-pack XLSX selection path]
4. Save the generated workbook.

The workbook contains these sheets:

- **Inputs**
- **Sources and uses**
- **Debt schedule**
- **CFADS and DSCR**
- **Stress**
- **Feasibility**

The debt schedule and cash flow include live formulas. The workbook requests a full formula recalculation when it opens in Excel or LibreOffice.

## Review technical details

[CHECK: verify these fields and their section placement in the lender pack]

The available Aqua result fields include:

- **Species · system**
- **Site class**
- **Sea temperature**
- **Water surface**
- **Air temperature, rain**
- **DO min (mg/L)**
- **DOC max**
- **Start DOY**
- **Stock day**
- **Unit area**
- **Dry yield**
- **Yield per m²**
- **Biomass (kg)**
- **Feed mode**
- **Total served**
- **Critical unmet**

Where the run does not contain enough evidence, the export shows **not assessed** and gives the reason.

## Review financial details

[CHECK: verify these financial fields in the lender-pack PDF]

Aqua finance and lender outputs use fields including:

- **Revenue (USD)**
- **Revenue at market**
- **Revenue with the contract**
- **CAPEX (USD)**
- **OPEX (USD)**
- **Senior debt (USD)**
- **Opening (USD)**
- **Closing (USD)**
- **Interest (USD)**
- **Principal (USD)**
- **Debt service (USD)**
- **CFADS (USD)**
- **Covenant DSCR**
- **DSCR by loan year**
- **LLCR excl. / incl. DSRA**
- **IRR (fraction)**
- **NPV (USD)**
- **Payback (years)**

A project without debt shows **The project carries no debt on these terms.**

If revenue or an offtake price is missing, Lumen8 shows **No lender pack: the run has no revenue and no offtake price.**

Revenue without an offtake contract is marked as market-exposed.

## Review risk and stress details

[CHECK: verify these risk and stress fields in the lender pack]

The lender pack includes stress, failed-crop and downside analysis. Aqua results also use fields including:

- **Risk idx**
- **Expected loss (technical)**
- **Expected payout**
- **Downside from the outbreak Monte Carlo**
- **Critical unmet**
- **PV share**
- **PV used**
- **Annual energy**
- **Annual energy mix**

If no outbreak priors are available, the export shows **No downside band: the run has no outbreak priors for this species or site.**

Unmet critical load is a hard failure. A run with unmet critical kilowatt-hours is not feasible on its current energy design.

## Review sources and licences

The Aqua dossier and lender pack include source attribution details such as:

- **Source ids**
- **Environmental sources used**
- **Species sources cited**
- source name;
- licence;
- commercial-use status;
- source tier.

The lender pack includes an attribution block. A result cannot be stamped bankable when an environmental source is not commercially permitted.

## Other Aqua exports

Depending on the completed run, **Export** may also provide:

- a site and layout GeoJSON;
- the Aqua dossier PDF;
- the site screening certificate PDF;
- a parametric cover term sheet PDF;
- the Aqua export model as XLSX.

The GeoJSON contains the site as a Point. It includes layout units as Polygon features when the species and system geometry agree. It includes the lease area as a Polygon feature when one exists.

## If something goes wrong

### The export is unavailable

- Run the project first.
- Check that the required project fields are complete.
- For a lender pack, confirm that revenue and an offtake price are available.

### The PDF will not build

The PDF export requires jsPDF. If it is unavailable, Lumen8 returns an `EXPORT_LIB_MISSING` error.

### The XLSX will not build

The XLSX export requires JSZip. If it is unavailable, Lumen8 shows **JSZip is required to build the XLSX**.

### The export model is incomplete

The relevant export requires a complete model. It may report one of these messages:

- **buildAquaPdf: a complete AquaExportModel is required**
- **buildAquaXlsx: a complete AquaExportModel is required**
- **buildCertificatePdf: a certificateModel() result is required**
- **buildTermSheetPdf: a term-sheet model is required**

### The result is not marked bankable

Check the attribution block. A bankable result requires all commercial sources and a run tier that supports bankable assessment. The interactive tier is not bankable by itself.

## Related

- [Run an aquaculture simulation](../how-to/run-an-aquaculture-simulation.md)
- [Assimilate aquaculture operations data](../how-to/assimilate-aquaculture-operations-data.md)
- [Review aquaculture site suitability](../how-to/review-aquaculture-site-suitability.md)
- [Review aquaculture 3D playback](../how-to/review-aquaculture-3d-playback.md)
