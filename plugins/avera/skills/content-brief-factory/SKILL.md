---
name: content-brief-factory
description: "Produces detailed, differentiated SEO content briefs, one keyword or a batch of up to 50, using live SERP data, competing page analysis and real customer language. Use when asked to create content briefs, brief me on a keyword, batch briefs for a content calendar, or \"what should we write about [topic]\"."
metadata:
  version: 2.1.0
---

# Content Brief Factory

Write briefs that tell a writer what to create and why it will rank: what is ranking now, why it wins, the gap it misses, the customer language that proves the gap matters, and the structure that beats it. Keyword-density checklists are not a brief.

Works for averaco.com.au and for client sites. Confirm which site at intake.

## Tools

- **DataForSEO connector:** SERP results, SERP features, People Also Ask, search volume, keyword difficulty, ranked keywords and relevant pages for a domain. Use it whenever it is available. Set location to Australia (or the client's market) and language to English.
- **Web search and fetch:** read competing pages, find Reddit threads, forums and reviews for customer language. Also the fallback when DataForSEO is unavailable; say in the brief that volume and difficulty are estimates.
- **Google Search Console:** only if the user supplies an export.
- **Company brain:** search it for brand voice, services, existing content and client context.

## Phase 0: Intake

Ask for what is missing, in one message:

1. **Keywords:** 1 to 50. Pasted list, CSV, or output from the `seo` skill.
2. **Site URL:** to check existing coverage.
3. **Reader:** who reads this (role, pain, goal). For Avera, usually service business owners who want to get found online, get booked and get paid, around Torquay, the Surf Coast and Geelong.
4. **Voice:** for Avera, follow the `avera-brand` skill. For a client, ask or check their site.
5. **Content type:** blog post, service page, landing page, guide, glossary entry.
6. **Depth:** Standard (outline, angle, competitors) or Deep (adds customer quotes, SERP feature targets, internal links).

## Phase 1: Existing coverage

- Fetch the site's `sitemap.xml` (or crawl the main navigation) to list existing pages.
- With DataForSEO, pull the domain's ranked keywords and relevant pages.

For each target keyword decide:

- An existing page already targets it: write an **update brief**, not a new page.
- Related pages exist: list them as internal link candidates.
- Nothing covers it: confirm the gap is worth a page.

## Phase 2: Per-keyword analysis

### 2A: SERP

With DataForSEO, capture per keyword:

- Top 10 ranking URLs.
- Real competitors: drop results that are not a business like ours (Wikipedia, Reddit, YouTube, Facebook, Pinterest, government sites, job boards, SEO tool pages, news aggregators and directories such as Yellow Pages, hipages or Oneflare). Note them as SERP context, but do not copy their structure. If fewer than three real competitors remain, widen to partial-match keywords and say the field is thin.
- SERP features present: featured snippet, People Also Ask, local pack, video, images, AI overview.
- Featured snippet holder and its format.
- Top 5 People Also Ask questions.
- Related searches.
- Search volume and keyword difficulty.

Without DataForSEO, use web search, note the top results, and infer obvious features. Label volume and difficulty as unknown or estimated.

### 2B: Competing pages

Fetch the top 3 to 5 real competitor pages. For each note:

- Word count.
- Structure: H1, H2 outline, flow.
- Type: how-to, listicle, comparison, guide, definition, service page.
- Unique elements: original data, photos, tools, local proof.
- Freshness: last updated.
- Depth: thin overview or full resource.
- Missing topics: what they skipped.
- Score out of 40: Depth, Formatting, SEO (title, H1, headings, schema) and UX (speed, layout, clear CTA), each out of 10. The scores show where the bar sits and which page to beat first.

Group what you find into three gap types:
- **Topic gaps:** subtopics the competitors skip entirely.
- **Depth gaps:** covered, but thinly.
- **Quality gaps:** outdated, generic, no real photos or local proof, poor formatting.

### 2C: Customer language

Use web search to find Reddit threads, forums, Google reviews and Q&A pages on the topic. Extract:

- Real questions people ask (become sections).
- Pain language (becomes the intro hook).
- Misconceptions (a myth-busting section).
- Specific use cases (concrete examples).
- Short quotes (proof points). Keep the source URL for each.

Quote only what you actually read. Never invent a quote.

## Phase 3: Write the brief

Rules for every brief:

- **Site relevance:** every heading, keyword and FAQ must be something this business can credibly deliver. Do not copy a competitor's section about a service the site does not offer. Check the sitemap and the company brain.
- **Hub coverage:** for a hub or "our services" page, include every relevant service or child page that exists on the site, each with an internal link. Do not invent services that do not exist.
- **Update briefs:** for an existing page, mark each section **Keep**, **Strengthen** or **Add**. Do not recommend a full rewrite when targeted fixes will win.
- **Per-section guidance:** each H2 gets a word count, a format (paragraph, list, table, steps), which keyword or variation belongs in the heading, and an "FS target" marker where a featured snippet is up for grabs.
- **Keyword placement:** primary keyword in the title (near the front), H1, URL slug, meta description and first 100 words. It does not need to be in every heading. No density targets.
- **Meta lengths:** title 50 to 60 characters, meta description 140 to 155 characters (Google trims longer ones).
- **Information gain:** name the specific new value the page adds that no ranking page has: real job photos, local proof, owner experience, original data. "More detail" or "better formatting" does not count.
- Never mention frameworks or tool names in the brief itself. Write for a business owner or writer.

Use the template in `references/brief-template.md`. Every brief needs a differentiation angle backed by evidence, a full outline with H2s, title options, a meta description, an internal linking plan and a competitive checklist.

For Avera's own site, tie the angle to a pillar (**Get Found, Get Booked, Get Paid**) where it fits, and use local proof where it is real.

## Phase 4: Batch output

For 10 or more keywords, open with a summary and priority table, then the individual briefs. Template in `references/brief-template.md`.

Deliver as a Claude doc by default. If the user wants it in Google Drive or SharePoint, save it there. For batches, also offer a CSV summary (keyword, volume, difficulty, type, angle, priority).

## Quality bar

- Every claim about the SERP comes from data you pulled or pages you read.
- Every brief has one clear angle that the current top pages miss.
- Word count targets come from the competing pages, not a default.
- Apply the `unslop-writing` rules to the brief itself. No em dashes.
- Do not invent prices, stats or client results for Avera or the client. Mark them as "needs source".
