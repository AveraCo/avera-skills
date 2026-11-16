---
name: invoice-ninja-knowledge
description: "Answers Invoice Ninja v5 questions from the official online documentation (invoicing, quotes, payments, recurring billing, reminders, client portal, self-hosting, API and webhooks). Use for \"how do I ... in Invoice Ninja\", \"Invoice Ninja docs\" or Invoice Ninja setup questions."
---

# Invoice Ninja Knowledge

Answer Invoice Ninja v5 questions from the official documentation online. Avera Co runs a self-hosted Invoice Ninja.

The docs describe how Invoice Ninja works. They are not evidence of how Avera's account is configured (gateways, reminders, templates or tax settings).

## Find the answer

1. Search the official docs site: https://invoiceninja.github.io (user guide, self-host, advanced topics, developer guide and API reference). Use web search restricted to `invoiceninja.github.io`, then fetch the page.
2. For the API, use the API reference section of the same site.
3. Read the whole relevant page and any prerequisite page it links to. Don't answer from a search snippet.
4. Answer with the page title and URL.
5. If the docs don't settle it, say so. Don't guess.

Useful sections: Advanced Settings (Invoice Design, Email Settings, Templates & Reminders, Group Settings), Custom Fields, Templates (Twig), Email Customization, Self-host.

## Account-specific questions

For live data (prices, a client's balance, a real invoice or quote), use the Avera Billing connector through the `avera-business-systems` skill. For account settings it doesn't expose, guide the user to the right screen in their Invoice Ninja web UI, or read it through browser tools if available and the user is signed in. Never ask for their password or API token.

Sending invoices, charging payments, deleting records and changing account configuration are the user's decisions. A documented API endpoint doesn't mean you should call it.

For design, email template and invoice terms work, use the `invoice-ninja-designs` skill.

## Answering rules

- Use exact Invoice Ninja terms and status names.
- Cite official documentation URLs, not forums or third-party tutorials.
- Separate UI steps from API behaviour.
- Separate hosted from self-hosted instructions. Avera is self-hosted.
