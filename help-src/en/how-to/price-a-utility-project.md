---
title: "Price a utility project"
description: "Learn how Lumen8 assigns rates to design quantities to produce a utility bill of quantities, CAPEX estimate and finance inputs."
product: lumen8
lang: en
section: how-to
slug: price-a-utility-project
status: needs-review
check_markers: 4
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Price a utility project

Pricing turns quantities produced by the utility design pipeline into a bill of quantities (BoQ), a CAPEX estimate and the inputs the finance stage works from. The **Cost** stage performs this work from the preceding design outputs, the selected country, the project currency and the active cost scenario.

This process does not replace supplier quotations. It uses public cost benchmarks and calculated quantities to produce an engineering estimate for review.

## Before you start

1. Run a utility design. The **Cost** stage runs as stage 8 of the ten-stage pipeline. [CHECK: is the Cost stage unavailable until the preceding design stages complete?]
2. Confirm that the site country and project currency are set. Lumen8 does not apply a default country or currency.
3. Review the design outputs for missing information. Missing design data can leave lines unpriced or carried as allowances.
4. Open **ENGINEERING PACK** after the run finishes.
5. Open **COST & FINANCE** or **BILL OF MATERIALS**.

## How pricing works

### 1. The pipeline creates the bill of quantities

The **Cost** stage builds the BoQ from the preceding design stages. It can include quantities for items such as:

- **PV module**
- **DC electrical BOS (string cable, combiners, connectors, earthing)**
- **Dual-axis tracker structure**
- **Fixed-tilt mounting structure**
- **Single-axis tracker structure**
- **Mechanical & electrical installation (incl. pile driving, commissioning)** [CHECK: is this line always included as a priced BoQ item?]
- **Access / service road**
- **Cable trench**
- **Cable trench (excavation)**
- **Perimeter fence**
- **Site clearing and tree removal**
- **Site grading — cut (bank measure)**
- **Site grading — fill (compacted measure)**
- **Topsoil strip, stockpile and respread**
- **Surplus spoil disposal**
- **Site drainage (swales, culverts)**
- **O&M building and warehouse**
- **Initial spare parts**
- **Crane mobilisation and primary lifts**
- **Construction all-risk insurance**
- **Grid connection charge** (or a per-kW grid connection allowance where applicable)
- **DC capacity (Wdc)**
- **BESS energy (pack/BMS/enclosure/thermal/fire)**
- **BESS power (PCS/switchgear/controls)**
- **Balance of plant (collection, control, internal MV, fencing)**

Some electrical and storage inputs do not have a fixed contract shape. The pricing stage therefore uses only the field names it can identify confidently. If it cannot identify the required capacity, the corresponding line remains unpriced.

### 2. Each quantity is matched with a rate

A line receives a rate only when the design provides the quantity needed for that rate. Lumen8 does not invent a quantity to make a line calculable.

The rate unit must match the quantity unit. For example:

| Line | Rate basis |
|---|---|
| **PV module** | per Wp |
| **DC electrical BOS (string cable, combiners, connectors, earthing)** | per Wdc |
| **Dual-axis tracker structure** | per Wdc |
| **Fixed-tilt mounting structure** | per Wdc |
| **Balance of plant (collection, control, internal MV, fencing)** | per kW-AC |
| **BESS energy (pack/BMS/enclosure/thermal/fire)** | per kWh |
| **BESS power (PCS/switchgear/controls)** | per kW |
| **Access / service road** | per square metre |
| **Perimeter fence** | per metre |
| **Site grading — cut (bank measure)** | per cubic metre |
| **Site grading — fill (compacted measure)** | per cubic metre |
| **Cable trench (excavation)** | per cubic metre |

The selected **Cost scenario** controls adjustments to the base rates. **Moderate** uses the published regional table without adjustment. **Conservative** and **Advanced** apply their defined adjustments. **Custom** uses the regional table with your own line overrides.

Country-specific regional multipliers also affect equipment and civil costs. There is no inherited country or currency default.

### 3. Lumen8 checks for duplicate pricing

The BoQ builder owns quantities. The rate-side completion only adds a line when:

