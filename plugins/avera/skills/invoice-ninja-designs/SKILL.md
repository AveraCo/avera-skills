---
name: invoice-ninja-designs
description: "Guides Avera Co invoice and quote design in self-hosted Invoice Ninja: custom HTML/CSS designs, defaults, recurring invoice text, email and reminder copy, and Avera invoice terms. Use for \"invoice design\", \"quote template\", \"edit the invoice email\", \"reminder emails\" or \"invoice terms\"."
---

# Invoice Ninja Designs

Design and copy work for Avera Co's self-hosted Invoice Ninja (v5): custom invoice and quote designs, which design is the default, recurring invoice text, and the wording of system emails.

There is no Invoice Ninja connector. Either:
- **Guide the user** through the web UI step by step, or
- **Operate the web UI in a browser** if browser tools (Claude in Chrome or the built-in browser) are available and the user is already signed in. Never ask for, type or store their password or API token.

For how a feature works, use the `invoice-ninja-knowledge` skill and cite its official docs. The most relevant pages: `advanced-topics/custom-fields.md` (custom designs, HTML mode, variables), `advanced-topics/templates.md` (Twig templates, data definitions) and `user-guide/advanced-settings.mdx` (Invoice Design, Templates & Reminders).

## Ground rules

- Real invoices and client details are confidential. Summarise only what's needed; don't paste full client records into chat.
- Never send or email an invoice, quote or test email, charge a card, or change auto-bill, schedules or payment gateways. Those are the user's call in the UI.
- Show proposed copy or design changes and get explicit approval before saving. Approval for one change isn't approval for the next.
- Never delete the previous design when publishing a new one.

## Where things live in the UI

| Task | UI path |
|---|---|
| Create or edit a custom design | Settings > Invoice Design > Custom Designs (New Design, or edit an existing one) |
| Edit design HTML/CSS | Custom design editor tabs: Settings, Body, Header, Footer, Includes, Variables |
| Set default designs, fonts, colours, page size | Settings > Invoice Design > General Settings (Template Settings) |
| Choose fields shown on the PDF | Settings > Invoice Design > Client Details, Invoice Details, Product Columns, Total Fields tabs |
| Email subject and body copy | Settings > Templates & Reminders (pick the template from the dropdown) |
| Reminder timing and late fees | Settings > Templates & Reminders > Reminder 1/2/3, Endless |
| Per-client or group overrides | Client > Settings, or Settings > Group Settings |
| Design on one invoice or quote | The record's Settings tab > Design |

## Avera brand on invoices and quotes

Take brand values from the `avera-brand` skill. Official tokens:

- Onyx `#0F0F0F` for text and dark bands; Avera Green `#01452C` for accents, rules and heading accents (never a large fill: no green page, header or table backgrounds); White `#F0F0F0` / `#FEFEFE` surfaces; Silver `#A3A3A3` / `#D6D6D6` / `#E8E8E8` borders; muted text `#636363`. Gold is off.
- Fonts: Poppins headings, Oxygen body. In Template Settings pick them if Invoice Ninja's font list has them; otherwise load them in the design's Includes CSS.
- Template Settings: Primary Color `#01452C`, Secondary Color `#0F0F0F` (confirm with the user before saving).
- Logo: the approved wide green + black on white SVG from Drive "Avera Co / 01 Brand".
- Radius: 6px default, 12px for elevated panels.

Tech on Demand's blue palette and Playfair/Inter fonts are retired. Flag any existing design still using them.

## Custom design workflow

Follow this revision discipline every time:

1. **Read current state.** Note the current default designs (Template Settings) and open the design being changed.
2. **Keep a rollback copy.** Copy the current design's Includes, Header, Body and Footer into a local file or doc before editing. Better: clone it.
3. **Create a named revision** (e.g. `Avera Invoice v3`) rather than overwriting the only known-good design.
4. **Edit the partials.** Classic designs are HTML partials: `includes` (CSS), `header`, `body`, `footer`. Most work happens in Includes and Body. See `references/design-notes.md` for structure and variables.
5. **Preview against a real invoice** (and a quote if relevant) using the editor's live preview. Look at every page, including page breaks and long line descriptions. Don't judge a design by the editor alone.
6. **Save and activate** the revision.
7. **Assign the default** in Template Settings (Invoice Design, Quote Design, Credit Design) only after the preview is right.
8. **Re-check**: open a real invoice's PDF after the change and confirm it renders as previewed.
9. **Record** what changed and the rollback design name (Company brain `put_page` if available, or tell the user).

## Recurring invoices

- Editing a recurring invoice changes future generated invoices only, not ones already issued.
- Safe text to edit: public notes (template description), terms, footer, and line item notes, cost and quantity. Leave frequency, dates, client, taxes, discounts and auto-bill to the user.
- A recurring invoice's live preview isn't proof of its real "View PDF" output. Twig custom designs can behave differently on saved recurring invoices (see `references/design-notes.md`). Check the actual PDF from a generated invoice.
- Keep Avera's agreed line layout: stacked line descriptions with per-unit GST shown. Don't swap to a native table workaround that loses those.

## Email templates

Templates & Reminders holds the subject and HTML body for invoice, quote, credit, payment, partial payment, failed payment, statement, purchase order, custom 1/2/3, invoice reminders 1/2/3 and endless, and quote reminder 1.

When rewriting email copy:
1. Read the current subject and body first (copy it out as a rollback).
2. Draft new copy in Avera's voice: minimal, short, friendly, no em dashes, no filler.
3. Keep the merge variables the template needs (e.g. `$number`, `$amount`, `$company.name`, `$view_link`). Use the template's merge-tag tabs and the Preview tab.
4. Show the draft, get approval, then save.
5. Clearing a template's text can make Invoice Ninja fall back to its default localised copy.

Remember these are stored company defaults. A client or group override can still win.

See `references/design-notes.md` for default copy and reminder settings.

## Avera invoice terms

What the source material establishes (don't add amounts, rates or new policies):

- Usual structure: **50% upfront, 50% on completion.**
- Some jobs are paid **all upfront**, some **after** completion.
- Clients can **store a card** for automated payment.

Use these when drafting invoice/quote terms text, deposit wording or payment-reminder copy. The design's `terms` text is display only; it doesn't set the payment schedule. Confirm the specific split for each job with the user.

Example terms wording (confirm before saving):

```
50% deposit due on acceptance. Balance due on completion.
Save a card in the client portal for automatic payment.
```
