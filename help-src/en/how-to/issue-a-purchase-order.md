---
title: "Issue a purchase order"
description: "Check purchase gate blockers, issue a purchase order and confirm the issued order state and PO number."
product: lumen8
lang: en
section: how-to
slug: issue-a-purchase-order
status: needs-review
check_markers: 0
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# Issue a purchase order

A purchase order authorises buying from a supplier. Payment follows under the order’s payment milestones and their chosen instruments. An order can be issued only when its purchase gate is open. The purchase gate checks 11 conditions: signed commercial agreements, document status, payment milestones and instruments, payment schedule validity, customs data, importer profile, dangerous-goods documentation and quote validity.

This guide covers the Order Room checks, the blocker list, the **Issue purchase order** action, and the resulting acknowledgement state.

## Before you start

- Open the Supply chain module. Its pipeline bar runs from **OVERVIEW** through **CONTROL TOWER**. The Order Room is step 4.
- Make sure the order has been assembled. The Order Room describes it as coming from upstream supply, landed, and contract inputs.
- Make sure an importer profile is available. If it is missing, the order issuance check reports: *Importer profile is missing — pass ctx.importer to evaluateGate()*.
- Check the worked-example banner before reading any figure. When the example is on, every surface carries the badge **EXAMPLE** and the message: “Every figure below is illustrative — quote prices are demonstration only, not a market reading”. Example quotes have expired; do not treat an example figure as a market price.
- To switch the example off, use **TURN EXAMPLE OFF** in the banner. The pipeline bar shows **EXAMPLE: ON** while active, and the header **EXAMPLE** group contains the **Example** button.

## Check the purchase gate

The purchase gate evaluates the required order, agreement, payment, customs and importer checks. When it is closed, **PURCHASE GATE** shows the blocker list.

### Commercial documents

Two agreements form the commercial core of the order:

- **Sales Agreement**: it must be present on the order and signed by the client.
  - Missing: *Sales Agreement document is missing from the order*
  - Unsigned: *Sales Agreement is not signed by the client*
- **Purchase Agreement**: it must be present on the order and countersigned by the supplier.
  - Missing: *Purchase Agreement document is missing from the order*
  - Not countersigned: *Purchase Agreement is not countersigned by the supplier*

### Payment milestones

The payment schedule must contain milestones and be internally consistent. Each milestone must also have a payment instrument.

- If no milestones are defined: *No payment milestones defined — call buildSchedule() to create one*
- If no milestone has a payment instrument: *No payment instrument selected on any milestone*

Supported milestone instruments and conditions include:

- Sight draft against B/L, invoice, packing list, CoO
- Usance draft (60 days from B/L) against conforming documents
- **TT — the most common payment method**
- Against B/L telex release / shipping documents
- Released 30 days after acceptance or warranty start
- Released after 12-month warranty / final acceptance
- Released on buyer confirmation of receipt / shipping update

### Order fields

To build an order, provide these required fields: **project_ref**, **supplier_id**, **port**, **currency**, **incoterm**, **lines**, **documents**, **landed** and **payment_schedule**. Set **incoterm** to EXW, FOB, CIF, DAP or DDP; provide at least one line; and use empty arrays for **documents**, **landed** and **payment_schedule** when there is no data yet.

An importer profile is also required. The gate requires it to have `sourced` confidence to clear the check.

Quote lines must agree on currency before an order can be built from a quote. Otherwise, the system returns *quote lines disagree on currency*.

## Review the Order Room

1. Open the Supply chain module and select **ORDER ROOM** on the pipeline bar.
2. Check the **GATE** header chip. It shows closed until the checks pass. Review the blocker list in **PURCHASE GATE**.
3. Review **LANDED COST**. Without an order, the surface states that no landed cost has been assembled. With the example, the table shows the component, its share of landed cost, the amount and a ledger marker.
4. Review **TAX STACK**. It shows Bea Masuk, the BM rate, PPN and the PPN rate when computable. Where the source data is unread, the landed assembler keeps the line, records a warning, and leaves Bea Masuk, PPN and PPh 22 at zero rather than estimating them.
5. Review the blocker list in **PURCHASE GATE** and resolve each blocker.

## Issue the purchase order

1. Use **Issue purchase order**.
2. When the gate is closed, the Order Room shows **ISSUE PURCHASE ORDER — BLOCKED**.
3. If issuance is attempted while the gate is closed, the action returns *GATE_BLOCKED* with the structured blocker list attached.
4. When the gate is open, Lumen8 assigns the computed PO serial, stamps a PO number and changes the order state from `draft` to `issued`.

## Review the issued order

1. Confirm that the order state has moved to `issued` and that it has a PO number. Before issuance, a draft may be labelled **DRAFT — not reviewed** or **DRAFT v2 — not reviewed**.

## If something goes wrong

- **The gate is closed.** Review the blocker list in **PURCHASE GATE**. It lists each reason rather than one general summary.
- **Importer profile is missing — pass ctx.importer to evaluateGate()**
- **No payment milestones defined — call buildSchedule() to create one**
- **issuePurchaseOrder: quote lines disagree on currency**
- **not yet signed — strict render refused**

## Related

- [Calculate landed equipment cost](../how-to/calculate-landed-equipment-cost.md)
- [Source equipment for a project](../how-to/source-equipment-for-a-project.md)
- [Track an equipment shipment](../how-to/track-an-equipment-shipment.md)
- [Review supply chain evidence](../how-to/review-supply-chain-evidence.md)
- [Supply chain glossary](../reference/glossary.md)