- the published BoQ does not already contain that line; and
- the line does not already use the same rate key.

This prevents a line from being counted twice when a later calculation would produce the same cost item.

### 4. The BoQ produces the CAPEX estimate

After rates are assigned, the priced BoQ is consolidated into CAPEX. The estimate is then passed to the **Finance** stage.

Some costs are handled outside the CAPEX total, including decommissioning (net of salvage), financing fees, VAT (PPN) on construction, and working capital. Other costs may be held in the finance calculation rather than the CAPEX estimate, including:

- **Debt service reserve account (initial funding)**
- **Grid connection (wind-side, substation reinforcement excluded)** [CHECK: confirm whether this is a finance-held cost outside CAPEX for the selected rate set]
- **Owner's permitting (environmental permit, licences, grid studies)**

Network-upgrade or connection fees may also be excluded where they are not included in the selected rates.

## Lines that may remain unpriced

Some lines require information that the current design does not provide. Lumen8 leaves these unpriced instead of applying an invented rate.

Common examples include:

- **MV step-up transformer (inverter stations)**: if the electrical stage does not publish an inverter count, the transformer kVA may be estimated from AC capacity at a specified power factor plus an oversize allowance; pricing can still depend on other required inputs.
- **MV cable**: no cable schedule or sized collector cable is available.
- **Substation**: no high-voltage level is supplied.
- **BESS energy (pack/BMS/enclosure/thermal/fire)**: no recognisable energy capacity is available.
- **BESS power (PCS/switchgear/controls)**: no recognisable power capacity is available.
- **CCTV camera**, **Met station** and **SCADA system**: in the current cost database these are quantity-only lines with no bundled citable unit-cost benchmark.
- **Gen-tie length NOT SET — not costed** (when the gen-tie length is unavailable)

The engineering pack distinguishes these cases from genuine zero quantities. For example, pile quantity is zero when no piles are set out in the layout and no grading sheet has reached the BoQ.

## Review the result

1. Open **BILL OF MATERIALS** to review every quantity and its assigned rate.
2. Check for lines marked **not estimated** or **not priced**.
3. Review any allowance. An allowance is not the same as a supplier quotation.
4. Open **COST & FINANCE** to review CAPEX and the applicable finance metrics, including LCOE and, where applicable, LCOS, LLCR and PLCR. LCOS is blank for a solar-only plant and warns when a battery is present but discharged nothing.
5. Use **Compare** to compare estimates. [CHECK: does Compare compare the estimate with another completed design?]

## Tips

- Review CAPEX per Wp and the largest CAPEX items when assessing a cost estimate.
- Confirm that electrical capacities are present before expecting transformer, MV cable or substation lines to be priced.
- Confirm that BESS energy and power capacities are present before expecting storage lines to be priced.
- Treat earthworks rates as low-confidence where the site model is an envelope rather than a detailed take-off.
- Review the selected grid connection and financing assumptions in **COMMERCIAL**.

## If something goes wrong

### A line has no rate

Check whether the required quantity is present and whether its unit matches the rate basis. Do not assign a rate to a line that lacks a valid quantity.

### A battery cost is missing

Check that the design publishes both energy and power capacity. Energy and power are priced separately.

### A cable or transformer cost is missing

Check the electrical design outputs. Missing collector cable schedules, inverter counts or high-voltage levels can prevent those lines from being priced.

### The result differs from a tender

The BoQ uses public benchmarks and calculated quantities. It does not include every commercial adjustment, local quotation or supplier-specific condition.

### A later finance change does not appear to update

Open **COMMERCIAL**, change the required input and press **Apply**. The finance stage reruns and refreshes the engineering pack. Until it is applied, **BUSINESS CASE** shows **NOT THIS RUN**.

## Related

- [Configure a utility project](../how-to/configure-a-utility-project.md)
- [Design a utility layout](../how-to/design-a-utility-layout.md)
- [Design a grid connection](../how-to/design-a-grid-connection.md)
- [Review utility metrics](../how-to/review-utility-metrics.md)
- [Export a utility engineering package](../how-to/export-a-utility-engineering-package.md)
