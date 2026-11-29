---
title: "Ask a village question"
description: "Ask natural-language questions about a selected village and review structured evidence for tenure, hazards, grid, finance and development."
product: lumen8
lang: en
section: how-to
slug: ask-a-village-question
status: review
check_markers: 7
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Ask a village question

## What this does

The Insights panel lets you ask natural-language questions about a selected village. **Village Summary** presents direct engine results in a structured card grid. Other insights use an LLM with pre-computed data as context and no tool calls. You can ask for focused analysis, a briefing, metric tables or village rankings.

## Before you start

1. Select a village on the map. If none is selected, the panel shows **Select a village on the map first.**
2. Open the Insights panel for the selected village. [CHECK: what is the exact tab or button label for opening the Insights panel?]
3. For a comparison question, add at least two villages to the compare list. Otherwise, the panel shows **Add 2+ villages to compare list first.**

## Ask a question

1. Type your question into the **Enter your question:** field and submit it.
2. Read the structured cards and supporting answer on screen.

For a selected village, **Ask AI** sends pre-computed data as context. It does not make tool calls. You can request outputs such as:

- A concise three-paragraph analyst briefing.
- A **Key Metrics** table containing IRR, NPV, LCOE, CAPEX and payback.
- A **Portfolio Overview** containing aggregate CAPEX, household count and IRR range.
- A **Tenure Grade** table with sub-scores.
- A **Risk Ranking** table containing village, tenure grade, AAL, concession conflicts and overall risk.

## Review the village summary

The **Village Summary** uses direct engine calls and presents the results as a structured card grid. It can cover these areas:

### Land Tenure

Review the tenure grade, forest class, permit pathway, FPIC complexity and time to close.

### Climate Risk

Review the hazard composite, earthquake information, seismic zone and related hazard findings. The displayed seismic zone may not distinguish locations reliably. [CHECK: does the Insights panel include the earthquake score and other individual hazard scores?]

### Grid Intel

Review grid proximity and the modelled PLN Lisdes information. Labels distinguish **PLN Lisdes pick (modelled)** and **PLN runway (modelled)** from measured evidence.

### Finance and affordability

Review the ability-to-pay assessment, bankability grade, system economics and key project values. Available labels include:

- **Ability to pay**
- **AAL (annual avg loss)**
- **Annual generation**
- **25-year project**
- **System PV**
- **System BESS**
- **IRR**
- **NPV**
- **LCOE**
- **CAPEX**
- **Payback**

Some values may be labelled **not modelled**, **no payback** or **none (never pays back)**.

### Solar Resource

Review peak sun hours, annual generation and the modelled PV and BESS sizes.

### Development factors

Review composite need score, household counts, unelectrified households, system capacity and other development indicators. Available labels include:

- **Composite need score**
- **Unelec HH**
- **total HH**
- **Peak load**
- **Trunk run (longest designed feeder)**
- **Whole designed backbone (all branches)**

[CHECK: confirm the complete set of cards in the Village Summary and the exact fields shown under each development area.]

## Read modelled findings carefully

Some information is modelled rather than measured.

- **PLN Lisdes pick (modelled)** is a heuristic estimate. The model expects PLN’s Lisdes programme to reach the village, but it does not identify individual villages in the programme. Check PLN’s Roadmap Lisdes before committing.
- **PLN runway (modelled)** estimates the remaining time before the modelled arrival. It is not a published project schedule for the village.
- **AAL (annual avg loss)** is an annual-average-loss estimate based on hazard risk. It is not an insurance quotation.
- Modelled income and affordability are not direct household measurements. [CHECK: what methodology does the Insights panel display for ability to pay?]

## Review tenure and blockers

If the tenure findings identify adat overlap, the panel may show **FPIC required** and advise you to initiate an FPIC consultation before land acquisition.

If the checks find no critical blockers, the panel may show **No critical blockers detected.** and suggest proceeding with a feasibility study and community engagement.

## Request a specific output

You can state the output you need in your question. Supported examples include:

- A concise three-paragraph analyst briefing.
- A **Key Metrics** table.
- A **Portfolio Overview** table.
- A **Tenure Grade** table.
- A **Risk Ranking** table.

Request a three-paragraph briefing, metric table, ranking table, or another supported output. [CHECK: how do you request a single metric in the Insights panel?]

For a risk ranking, the supported request asks for the five worst villages. [CHECK: does this ranking cover the compare list, all visible villages, or another scope?]

## If something goes wrong

- **Select a village on the map first.** Select a village, then ask your question again.
- **Add 2+ villages to compare list first.** Add the required villages to the compare list before asking a comparison question.
- **run sizing first.** Run system sizing before asking for an analysis that depends on the designed system.
- **Requires selected village.** Select the village before requesting an analysis that needs village evidence.
- If both village names are ambiguous, JARVIS reports that it could not resolve both names uniquely and asks for two exact names. [CHECK: is this error and guidance provided by the Insights panel or by JARVIS?]

## Tips

- Ask about one topic at a time when you want a short answer.
- Name the evidence you need, such as tenure, climate risk, grid access, affordability, system economics or development needs.
- Separate measured figures from modelled estimates when reviewing an answer.
- Check **PLN Lisdes pick (modelled)** against PLN’s Roadmap Lisdes before relying on a grid-arrival estimate.
- Treat AAL as a risk estimate, not an insurance offer.
- If the model cannot answer from the supplied context, it should identify the missing evidence or next action.

## Related

- [Choose and compare villages](../getting-started/choose-and-compare-villages.md)
- [Compare project scenarios](../how-to/compare-project-scenarios.md)
- [Explore village map layers](../how-to/explore-village-map-layers.md)
- [Run your first feasibility analysis](../getting-started/run-your-first-feasibility-analysis.md)
- [Glossary](../reference/glossary.md)
