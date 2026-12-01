---
title: "Build a berth business case"
description: "Learn how to enter economic assumptions and review the financial outputs for one berth."
product: lumen8
lang: en
section: how-to
slug: build-a-berth-business-case
status: needs-review
check_markers: 0
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# Build a berth business case

## What this does

The berth business case uses the placed equipment, routed cable and simulated year to show capital cost, operating cost, gross margin, energy cost, NPV, IRR, payback, DSCR and LCOE. It also shows which inputs are assumptions rather than measurements.

## Before you start

- You need a berth with a simulated year. Run the year before you review the case.
- Place at least one shore-power unit on the apron. The case uses the placed unit’s rating.
- Route a cable from the unit to a connection pit. An unsized run remains unpriced.
- The unit price is not published in the BOS catalogue. CAPEX-dependent outputs remain unavailable unless you enter a price. The screen does not guess a catalogue price.

## Open the business case

1. Open the berth twin for the port you are working on.
2. Place a unit in the **EQUIPMENT** section.
3. Add a connection pit and route a cable from the unit to the pit.
4. In the simulation section, select **RUN YEAR**.
5. When the run completes, open section 6, **Business case**.

The business case reads the placed unit, routed cable, simulated year, hardware catalogue and economic inputs from the berth workspace.

## Enter economic assumptions

1. Open section 6, **Business case**.
2. Set the **Project name**.
3. Set the unit price. The catalogue does not publish unit prices. Enter a price only if you are prepared to treat it as an assumption, not a quotation.
4. Set the **Energy buy price X** and **Energy sell price Y** inputs. **Gross margin** is calculated from the energy spread, less conversion and cable-loss costs. It is not the sale price.
5. In section 7, **Policy**, set **What-if rule year**, **What-if target share percent** and **What-if vessel type**. These values apply the regulatory curve to the scenario rather than to the base year. A what-if is not saved with the project.
6. Review the **Energy prices** inputs.
7. Review assumptions marked with `*`. These are assumed defaults, not measurements. Hover over a label to see what it determines.

## Review the outputs

| Output | What it tells you |
| --- | --- |
| **Capital cost** | The capital cost of the design, based on the price entered and other priced items. The catalogue does not publish a unit price, so this is not a quotation. |
| **Operating cost** | The operating cost shown for the modelled berth case. |
| **Gross margin** | The spread between the sell price and the purchase price. |
| **Energy cost** | The cost of the energy used by the modelled case. |
| **Energy prices** | The energy-price inputs used in the case. |
| **NPV** | NPV is shown when the capital-cost inputs are known. |
| **IRR** | IRR is shown when the capital-cost inputs are known. |
| **Payback** | Payback is shown when the capital-cost inputs are known. |
| **DSCR** | DSCR is shown when the capital-cost inputs are known. |
| **LCOE** | LCOE is shown when the capital-cost inputs are known. |

## Interpret the result

1. **Review refusals.** A ship whose hotel load exceeds the unit rating is refused and counted.
2. **Distinguish the two scopes.** The port dossier covers the port. The berth business case covers one berth and the placed unit.

## If something goes wrong

- **“No case computed.”** Run the simulated year before opening the business case.
- **BOS unit CAPEX not published.** The catalogue has no published unit price. Enter an assumption to calculate the capital-cost-dependent outputs.
- **“No unit rating yet — place a BOS unit and run a year first.”** Place a unit and run the year again.
- **No cable routed yet.** Route a cable from the unit to a connection pit so cable and trench costs can be priced.
- **“No connection pit to connect to — add one on section 3.”** Add a connection pit in the cable section.

## Tips

- Use **SIZE AGAINST THE WHOLE YEAR** rather than sizing equipment against one ship.
- Review the unit-price assumption with a vendor quote before using the case as an investment decision.
- Treat the results as a screening case unless the inputs and equipment pricing have been verified.

## Related

- [Simulate berth operations](../how-to/simulate-berth-operations.md)
- [Draw a berth layout](../how-to/draw-a-berth-layout.md)
- [Investigate a maritime port](../how-to/investigate-a-maritime-port.md)
- [Run the berth operations demo](../how-to/run-the-berth-operations-demo.md)
- [Troubleshoot unexpected results](../troubleshooting/troubleshoot-unexpected-results.md)
