---
title: "Export a hydro executive brief"
description: "Generate a one-page-per-slide hydro executive brief, then review its answers, asks, assumptions, caveats and key numbers."
product: lumen8
lang: en
section: how-to
slug: export-a-hydro-executive-brief
status: needs-review
check_markers: 3
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Export a hydro executive brief

The hydro executive brief is an A4 landscape PDF with one slide per page. Each page presents one answer and one ask for decision-makers. It uses values from the hydro run and states missing information rather than presenting it as zero.

## Before you start

Complete the hydro stages relevant to your study. The brief is most useful after **Scheme**, **Cost** and **Finance** have run.

You can export a brief from an incomplete run. Relevant pages will then show **NOT ASSESSED** or a study-specific next action.

[CHECK: the exact control used to start the executive brief export is not shown in the available facts.]

## Generate the brief

1. Open the hydro studio for the project.
2. Select **Report**.
3. Select the executive brief export action. [CHECK: the exact button label is not shown in the available facts.]
4. Wait for Lumen8 to build the PDF.
5. Open or download the generated PDF.

The downloaded file is named `lumen8-hydro-<shortid>-<kind>.<ext>`. [CHECK: the exact file-extension spelling for the executive brief is not shown in the available facts.]

The brief uses vector charts and contains one slide per page.

## Review the answer

Read the **answer** on each page. It gives the conclusion for that part of the study.

Check that the answer reflects the site and scope you analysed. The study may describe:

- A grid-connected scheme sized for sale to PLN.
- An off-grid scheme sized to supply nearby villages using firm dry-season flow.

If the answer identifies the study as screening grade, treat the brief as a screening document rather than a construction-ready design.

## Review the asks

Each page includes one **ask**. Lumen8 derives these asks from gaps in the run rather than using a generic sales message.

Common asks include:

- **PLN interconnection study for the named injection point.**
- **PLN to name the nearest 20 kV injection point so the line length and voltage drop can be set.**
- **A topographic survey of the waterway route to firm the quantities.**
- **Confirmation of the flow record with the gauge owner before financial close.**

Check that each ask matches the gap shown in the study. Pay particular attention to **Flow grade**, **Grade reason** and **Run citations**, as these indicate whether the study needs further gauging or survey work before it is suitable for lender review.

## Review assumptions and caveats

Read the assumptions and caveats before sharing the brief. Pay particular attention to values labelled **ASSUMED**.

Typical items to check include:

- Environmental flow assumptions.
- Catchment or geometry assumptions.
- Cost assumptions.
- Whether the waterway geometry is indicative desk-study geometry rather than a survey alignment.
- Whether the licence register and programme terms were loaded.
- Whether any study stage was not run.
- Whether the brief refers to a demo fixture rather than a live site.

Hydro outputs describe missing information as **NOT ASSESSED — unknown, not zero**. Do not interpret an absent flow band, CAPEX band, energy result or financial result as zero.

## Review the key numbers

Compare the headline figures with the hydro run. The brief can include figures from these areas:

- **Flow grade** and **Grade reason**.
- **Catchment area** and site coordinates.
- **Design flow** and **Firm P90**.
- **Installed capacity** and **Net head**.
- **Energy P50** and **Energy P90**.
- **Capacity factor**.
- **CAPEX band**, including low, mid and high estimates.
- **BOQ total**, BOQ per kW and unpriced lines.
- **Cash flow**, **LCOE**, **NPV**, **IRR** and **Payback**.
- **Environmental and social** information.
- **Permits roadmap** and **Risks and warnings**.
- **Sources and licences**.

Check the units and data basis where shown. A figure may be modelled, indicative or assumed.

## Interpret the financial figures

Use **CAPEX mid** as the figure that drives the finance screen. The low and high values describe the CAPEX band.

If the cost is based on an incomplete bill of quantities, read it as a floor. Lines without a dated rate appear under **Unpriced lines** rather than being valued at zero.

A blank IRR means the cash flow never changed sign, so an IRR could not be calculated. A missing LCOE means finance was not assessed.

If the brief uses a user-entered tariff, check that it states that the province was outside the available location-factor table and that finance used your tariff.

## Tips

- Run the complete study before exporting the brief. This gives each page enough information to contain a meaningful answer and ask.
- Use **Flow grade**, **Grade reason** and **Run citations** to judge how much confidence to place in the brief.
- Review **Risks and warnings** before sharing it with decision-makers.
- Check the caveat about indicative desk-study geometry before treating the waterway route as a construction alignment.
- Use the full PDF dossier when you need more detail than the executive brief provides.

## If something goes wrong

### The PDF is not downloaded

Check that the hydro run is available and that the report export action completed. The PDF builder requires `jsPDF` to be loaded.

### The brief shows **NOT ASSESSED**

Run the relevant stage. Common guidance shown in the product includes:

- Run **FLOW** to populate the FDC band.
- Run **SCHEME** to design the scheme and obtain daily dispatch.
- Run **COST** to populate CAPEX.
- Run **FINANCE** to calculate LCOE, NPV, IRR and payback.

### The licence register could not be loaded

The brief falls back to the run’s own citations and records that the licence register could not be loaded. Review **Data sources, licences and citations** before relying on the source list.

### Programme terms are missing

The brief states that programme terms were not loaded. The DAK eligibility section is therefore indicative and cannot be treated as a final programme assessment.

### The field kit cannot be created

The field kit archive requires `JSZip`. This does not prevent creation of the executive brief.

## Related

- [Screen a hydroelectric site](../how-to/screen-a-hydroelectric-site.md)
- [Design a hydroelectric scheme](../how-to/design-a-hydroelectric-scheme.md)
- [Build a hydro cost model](../how-to/build-a-hydro-cost-model.md)
- [Evaluate hydro finance](../how-to/evaluate-hydro-finance.md)
- [Review hydro accuracy](../how-to/review-hydro-accuracy.md)
