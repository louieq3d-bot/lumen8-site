---
title: "Run a portfolio analysis"
description: "Review the five-site demonstration fleet, compare fleet-wide metrics, and assess the selected site's performance."
product: lumen8
lang: en
section: how-to
slug: run-a-portfolio-analysis
status: review
check_markers: 0
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Run a portfolio analysis

Use the Portfolio cockpit to review a demonstration fleet across generation, financial performance, affordability, risk, and operations. The cockpit contains five demonstration sites: Agats, Saumlaki, Okaba, Morotai, and Bade. Its plant records and operating figures are simulated.

## Before you start

The cockpit opens on **Overview**. You can enter through **PORTFOLIO**, the command **Portfolio Cockpit · deployed-fleet operations**, or the address `#/portfolio`.

## 1. Select the site to review

1. Open the Portfolio cockpit.
2. In the **SITES** column, select the site card to review. **Agats** is selected by default.
3. Use the timeframe pills **7D**, **30D**, **90D**, **1YR**, or **ALL** where they are available. **30D** is the default.
4. Use the section tabs to inspect each area:
   - **Overview** for fleet-wide status and portfolio economics.
   - **Site** for the selected installation.
   - **PV Gen**, **BESS**, **Load**, **EMS**, **Network**, and **O&M** for operations.
   - **Households**, **Social**, **Productive**, and **Carbon** for impact.
   - **Economics** and **Government** for commercial and fiscal performance.

**Overview** and **Government** are fleet-wide. The selected site still controls the **TODAY AT** row on **Overview**.

## 2. Review generation and operating metrics

Use **Overview** for fleet-wide generation metrics and **PV Gen** for the selected site's generation metrics:

- Fleet generation against load.
- Installed solar capacity and average performance ratio.
- Daily and intraday generation.
- String performance.
- Actual generation against the design forecast.
- Irradiance and output.

Use **Load** to review the selected site's:

- Average load and load per household.
- The 24-hour load profile.
- Weekly load patterns and peak demand.
- Appliance breakdown and demand growth.

The **IRRADIANCE VS OUTPUT** chart does not use measured irradiance. Its horizontal axis is derived from daily output plus random noise, so it cannot identify soiling or faults.

## 3. Review financial metrics

Open **Economics** to review the selected site's:

- Revenue and collection performance.
- NPV and IRR.
- Tariff comparisons.
- Portfolio capital structure.
- Cash-flow and sensitivity views.

On **Overview**, review **LCOE BY SITE**, **IRR BY SITE**, **CAPEX DISTRIBUTION BY SITE**, and **NPV, 25 YEARS**.

The **AVG LCOE** and **AVG IRR** remarks on **Overview** are fixed text. They do not test the underlying values.

## 4. Review affordability and energy access

Open **Households** to review the selected site's:

- Connected households and the waitlist.
- Connection rate against target.
- Households reaching **TIER 3 OR ABOVE**.
- Hours of supply during the day and evening.
- Energy spend as a share of income.
- Service reliability, including **SAIDI** and **SAIFI**.
- Metering, affordability, and grievance redressment.

The affordability indicator is **▲ under threshold** when energy spend is below 5%.

## 5. Review risk, resilience, and social outcomes

Use **EMS** and **Social** to assess the selected site's operating risk and social impact.

**EMS** includes:

- **CURTAILED** generation.
- **UNSERVED ENERGY**.
- Reserve margin and forecast error.
- Genset reliance and load shedding.
- Grid frequency and voltage excursions.

**Social** compares observed outcomes with a counterfactual. It includes household income, household time use, health and cold-chain access, grievances, and village development index measures. Modelled outcome tiles are labelled **SYNTHETIC**.

Use **Carbon** to review the selected site's avoided CO₂, diesel displaced, emissions intensity, and carbon-credit pipeline.

## 6. Review maintenance and network performance

Use **O&M** to review the selected site's:

- Events logged, corrective work, resolved work, and pending work.
- Fault patterns by component.
- Mean time between failures.
- Spare-parts inventory.
- Maintenance cost per kWh served.
- The maintenance log.

Use **Network** to review the selected site's:

- Link uptime and availability.
- Average latency and throughput.
- SCADA poll success.
- Link status history.

The **SCADA POLL SUCCESS RATE** chart changes on every visit and is not a measure of actual polling performance.

## 7. Identify the binding constraint

Review the sections together and identify the metric that prevents the selected site or fleet from meeting its objective.

- If **UNSERVED ENERGY** is above zero, demand is not fully met.
- If **CURTAILED** generation is high while battery state of charge is also high, the system may have excess generation that cannot be used.
- If **COLLECTION RATE** is weak, revenue collection may be the constraint rather than project output.
- If **ENERGY SPEND** exceeds the affordability threshold, household affordability may limit demand.
- If **PENDING** maintenance is above three, the maintenance backlog may constrain service.
- If **BACKHAUL AVAILABILITY** or SCADA polling is weak, remote monitoring may be impaired.
- If **HOUSEHOLDS SERVED** and **TIER 3 OR ABOVE** lag the target, energy-access outcomes may be the constraint.

These are diagnostic comparisons, not automated causal findings. Confirm the constraint against the relevant chart, provenance label, and project record.

## Tips

- Use **Expand — zoom, data table, PNG** to inspect a chart closely or download it as an image.
- Use **Present** to hide the cockpit chrome.
- Use the section address to share a view, such as `#/portfolio/carbon`.
- Check each tile's provenance chip before citing a value:
  - **SYNTHETIC** values are projections generated by the seeded demo engine.
  - **REFERENCE** values are published figures read from platform data at runtime.
  - **DERIVED** values are calculated from stated inputs.

## If something goes wrong

- If a chart shows **charting library unavailable** or **render error**, continue with the other sections. The chart registry isolates the failed chart.
- If the **Buildings** overlay is unavailable, check whether the local Genesis service is running. The overlay requires it.
- If results look inconsistent, use **Esc** to close any enlarged chart before leaving the cockpit.

## Related

- [Review business performance](../how-to/review-business-performance.md)
- [Compare project scenarios](../how-to/compare-project-scenarios.md)
- [Explore a behavioural twin](../how-to/explore-a-behavioural-twin.md)
- [Navigate Lumen8 workspaces](../workspace/navigate-lumen8-workspaces.md)
- [Troubleshoot unexpected results](../troubleshooting/troubleshoot-unexpected-results.md)
