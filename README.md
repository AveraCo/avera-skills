# Avera Co skills

Avera Co's house skills for Claude, packaged as one plugin (`avera`) inside a plugin marketplace.

## Install

**Whole team (Team/Enterprise plan):** an org owner adds this repo as the organisation's plugin marketplace, then sets the `avera` plugin to install by default (or required).

**Individually:** in Claude, add a plugin marketplace from GitHub and enter `AveraCo/avera-skills`, then install `avera`. In Claude Code: `/plugin marketplace add AveraCo/avera-skills` then `/plugin install avera@avera-skills`.

## What's in it

| Group | Skills |
|---|---|
| Brand & meta | avera-brand (palette, type, logo, voice; tokens in references/), avera-company-brain (default shared memory: what to save, how, and what never to store), avera-skill-authoring (capturing workflows as personal skills and promoting proven ones into this repo) |
| Content & marketing | monthly-content-calendar, facebook-post-creation, gmb-post, content-brief-factory, content-research, content-asset-creator, client-audit (website, GBP and social audit with scored report), seo, seo-content-writer, google-reviews, video-insights (video link to tips), stop-slop, unslop-writing |
| Business ops | avera-business-systems (prices, billing, domains and devices via the Avera MCP connectors, read and write), design-proposal, lead-intake, sop-pdf-generator, invoice-ninja-designs, invoice-ninja-knowledge (official docs online), servicem8-knowledge (official docs online) |
| Review & quality | output-review, proof-of-work-verifier, task-review, userinterface-wiki, people-lookup, people-updates |

Skills that need company context use the **Company brain** connector; others use Google Drive, Microsoft 365 and DataForSEO when connected. The Avera Billing, Domains and RMM connectors (repo AveraCo/avera-mcp) can make changes, always after confirmation; invoices and quotes stay drafts. Nothing posts to Facebook, Google Business Profile, Invoice Ninja or ServiceM8 by itself: skills draft, and a person publishes or Claude drives the web UI through a browser.

## Updating

Edit a skill, bump `version` in `plugins/avera/.claude-plugin/plugin.json`, and push. Some SEO and audit checks are adapted from claude-seo (MIT); see THIRD_PARTY_NOTICES.md. Origin: adapted on 2026-11-07 from `Avera-Co/averaco-agent-platform` `skills/global/` (commit 5d8bc38) when the Hermes agents were retired.

## Rules for skills in this repo

- Avera Co branding only (see `avera-brand`). Tech on Demand colours, fonts and residential positioning are retired.
- No credentials, tokens, account IDs or client personal data in skill files.
