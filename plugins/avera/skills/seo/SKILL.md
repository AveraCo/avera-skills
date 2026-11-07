---
name: seo
description: "Runs SEO analysis and writes SEO content briefs for Avera Co or client sites using DataForSEO data, with GEO (AI search) checks. Use when asked for keyword research, an SEO brief, ranking analysis, page optimisation, traffic insights, local SEO, or \"why aren't we ranking\"."
metadata:
  version: 2.0.0
---

# SEO

Use this skill for SEO tasks on averaco.com.au or a client site. Ground every recommendation in real data before writing anything.

## Step 1: Pull real data

Use the DataForSEO connector (location Australia, language English, or the client's market):

- **Ranked keywords** for the domain: what it ranks for now, positions, volumes.
- **Domain rank overview**: overall visibility and traffic estimate.
- **Relevant pages**: which URLs carry the traffic.
- **Keyword overview / ideas / suggestions** for the target topics.
- **SERP results** for priority keywords: who ranks, which features appear (local pack, People Also Ask, AI overview).
- **Competitors domain** and **domain intersection** to find keywords competitors rank for and the site does not.
- **Backlinks summary** when authority is part of the question.

If the user supplies a Google Search Console export, use it for real clicks, impressions, CTR and average position. It beats estimates.

Use the data to:

- Find CTR problems: high impressions, low clicks (needs GSC data).
- Find striking-distance keywords: positions 8 to 20 with real volume.
- Decide which pages to optimise and which topics need a new page.
- Skip keywords the site already ranks well for.

If DataForSEO is not available and no GSC export is supplied, say so. Continue with a public-SERP-only brief (web search) only if the user agrees, and label volumes as estimates.

## Step 2: Write the brief

For each keyword or page, write a full brief using the prompt in `references/seo-brief-prompt.md`. It covers SERP analysis, intent, structure, keyword use, differentiation, on-page checklist, content requirements and success measures. For a batch of keywords, use the `content-brief-factory` skill instead.

Apply the GEO checklist below to every brief.

## Step 3: Hand off

Deliver each brief as a Claude doc (or in Google Drive / SharePoint if the user asks). Then add one task per brief to the task list or tracker the user uses:

- Title: `SEO: [keyword] ([update existing page | create new page])`
- Description includes: target keyword and intent, recommended H1, three meta title options, three meta description options, URL slug, full H2/H3 outline with key points, related terms to include, internal and external links, word count target, schema needed, and what makes it better than the current top 10.

When the user wants the page written, hand the brief to the `seo-content-writer` skill.

## GEO: Generative Engine Optimisation

AI search (ChatGPT, Perplexity, Claude, Google AI overviews) now answers many queries before anyone clicks. Treat GEO as a parallel priority to classic SEO. The DataForSEO connector includes AI optimisation tools (LLM mentions, ChatGPT results) that show whether a brand is cited.

| Signal | Action |
|--------|--------|
| Quotable content | Short, factual, citable sentences. AI pulls these verbatim. |
| Earned mentions | Get the business mentioned on other sites. AI trusts cited sources. |
| Schema | LocalBusiness, Service, FAQPage, HowTo. |
| Direct answers | State facts plainly. Use only verified facts; never invent prices or claims. |
| Clear structure | Headings and short sections an AI can summarise in two sentences. |

GEO checklist (add to every brief):

- [ ] At least three directly quotable, factual sentences.
- [ ] LocalBusiness schema on the site.
- [ ] Common questions answered in the first 100 words.
- [ ] Other sites mention or link to the business.
- [ ] An AI could summarise the page accurately in two sentences.

Write for people, structure for AI.

## Context: Avera Co

- Domain: averaco.com.au (rebranded from Tech on Demand on 1 September 2026; the old domain was techondemand.com.au, useful when comparing historical data).
- Location: Torquay / Surf Coast and Geelong, Victoria.
- Pillars: **Get Found, Get Booked, Get Paid** ("from found to paid").
- Focus: Avera is a marketing agency for local service businesses: get found, get booked and get paid (Get Found covers websites, Google Business Profile and socials; local SEO sits here too). Search the company brain for the current service list before writing; Tech on Demand's list (IT support, computer repair, managed services) may only partly carry over, so confirm against the `avera-brand` skill.
- Audience: service business owners and local businesses. Avera does not target residential customers.
- Priority keywords: local service + location modifiers, for example "web design torquay" or "google business profile help geelong". Drop Tech on Demand-era residential keywords such as "computer repair torquay".
- Voice for any copy in briefs: minimal, short, to the point, no em dashes. Apply the `unslop-writing` skill.

For client sites, search the company brain for the client's context and confirm their domain, location and services before pulling data.
