---
title: "Frequently asked questions"
description: "Answers common questions about navigating Lumen8, analysing projects, reviewing evidence, exporting results and troubleshooting warnings."
product: lumen8
lang: en
section: reference
slug: faq
status: needs-review
check_markers: 1
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# Frequently asked questions

## Getting started

### What is Lumen8?

Lumen8 is a browser-based decision platform for rural electrification. Its workspace and module listings also cover areas such as agrivoltaics, controlled-environment farming, aquaculture, hydropower, geothermal, maritime ports, supply chain and business analysis. Some modules may be internal or have limited availability.

### How do I open Lumen8?

Open `app.lumen8.ai` in your browser and select the **Analyst** workspace if it is not already open.

### Which workspaces are available?

The documented modes are:

- **Analyst** provides a four-panel analyst workspace.
- **Mission Control** provides a full-screen cockpit. Use `Ctrl+M`.
- **Field** provides a mobile-optimised field view. Use `Ctrl+F`.
- A village profile is available through a village link.

Other modules in the product include **Geothermal**, **Hydro**, **Grow**, **Aqua**, **Supply Chain** and **Business**. Availability may vary by build. The header menus directly cover **Telco**, **Maritime**, **Agri**, **Wind** and **Geothermal**.

### What are the main keyboard shortcuts?

- `/` focuses search.
- `Ctrl+K` opens the command palette.
- `Ctrl+M` opens Mission Control.
- `Ctrl+F` opens Field mode.
- `R` resets the map.
- `S`, `M`, `T` and `D` select the satellite, streets, topo and dark basemaps.
- `B`, `C` and `P` select bookmark, compare and PDF actions.
- `?` opens help.
- `Esc` closes the active panel.

## Villages and intelligence

### How do I find a village?

Use the search field labelled **Search village / province / lat,lon**. You can search by village, province or coordinates. You can also narrow results with **Provinces**, **Topography**, **Priority tier** and **Only unelectrified**.

### What appears after I select a village?

The **Village Profile** panel can show:

- **Demographics**
- **Geography**
- **Infrastructure**
- **Solar Resource**
- **Weather (16d)**
- **Seismic (10y)**
- **Grid proximity**
- **Hazard**
- **Stakeholders**
- **Market Intel**
- **Recommended System**
- **Economics**
- **Impact**
- **Logistics to Site**
- **Bottom-up BOQ**
- **Monte Carlo**
- **Grants & Subsidies**
- **Pipeline**
- **Permits**

### Which maps can I use?

Select **Satellite**, **Streets**, **Topo** or **Dark** with `S`, `M`, `T` or `D`. You can also reset the map with `R`.

### Can I compare villages?

Yes. Select up to four sites. If the comparison already contains four sites, clear one before adding another.

### What is the Digital Twin?

The map can show an inline 3D village view. You can select a village and use the 3D control to open the inline view.

### What does **Run hourly sim** do?

**Run hourly sim** runs the hourly simulation for the selected village. If the selected village or required inputs are unavailable, the interface shows the reason the run cannot start.

### What does **Stress test** do?

**Stress test** runs the Monte Carlo stress analysis and presents the **Stress distribution** for the selected project.

### Which reports can I create?

The product lists these deliverables:

- **Briefing (8pg)**, described in the documentation as the presidential briefing.
- **Bankable (20pg)**.
- **Quarterly report** for an investor or board view.

The interface also provides **Briefing (8pg)**, **Bankable (20pg)** and **Quarterly report** actions.

### Can I save a village view?

Yes. Use **Bookmark** or the bookmark action shown in the application.

## Utility-scale projects

### How do I start a utility design?

1. Open the utility workspace.
2. Place a site pin, draw a boundary, or use a quick site box.
3. Choose **INTERACTIVE**, **STANDARD** or **BANKABLE**.
4. Select **RUN DESIGN**.
5. After the run finishes, select **ENGINEERING PACK**.

If **RUN DESIGN** is unavailable, the application explains which required site or design input is missing.

### Can I use a quick site box?

Yes. The available quick boxes are **50 ha**, **150 ha** and **300 ha**.

### Where can I find the engineering results?

Open **ENGINEERING PACK** after the run finishes. It includes **Overview**, **Commercial**, **Business case**, **Generation**, **Hybrid & services**, **Wind**, **3D site model**, **Single-line**, **Protection · TCC**, **Bill of materials**, **Cost & finance**, **Compare designs**, **Optimise design** and **Documents**.

### Why is my LCOE high?

Lumen8 does not compare the result with a market benchmark. Review the LCOE, its currency and tier, then inspect the largest CAPEX items, specific yield, loss chain, discount rate, project life and any battery cost in the completed design.

### What drives my NPV?

Open **COST & FINANCE** in **ENGINEERING PACK** to review the cost and finance results.

### Why is a design validation failing?

Check the warning beside the failed stage. Common causes include missing design fields, incomplete electrical data, an absent layout, an unavailable baseline, unresolved inputs, or values outside their permitted ranges. Correct the failed input and run the design again.

### Can I export the engineering package?

Yes. Open **ENGINEERING PACK** after a completed run and use its **Documents** tab to export the engineering package.

## Agrivoltaics and controlled-environment farming

### How do I run an agrivoltaics model?

Check the warning list when a stage does not complete.

### How do I design a controlled-environment farm?

The Grow design includes crop, layout, climate, energy and cost information. Missing values remain distinct from zero and are shown with their reason.

### What do the operation alerts mean?

