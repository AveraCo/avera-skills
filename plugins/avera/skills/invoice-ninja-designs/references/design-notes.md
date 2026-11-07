# Invoice Ninja design notes

Reference for Avera Co design and template work. Official docs live in the `invoice-ninja-knowledge` skill under `references/docs/<revision>/docs/`; search there for anything not covered here.

## Custom design structure

A classic custom design has four HTML partials, edited under Settings > Invoice Design > Custom Designs:

| Partial | Purpose |
|---|---|
| `includes` | CSS (`<style>`) and anything loaded once |
| `header` | Semantic header content |
| `body` | Main layout: company and client blocks, entity details, line item tables, totals |
| `footer` | Semantic footer content |

The design record is `{"name": "...", "design": {"includes": "...", "header": "...", "body": "...", "footer": "..."}}`. The editor also has Settings and Variables tabs.

Variables use `$` placeholders, e.g. `$invoice.number`, `$client.name`, `$entity_footer`, `$view_link`. The Variables tab and `advanced-topics/custom-fields.md` list them.

Twig templates (`advanced-topics/templates.md`) use `<ninja>` blocks with loops over data such as `invoices`, `payments`, `tasks`. Only allow-listed tags, filters and functions work.

## Default Template Settings (Invoice Ninja defaults)

| Setting | Default |
|---|---|
| Page size | A4 |
| Font size | 7 |
| Primary / secondary font | Roboto |
| Primary colour | `#0c45a3` |
| Secondary colour | `#7081e0` |
| Empty columns | Show |

These are product defaults, not Avera's brand. Use Avera's tokens from the `avera-brand` skill (Primary `#01452C` Avera Green, Onyx `#0F0F0F` text, Poppins / Oxygen).

## Designs that can be set as defaults

Invoice, quote, credit, purchase order, statement, delivery note, payment receipt and payment refund designs. A design must be active (published) before it can be a default.

Entities a design can be previewed against: invoice, quote, credit, purchase order.

## Recurring invoice rendering caveat (observed on v5.13.40)

- Live preview treats a recurring invoice as `invoices`. A saved recurring invoice's real PDF supplies `recurring_invoices`, which the Twig transformer was seen to drop.
- So a Twig design that looks right in live preview can render wrongly on a recurring invoice's View PDF.
- Swapping `invoices|first` for `recurring_invoices|first` is not a confirmed fix.
- Verify on a real recurring View PDF and re-check a normal invoice for regressions. Treat access, design fix and customer PDF check as separate steps.
- Keep the agreed layout: stacked descriptions and per-unit GST.

## Email templates

Stored settings pair `email_subject_<type>` with `email_template_<type>` (e.g. `email_subject_invoice`, `email_template_reminder1`). Templates: invoice, quote, credit, payment, partial payment, failed payment, statement, purchase order, custom 1/2/3, invoice reminders 1/2/3 and endless, quote reminder 1. Quote reminder keys are `email_quote_subject_reminder1` and `email_quote_template_reminder1`. Quote has only reminder 1.

Invoice Ninja's default invoice email:

- Subject: `New invoice $number from $company.name`
- Body: `<p>To view your invoice for $amount, click the link below.</p><div class="center">$view_link</div>`

Limits observed: subject up to 1,000 characters, body up to 200,000. Empty text clears stored copy and may trigger the default localised fallback.

## Reminder settings

Per reminder (1, 2, 3):
- **Days**: number of days offset
- **Schedule**: after invoice date, before due date, or after due date
- **Send Email** toggle
- **Late fee** amount or percent

Endless reminder: on/off and frequency. Company-wide context: send reminders on/off, reminder send time, timezone.

These are company defaults. Client and group settings can override them, and a stored reminder doesn't guarantee one is sent.

## Concurrency

Invoice Ninja doesn't lock records while you edit. If someone else (or a scheduled job) changes the same design, template or recurring invoice, the last save wins. Re-open and check after saving.
