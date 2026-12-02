---
title: "Evaluate hydro finance"
description: "Review debt, DSCR, NPV, IRR, tariffs, funding and lender-view assumptions in the hydro finance workspace."
product: lumen8
lang: en
section: how-to
slug: evaluate-hydro-finance
status: needs-review
check_markers: 0
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# Evaluate hydro finance

Hydro finance gives you a view of debt, funding, tariffs, cash flow and risk analysis for a hydro run. The hydro finance workspace uses the production finance model to rebuild annual cash flow, debt, DSCR, NPV and IRR when inputs change.

## Before you start

The finance inputs use the priced BOQ total when every line is priced, and fall back to the CAPEX band midpoint otherwise.

For off-grid cases, the village is the offtaker. There is no PPA revenue to lend against, so the funding stack and lender case can differ from a grid-connected scheme.

## Review the finance screen

1. Open the hydro run and select **FINANCE**.
2. Review **LUMEN8 Hydro — Finance**.
3. Check whether the screen states that finance has run. If it says **finance not run**, complete the required upstream steps and run **FINANCE** again.
4. Read the central result first. The screen includes:
   - **CAPEX (USD)**
   - **OPEX (USD/yr)**
   - **Cost per served kWh (USD/kWh)**
   - **LCOE (USD/kWh)**
   - **NPV, project (USD)**
   - **IRR, project**
   - **IRR, equity**
   - **Debt sizing**
   - **Debt tenor**
   - **Grace period**
   - **DSCR, minimum**
   - **DSCR, average**
   - **Annual tariff escalation**
   - **Target tariff (USD/kWh)**
5. Check the basis note beside each result. **NOT ASSESSED** means the input is unknown, not zero.
6. Review the finance warnings and caveats before using the result in an investment decision.

## Review debt and DSCR

1. In **Lender view**, check **Debt sizing** and confirm that it is consistent with **Debt tenor**, **Debt share of CAPEX**, and the target DSCR.
2. Review **DSCR, minimum** against the **P50 DSCR covenant**.
3. Review **DSCR, average** and the minimum DSCR across the years with debt service.
4. Check the construction and grace assumptions under:
   - **Construction period**
   - **Debt tenor incl. grace (yr)**
   - **Grace (yr, interest capitalised)**
   - **Debt sculpting**
5. Check **Interest rate** under the finance inputs. If you export the finance workbook, review **Annuity payment (USD/yr)** there.
6. If **Debt sculpting** is shown, confirm that the selected structure is consistent with the project cash flow.

An off-grid case can have no lending case because the village consumes the electricity and provides no PPA revenue.

## Review NPV and IRR

1. Read **NPV, project (USD)** for the unlevered project result.
2. Read **IRR, project** for the project return before financing.
3. Read **IRR, equity** for the return after debt and tax.
4. If **IRR, equity** is blank, check whether the cash flow changes sign within the model's search range. The screen may report that the equity IRR could not be located.
5. Check **Discount rate**, **Tariff mode**, energy assumptions and CAPEX before interpreting a negative result.

The customer-visible **FINANCE** workspace rebuilds the finance model and recalculates the cash flow, DSCR, NPV and IRR when inputs change.

## Check tariffs

1. Read **Tariff (VALUE: schedule FINANCE priced)** to see the tariff used by the finance model.
2. Check **Tariff mode**.
3. For a regulated grid-connected case, select a province with an available location factor.
4. For a user-supplied tariff, select **Custom PPA** and confirm that **Custom year-1 price** is correct.
5. Check **Annual tariff escalation** and any **Step-down price** and **Step-down year (custom)**.

If the province has no published location factor, the screen reports that the location factor was not extracted. For a user-supplied tariff, select **Custom PPA** and enter **Custom year-1 price**. The dossier should flag the basis.

## Review funding and grants

1. In **Lender view**, review the least-cost check and funding stack.
2. Review the **fundingStack** entries, including any grant.
3. Check **Viability-gap grant (USD)** and the proposed **Requested DAK amount**.
4. Compare the amount with the **DAK Energi** award range.
5. If the estimate is below the typical minimum award, consider the screen's stated response: bundle the village with other villages in one kabupaten proposal.
6. If the estimate exceeds the award range, review the funding stack or project size before proceeding.

The DAK Energi assessment is indicative. Programme terms must be loaded from the programme data, and the draft must be lodged by the kabupaten.

## Review the least-cost comparison

1. Check **Least-cost basis**.
2. Compare hydro cost per served kWh with the **PV + BESS (Lisdes cost engine)** comparison where available.
3. Read the least-cost verdict and its basis.
4. If the comparison cannot be made, review the reason. It may be that the hydro case has no cost per served kWh or that the scheme serves no households at the reference demand.

Hydro surplus is not treated as sold energy in this comparison.

## Review lender-view assumptions

1. Check the tariff basis and confirm whether it is regulated or user-supplied.
2. Review the **Energy case**, including **Energy P50** and **Energy P90**.
3. Confirm **Flow spread**, **CAPEX band**, construction delay and FX assumptions under **Run risk**.
4. Check that key assumptions are labelled **ASSUMED**.
5. Review the **P50 DSCR covenant** and **P90 DSCR covenant**.
6. Check **CAPEX before contingency (USD)**, **CAPEX contingency (fraction)**, **OPEX escalation**, **Operating horizon**, **Construction period**, **Debt tenor** and **Interest rate**.
7. Run **Run risk** to review the seeded Monte Carlo results, including the effect of flow, CAPEX, delay and FX.
8. Review the tornado, breakeven and percentile results. These calculations must use the project model and tariff inputs; they do not replace missing data.

## If something goes wrong

### The bankable model refused the inputs

Review the stated reason. Common checks include finite P50 and P90 energy, a valid tariff, positive debt assumptions and a target DSCR above zero.

### There is no target tariff

Open **Tariff mode**, select **Custom PPA**, and enter **Custom year-1 price**. For a regulated grid-connected case, select a province with an available location factor. See the pricing page for current commercial terms where relevant.

### Firm P90 is zero

The conservative flow may be below the minimum operating flow after environmental flow is deducted. Check the flow grade, environmental flow and unit minimum-flow requirements.

### The finance result needs review

Do not use a result with missing inputs, assumptions or warnings without review. The production **FINANCE** workspace uses the implemented finance model.

### The CAPEX appears too low

Review **Unpriced lines** and **PARTIAL — unpriced lines excluded**. A missing rate is not priced at zero. The displayed total is a floor until the missing lines are quoted and priced.

## Tips

- Use **CAPEX mid (drives finance)** as the central finance case only after reviewing the low and high band.
- Keep the flow grade visible in finance reviews. Grade E carries the highest contingency in the stated ladder.
- Treat modelled flow as planning evidence, not measured telemetry.
- Read the basis note before comparing results from different runs.
- Use the executive brief or engineering pack to carry the finance assumptions and caveats into external review.

## Related

- [Build a hydro cost model](../how-to/build-a-hydro-cost-model.md)
- [Design a hydroelectric scheme](../how-to/design-a-hydroelectric-scheme.md)
- [Export a hydro executive brief](../how-to/export-a-hydro-executive-brief.md)
- [Review hydro accuracy](../how-to/review-hydro-accuracy.md)
- [Glossary](../reference/glossary.md)
