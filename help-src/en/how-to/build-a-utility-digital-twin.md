---
title: "Build a utility digital twin"
description: "Learn how to model a utility site, generate its 3D twin, inspect the scene and move between 2D and 3D views."
product: lumen8
lang: en
section: how-to
slug: build-a-utility-digital-twin
status: needs-review
check_markers: 1
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# Build a utility digital twin

The Utility-scale designer runs a ten-stage design. After a run finishes, **ENGINEERING PACK** becomes available. Open **ENGINEERING PACK**, then select **3D SITE MODEL**. The model is based on the solved plant layout and its view buttons are **WHOLE SITE**, **ARRAY**, **SUBSTATION**, **BESS** and **GEN-TIE**.

## Before you start

- A site must be defined before you can run the design.
- Place a site pin with **DROP PIN**, draw a boundary with **DRAW SITE**, or use one of the quick boxes: **□ 50 ha**, **□ 150 ha** or **□ 300 ha**.
- A design run must finish before **ENGINEERING PACK** becomes available.

## 1. Open the site and run the design

1. Open the Utility-scale designer workspace.
2. Place the site pin with **DROP PIN**, or draw the site boundary with **DRAW SITE**. To draw the boundary, click the corners and double-click or press Enter to close the ring. Press Backspace to remove the last corner or Escape to cancel.
3. Select a fidelity tier:
   - **INTERACTIVE** is the default.
   - **STANDARD**
   - **BANKABLE**
4. Press **RUN DESIGN**. The button reads **RUNNING** with a percentage while the ten stages execute. The status line reports each step.
5. Wait for the run to finish. The status line then reports the run time and selected tier.

Changing the fidelity tier does not recompute an existing run. Results from a run at another tier are marked stale.

## 2. Review the 2D plan

After the run, the map shows a **PLAN VIEW** legend for:

- **Module tables**
- **Inverter stations**
- **Roads**
- **Perimeter fence**
- **Substation and BESS compound**, marked "indicative siting"

Use **EDIT LAYOUT** to review the solved design. [CHECK: does **EDIT LAYOUT** support selecting, moving and deleting rows, and do capacity, cabling, yield and cost remain unchanged?] A re-run discards any edits.

## 3. Open and generate the 3D scene

Open **ENGINEERING PACK** after the run, then select **3D SITE MODEL**.

## 4. Inspect the scene

The utility scene uses its own orbit camera and a directional sun light. The view buttons are **WHOLE SITE**, **ARRAY**, **SUBSTATION**, **BESS** and **GEN-TIE**.

Use the available scene controls to inspect the model.

## 5. Switch between 2D and 3D views

In the 2D plan, **EDIT LAYOUT** remains available after a run. **CLEAR** removes the pin, boundary and results.

## Tips

- Choose the fidelity tier before **RUN DESIGN**. Changing tiers does not recompute the design.
- Review the 2D plan before opening the 3D scene.
- Treat **EDIT LAYOUT** changes as sketches. A re-run discards them.
- Read the **Substation and BESS compound** as indicative siting in the 2D plan.

## If something goes wrong

- If **RUN DESIGN** is disabled, read its tooltip. The stated reasons include:
  - "Place a site pin first — click anywhere on the map".
  - "Draw a site boundary, or use the 50 / 150 / 300 ha quick box".
- If the status line shows **Run stopped at STAGE: reason**, the run stopped at the named stage.
- If the 3D scene is unavailable, see [Troubleshoot generation and 3D errors](../troubleshooting/troubleshoot-generation-and-3d-errors.md).

## Related

- [Configure a utility project](../how-to/configure-a-utility-project.md)
- [Design a utility layout](../how-to/design-a-utility-layout.md)
- [Export a utility engineering package](../how-to/export-a-utility-engineering-package.md)
- [Navigate in three dimensions](../how-to/navigate-in-three-dimensions.md)
- [Troubleshoot generation and 3D errors](../troubleshooting/troubleshoot-generation-and-3d-errors.md)
