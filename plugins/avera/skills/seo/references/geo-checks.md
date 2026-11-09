# GEO (AI Search) Checks

Last checked: November 2026. Crawler names and Google guidance change. If a check here looks out of date, confirm against the primary source before putting it in front of a client.

Parts adapted from claude-seo by AgriciDaniel (MIT License). See THIRD_PARTY_NOTICES.md at the repo root.

## Ground rule

Google's own guidance ("Optimizing for generative AI features", Google Search Central) says optimising for AI search is still SEO. AI Overviews and AI Mode come from the same index and quality systems as normal results. Frame every GEO finding as SEO basics applied to AI answers, not a separate discipline. When a blog post or tool vendor disagrees with Google's docs, go with Google and say so.

Do not promise AI citations. Scores here are Avera's own heuristics, not Google signals. Say that in any client report.

## Scoring (out of 100)

| Area | Weight | What earns the points |
|------|--------|----------------------|
| Citability | 25 | Direct answer in the first 40 to 60 words of each key section. Self-contained passages that make sense when quoted alone. Specific facts (prices only if real, service areas, years in business, licences). Definitions in "X is..." form. |
| Structure | 20 | Clean H1 > H2 > H3. Question-style headings that match how people search. Short paragraphs (2 to 4 sentences). Lists for steps, tables for comparisons. FAQ section with real questions. |
| Authority and brand | 20 | Named business and real people (owner bio, licences, memberships). Visible published and updated dates. Sources cited for any stats. Mentions of the business on other sites: local news, directories, Reddit, YouTube, Facebook groups. |
| Technical access | 20 | Key content in the server-rendered HTML (not loaded only by JavaScript). AI search crawlers allowed in robots.txt (see below). Page indexable. |
| Freshness and media | 15 | Updated in the last 6 months for anything time-sensitive. Real photos of the work and team. Video where it helps. |

Give a qualitative read for each AI platform unless you measured it. Only score a platform when you have data, for example the DataForSEO `ai_optimization_chat_gpt_scraper` or LLM mentions tools.

## AI crawlers in robots.txt

Check each crawler separately and report each one separately. Search crawlers decide whether a page can be cited. Training crawlers only decide whether content is used to train models. Never merge the two in a finding.

| Crawler | Owner | Controls |
|---------|-------|----------|
| Googlebot | Google | Google Search, AI Overviews and AI Mode |
| Google-Extended | Google | Gemini and Vertex training and grounding. Does NOT affect Google Search, AI Overviews or AI Mode |
| OAI-SearchBot | OpenAI | ChatGPT search citations |
| GPTBot | OpenAI | OpenAI model training only |
| ChatGPT-User | OpenAI | Fetches when a user asks ChatGPT to open a page |
| Claude-SearchBot | Anthropic | Claude search citations |
| ClaudeBot | Anthropic | Anthropic model training only |
| Claude-User | Anthropic | Fetches when a user asks Claude to open a page |
| PerplexityBot | Perplexity | Perplexity search citations |
| Bingbot | Microsoft | Bing, Copilot, and much of ChatGPT's web results |
| Applebot | Apple | Siri, Spotlight, Safari suggestions |
| Applebot-Extended | Apple | Apple Intelligence training opt-out only |
| CCBot | Common Crawl | Public training datasets |

Recommendation for local service businesses: allow Googlebot, Bingbot, OAI-SearchBot, Claude-SearchBot, PerplexityBot and Applebot. Blocking training crawlers (GPTBot, ClaudeBot, Google-Extended, CCBot, Applebot-Extended) is a business preference and does not hurt search visibility.

Common mistakes to flag:
- Blocking GPTBot and claiming the site is hidden from ChatGPT search. Only OAI-SearchBot controls that.
- Blocking Google-Extended and claiming it hides the site from AI Overviews. It does not.
- A security plugin or Cloudflare bot setting blocking AI search crawlers that robots.txt allows. Check the site's bot protection settings if pages are missing from AI answers.

## llms.txt

Report whether `/llms.txt` exists, but give it no weight. Google says llms.txt and similar files do not help or hurt Google Search or AI features. No major AI provider has confirmed using it. Never sell it to a client as a ranking or citation lever.

## Controlling AI appearance

There is no AI-only opt-out file. Search Console has a "Search generative AI" setting that controls eligibility for AI Overviews and AI Mode; it is not a ranking signal. Page-level controls are the normal ones: `nosnippet`, `data-nosnippet`, `max-snippet`, `noindex`.

## Platform notes

- **Google AI Overviews:** mostly cites pages that already rank. Classic SEO first.
- **Google AI Mode:** draws from a wider pool. Freshness and clear entity information (who the business is, where, what it does) matter more.
- **ChatGPT and Copilot:** lean heavily on Bing. For local businesses, a claimed and complete Bing Places listing matters.
- **Perplexity:** cites forums and community content often. Genuine mentions in local Facebook groups, Reddit and review sites help.

## Local business quick wins

1. One page per core service, each opening with a plain answer: what it is, who it is for, where.
2. Suburb and region names in body copy where true (for example Torquay, Surf Coast, Geelong for Avera).
3. LocalBusiness schema (correct subtype) with `areaServed` and `sameAs` links to GBP, Facebook and Instagram. See `schema-guide.md`.
4. Owner bio with real credentials, licences and memberships.
5. Visible "last updated" dates on guides.
6. Claim Bing Places and Apple Business Connect, with details matching GBP exactly.
7. Allow the AI search crawlers listed above.

## Output

For a GEO check, give:
1. GEO readiness score out of 100 with the five-area breakdown.
2. Crawler access table, one row per crawler checked.
3. llms.txt status (noted, no weight).
4. Where the business is mentioned off-site.
5. Two or three passages rewritten to be more citable.
6. Top five changes, in priority order.
