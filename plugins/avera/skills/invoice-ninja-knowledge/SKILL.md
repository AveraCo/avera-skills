---
name: invoice-ninja-knowledge
description: Answers Invoice Ninja v5 questions from bundled official documentation: invoicing, quotes, payments, recurring billing, reminders, client portal, self-hosting, API and webhooks. Use for "how do I ... in Invoice Ninja", "Invoice Ninja docs", "Invoice Ninja API" or Invoice Ninja setup questions.
metadata:
  license: Elastic-2.0 (bundled upstream docs)
---

# Invoice Ninja Knowledge

Bundled official Invoice Ninja v5 documentation. Use it before answering how Invoice Ninja behaves, how to configure it, how to self-host or troubleshoot it, or what the API and webhooks do. Avera Co runs a self-hosted Invoice Ninja.

This is documentation, not evidence of Avera's live account. The docs can't tell you which gateway, reminder, template or tax setting Avera actually uses.

## Find the answer

All paths are under `${CLAUDE_PLUGIN_ROOT}/skills/invoice-ninja-knowledge/references/`.

1. **Search the manifest** for likely pages and exact terminology. `manifest.md` has section, title, word count, local path and official URL per page.
   ```bash
   grep -i "reminder\|recurring" ${CLAUDE_PLUGIN_ROOT}/skills/invoice-ninja-knowledge/references/manifest.md
   ```
2. **Search the docs** for exact phrases if the manifest isn't enough.
   ```bash
   grep -ril "auto bill" ${CLAUDE_PLUGIN_ROOT}/skills/invoice-ninja-knowledge/references/docs
   ```
   Use `rg` if available, or the Grep/Glob tools with the same paths.
3. **Read the whole relevant page** plus any prerequisite page it links to. Don't answer from a search snippet.
4. **Answer** from the docs and cite the page title and official URL from the manifest.
5. **Name the bundled revision** (`9d676ad67cec`, fetched 2026-09-05) when version drift could matter.
6. If the docs don't settle it, say so.

## Reference layout

- `references/docs/9d676ad67cec/docs/` official Markdown/MDX: `user-guide/`, `hosted/`, `self-host/`, `advanced-topics/`, `developer-guide/`, `api-reference/`, `editor-guides/`, `legal/`
- `references/docs/9d676ad67cec/openapi.yaml` full API schema
- `references/manifest.json` per-file metadata (source URL, path, size, hash)
- `references/manifest.md` compact lookup table
- `references/UPSTREAM-LICENSE.txt`, `references/UPSTREAM-NOTICE.md` licence and source notice

Good starting pages:
- Settings overview: `user-guide/advanced-settings.mdx` (Invoice Design, Email Settings, Templates & Reminders, Group Settings)
- Custom designs and PDF variables: `advanced-topics/custom-fields.md`
- Twig templates: `advanced-topics/templates.md`
- Email: `advanced-topics/email-customization.md`

## Account-specific questions

For live facts (a client's balance, a real invoice, current settings), there's no connector. Guide the user to the right screen in their Invoice Ninja web UI, or read it through browser tools if available and the user is signed in. Never ask for their password or API token.

Sending invoices, charging payments, deleting records and changing account configuration are the user's decisions. A documented API endpoint doesn't mean you should call it.

For design, email template and invoice terms work, use the `invoice-ninja-designs` skill.

## Answering rules

- Use exact Invoice Ninja terms and status names.
- Cite official documentation URLs, not forums or third-party tutorials.
- Separate UI steps from API behaviour.
- Separate hosted from self-hosted instructions. Avera is self-hosted.
- For self-hosting commands or env vars, account for the deployed version and platform.
- For API field questions, check both the `api-reference` page and `openapi.yaml`. Report contradictions rather than picking one.
- Don't claim certainty when the docs are silent, inconsistent or older than the running app.

## Checklist

- [ ] Grounded in one or more bundled docs
- [ ] Each material claim has a title and official URL
- [ ] Docs not presented as live account state
- [ ] Hosted vs self-hosted and UI vs API kept apart
- [ ] Revision named where version matters
- [ ] Gaps or contradictions labelled
