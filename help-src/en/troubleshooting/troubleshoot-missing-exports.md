---
title: "Troubleshoot missing exports"
description: "Diagnose missing PDF, spreadsheet, CSV, DXF and trace exports caused by incomplete runs, absent libraries or browser restrictions."
product: lumen8
lang: en
section: troubleshooting
slug: troubleshoot-missing-exports
status: review
check_markers: 4
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Troubleshoot missing exports

Some exports do not appear because the model behind them never finished, a required library is absent, or the browser stopped the download. Work through these checks in order.

## What this does

An export depends on the run and inputs used to produce it. Lumen8 writes a dash, an empty cell or a stated reason where a number is missing. It may also refuse to build a file when the model it needs is absent.

This page helps you distinguish between a missing value inside a file and a file that never downloaded.

## Before you start

- Confirm that the run finished.
- Check whether a stage failed. The results panel names failed stages and their errors.
- Check whether the export is offered for the current view. Each product exposes its own export formats.
- Note the format. PDF, spreadsheet, CSV, DXF and daily trace exports use separate writers, so one format can fail while another succeeds.

## Check the run before exporting

1. Open the results or engineering pack for the run you want to export.
2. Read the stage list. A failed stage retains its error message. A stage that did not run is identified separately rather than shown as a zero.
3. Fix the failing stage and run the design again. A stale run does not reflect the new inputs.
4. Confirm that the values required by the export exist. Where a value is missing, the export may print a dash and, where the engine recorded it, the reason.

Depending on the export and view, examples of missing-input or failed-export messages include:

- **SLD:** `No SLD model`, `DC design unavailable — strings will not render`, and `MV design unavailable — collector bus will not render`.
- **Finance:** `cashflow not available`, `Cash flow unavailable — provide a complete run.`, and `Project NPV could not be computed (a price or cost is missing).`
- **Aquaculture:** `No harvest volume on the run: the offtake cannot be applied.`, `No cycles produced yet.`, and `Lender pack could not be built.`
- **CSV:** `CSV has no data rows.` and `CSV text is empty`.
- **Utility:** `No data host: the library is empty.`, `ground_tin:terrain.elevation raster missing or incomplete`, and `layout is missing or not an object`.

## Missing libraries

Some writers need a file-writing library to be present in the page. When it is absent, the export stops with a named message.

| Format | Message you may see | What to do |
| --- | --- | --- |
| PDF | `jsPDF is required to write the dossier PDF` | The PDF writer library did not load in this page. Reload the page and try again. |
| PDF | `jsPDF is required to write the lender PDF` | Reload the page and try again for the lender pack. |
| PDF | `jsPDF is required to build the lender pack PDF` | Reload the page and try again for the aquaculture lender pack. |
| PDF | `jsPDF is required to build the term sheet` | Reload the page and try again for the parametric cover term sheet. |
| Spreadsheet | `JSZip missing from window` | The spreadsheet writer library did not load. Reload the page and try again. |
| Spreadsheet | `JSZip is required to write .xlsx` | Reload the page and try again. |
| Spreadsheet | `window.JSZip missing` | Reload the page and try again. |
| Spreadsheet | `JSZip is required to build the XLSX` | Reload the page and try again for the aquaculture workbook. |

[CHECK: is the exact label of the export control shown on each screen? The facts name **Export** but do not specify each per-format control label.]

## Exports blocked by the browser

- If the browser blocks automatic downloads, allow downloads for the site in its browser settings and try again.
- If a copy action reports `Copy failed` or `Could not copy`, select the text manually and copy it.
- Some browsers or private windows do not retain local storage. If you see `Project storage is unavailable in this browser. Projects will be lost on reload.`, export before leaving or reloading the page.
- If a project is too large for a share link, use **Export** to save the file instead of sharing a link.

## Exports that need a run first

- The daily trace CSV needs a completed simulation. Without one, the export may report `No run yet. Run the project first.` or `No cycles produced yet.`
- The aquaculture lender pack needs revenue and an offtake price. Without them, it may report `No lender pack: the run has no revenue and no offtake price.`
- The parametric cover term sheet needs a burn history and a trigger. Without them, it may report `No burn analysis: load the history and set a trigger.`
- The methods document can display `_(no validation report loaded)_` and `_(no climate benchmark loaded)_` when those inputs were not supplied.

## DXF site plan

The Utility DXF writer runs in the browser and needs no second service. It creates an ASCII DXF R12 file. Other DXF export paths may differ.

If you see `Genesis server offline`, that message may belong to an engineering DXF path that calls the Genesis backend. It does not, by itself, show that the Utility browser-based DXF writer is unavailable.

[CHECK: the exact menu path to the DXF control on the Utility screen is not stated.]

## If something goes wrong

- `Export failed:` — the writer encountered an error. Read the detail that follows, fix the named missing input, then try again.
- `PDF save failed:` — the document was built, but the browser refused the save. Allow downloads for the site and try again.
- `The download failed` — the browser stopped the file. Check the download settings and try again.
- `The browser could not read this file` — [CHECK: is this error specifically shown during export, and is re-importing a boundary or data file the supported remedy?]
- `Workbook could not be built.` — check the stage errors for missing inputs.
- `Project storage is unavailable in this browser.` — export the run before reloading because it may not be recoverable afterwards.
- `Audit log unavailable` or `Request log is not available from this app server.` — [CHECK: do these messages specifically indicate that an export completed, and are they specifically about a provenance trail?]

## Related

- [Troubleshoot missing or stale data](../troubleshooting/troubleshoot-missing-or-stale-data.md)
- [Troubleshoot design validation failures](../troubleshooting/troubleshoot-design-validation-failures.md)
- [Export a utility engineering package](../how-to/export-a-utility-engineering-package.md)
- [Export a grow feasibility dossier](../how-to/export-a-grow-feasibility-dossier.md)
- [Export aquaculture results](../how-to/export-aquaculture-results.md)
