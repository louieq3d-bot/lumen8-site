---
title: "Issue a purchase order"
description: "Check documents and payment milestones, clear the purchase gate, issue a purchase order, and review its acknowledgement state."
product: lumen8
lang: en
section: how-to
slug: issue-a-purchase-order
status: needs-review
check_markers: 3
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Issue a purchase order

A purchase order authorises buying from a supplier and is the last step before payment under the order’s payment milestones. Lumen8 issues one only when its purchase gate is open. The gate checks the required order fields, agreements, payment schedule, payment instruments, and importer profile.

This guide covers the Order Room checks, the blocker list, the **Issue purchase order** action, and the resulting acknowledgement state.

## Before you start

- Open the Supply chain module. Its pipeline bar runs from **OVERVIEW** through **CONTROL TOWER**. The Order Room is step 4.
- Make sure the order has been assembled. The Order Room describes it as coming from upstream supply, landed, and contract inputs.
- Make sure an importer profile is available. Without one, the gate reports: *Importer profile is missing — pass ctx.importer to evaluateGate()*.
- Check the worked-example banner before reading any figure. When the example is on, every surface carries the badge **EXAMPLE** and the message: “Every figure below is illustrative — quote prices are demonstration only, not a market reading”. Example quotes have expired; do not treat an example figure as a market price.
- To switch the example off, use **TURN EXAMPLE OFF** in the banner, **EXAMPLE: ON** in the pipeline bar, or **EXAMPLE** in the header.

## Check the purchase gate

The purchase gate evaluates the required order, agreement, payment, and importer checks. It returns either an open or closed result. A closed gate does not throw. It returns the reasons as a structured blocker list.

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
- The schedule must carry a total as a Money value with a three-letter ISO-4217 currency. No locale default is permitted.

Supported milestone instruments and conditions include:

- Sight draft against B/L, invoice, packing list, CoO
- Usance draft (60 days from B/L) against conforming documents
- TT — the most common payment method in trade
- Against B/L telex release / shipping documents
- Released 30 days after acceptance or warranty start
- Released after 12-month warranty / final acceptance
- Released on buyer confirmation of receipt / shipping update

### Order fields

The order must contain the following required fields:

- **project_ref**
- **supplier_id**
- **port**
- **currency**
- **incoterm**, set to EXW, FOB, CIF, DAP or DDP
- **lines**, with at least one line
- **documents**, using an empty array when there are no documents yet
- **landed**, using an empty array when there is no landed cost yet
- **payment_schedule**, using an empty array when there is no schedule yet

**ctx.importer** is also required. Its confidence must be `sourced` to clear the gate.

Quote lines must agree on currency before an order can be built from a quote. Otherwise, the system returns *quote lines disagree on currency*.

## Review the Order Room

1. Open the Supply chain module and select **ORDER ROOM** on the pipeline bar.
2. Check the header chips. **GATE** shows closed until the checks pass, while **BLOCKERS** counts the open reasons.
3. Review **LANDED COST**. Each row shows the component, its share of landed cost, the amount and a ledger marker. Without an order, the surface states that no landed cost has been assembled. [CHECK: is this landed-cost card visible with current seed data, and is the omission of duty and VAT disclosed?]
4. Review **TAX STACK**. It shows Bea Masuk, the BM rate, PPN and the PPN rate. Where the source data is unread, the lines are refused rather than estimated.
5. Check the commercial documents and payment milestones.
6. Review the blocker list in **PURCHASE GATE** and resolve each blocker.

## Issue the purchase order

1. Use **Issue purchase order**.
2. When the gate is closed, the Order Room shows **ISSUE PURCHASE ORDER — BLOCKED**.
3. If issuance is attempted while the gate is closed, the action returns *GATE_BLOCKED* with the structured blocker list attached.
4. When the gate is open, Lumen8 assigns the computed PO serial, stamps a PO number and changes the order state from `draft` to `issued`.

## Review the issued order

1. Confirm that the order state has moved to `issued` and that it has a PO number. Before issuance, a draft may be labelled **DRAFT — not reviewed** or **DRAFT v2 — not reviewed**.
2. Review the factory acknowledgement status. The available state is **PO acknowledged by factory**.
3. [CHECK: how is the PO acknowledged by factory, and is the acknowledgement status customer-visible?]
4. [CHECK: is the payment milestone list visible on the issued order?]

## If something goes wrong

- **The gate remains closed.** Review the blocker list in **PURCHASE GATE**. It lists each reason rather than one general summary.
- **The importer profile is missing.** No importer profile was supplied to the gate. The action reports: *Importer profile is missing — pass ctx.importer to evaluateGate()*.
- **There are no payment milestones.** Build the schedule, then confirm that it is internally consistent and that each milestone has a payment instrument.
- **The quote lines disagree on currency.** Correct the currency mismatch before building the order.
- **A document is marked “not signed — strict render refused”.** Strict rendering refuses an unsigned document. A draft carries a watermark.

## Related

- [Calculate landed equipment cost](../how-to/calculate-landed-equipment-cost.md)
- [Source equipment for a project](../how-to/source-equipment-for-a-project.md)
- [Track an equipment shipment](../how-to/track-an-equipment-shipment.md)
- [Review supply chain evidence](../how-to/review-supply-chain-evidence.md)
- [Supply chain glossary](../reference/glossary.md)
