---
title: "Source equipment for a project"
description: "Learn how to select an equipment family, create an RFQ, check supplier quotes and compare commercial terms in Lumen8."
product: lumen8
lang: en
section: how-to
slug: source-equipment-for-a-project
status: needs-review
check_markers: 15
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Source equipment for a project

Use the Supply chain **SOURCING** surface to request supplier quotations, check returned quotes and compare commercial terms. You can also select an equipment family in the **CATALOGUE** surface before sourcing.

## Before you start

- Open **SUPPLY** from the module rail.
- Have the project reference, required equipment family and commercial terms ready.
- Do not rely on a default incoterm or port. Both are required.
- Make sure that each supplier quote contains the required commercial fields, consistent units, one currency, valid dates and reviewable extraction confidence.

## Create an RFQ

1. Press **SOURCING** in the pipeline bar, open `#/supply/sourcing` or use the header **BUY** group.
2. Create an RFQ. [CHECK: what control creates an RFQ, and is it visible to customers?]
3. Enter the project reference. [CHECK: what is the exact live project-reference field label?]
4. Set the catalogue family used by the request. [CHECK: does the live RFQ creation form include a catalogue-family selector?]
5. Enter the commercial terms, including the incoterm, port and delivery window. [CHECK: what are the exact live commercial-term fields and labels?]
6. Add at least one requested line. **TKDN percentage** and notes are optional. [CHECK: what are the exact live RFQ-line fields and labels?]
7. Set the requested validity period in days. [CHECK: what is the exact live validity-period field label?]
8. Identify the suppliers to approach. The supplier list may be empty. [CHECK: does the live RFQ creation form expose supplier selection?]
9. Save the RFQ in the **draft** state. [CHECK: what is the exact live control that saves the RFQ as a draft?]

An RFQ uses the lifecycle `draft` → `sent` → `quotes_in` → `awarded` → `converted`. The `cancelled` state can be reached from any state. [CHECK: how are RFQ lifecycle transitions performed in the live UI?]

Lumen8 does not supply a default incoterm or port. If either is absent, the RFQ is not created and reports **MISSING_REGIME**. The delivery window start date must be on or before its end date.

## Normalise supplier quotes

1. Receive or enter a quote for an existing RFQ. [CHECK: how is a supplier quote received or entered in the live UI?]
2. Check that the quote includes `unit_price`, `currency`, `lead_time_weeks`, `valid_to_days` and `payment_terms`.
3. Check that each quote line uses the unit required by the selected catalogue family.
4. Check that all lines use the same currency.
5. Check the quote dates. `received_at` and `valid_to` must use the `YYYY-MM-DD` format, and `valid_to` must be on or after `received_at`.
6. Check the supplier, port and incoterm values.
7. Review returned values with extraction confidence below 90%. These cells are queued for human review and remain unapproved.
8. Check the quote validity against the current date. An expired quote is not awardable.

Invalid cells prevent the quote from being saved. Lumen8 does not save a partially normalised quote because downstream awards could inherit incorrect values. [CHECK: is there a customer-facing quote-save action?]

Returned validation states include **CURRENCY_MISMATCH**, **UNIT_MISMATCH** and **INVALID_LINE**.

## Compare commercial terms

1. Open the **REQUESTS FOR QUOTATION** table. [CHECK: how is an RFQ selected in the live REQUESTS FOR QUOTATION table?]
2. Review the **COMPARISON MATRIX**. It contains one row per RFQ line and one column per supplier.
3. Review each quote's unit price, TKDN information and lead time.
4. Review **Δ bm** against the market benchmark and **Δ agr** against the agreement.
5. Check cells marked **low-conf** for human review.
6. Review quotes marked **not awardable**. The matrix labels a quote this way when it has expired or has low confidence.
7. Review **RECOMMENDED SUPPLIER**, **SUPPLIER ID** and **SCORE** in the Award recommendation card.
8. Review the per-criterion score breakdown.
9. Select an award candidate only after the review is complete. [CHECK: is there a customer-facing action to select an award candidate?]

The award recommendation is a weighted ranking, not the purchase decision. Its criteria weights are fixed at equal, and there is no on-screen control for changing them.

## Select a catalogue family

1. Press **CATALOGUE** in the pipeline bar, open `#/supply/catalogue` or use the header **PRICE** group.
2. In **BROWSE**, enter a label, family id or HS8 code in **Filter by label, id, or HS8 code**. Alternatively, select **ALL** or a category filter.
3. Review the matching family cards. Each card shows its unit, HS8 code and applicable SNI status.
4. Click the family card that matches the required equipment and specification. [CHECK: does selecting a family here carry the selection into the RFQ creation form?]
5. Review **COMPONENT DETAIL**, including **SPEC KEYS**, **PACK GEOMETRY**, **CARRIAGE**, **CUSTOMS**, **SUPPLIERS** and **SOURCE**.
6. Confirm that the required specification keys are present and that the quoted unit matches the family.
7. Use the selected family when building the RFQ. [CHECK: how is a catalogue selection carried into the RFQ creation form?]

Catalogue matching uses ordered, named rules. The first matching rule wins. The catalogue UI shows the matching rule beside the matched family. If no rule matches, the family remains unknown.

## Tips

- Choose the catalogue family before asking suppliers for prices. This keeps the required specification and unit consistent across the RFQ.
- Select a quote only after checking the low-confidence cells and validity dates.
- Use the market benchmark and agreement deltas as evidence, not as the award decision.
- Use **TURN EXAMPLE OFF** to turn off the worked example. Its quote figures are illustrative and are not market prices.

## If something goes wrong

- **MISSING_REGIME**: Add the required incoterm, port or other required commercial term. Lumen8 does not choose defaults for these fields.
- **CURRENCY_MISMATCH**: Make all quote lines use the same currency.
- **UNIT_MISMATCH**: Check the family's required unit and correct the quote.
- **INVALID_LINE**: Correct the invalid quote field before saving.
- No eligible candidate: Check quote validity, low-confidence values and missing required cells.
- Unknown family: Review the catalogue specification and try the next matching rule.

## Related

- [Calculate landed equipment cost](../how-to/calculate-landed-equipment-cost.md)
- [Issue a purchase order](../how-to/issue-a-purchase-order.md)
- [Review supply chain evidence](../how-to/review-supply-chain-evidence.md)
- [Navigate Lumen8 workspaces](../workspace/navigate-lumen8-workspaces.md)