The operation alerts compare readings with the selected crop’s optimum and critical bands. Missing crop data may cause the system to use general hydroponic defaults.

### How do I compare crop performance?

Run the relevant crop and farm cases, then open the accuracy view.

## Aquaculture

### What do I need to run an aquaculture simulation?

Select a place, a species and a system, then press **Run**. The answer line, yield band and warnings appear in the results.

### Why can a site not be screened?

The site may lack the required coordinates, environmental data, species or system inputs.

### What does the daily trace export contain?

The CSV contains one row for each cycle and day. It uses the series included in the studio’s trace and follows the stated CSV format.

## Hydropower and geothermal

### How do I screen a hydroelectric site?

Provide the river location and run the catchment and screening steps. If the catchment solver is offline, or the required river data is missing, the design stops and the interface reports the cause.

### What do I need for a hydro finance model?

A completed run with the energy, CAPEX, tariff, discount-rate and cash-flow inputs needed by the finance stage is required. Missing inputs prevent the finance result from being calculated.

### How do I screen a geothermal prospect?

Provide the prospect boundary and evidence required by the screening process. The result distinguishes blind and expressed prospects and reports the available alteration-evidence layers.

### Can a prospect be evaluated without evidence?

No. Missing evidence remains unknown rather than being treated as a pass.

## Maritime ports

### Which ports should I investigate first?

The OPS opportunity score and the business case use different rankings. Review the score, rationale and business case together rather than treating either ranking as a complete investment verdict.

### Are the vessel positions live?

Check the feed badge:

- **LIVE** means real vessel positions are being received.
- **REPLAY** shows earlier recorded positions.
- **SIMULATED** contains a generated demo fleet.
- **AIS STALE** shows last known positions.
- **NO AIS** means nothing is arriving.

### How do I design a berth?

1. Open the port dossier.
2. Select **DESIGN A BERTH**.
3. Draw the berth rectangle.
4. Select a unit and place it.
5. Add a pit and route the cable.
6. Berth a ship and connect it.
7. Run a year.
8. Review the business case.

### Why can one berth show a negative NPV?

The berth simulation and port programme answer different questions. A single berth may have few profitable connections if few calling ships are fitted for shore power. The port programme includes all berths and a ramp in fitted vessels.

### How should I interpret traffic data?

Check the traffic badge and evidence view:

- **OBSERVED TRAFFIC** is based on observed calls.
- **PART-OBSERVED** combines observed cargo calls with modelled passenger or ferry calls.
- **MODELLED TRAFFIC** uses desk estimates.
- **NO TRAFFIC DATA** means the business case is not computed.

## Supply chain

### Can I issue a purchase order?

Not until every purchase-gate condition passes. A missing signed agreement, payment instrument, importer of record or confirmed duty information can close the gate.

### How do I get a quote?

Open the Supply Chain **Sourcing** surface. It includes **REQUESTS FOR QUOTATION** and **New RFQ**.

### Does the landed cost include all charges?

No. A landed-cost result can omit import duty and VAT when licence status and duty rates are unknown. It is suitable for screening, not for issuing a purchase order.

### Are prices current?

Check the freshness information for every market price. A market print is not an agreed quote. Use the supply chain **Market** surface for market price prints.

### Where is my shipment?

Open the Supply Chain **Control Tower** to review the **EXCEPTION RAIL** and **MILESTONE TIMELINE**.

### Can batteries travel by sea?

[CHECK: shipping guidance, classification and carrier requirements are unknown.]

## Behaviour and AI features

### Can I use voice commands?

Yes, where browser speech recognition is available. The microphone must be connected or enabled. If speech recognition is unavailable, typed commands and spoken responses remain active.

### What happens if the AI model is unavailable?

Some actions fall back to the rules engine, templates or your existing draft. The interface identifies when a response is template-based rather than model-generated.

### How do I use the command palette?

Select `Ctrl+K`, then enter the action you want. You can also use the **Command palette** from the application shell.

## Data, exports and troubleshooting

### Why is data unavailable?

Common messages include **Data unavailable**, **server offline**, quota limits, missing baselines and failed upstream requests. The interface usually identifies the specific source or stage that could not be read.

### Why is a 3D view unavailable?

The browser may not support WebGL, the render module may not have loaded, or the terrain may have failed. Where a fallback is available, Lumen8 shows a 2D or procedural view and displays a warning.

### Why did an export fail?

Check that the required run or stage has completed and that the browser can access the export. If data is stored only in browser memory, an unavailable storage service can also prevent the export.

### Can I back up browser data?

Yes. Use the backup and snapshot panel to review what the browser holds, its age and the available export actions.

### What should I do if a result looks wrong?

1. Review **Assumptions & warnings** or **Risks and warnings**.
2. Confirm that the required stages completed.
3. Check each value’s evidence tier and source.
4. Resolve missing inputs or failed stages.
5. Rerun the relevant analysis.

## Related

- [Get started with Lumen8](../getting-started/get-started-with-lumen8.md)
- [Navigate Lumen8 workspaces](../workspace/navigate-lumen8-workspaces.md)
- [Choose and compare villages](../getting-started/choose-and-compare-villages.md)
- [Review utility metrics](../how-to/review-utility-metrics.md)
- [Troubleshoot missing or stale data](../troubleshooting/troubleshoot-missing-or-stale-data.md)
- [Troubleshoot generation and 3D errors](../troubleshooting/troubleshoot-generation-and-3d-errors.md)
