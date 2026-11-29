---
title: "Review supply chain evidence"
description: "Inspect the corridor map, ledger provenance, agreements, shipment records and the purchase gates that control a buy in Supply Chain."
product: lumen8
lang: en
section: how-to
slug: review-supply-chain-evidence
status: review
check_markers: 1
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Review supply chain evidence

The Supply Chain module keeps the paper behind every figure one click away. This guide shows how to check the evidence that sits behind the corridor map, market prints, agreements, shipments and the purchase gate, and how to read the gaps the module shows you instead of hiding them.

## What this does

Supply Chain is a procurement pipeline with seven stages: **OVERVIEW**, **MARKET**, **CATALOGUE**, **SOURCING**, **ORDER ROOM**, **FREIGHT** and **CONTROL TOWER**. The corridor map shows where equipment comes from and where it lands. The ledger sheet opens behind any traceable figure. Agreement, tariff, tracking and shipment records each live in their own surface, and the purchase gate lists every reason a buy cannot proceed.

## Before you start

Open Supply Chain from the **SUPPLY** entry on the module rail. The surface you are on is written into the address as `#/supply/<surface>`, so you can switch by editing the address or by moving along the pipeline bar with the left and right arrow keys, or Home and End for the ends.

Before you start, note what the module currently holds:

- 8 index series, 0 framework agreements, 52 equipment families in 13 categories, 30 manufacturers, 57 customs tariff lines, 15 freight lanes, 0 RFQs, 0 quotes, 0 orders, 0 shipments in transit.
- Every duty rate is unread and every LARTAS status is unknown.
- No importer of record has been appointed, so the purchase gate stays shut.

These counts read the seed files only, so they do not change while the worked example is on.

## 1. Inspect the corridor map

1. Open the **OVERVIEW** surface. The corridor map sits beside the hero block.
2. Read the map for orientation only: a coastline drawn from Natural Earth, a dot for each manufacturer's published headquarters city, a dot for each port, and an arc per freight lane labelled with its indicative transit days.
3. Check the header chips: **AS OF**, **CORRIDOR** CN → ID and **GATE** closed.
4. For the lanes themselves, open the **FREIGHT** surface and read the **LANE LEDGER** table: origin, destination, mode, transit days, dangerous goods allowed, per TEU and per 40HC.
5. Treat every freight figure as indicative. Each lane carries one indicative forwarder band rather than a quote, and the three long-haul eastern lanes use the same placeholder band as the Jakarta lanes. Figures with no dot beside them are dimmed: they have no ledger entry, so they are not traceable and are not used in any total.
6. Read the **PACKING & CONTAINERISATION** section for the two caps on a 40-foot high-cube container: 67.7 cubic metres and 26,460 kilograms. Families are sorted into **STANDARD**, **OUT-OF-GAUGE** and **CLASS 9 (LITHIUM)**.

## 2. Check source provenance on any figure

1. Click any traceable figure. The ledger sheet opens on the right.
2. Read the entry in full: the value, when it was true, who published it, how it was computed, how far it is from a primary source, and which other entries it was built from.
3. Check the confidence grade. A derived figure is only as strong as its weakest input, so the entry lists the inputs it was built from.
4. If a figure is dimmed and carries no dot, hover it. It reads that the figure is not traceable and is not used in any total. A stand-in used because the real source could not be read never enters a total and never opens a gate.
5. Use the **MARKET** surface for feed provenance: **FEED ACCESS** lists Series, Provider, Licence, Freshness and Prints. Seven of the eight feeds are readable; the remaining one is the BloombergNEF battery survey, held under a subscription that is not in force. Every series holds a single dated print, so no card shows a trend line.
6. Read the supporting registers beside their surfaces: **TKDN verifiers** in the **CATALOGUE** and **USGS Mineral Commodity Summaries** in **MARKET**. Each carries its own confidence, because the current appointment list and register have not been read from their sources.

## 3. Review agreements

1. Open the **MARKET** surface and find **OUR AGREEMENTS**.
2. Read the empty state: **NO FRAMEWORK AGREEMENT IS IN FORCE**. The agreements file is deliberately empty.
3. In the same surface, read the two market questions kept apart: what the world charges today, and what your agreements charge. Because nothing has been countersigned, the second half is empty and that emptiness is the honest headline.
4. Note what an agreement would contain once signed: benchmark plus spread, times any adjustment factors, times the exchange rate, with the countersigned document behind every term.
5. Check the supplier cards for bankability. Each rubric row shows its citation and period, and a missing row looks missing rather than being averaged away. With no payment terms on file, every maker reads **No payment terms on file**.

