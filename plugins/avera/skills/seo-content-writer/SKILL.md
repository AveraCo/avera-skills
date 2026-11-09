---
name: seo-content-writer
description: "Writes a complete SEO page or article from a brief or keyword through a fixed pipeline (draft, quality gate, unslop, technical SEO package). Use when asked to write a page for a keyword, draft content from a brief, write a service page, blog post, landing page or glossary entry for SEO."
metadata:
  version: 2.1.0
---

# SEO Content Writer

Write one finished SEO page through four steps, in order. One page per run.

In Claude Code, you can hand the pipeline to a subagent for long pages. Otherwise run it in the conversation.

## Inputs

- **Keyword:** target keyword.
- **Page type:** service page, blog post, glossary term, landing page.
- **Site and URL path:** for example averaco.com.au/services/web-design-torquay.
- **Word count:** from the brief. Default floor 800 for articles, 500 for glossary terms.
- **Brief:** from the `seo` or `content-brief-factory` skill, or key points: audience, intent, points to cover, competitor pages, internal pages to link to.

If there is no brief, run a short version of the `seo` skill first (DataForSEO SERP and People Also Ask for the keyword).

For Avera's own site, follow the `avera-brand` skill for voice and search the company brain for the current service list. For a client, search the company brain for the client's context and confirm their voice.

## Step 1: Draft

- Write the full page in markdown.
- Write as the business: a real local company, not a generic AI. For Avera, that is Avera Co in Torquay, serving the Surf Coast and Geelong.
- Use local references where they are true and natural.
- Write for the reader, not the search engine.
- Include 3 to 5 FAQs from People Also Ask data.
- Apply the `unslop-writing` rules while drafting.
- For Avera: minimal, short, to the point. Tie to **Get Found, Get Booked, Get Paid** where relevant. No em dashes. Never invent prices, stats or client results.

## Step 2: Quality gate

Run all ten checks. Fix any failure before moving on.

1. Word count meets the target.
2. Differentiated: does not rehash an existing page on the same site.
3. At least 3 internal links.
4. FAQ section with 3 to 5 questions.
5. Readability around grade 6 to 8.
6. Keyword in the title, H1, first paragraph and at least two H2s.
7. Meta title 50 to 60 characters, meta description 140 to 155 characters.
8. Alt text suggested for every image.
9. Zero AI slop patterns.
10. Schema types identified.

## Step 3: Unslop

Run the `stop-slop` skill over the draft. Remove anything left, including: "In today's...", "Whether you're...", "It's important to note...", "comprehensive guide", "look no further", "at the end of the day", "navigating", "landscape", "robust", "streamline", "leverage". Replace with plain, direct language. Remove every em dash.

## Step 4: Technical SEO package

Produce:

- JSON-LD schema. Choose from Article, Service, LocalBusiness, using the schema guide in the `seo` skill (`references/schema-guide.md`) for the subtype and template. Add FAQPage only if useful; it no longer earns a rich result. Never HowTo. Use only real business details (name, address, phone, URL) from the company brain or the user. Leave placeholders for anything unknown.
- Meta tags: title, description, og:title, og:description, og:image placeholder.
- Canonical URL.
- Internal link suggestions with anchor text, if not already in the copy.

## Output

Return three clearly separated sections:

1. **Article:** finished markdown, ready to publish.
2. **Quality report:** pass/fail for each of the ten checks and an overall score.
3. **Technical SEO package:** meta title, meta description, JSON-LD block, internal links, canonical URL.

Deliver as a Claude doc by default, or save to Google Drive / SharePoint if asked.

## After writing

- Add a task to the user's task list or tracker for whoever publishes it: `SEO: Publish [page title]`, with the article, schema, meta tags and target URL path.
- If the user keeps an SEO content tracker, add a row with status "ready to publish".
- If the page is worth keeping as a reference, offer to save a short note to the company brain.
