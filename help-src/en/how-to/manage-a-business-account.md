---
title: "Manage a business account"
description: "Learn how to create, find, update and export business accounts, with account-related activity guidance where supported."
product: lumen8
lang: en
section: how-to
slug: manage-a-business-account
status: needs-review
check_markers: 11
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Manage a business account

Lumen8 Business provides an **Accounts** view for creating, finding, filtering and exporting business account records. It also provides account-related insights and links to wider customer performance views.

## Before you start

[CHECK: is the Business tab visible to customers?] The Business console is described as an owner-facing workspace. Confirm that you can open it before you begin.

## Open an account

1. Open the **Business** tab.
2. Open the **Accounts** view.
3. Select **New account**.
4. Enter the available account details.
5. Save the record.

New account records are initially saved with the status `lead`.

[CHECK: what fields are available in the **New account** form?]

## Find an account

Use the search field to search by account name or website.

Use the segmented filter to select one of these groups:

- **All**
- **Customers**
- **Trials**
- **Leads**
- **Churned**
- **At risk**

The **At risk** group includes accounts with health below 50.

[CHECK: can an account be opened directly from the **Accounts** list?]

## Update account details and notes

[CHECK: what account details and note controls are available in the customer-facing console?]

1. Open the **Business** tab.
2. Open the **Accounts** view.
3. Find the account using search or a status filter.
4. Open the available account details or notes controls.
5. Make your changes.
6. Save the changes.

## Manage contacts

The Business dataset includes contacts, but the supported **Accounts** view details do not establish that contacts can be opened, edited or saved there.

[CHECK: is contact management visible to customers?]

## Track service activity

The Business dataset includes account-related information, but the supported view facts do not confirm that a service-activity history is exposed for each selected account.

[CHECK: is per-account service activity visible to customers?]

[CHECK: is account history visible to customers?]

[CHECK: is service-activity history included in account briefs?]

You can also track customer performance through wider Business views. The **Retention** view includes:

- Logo and revenue churn
- Net revenue retention
- Customer lifetime value
- Average customer lifetime
- Reactivations
- Churn by reason, plan and segment
- At-risk accounts
- Churned monthly recurring revenue
- Net Promoter Score responses

Select an at-risk account in the **Retention** view to navigate to it in the **Accounts** view.

## Use AI-assisted account information

Select **Ask AI** to request an AI-assisted account brief.

[CHECK: what information does the account brief include?]

AI actions available elsewhere in the Business console include:

- **Brief on this deal**
- **Ask AI: why did traffic change?**
- **Draft a win-back email**, which prepares a win-back email for a selected at-risk account
- **Drafting a payment reminder…**, which produces an AI-drafted payment reminder

If an AI action is unavailable or fails, the interface may show messages such as:

- **AI unavailable — keep your draft**
- **AI draft failed**
- **AI could not draft a reply**

Write the response manually in these cases.

[CHECK: is rules-based account information visible to customers?]

## Export account data

1. Open the **Accounts** view.
2. Apply your search and status filters.
3. Select **Export CSV**.
4. Download the generated file.

The export contains the filtered account rows.

## Tips

- Use **At risk** to focus on accounts with health below 50.
- Use **Export CSV** after filtering to export only the rows you need.
- Treat generated business records as **Demo data** unless they come from a connected source.
- Use **Reset local edits** in **Settings** to remove local changes for the product.

## If something goes wrong

### The account does not appear

1. Clear the search field.
2. Select **All**.
3. Confirm that you are in the correct product workspace.

### The AI brief is unavailable

Select **Ask AI** again. If the AI remains unavailable, review the available account details and notes manually.

[CHECK: is rules-based account information visible to customers?]

### The export does not match what you see

1. Check the search text.
2. Check the selected status filter.
3. Select **Export CSV** again.

**Export CSV** uses the filtered rows.

## Related

- [Review business performance](../how-to/review-business-performance.md)
- [Use AI-assisted business drafts](../how-to/use-ai-assisted-business-drafts.md)
- [Navigate Lumen8 workspaces](../workspace/navigate-lumen8-workspaces.md)
- [Frequently asked questions](../reference/faq.md)
