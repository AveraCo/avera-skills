---
name: avera-company-brain
description: "Makes the Avera company brain (Company brain connector) the default place to save and look up work knowledge. Use whenever work facts come up worth keeping or needed: clients, decisions, pricing, processes, meeting notes, posts, \"remember this\", \"note that\", \"what did we decide\", \"what do we charge\"."
---

# Avera company brain

The company brain (the **Company brain** connector, gbrain) is Avera Co's shared memory. Everything Brayden and Gemma need to find again about the business lives there, not in one person's Claude memory.

## What goes where

| Company brain (shared) | Claude's own memory (personal) |
|---|---|
| Clients, contacts and jobs | The user's personal preferences for how Claude works |
| Decisions, prices, packages, policies | Personal life details |
| Processes, how-tos, SOPs | |
| Meeting notes and summaries | |
| Social posts, campaigns, content | |

If a fact is about Avera or its clients, it goes in the brain.

## Look up first

Before answering a question about Avera's clients, prices, decisions or past work, search the brain (`search` for names and exact terms, `query` for broader questions) and read the page (`get_page`). Say so when the brain has nothing; don't guess.

## Save without duplicating

1. Search for an existing page on the subject first.
2. If one exists, update it with `put_page` on the same slug, keeping its frontmatter and adding the new fact in the right section with a date. Never create a second page for the same client, person or topic.
3. Only create a new page when nothing fits. Use readable slugs that match what's already there, e.g. `clients/<client-name>`, `people/<name>`, `marketing/<topic>`, `notes/<topic>`, `meetings/<yyyy-mm-dd>-<topic>`.
4. Frontmatter: `title`, `type` (note, client, person, meeting), `tags` (lowercase, hyphenated; reuse existing tags such as `social-media-posts`), and `source` (where the fact came from and the date).
5. Write facts plainly, one per line, with a date and who said or decided it. Mark proposals and unconfirmed figures as such.

The brain keeps one previous version of each page and skips saves that change nothing, so editing a page in place is cheap and safe. Avoid re-saving a page just to touch it.

## Keep it lean

The brain runs on a 500 MB free database. Notes and decisions are tiny; long raw transcripts are what fill it.

- Meeting notes: save a concise summary with decisions, actions and owners. Include the raw transcript only when the user asks for it.
- Don't paste whole documents that already live in Drive or SharePoint; summarise and link instead.

## Never store

Passwords, API keys, tokens, card or bank numbers, ID numbers, or anything a user marks confidential. Put a pointer instead ("credentials are in the password manager").

## After saving

Tell the user in one line what was saved and the slug, e.g. "Saved to the brain: `clients/bayside-demolition` (Stage 1 price and terms)."
