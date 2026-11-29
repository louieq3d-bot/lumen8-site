---
title: "Export a utility engineering package"
description: "Generate and download utility engineering outputs, including SLD drawings, bills of materials, BOQs, DXF files and validation reports."
product: lumen8
lang: en
section: how-to
slug: export-a-utility-engineering-package
status: review
check_markers: 4
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Export a utility engineering package

The **Engineering Studio** turns a village’s energy system into an engineering package. It includes a single-line diagram, a bill of materials, a bottom-up bill of quantities, verification results, protection checks, validation findings and export files.

Some outputs are generated in the browser. Server-rendered outputs require the local Genesis backend.

## Before you start

1. Select a village on the map. If no village is selected, the studio asks you to **Select a village first.**
2. Open the **Engineering** panel in the header. You can also use `Shift+E`.
3. Check the status pill:
   - **SERVER** means the Genesis backend is available.
   - **fallback (no server)** or **offline** means some outputs are limited.
4. Check the catalogue warning. A catalogue older than 90 days is shown as stale.
5. Review the **REGION** setting. It sets the pricing region for the bill of materials and defaults from the village’s province when possible.
6. Review **PE-APPROVED**. It is your declaration and is not checked against an engineer’s credentials.

## Generate the engineering package

1. Select **⚡ GENERATE**.
2. Wait while the engineering kernel runs. The button displays **⏳ GENERATING…** while processing.
3. When generation completes, the studio makes the engineering tabs available.
4. If generation fails, read the **Engineering generation failed** message. Check the browser console and the Genesis server status.

Changing **REGION** after a package exists regenerates the package.

## Review the single-line diagram

Open the **SLD** tab.

1. Choose **📋 Simplified** for a single-sheet diagram.
2. Choose **🔍 Full** for a multi-sheet package. This requires a Genesis 3D twin for the same village.
3. If the full package is unavailable:
   - Select **⚡ GENERATE TWIN FIRST** to create the twin.
   - Select **⚡ RE-RUN GENESIS FOR THIS VILLAGE** if a twin exists for another village.
   - Select **📋 SHOW SIMPLIFIED SLD INSTEAD** to use the simplified drawing.
4. Use **⤧ FIT** to fit the drawing in the viewport.
5. Use **100%** to display it at its nominal size.
6. Scroll to zoom and drag to pan.
7. Select **↓ SVG** to download the diagram as an SVG file.
8. Select **↓ DXF** to download the diagram as an DXF file.

The **SLD-LIVE** tab displays bus voltages, branch loading and BESS state beside the diagram. These values are simulated from power-flow results, not live operational telemetry.

## Download the bill of materials

Open the **BOM** tab.

1. Check the pricing region, catalogue version and grouping.
2. Choose one grouping:
   - **Flat**
   - **Grouped**
   - **Summary**
3. Review each row’s SKU, tag, description, quantity, unit, unit cost, total cost and confidence.
4. Select **↓ XLSX** to download the Excel bill of materials.

The **↓ CSV** control on this tab downloads the **IEC 60364-5-52 cable schedule** as an Excel workbook, not a CSV file.

## Review the bottom-up bill of quantities

Open the **BOM** tab in the Utility-scale design workspace. The bill of quantities is presented as a **Bottom-up BOQ**.

1. Run the utility design.
2. Open the **ENGINEERING PACK**.
3. Select **BILL OF MATERIALS**.
4. Review the quantities, rates and totals.
5. Select **Export** to download the available bill-of-quantities output.

[CHECK: the exact export format and download action for the Bottom-up BOQ are not stated.]

## Review verification and validation

### Verification

Open the **VERIFICATION** tab. It shows:

- Whether power flow and short-circuit verification converged or failed.
- Any violations and suggested fixes.
- Bus voltages in per unit.
- Cable loadings.
- PV string checks for cold open-circuit and hot maximum-power voltage.
- Short-circuit current by bus.

### Validation

1. Open the **VALIDATION** tab.
2. Review the number of rules run and findings returned.
3. Review the **ERRORS**, **WARNINGS** and **INFO** counts.
4. Check each finding’s rule ID, element, value, limit, cited standard and suggested fix.
5. Select **↻ RE-RUN** to run the validation again.

A **PASS — clear for construction** badge means the package has no validation errors. It does not confirm approval by a licensed professional. The findings retain the information item **DRAFT — Not yet approved by licensed PE**.

## Review protection and lightning risk

### Protection coordination

Open the **TCC** tab to review time-current curves for protective devices. The chart reports coordination losses where curves cross.

[CHECK: the exact export action for a TCC chart is not stated.]

### Lightning risk

Open the **LPS** tab.

1. Enter the building **Length (m)**, **Width (m)** and **Height (m)**.
2. Enter the number of **Persons**, **Hours/day** and **Location**.
3. Set **PV system?** and **BESS?** according to the building.
4. Select **⚡ ASSESS RISK**.
5. Review the protection class, efficiency, expected strikes, risk results, termination requirements and recommendations.

The LPS calculation requires the Genesis backend.

## Export related engineering outputs

Open the **EXPORT** tab. Available formats include:

- HTML Calc Report
- Excel BOM Workbook
- Cable Schedule (XLSX)
- AutoCAD DXF (SLD)
- SVG (SLD)
- JSON-LD (full package)
- CGMES 2.4.15
- Construction-Issue Pack

Select **📦 DOWNLOAD ALL (HTML + XLSX + DXF + JSON)** to download those four formats together.

The **Construction-Issue Pack** requires an approved package. Every export is made by the Genesis backend.

## Export utility design documents

After a utility design finishes:

1. Select **ENGINEERING PACK**.
2. Open the **DOCUMENTS** tab.
3. Select the required report or drawing.

[CHECK: the exact document list and download controls in **DOCUMENTS** are not stated.]

## If something goes wrong

### Genesis server unavailable

The browser can provide a simplified fallback. The fallback does not provide every server output, and **TCC** is unavailable for a browser-fallback package.

To restore server-rendered outputs, start the Genesis backend and generate the package again. [CHECK: the customer-facing command for starting the Genesis backend is not stated.]

### The full SLD is unavailable

Confirm that a Genesis 3D twin exists for the selected village. If the twin belongs to another village, select **⚡ RE-RUN GENESIS FOR THIS VILLAGE**.

### No SLD is available

Read the message shown on the **SLD** tab. It may indicate that the server returned no sheets or no SVG.

### BOM is not yet generated

Run the engineering package before opening or downloading the BOM.

### Validation findings are present

Review the cited standard, affected element, measured value and suggested fix. Correct the design and regenerate the package before relying on the validation result.

### Exports are missing

Check the status pill and the **EXPORT** tab. Confirm that the required output is listed and that the Genesis backend is available. For DXF, the utility documentation also provides a browser-side writer, but its exact customer-facing action is not stated.

## Related

- [Export a utility engineering package](../how-to/export-a-utility-engineering-package.md)
- [Configure a utility project](../how-to/configure-a-utility-project.md)
- [Design a utility layout](../how-to/design-a-utility-layout.md)
- [Review utility metrics](../how-to/review-utility-metrics.md)
- [Troubleshoot missing exports](../troubleshooting/troubleshoot-missing-exports.md)
