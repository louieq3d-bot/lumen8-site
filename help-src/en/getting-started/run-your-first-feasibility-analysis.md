---
title: "Run your first feasibility analysis"
description: "Run a feasibility analysis from a selected village through area selection, digital-twin generation, engineering analysis and dossier review."
product: lumen8
lang: en
section: getting-started
slug: run-your-first-feasibility-analysis
status: needs-review
check_markers: 5
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Run your first feasibility analysis

This guide takes you from a selected village to a reviewed bankable dossier. You will define the area to model, generate its digital twin, review the engineering analysis and open the resulting dossier.

## Before you start

1. Open Lumen8 and select a village from the map or village list.
2. Confirm that the **Village Profile** shows the intended village.
3. Make sure the Genesis server is available. The opening screen displays **GOB SERVER ONLINE** when it is available.
4. Run **Run hourly sim** to obtain the load profile required for sizing.

[CHECK: The facts do not describe how to start the Genesis server from within Lumen8.]

## 1. Open the Genesis review

1. Open **GENESIS** from the application header.
2. If the Engineering Studio is already open, select **⚡ GENERATE TWIN FIRST**.
3. Review the village context shown on the opening screen. This includes **HOUSEHOLDS**, **UNELEC**, **PSH**, **TIER**, **TOPO** and **IDM**.
4. Select **ENTER GENESIS →** to start the run.

Only one Genesis run can be in progress at a time. Opening Genesis clears earlier Genesis data held in the browser, so each opening starts fresh.

## 2. Select the area to model

Genesis opens with a review map after the pipeline finishes.

1. Select **▭ SELECT AREA** to drag a rectangle over the settlement you want to model.
2. Alternatively, select **⬠ POLYGON** and click each corner. Select the first point or press **Enter** to close the polygon.
3. Check the readout for the number of buildings and hectares inside the selection.
4. Select **✓ BUILD TWIN FROM SELECTION** to rebuild the engineering output for that area only.
5. Select **⟲ FULL AREA** if you want to restore the whole village.

The **AOI CROPPED** banner reports how many buildings were kept and dropped. The solar, battery and inverter ratings remain based on the platform sizing controls. Cropping does not resize the plant.

### Area selection checks

- Make sure the rectangle covers the intended buildings.
- Make sure the polygon contains at least three distinct corners.
- If no polygon appears, select **click corners**, then select the first point or press **Enter** to close it.
- If the map still shows the default village area, select **FULL AREA** and repeat the selection.

## 3. Generate the digital twin

1. Review **DESIGN SUMMARY**. This shows **Buildings**, **Poles**, **Backbone**, **Drops**, **Max Vdrop** and **Compliance**.
2. Review **PV · BESS · PCS** to confirm the system capacities used in the design.
3. Review **CAPEX · ALL-IN · LINKED TO SYSTEM SELECTOR**. This includes the household and watt-peak figures, the **Hardware BOQ (this twin only)** total and its category breakdown.
4. Review **PLN COMPLIANCE** and address any failed checks before continuing.
5. Select **ENTER 3D TWIN →** to inspect the physical model.
6. Confirm that the scene reports the live status shown in the 3D review, for example **Three.js scene live**.
7. Inspect the building, pole and network layers in the **3D VILLAGE TWIN** panel.
8. Use the **TIME OF DAY** control to review the model at different times of day.

The 3D review supports **DAY**, **NIGHT**, terrain presentation, engineering and presentation modes, and layer visibility.

## 4. Run the engineering analysis

Open **Engineering Studio** from the current workspace.

1. Confirm that the selected village matches the twin.
2. Review the region and catalogue status shown above the engineering tabs. [CHECK: Is this wording accurate for the current Engineering Studio layout?]
3. Select **Generate Package**.
4. Wait while the engineering kernel, validation engine and lightning-risk model run. [CHECK: Do these three stages run together during Generate Package?]
5. Review the results in the engineering tabs:
   - **SLD** and **SLD-Live**
   - **BOM**
   - **TCC**
   - **Verification**
   - **Sizing**
   - **LPS**
   - **Catalogue**
   - **Validation**
   - **Export**
6. Check **PV (optimal)** and **BESS (optimal)** against the sizing results.
7. Review the voltage, cable-loading, earthing and lightning-protection checks.
8. Confirm that the package shows **Clear for construction** only after the relevant checks have passed. [CHECK: What exact validation state is required before Clear for construction appears?]

## 5. Review and export the bankable dossier

1. Return to the Genesis review screen.
2. Select **PUSH TO BANKABLE DOSSIER →** to pass the engineered bill to the dossier for the current browser session.
3. Select **Bankable (20pg)** in the village profile. [CHECK: Does **Bankable (20pg)** open the dossier described in this step, and what is its current page count?]
4. Review the dossier sections, including:
   - village profile and investment thesis;
   - system sizing;
   - financial key performance indicators;
   - bankability;
   - funding stack;
   - risks and environmental and social considerations;
   - document index.
5. Check that the dossier uses the Genesis **Hardware BOQ (this twin only)** after the hand-off.
6. Review any failed compliance or validation items before relying on the result.

Reopening Genesis clears the hand-off. If this occurs, push the current Genesis bill to the dossier again.

## If something goes wrong

### The Genesis server is offline

If the opening screen shows **GOB SERVER OFFLINE · start with launch-genesis-server.bat**, **ENTER GENESIS →** is disabled. Start the Genesis server and reopen Genesis.

### The run stops

On the **⚠ GENESIS HALTED** screen, read the reason, code and **REMEDIATION** line. You can then select **RETRY**.

### The engineering package does not run

- Confirm that the current village has a twin. A twin from another village is not accepted.
- Confirm that **Run hourly sim** has run. Without an hourly profile, the sizing stage cannot run.
- Select **Generate Twin** or **RE-RUN GENESIS FOR THIS VILLAGE**, as applicable.
- If the Genesis server is unavailable, Engineering Studio shows limited topology and a browser fallback. Regenerate with Genesis online when server-rendered output is required.

### The 3D view does not open

- Confirm that the Genesis review stage is present.
- Reopen the 3D Twin from the review screen.
- If the message says that Three.js did not load, hard-reload the page with **Ctrl+Shift+R** and retry.
- If the 2D preview failed, the scene uses the procedural terrain fallback.

### An export is missing

- Confirm that the relevant engineering package has been generated.
- For **SLD-Live**, confirm that the verification report is available.
- For **TCC**, confirm that the package contains overcurrent protection devices.
- Regenerate the package if the required engineering stage was not run.

## Tips

- Use **VIEW GOB FOOTPRINTS** to check building polygons before selecting the area.
- Use **REGISTRATION QA** to check the alignment between the building footprints and satellite imagery.
- Use **DIGITIZE** when you need a classified land-use view for the selected area.
- Keep the selected area narrow when you only need to model part of a settlement. Confirm the building count before rebuilding the twin.
- Do not rely on a partial-network result as a complete compliance verdict.

## Related

- [Choose and compare villages](../getting-started/choose-and-compare-villages.md)
- [Build a utility digital twin](../how-to/build-a-utility-digital-twin.md)
- [Export a utility engineering package](../how-to/export-a-utility-engineering-package.md)
- [Review a solar dossier](../how-to/review-a-solar-dossier.md)
- [Troubleshoot generation and 3D errors](../troubleshooting/troubleshoot-generation-and-3d-errors.md)
