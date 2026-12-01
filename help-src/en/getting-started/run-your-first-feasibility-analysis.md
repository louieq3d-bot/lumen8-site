---
title: "Run your first feasibility analysis"
description: "Run a feasibility analysis from a selected village through area selection, digital-twin generation, engineering analysis and dossier review."
product: lumen8
lang: en
section: getting-started
slug: run-your-first-feasibility-analysis
status: review
check_markers: 0
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# Run your first feasibility analysis

This guide takes you from a selected village to a reviewed bankable dossier. You will define the area to model, generate its digital twin, review the engineering analysis and open the resulting dossier.

## Before you start

1. Open Lumen8 and select a village from the map or village list.
2. Confirm that the selected village is the intended village.
3. Make sure the Genesis server is available. The opening screen displays **GOB SERVER ONLINE** when it is available.

## 1. Open the Genesis review

1. Open **Genesis** from the application header.
2. If the Engineering Studio is already open, select **⚡ GENERATE TWIN FIRST** on the blocked full single-line diagram card to start the twin.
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
- If no polygon appears, click each corner, then select the first point or press **Enter** to close it.
- If the map still shows the default village area, select **⟲ FULL AREA** and repeat the selection.

## 3. Generate the digital twin

1. Review **DESIGN SUMMARY**. This shows **Buildings**, **Poles**, **Backbone**, **Drops**, **Max Vdrop** and **Compliance**.
2. Review **PV · BESS · PCS** to confirm the system capacities used in the design.
3. Review **CAPEX · ALL-IN · LINKED TO SYSTEM SELECTOR**. This includes the household and watt-peak figures, the **Hardware BOQ (this twin only)** total and its category breakdown.
4. Review **PLN COMPLIANCE** and address any failed checks before continuing.
5. Select **Enter 3D Twin →** to inspect the physical model.
6. Confirm that the status line reads **Three.js scene live**.
7. Inspect the building, pole and network layers in the **3D VILLAGE TWIN** panel.
8. Use the **TIME OF DAY** control to review the model at different times of day.

The 3D twin screen supports **DAY**, **NIGHT**, terrain presentation, engineering and presentation modes, and layer visibility.

## 4. Run the engineering analysis

Open **Engineering** from the application header.

1. Confirm that the selected village matches the twin.
2. Review the region selector and catalogue staleness banner in the Engineering Studio top bar.
3. Select **Generate Package**.
4. Wait while the engineering package is generated.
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
6. Review the **Sizing** tab and compare the system results with the sizing inputs.
7. Review the voltage, cable-loading, earthing and lightning-protection checks.
8. Review the package's **Clear for construction** status.

## 5. Review and export the bankable dossier

1. Return to the Genesis review screen.
2. Select **Push to Bankable Dossier →** to use the Genesis bill on the dossier's CAPEX pages for the current browser session.
3. Review the dossier sections, including:
   - village profile and investment thesis;
   - system sizing;
   - financial key performance indicators;
   - bankability;
   - funding stack;
   - risks and environmental and social considerations;
   - document index.
4. Check that the dossier's CAPEX pages use the Genesis bill after the hand-off.
5. Review any failed compliance or validation items before relying on the result.

Reopening Genesis clears the hand-off. If this occurs, push the current Genesis bill to the dossier again.

## If something goes wrong

### The Genesis server is offline

If the opening screen shows **GOB SERVER OFFLINE · start with launch-genesis-server.bat**, **ENTER GENESIS →** is disabled. Start the Genesis server and reopen Genesis.

### The run stops

On the **⚠ GENESIS HALTED** screen, read the reason, code and **REMEDIATION** line. You can then select **RETRY**.

### The engineering package does not run

- Confirm that the current village has a twin. A twin from another village is not accepted.
- Confirm that an hourly profile is available. Without one, the sizing stage cannot run.
- Select **RE-RUN GENESIS FOR THIS VILLAGE** in the Engineering Studio, as applicable.
- If the Genesis server is unavailable, Engineering Studio shows limited topology and a browser fallback. Regenerate with Genesis online when server-rendered output is required.

### The 3D view does not open

- Confirm that the Genesis review stage is present.
- Reopen the 3D Twin from the review screen.
- If the message says that Three.js did not load, hard-reload the page and retry.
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
