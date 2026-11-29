---
title: "Use AI-assisted business drafts"
description: "Request, review and handle AI-generated business insights, drafts and responses when the copilot is unavailable or returns no content."
product: lumen8
lang: en
section: how-to
slug: use-ai-assisted-business-drafts
status: review
check_markers: 3
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Use AI-assisted business drafts

The Business workspace includes an **AI copilot** that can provide rules-based insights and generate drafts from the current business data. It is available in the **AI copilot** view, and some sections also provide section-specific AI actions, such as **Compose with AI**, **Generate with AI**, **Draft reply with AI**, and win-back or reminder drafting.

Treat AI outputs as drafts. Review them against the source data before using them in customer communications, financial reporting or operational decisions.

## Before you start

1. Open the **Business** tab.
2. Select the product business you want to review.
3. Check whether the console is showing **Demo data** when you need synthetic figures.
4. Open **AI copilot** to ask a question or review saved conversations.

## Request an AI draft

You can request a draft from a section-specific AI action or from **AI copilot**.

1. Open the relevant business section.
2. Select the available draft action. Examples include **Compose with AI**, **Generate with AI**, **Draft reply with AI** and **Draft a win-back email**.
3. Add context or instructions if the action provides an input field.
4. Review the draft shown in the drawer.
5. Copy or download the draft when it is suitable.

For example, in the Marketing view, select **Compose with AI** to start an email draft. In the Retention view, select **Draft a win-back email** for an at-risk account.

In the AI copilot workspace's Reports card, select **Weekly business review** or **Investor update** to open the corresponding draft drawer.

### Use the AI copilot chat

1. Open **AI copilot**.
2. Enter your question in **Ask anything about this business — Enter to send, Shift+Enter for a new line**.
3. Press Enter to send; use Shift+Enter for a new line, or select the available **Ask AI… (Enter)** action.
4. Select **Ask** next to an insight in the AI copilot feed to ask about that topic, or use **Ask AI** where that label is shown in other sections.
5. Read the response in the chat transcript.

The chat transcript reads saved messages from the current product business and renders them newest-bottom, with the input below the thread.

## Request an AI insight

Business sections can show an **AI insights** feed based on the current metrics and records.

1. Open a section such as **Overview**, **Finance**, **Marketing**, **Revenue**, **Retention**, **Support**, **Team & access** or **Product usage**.
2. Find the **AI insights** strip or feed.
3. Review the insight title, body, severity and supporting metric.
4. Select **Ask AI** or **Ask** where that label is shown to investigate the insight further.
5. Use **Open section** to review the underlying data. [CHECK: is "Open section" available in every section-specific AI insights strip, or only in the AI copilot workspace?]

If the data has insufficient variation, the feed may show **No AI insights yet — once the dataset has more variation the rules engine will surface watchpoints here.**

## Review a draft or insight

Check the output against the source data before using it.

1. Read the complete draft, including any placeholders or assumptions.
2. Check names, figures, dates, account details and product references.
3. Compare the insight with the KPIs and records shown in the same section.
4. Revise or rewrite content that does not match your intended message.
5. Use **Copy text** when supported. If copying fails, select the text manually.
6. Use **Download .md** for drafts opened from the AI copilot workspace's Reports card.

For AI-generated reports, the interface may label the output as **Drafted from current demo data · all numbers are synthetic** or **Drafted from the current facts · download or copy**.

## Handle unavailable AI responses

The interface may show one of the following states.

### **AI unavailable**

If the copilot cannot respond, check the available AI model and agent configuration, then retry the request using the available action.

If it says **AI unavailable — try again**, retry the request.

If it says **AI unavailable — keep your draft**, continue working from the text already available on screen.

### **AI model unavailable**

The available **AI model** setting and rules-only option are shown in AI settings. [CHECK: can users select and switch models, and where is that control exposed?]

### **AI unavailable — wrote a placeholder reply**

Replace the placeholder with your own response. The copilot has not produced a usable reply.

### **AI returned an empty draft**

If the response remains empty, continue with a manual draft.

### **AI could not draft a reply** or **AI draft failed**

Review the request and try again. If a reply still cannot be produced, write it manually; the interface may offer **Copy** or a manual-copy instruction.

### **Could not open AI copilot**

[CHECK: is reopening AI copilot from the Business workspace the supported recovery path?]

## Tips

- Keep the request specific. Include the audience, objective, channel and relevant period when useful.
- Check whether the console is showing **Demo data** before using its figures.
- Read **Open section** links to confirm the evidence behind an insight.
- Treat generated wording as a draft, especially for customer emails, payment reminders and investor updates.
- Replace any placeholder before copying or downloading.

## Related

- [Review business performance](../how-to/review-business-performance.md)
- [Manage a business account](../how-to/manage-a-business-account.md)
- [Ask a village question](../how-to/ask-a-village-question.md)
- [Use JARVIS voice and commands](../how-to/use-jarvis-voice-and-commands.md)
