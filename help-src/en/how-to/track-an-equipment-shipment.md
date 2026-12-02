---
title: "Track an equipment shipment"
description: "Review the 13-step shipment milestone ladder from purchase order and deposit through site receipt."
product: lumen8
lang: en
section: how-to
slug: track-an-equipment-shipment
status: review
check_markers: 0
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# Track an equipment shipment

The Supply Chain Control Tower displays the canonical 13-step milestone ladder from **Purchase Order issued** and **Deposit paid** through **Site receipt**.

## Before you start

A shipment record requires an order identifier (`order_id`), a port of loading (`pol`), and a port of discharge (`pod`). A container list is optional, but if present it must be an array.

## Open the Control Tower

1. Open **SUPPLY**.
2. Select **CONTROL TOWER**.
3. Review **AT A GLANCE** for the current shipment count and state.
4. Review **EXCEPTION RAIL** for late milestones, vessel demurrage, the import-declaration window and the customs-release window.

Without a shipment, the Control Tower shows no shipment-specific milestones or exceptions.

## Record production and gate-out milestones

The shipment timeline includes these event types:

- **planned**: a milestone expected from the plan
- **present**: a recorded event
- **regression**: a recorded event flagged as a regression

Each event requires a valid source kind, a non-empty code and location, and a valid ISO datetime. Manual events also require the person reporting the event and a parseable receipt time.

Recognised milestones include:

- **Production start**
- **Ex-works (goods ready)**
- **Gate out full**
- **Gate out empty**
- **Gate out to consignee**
- **Bill of Lading issued**

## Review container and terminal movements

The shipment timeline recognises these carrier-event names:

- **Gate-in at terminal**
- **Gate in full**
- **Gate in empty**
- **Gate in at origin port**
- **Gate out full**
- **Gate out empty**
- **Gate out to consignee**
- **available for pickup**
- **container available for pickup**
- **vgm received**

Repeated events are absorbed. The timeline records **event absorbed — already seen** rather than adding the same milestone twice.

## Review vessel movements

The supported vessel milestones include:

- **loaded on vessel**
- **loaded on vessel at origin port**
- **loaded on vessel at transshipment port**
- **vessel departure**
- **vessel departure from origin port**
- **vessel departure from transshipment port**
- **vessel arrival**
- **vessel arrival at transshipment port**
- **vessel arrived**
- **vessel arrived at destination port**
- **vessel berthed in port**
- **vessel berthed at destination port**
- **discharged from vessel**
- **discharged from vessel at transshipment port**
- **discharged from vessel at destination port**

## Review arrival and customs release

The relevant milestones include:

- **Customs release**
- **SPPB (customs release)**
- **customs hold**
- **customs hold release**
- **carrier release**

The **EXCEPTION RAIL** lists late milestones, vessel demurrage, the import-declaration window and the customs-release window.

## Confirm site receipt

The timeline records **Site receipt** after the goods arrive at the project site.

Until this event is recorded, the Control Tower continues to show that no site receipt has been recorded.

## Check dangerous-goods documentation

For lithium sea cargo, review the dangerous-goods document pack. The dangerous-goods document pack includes:

- **UN38.3 test summary**
- **Safety Data Sheet with IMDG transport section**
- **Shipper-signed dangerous-goods declaration**
- **CSC plate + classification-society statement (containerised system)**
- **Maritime transport-condition appraisal (accredited inspector)**

The shipping checks require a state-of-charge declaration for UN3480 or UN3536 sea carriage under IMDG Code amendment 42-24. For UN3536 sea carriage under IMDG Code Amendment 42-24, the state-of-charge ceiling is 30%.

## Verify imported tracking events

Carrier webhook events are checked before they enter the timeline. Lumen8 verifies the HMAC-SHA256 signature against the raw request body using the **X-T49-Webhook-Signature** header.

The verification fails closed when:

- The signature header is missing
- The signature is not a 64-character hexadecimal HMAC-SHA256 digest
- No webhook secret is configured
- The payload does not contain `webhook_notification` or `transport_event` data

A valid event is then normalised and checked for source kind, datetime, code and location. Invalid events do not enter the timeline.

## Review the milestone timeline

1. Open **MILESTONE TIMELINE** in the Control Tower.
2. Review planned and recorded milestones together.
3. Check for late and regressed events.
4. Use a manual milestone update when no carrier event is available.

The current milestone ladder contains 13 steps, although the Control Tower subtitle says 14 steps. Treat the visible event list as the source of truth and do not rely on the subtitle count.

## If something goes wrong

- **NO EXCEPTIONS — BECAUSE THERE IS NO SHIPMENT**: check that the order contains `order_id`, `pod` and `pol`. If containers are present, confirm that they are in an array.
- **event absorbed — already seen**: this is expected when a repeated event is received.

## Related

- [Source equipment for a project](../how-to/source-equipment-for-a-project.md)
- [Issue a purchase order](../how-to/issue-a-purchase-order.md)
- [Calculate landed equipment cost](../how-to/calculate-landed-equipment-cost.md)
- [Review supply chain evidence](../how-to/review-supply-chain-evidence.md)
- [Troubleshoot missing or stale data](../troubleshooting/troubleshoot-missing-or-stale-data.md)
