---
title: "Source equipment for a project"
description: "Learn how to select an equipment family, create an RFQ, check supplier quotes and compare commercial terms in Lumen8."
product: lumen8
lang: en
section: how-to
slug: source-equipment-for-a-project
status: needs-review
check_markers: 0
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# Source equipment for a project

Use the Supply chain **SOURCING** surface to request supplier quotations, check returned quotes and compare commercial terms. You can also select an equipment family in the **CATALOGUE** surface before sourcing.

## Before you start

- Open **SUPPLY** from the module rail.
- Have the project reference, required equipment family and commercial terms ready.
- Do not rely on a default incoterm or port. Both are required.
- Make sure that each supplier quote contains the required commercial fields, consistent units, one currency, valid dates and reviewable extraction confidence.

## Create an RFQ

1. Press **SOURCING** in the pipeline bar or use the header **BUY** group.
2. Create an RFQ.
3. Enter the project reference.
4. Set the catalogue family used by the request.
5. Enter the commercial terms, including the incoterm, port and delivery window. The required fields include **Incoterm** and **Port**; the delivery window must have a start date on or before its end date.
6. Add at least one requested line. The line fields include **Item requested**; **TKDN percentage** and notes are optional.
7. Set the requested validity period in days.
8. Identify the suppliers to approach. The supplier list may be empty.
9. Save the RFQ in the **draft** state.

An RFQ uses the lifecycle `draft` → `sent` → `quotes_in` → `awarded` → `converted`. The `cancelled` state can be reached from any state.

Lumen8 does not supply a default incoterm or port. If either is absent, the RFQ is not created and reports **MISSING_REGIME**. The delivery window start date must be on or before its end date.

## Normalise supplier quotes

1. Receive or enter a quote for an existing RFQ.
2. Check that the quote includes `unit_price`, `currency`, `lead_time_weeks`, `valid_to_days` and `payment_terms`.
3. Check that each quote line uses the unit required by the selected catalogue family.
4. Check that all lines use the same currency.
5. Check the quote dates. `received_at` and `valid_to` must use the `YYYY-MM-DD` format, and `valid_to` must be on or after `received_at`.
6. Check the supplier, port and incoterm values.
7. Review returned values with extraction confidence below 90%. These cells are queued for human review and remain unapproved.
8. Check the quote validity against the current date. An expired quote is not awardable.

Invalid cells prevent the quote from being saved. Lumen8 does not save a partially normalised quote because downstream awards could inherit incorrect values.

Returned validation states include **CURRENCY_MISMATCH**, **UNIT_MISMATCH** and **INVALID_LINE**.

## Compare commercial terms

1. Open the **REQUESTS FOR QUOTATION** table.
2. Review the **COMPARISON MATRIX**. It contains one row per RFQ line and one column per supplier.
3. Review each quote's unit price, TKDN information and lead time.
4. Review **Δ bm** against the market benchmark and **Δ agr** against the agreement.
5. Check cells marked **low-conf** for human review.
6. Review quotes marked **not awardable**. The matrix labels a quote this way when it has expired or has low confidence.
7. Review **RECOMMENDED SUPPLIER**, **SUPPLIER ID** and **SCORE** in the Award recommendation card.
8. Review the per-criterion score breakdown.
9. Select an award candidate only after the review is complete.

The award recommendation is a weighted ranking, not the purchase decision. Its criteria weights are fixed at equal, and there is no on-screen control for changing them.

## Select a catalogue family

1. Press **CATALOGUE** in the pipeline bar or use the header **PRICE** group.
2. In **BROWSE**, enter a label, family id or HS8 code in **Filter by label, id, or HS8 code**. Alternatively, select **ALL** or a category filter.
3. Review the matching family cards. Each card shows its unit, HS8 code and applicable SNI status.
4. Click the family card that matches the required equipment and specification.
5. Review **COMPONENT DETAIL**, including **SPEC KEYS**, **PACK GEOMETRY**, **CARRIAGE**, **CUSTOMS**, **SUPPLIERS** and **SOURCE**.
6. Confirm that the required specification keys are present and that the quoted unit matches the family.
7. Use the selected family when building the RFQ.

Catalogue matching uses ordered, named rules. The first matching rule wins. If no rule matches, the family remains unknown.

## Tips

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
