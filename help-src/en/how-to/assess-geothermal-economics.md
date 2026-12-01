---
title: "Assess geothermal economics"
description: "Learn how geothermal resource estimates are converted into capacity, CAPEX, risked NPV and exploration-budget indicators."
product: lumen8
lang: en
section: how-to
slug: assess-geothermal-economics
status: review
check_markers: 0
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# Assess geothermal economics

The geothermal economics assessment converts evaluable resource branches into project capacity, capital cost, risked NPV and exploration-budget indicators. It presents deterministic and risked figures for **CAPEX**, **LCOE** and **NPV**, followed by **IRR**, **Payback (yr)**, **Capacity** and **p(success)**.

These outputs are screening estimates. They do not represent proven reserves or a reserve statement.

## Before you start

Complete the geothermal resource assessment first. The economics calculation needs:

- A conceptual model.
- A reservoir temperature.
- Resource estimates with valid P90, P50 and P10 values.
- A resource branch that can be evaluated.

The assessment uses the resource estimate shown in the **ECONOMICS** tab. The run banner's P50 is the run-level planning case. LCOE is shown in US dollars per MWh.

## Review the economics

1. Open a geothermal prospect dossier.
2. Select **ECONOMICS**.
3. Review **CAPEX (det)**, **LCOE (det)** and **NPV (det)**, followed by **CAPEX (risked)**, **LCOE (risked)** and **NPV (risked)**, then **IRR**, **Payback (yr)**, **Capacity** and **p(success)**.
4. Review **Plant selection**.
5. Review **Well programme + cost waterfall** for the exploration, production and injection well counts.

## Understand resource conversion

1. Review the **RESOURCE** tab for P90, P50 and P10 in MWe.
2. Treat P90 as the conservative case and P10 as the optimistic case. These labels follow the geothermal resource convention.
3. Use P50 as the planning case for the economics assessment.
4. Review the resource distribution and inputs in the Monte Carlo histogram and parameter table.

Capacity is expressed as nameplate megawatts over the plant lifetime.

## Understand CAPEX

CAPEX is built from the selected plant type, drilling programme and resource-dependent scale. The plant type depends on reservoir temperature and mass flow.

The **Plant selection** card in the Economics tab may use a fixed mass flow when selecting a plant type. Use the plant type shown in the run banner as the source of truth for the run.

## Understand risked NPV

Risked NPV combines the resource cases and drilling success probability:

- P90 receives a weight of 0.30.
- P50 receives a weight of 0.40.
- P10 receives a weight of 0.30.
- The weighted result is multiplied by **p(success)** from the confidence band.

## Understand exploration-budget indicators

1. Review **Well programme + cost waterfall** in the **ECONOMICS** tab.
2. Check the exploration, production and injection well counts.
3. Review the exploration well count in **Well programme + cost waterfall**.

## If the assessment cannot be completed

- **CONCEPTUAL_MODEL_MISSING**: the conceptual model is missing or malformed.
- The conceptual model has no reservoir temperature.
- The resource assessment is missing or malformed.
- The resource assessment does not contain positive P90, P50 and P10 values.
- The drilling programme cannot be sized at P50.
- The resource depth is outside the calibration range.
- At least one resource branch could not be evaluated.

## Tips

- Use the run banner for the run-level P50 and plant type.
- Use the **RESOURCE** tab to inspect the spread around P50.
- Treat **p(success)** as a band-based screening assumption, not as a measured drilling result.
- Do not treat nameplate capacity as proven reserves.

## Related

- [Screen a geothermal prospect](../how-to/screen-a-geothermal-prospect.md)
- [Assess geothermal economics](../how-to/assess-geothermal-economics.md)
- [Export a geothermal prospect dossier](../how-to/export-a-geothermal-prospect-dossier.md)
