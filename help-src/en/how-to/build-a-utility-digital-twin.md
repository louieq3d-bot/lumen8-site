---
title: "Build a utility digital twin"
description: "Learn how to model a utility site, generate its 3D twin, inspect the scene and move between 2D and 3D views."
product: lumen8
lang: en
section: how-to
slug: build-a-utility-digital-twin
status: review
check_markers: 12
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Build a utility digital twin

The Utility-scale designer runs a ten-stage design. After a run finishes, **ENGINEERING PACK** becomes available. A utility 3D scene is also part of the product, but its customer access and displayed plan elements are not confirmed. [CHECK: is the utility 3D scene visible to customers, and where is it opened? What plan elements appear in it?]

## Before you start

- A site must be defined before you can run the design.
- Place a site pin with **DROP PIN**, draw a boundary with **DRAW SITE**, or use one of the quick boxes: **□ 50 ha**, **□ 150 ha** or **□ 300 ha**.
- A design run must finish before **ENGINEERING PACK** becomes available.
- [CHECK: is the 3D utility scene built from the solved layout?]
- [CHECK: does the utility twin require a backend service? The port 8613 dependency is documented for Genesis only.]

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

[CHECK: what control opens the utility 3D scene, and what exact label does it use?]

[CHECK: what exact status text and progress wording appear while the utility scene is building?]

[CHECK: what exact label or badge confirms that the utility 3D scene is live?]

## 4. Inspect the scene

The utility scene includes an orbit camera and a directional sun light. [CHECK: does the utility 3D scene use the Genesis ground-anchored camera, or its own orbit camera? The Genesis bindings for **W**, **A**, **S**, **D**, **Q** and **E**, including the Shift speed rule, are documented for Genesis only.]

[CHECK: is **F** a framing shortcut in the utility twin? It is documented for the Genesis twin only.]

Use the available scene controls to inspect the model. [CHECK: which zoom, pan, orbit and framing controls are exposed to customers in the utility twin?]

## 5. Switch between 2D and 3D views

[CHECK: what controls let you open the utility 3D scene from the 2D plan and return to the plan from 3D?]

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
- [CHECK: does a hard reload fix missing render dependencies in the utility twin? This guidance is documented for the Genesis twin only.]
- If the 3D scene is unavailable, see [Troubleshoot generation and 3D errors](../troubleshooting/troubleshoot-generation-and-3d-errors.md).

## Related

- [Configure a utility project](../how-to/configure-a-utility-project.md)
- [Design a utility layout](../how-to/design-a-utility-layout.md)
- [Export a utility engineering package](../how-to/export-a-utility-engineering-package.md)
- [Navigate in three dimensions](../how-to/navigate-in-three-dimensions.md)
- [Troubleshoot generation and 3D errors](../troubleshooting/troubleshoot-generation-and-3d-errors.md)
