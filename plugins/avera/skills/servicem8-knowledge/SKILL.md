---
name: servicem8-knowledge
description: Answers ServiceM8 questions from bundled official support and developer docs: jobs, scheduling, bookings, quotes, invoicing, payments, forms, inbox, staff, clients, API and webhooks. Use for "how do I ... in ServiceM8", "ServiceM8 help", "ServiceM8 API" or ServiceM8 setup questions.
---

# ServiceM8 Knowledge

Bundled official ServiceM8 Help Center and Developer documentation. Use it first for any ServiceM8 how-to, setup, workflow, troubleshooting, API or integration question.

This is documentation, not evidence of how Avera Co's ServiceM8 account is configured.

## Find the answer

All paths are under `${CLAUDE_PLUGIN_ROOT}/skills/servicem8-knowledge/references/`.

1. **Search the manifest** for likely pages. `manifest.md` lists section, title, word count, local path and source URL.
   ```bash
   grep -i "booking\|schedule" ${CLAUDE_PLUGIN_ROOT}/skills/servicem8-knowledge/references/manifest.md
   ```
2. **Search the docs** for exact phrases.
   ```bash
   grep -ril "job status" ${CLAUDE_PLUGIN_ROOT}/skills/servicem8-knowledge/references/support
   ```
   Use `rg` if available, or the Grep/Glob tools with the same paths.
3. **Read the relevant page in full**, not just the matching line.
4. **Answer** from the docs with the page title and source URL from the manifest.
5. **Mention the fetch date** (2026-06-08) when freshness matters.

## Reference layout

- `references/support/2026-06-08/` ServiceM8 Help Center pages (from `support.servicem8.com/llms.txt`)
- `references/developer/2026-06-08/` Developer docs and API reference (from `developer.servicem8.com/llms.txt`)
- `references/manifest.json` per-page source URL, fetch date, title, path, word and byte counts, hash
- `references/manifest.md` compact lookup table

## Account-specific questions

For live facts (current jobs, a client record, staff, schedules, invoices), there's no connector. Either guide the user to the right screen in the ServiceM8 web app step by step, or operate the web app through browser tools if they're available and the user is signed in. Never ask for their password or API keys.

Don't create, edit, send or delete anything in ServiceM8 without the user's explicit go-ahead.

Access is per ServiceM8 account. Don't assume one login covers another business's account.

## Answering rules

- Use exact ServiceM8 terms from the docs.
- Separate Help Center (how to use the app) from Developer (API) guidance.
- Say when an answer comes from the bundled docs and give the fetch date if it could be stale.
- Cite only official ServiceM8 sources, not third-party blogs, forums or vendor pages.
- If the docs don't cover it, say so.
