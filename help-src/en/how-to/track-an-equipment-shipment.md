---
title: "Track an equipment shipment"
description: "Record and track shipment milestones from production and gate-out through customs release and site receipt."
product: lumen8
lang: en
section: how-to
slug: track-an-equipment-shipment
status: needs-review
check_markers: 0
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Track an equipment shipment

The Supply Chain Control Tower records and displays shipment milestones from production and gate-out through vessel arrival, customs release and site receipt.

## Before you start

You need a shipment record. A shipment requires an order identifier (`order_id`), a port of loading (`pol`), and a port of discharge (`pod`). A container list is optional, but if present it must be an array.

## Open the Control Tower

1. Open **SUPPLY**.
2. Select **CONTROL TOWER**.
3. Review **AT A GLANCE** for the current shipment count and state.
4. Review **EXCEPTION RAIL** for late milestones, customs holds and other shipment exceptions.

Without a shipment, the Control Tower shows no shipment-specific milestones or exceptions.

## Record production and gate-out milestones

1. Create or select the shipment.
2. Add a milestone event with:
   - A recognised event code
   - The event location
   - The event date and time in ISO format
   - The reporting source
3. Add milestones such as:
   - **Production start**
   - **Ex-works (goods ready)**
   - **Gate out full**
   - **Gate out empty**
   - **Gate out to consignee**
   - **Bill of Lading issued**

The shipment timeline can include these event types:

- **planned**: a milestone expected from the plan
- **present**: a recorded event
- **regression**: an event that moves the shipment backwards
- **complete**: an event that completes the relevant stage

Each event requires a non-empty code and location, plus a valid ISO datetime. Manual events also require the person reporting the event and a parseable receipt time.

## Record container and terminal movements

1. Add the relevant container number to the shipment.
2. Confirm that each container has a type.
3. Set the out-of-gauge status when it applies.
4. Add the container or gate events in sequence.

Recognised milestones include:

- **Gate in at terminal**
- **Gate in full**
- **Gate in empty**
- **Gate in at origin port**
- **Gate out full**
- **Gate out empty**
- **Gate out to consignee**
- **available for pickup**
- **container available for pickup**
- **vgm received**

Repeated events are absorbed. The timeline records that the event was already seen rather than adding the same milestone twice.

## Record vessel movements

1. Add events for loading, departure and arrival.
2. Include the location for each event.
3. Record transshipment events where applicable.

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

## Record arrival and customs release

1. Add the vessel arrival event at the destination port.
2. Add the customs release milestone when release is confirmed.
3. Review any customs hold and its release separately.
4. Check the import declaration and customs-release windows in **EXCEPTION RAIL**.

The relevant milestones include:

- **Customs release**
- **SPPB (customs release)**
- **customs hold**
- **customs hold release**
- **carrier release**

The **EXCEPTION RAIL** lists free time, the import-declaration window and the customs-release window.

## Confirm site receipt

1. Add the **Site receipt** milestone after the goods arrive at the project site.
2. Record the receiving location and time.
3. Confirm that the timeline records **Site receipt**.

Until this event is recorded, the Control Tower continues to show that no site receipt has been recorded.

## Check dangerous-goods documentation

For lithium sea cargo, review the dangerous-goods document pack. The dangerous-goods document pack includes:

- **UN38.3 test summary**
- **Safety Data Sheet with IMDG transport section**
- **Shipper-signed dangerous-goods declaration**
- **CSC plate + classification-society statement (containerised system)**
- **Maritime transport-condition appraisal (accredited inspector)**
- **Pre-shipment inspection**

The shipping checks require a state-of-charge declaration for UN3480 or UN3536 sea carriage under IMDG Code amendment 42-24. For UN3536 sea carriage under IMDG Code Amendment 42-24, the state-of-charge ceiling is 30%.

## Verify imported tracking events

Carrier webhook events are checked before they enter the timeline. Lumen8 verifies the HMAC-SHA256 signature against the raw request body using the **X-T49-Webhook-Signature** header.

The verification fails closed when:

- The signature header is missing
- The signature is not a 64-character hexadecimal HMAC-SHA256 digest
- No webhook secret is configured
- The payload does not contain the expected tracking data

A valid event is then normalised and checked for source kind, datetime, code and location. Invalid events do not enter the timeline.

## Review the milestone timeline

1. Open **MILESTONE TIMELINE** in the Control Tower.
2. Review planned and recorded milestones together.
3. Check for late and regressed events.
4. Use a manual milestone update when no carrier event is available.

The current milestone ladder contains 13 steps, although the Control Tower subtitle says 14 steps. Treat the visible event list as the source of truth and do not rely on the subtitle count.

## If something goes wrong

- **No shipment is shown**: check that the order contains `order_id`, `pod` and `pol`. If containers are present, confirm that they are in an array.
- **An event is rejected**: confirm that the code, location and datetime are present and use an ISO datetime.
- **A carrier event is rejected**: confirm that the webhook signature is based on the raw request body and that the signature header is present.
- **A duplicate event is ignored**: this is expected. The timeline records that the event was already seen.
- **The shipment appears to move backwards**: review events marked **regression** in the timeline.

## Related

- [Source equipment for a project](../how-to/source-equipment-for-a-project.md)
- [Issue a purchase order](../how-to/issue-a-purchase-order.md)
- [Calculate landed equipment cost](../how-to/calculate-landed-equipment-cost.md)
- [Review supply chain evidence](../how-to/review-supply-chain-evidence.md)
- [Troubleshoot missing or stale data](../troubleshooting/troubleshoot-missing-or-stale-data.md)