## 4. Review shipment records

1. Open the **CONTROL TOWER** surface.
2. Read **AT A GLANCE**: **IN TRANSIT**, **EXCEPTIONS OPEN**, **DOCUMENTS MISSING** and **SPPB DAYS REMAINING**. Without a shipment each reads a dash.
3. Read the **EXCEPTION RAIL**: late milestones, demurrage, the import-declaration window and the customs-release window. Without a shipment it says there are no exceptions because there is no shipment.
4. Read the **MILESTONE TIMELINE**: thirteen milestones from Purchase Order issued to Site receipt, each with planned and actual dates. The route, not a populated story, is what you see when no shipment exists.
5. Read the **DANGEROUS-GOODS DOCUMENT PACK**: the five mandatory documents for lithium sea cargo. It is not assessed without a shipment.
6. Check container tracking. The tracker is built and idle for two reasons: a tracking key and a booked container are both missing, so there is no container number to track. Until a shipment is booked, the actual dates come from manual updates.
7. Check the milestone ladder for the customs steps: the import declaration is expected within 3 days of the vessel's arrival, the customs release is treated as valid for 30 days from issue, and the release and site receipt are always manual — a carrier event is never read as either.

## 5. Review the gates that control a purchase

1. Open the **ORDER ROOM** surface.
2. Read the **PURCHASE GATE** section. The **ISSUE PURCHASE ORDER — BLOCKED** button is disabled, and the blocker list states each condition that has not cleared. The gate is a single check between an order and a payment to a factory, and it fails closed on eleven conditions.
3. Read the blocker names as they appear on screen. Today it shows six blockers, including an unconfirmed regime, an unread rate, an unknown LARTAS status, a missing importer of record and absent signature. [CHECK: the exact blocker labels and count shown in the live build are not listed in the source material available for this guide.]
4. Read the **DUTY REGIME** cards: **MFN**, **ACFTA Form E**, **RCEP Form RCEP**, the PMK 66 capital-goods exemption and the **BKPM Master List**. They read **NOT ASSESSABLE** until an importer profile and an 8-digit HS line exist. The cards look clickable, but choosing one does not change anything yet.
5. Read the **TAX STACK**: **Bea Masuk (BM)**, **BM rate applied**, **PPN (value-added tax)** and **PPN rate applied**. These are zero on every line today, because no tariff line has been read, so a landed total shown today leaves out import duty and PPN and is understated.
6. Read the **PPh 22 — a credit, and never inside the landed total** card. It shows **WITHHELD AT THE PORT** with a **CREDITABLE** chip, and sits below the total rather than inside it.
7. Read the customs table under the gate. Each line shows its requirement codes and the regime it needs; every rate cell is a dimmed dash.
8. When every check has cleared, issuing the order assigns the purchase order number and moves the order to issued. Until then, the gate stays shut.

## If something goes wrong

- **A figure has no dot and is dimmed.** It carries no ledger entry. Hover it to confirm that it is not traceable and is not used in any total.
- **A market card shows one print only.** Every series holds a single dated print, so no card shows a trend line.
- **The landed total looks too small.** Import duty and PPN are zero on every line because no tariff rate has been read, so the total is understated.
- **The gate will not open.** An importer of record has not been appointed and no framework agreement has been countersigned. These are decisions for a person, not gaps the module can close.
- **The freight figure does not match a quote.** Lane rates are one indicative forwarder band, not quotes, and the eastern lanes use the same placeholder band as the Jakarta lanes.
- **You are reading a figure from the worked example.** The banner with the badge **EXAMPLE** sits on every surface while it is on. Those prices are illustrative and the quotes expired on 18 September 2026. Never quote an example figure as a market price.

## Tips

- Hover a step on the pipeline bar to read the question that surface answers.
- Use the **DATA** group in the header to reload the seed files. **Warnings** shows up to four data-loading warnings in a toast.
- The pipeline bar's **SHOW EXAMPLE** toggle reads **EXAMPLE: ON** while active. The same toggle appears as **EXAMPLE** in the header.
- Read the ledger sheet before quoting any number in a board paper. If it has no entry, it is not traceable.

## Related

- [Source equipment for a project](../how-to/source-equipment-for-a-project.md)
- [Calculate landed equipment cost](../how-to/calculate-landed-equipment-cost.md)
- [Issue a purchase order](../how-to/issue-a-purchase-order.md)
- [Track an equipment shipment](../how-to/track-an-equipment-shipment.md)
- [Review supply chain evidence](../how-to/review-supply-chain-evidence.md)
