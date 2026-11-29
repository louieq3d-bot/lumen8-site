---
title: "Calculate landed equipment cost"
description: "Learn how Lumen8 combines factory, freight, tax, delivery, inspection, and finance costs into an indicative landed equipment cost."
product: lumen8
lang: en
section: how-to
slug: calculate-landed-equipment-cost
status: review
check_markers: 0
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Calculate landed equipment cost

Landed equipment cost is the total cost of delivering equipment to your project site. Lumen8 builds it from the factory price and adds international freight, cargo insurance, import duty, value-added tax, port and broker fees, domestic delivery, last-mile delivery, pre-shipment inspection, and finance charges.

The total excludes PPh 22 because it is a creditable import income tax, not a project cost. The confidence of the total is the weakest confidence among its inputs.

## Before you start

You need an importer of record, an import regime, the equipment lines, an order currency, and the applicable tariff and freight data. Lumen8 does not apply a default currency or import regime.

A sourced tariff rate, import-licence status, and freight rate are needed for a complete result. If any of these are unavailable, Lumen8 keeps the line and marks the missing information as **quote required** or **indicative**.

## How the landed total is calculated

Lumen8 first calculates the cost of each line and then combines the lines into a landed-cost waterfall.

1. **Start with FOB.** FOB, or Free On Board, is the factory price after the goods are loaded at the origin port.
2. **Add international freight.** Freight is allocated to equipment lines pro rata by shipped volume. If volume is unavailable, Lumen8 uses FOB value.
3. **Add cargo insurance.** Insurance is calculated from FOB plus freight, using the Institute Cargo Clauses (A) band.
4. **Calculate CIF.** CIF, or Cost, Insurance and Freight, is FOB plus international freight and cargo insurance. Import duty is based on CIF.
5. **Add import duty.** Bea Masuk is CIF multiplied by the applicable duty rate. An unread rate is treated as unconfirmed, not as a confirmed zero rate.
6. **Add value-added tax.** PPN is calculated on CIF plus Bea Masuk. Lumen8 applies the formula used by the product’s tax stack.
7. **Show PPh 22 separately.** PPh 22 is shown as **WITHHELD AT THE PORT** with a **CREDITABLE** chip. It is not included in the landed total.
8. **Add port and broker fees.** These cover terminal handling, delivery order, brokerage and documentation. Shipment-level charges are allocated across lines.
9. **Add domestic delivery.** Domestic freight covers the route from the port of discharge to the site. If a rate is not sourced, Lumen8 marks the amount as **quote required** rather than inventing a value.
10. **Include last-mile delivery.** This component is zero in the current build.
11. **Add pre-shipment inspection.** The current method applies inspection cost to eligible PV lines based on their specified watt-peak. Other lines receive zero.
12. **Add finance and FX hedge.** This covers bank and letter-of-credit charges using the order currency and relevant finance assumptions.
13. **Combine the lines.** Lumen8 sums the landed costs into **LANDED TOTAL**, excluding the PPh 22 credit.
14. **Review confidence.** An indicative input makes the total indicative because the total uses the weakest confidence among its inputs.

## Freight and domestic delivery

Lumen8 supports three freight layers:

- **Index** provides a periodic market reference.
- **Quote** provides a forwarder’s committed price and validity period.
- **Actual** reflects booking and tracking information.

The working layer is selected in this order: an available actual layer, an unexpired quote, then the index. Other layers remain visible as supporting evidence and do not silently replace the selected layer.

International freight requires a named port pair and a container plan. Domestic delivery requires routing from the port of discharge to the site. Missing routes or unsourced rates produce an indicative amount or **quote required**.

## Import regimes

The available regimes are:

- **MFN**: the fallback tariff route. Its rate must be read for the relevant HS code.
- **ACFTA Form E**: requires an original Form E issued in China and matched line by line with the commercial invoice.
- **RCEP**: requires an original Form RCEP and compliance with the regional value-content rule.
- **PMK 66**: requires a power purchase agreement with an IUPTL holder and an eligible importer.
- **BKPM Master List**: requires an eligible API-P importer importing machinery for own use.

Lumen8 does not treat a zero-duty regime as automatically available. Eligibility must be supported by the importer profile.

## Tax stack

For each line, Lumen8 uses these rules:

- **Bea Masuk (BM)**: CIF multiplied by the selected regime’s duty rate.
- **PPN**: (CIF + BM) multiplied by 12% × 11/12.
- **PPh 22**: (CIF + BM) multiplied by 2.5% when the importer holds an API, or 7.5% without an API. It is creditable and remains outside the landed total.

The tax stack also identifies requirements such as an import licence, surveyor report, technical consideration, SNI certificate, original Form E, original Form RCEP, power purchase agreement or Master List entry.

## If a cost cannot be priced

Lumen8 preserves the missing value and its confidence instead of presenting an unsupported estimate.

Common messages include:

- **quote required**
- **A sourced rate is required before the landed cost can be priced.**
- **ACFTA (Form E) and RCEP preference rates have not been read —**
- **MFN duty rate unconfirmed — broker has not read the BTKI 2022 /**
- **Import-licence status unknown — LARTAS not classified by broker.**
- **Without a current SNI certificate the goods cannot clear customs.**
- **Importer profile confidence at "sourced"**

## Current accuracy limits

The current tariff data does not contain confirmed duty rates or import-licence statuses for all lines. When this happens, the tax stack leaves duty and PPN unpriced or at zero and records a blocker. Any landed total that excludes those amounts is understated.

No importer of record or framework agreement is currently selected. You must resolve these items before relying on the purchase gate or signing against a quoted landed cost.

## Related

- [Source equipment for a project](../how-to/source-equipment-for-a-project.md)
- [Issue a purchase order](../how-to/issue-a-purchase-order.md)
- [Review supply chain evidence](../how-to/review-supply-chain-evidence.md)
- [Troubleshoot unexpected results](../troubleshooting/troubleshoot-unexpected-results.md)
