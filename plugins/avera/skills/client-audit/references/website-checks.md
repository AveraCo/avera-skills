# Website Checks

Score out of 100 across six areas. Each check is **Pass** (full points), **Partial** (half), **Fail** (0) or **Not checked** (removed from the total, then re-scale to 100).

Parts adapted from claude-seo by AgriciDaniel (MIT License). See THIRD_PARTY_NOTICES.md at the repo root.

Check the homepage, the contact page, and every core service page. For larger sites, sample up to 10 pages including at least two blog posts or guides.

## A. Technical basics (15 points)

| Check | Points | Pass when |
|-------|--------|-----------|
| HTTPS | 2 | Every page loads on https with no mixed-content warnings. |
| Mobile | 3 | Readable without zooming; tap targets usable; no sideways scroll. |
| Speed | 3 | Mobile Lighthouse performance 70+ (DataForSEO `on_page_lighthouse` or PageSpeed Insights). Partial at 50 to 69. Report LCP, INP and CLS where available. |
| Indexable | 3 | Key pages not blocked by robots.txt or noindex; XML sitemap present and listed in robots.txt; a `site:` search returns the main pages. |
| Titles and H1s | 2 | Every key page has a unique title and one H1. |
| Content in HTML | 2 | Main text is in the server-rendered HTML, not only loaded by JavaScript (fetch the raw HTML and look for the body copy). |

Note the platform (WordPress, Wix, Squarespace, Shopify, custom) and anything outdated that affects the fixes.

## B. Local on-page SEO (25 points)

| Check | Points | Pass when |
|-------|--------|-----------|
| Service + area in titles and H1s | 5 | Homepage and service pages name the service and the main suburb or region. |
| One page per core service | 6 | Each core service has its own page. Partial if services are lumped onto one page. |
| NAP visible | 4 | Business name, phone and (if shown on GBP) address in the footer or contact page, as text not an image. |
| Click-to-call | 3 | Phone is a `tel:` link and visible in the header on mobile. |
| Location pages | 4 | If there are suburb or location pages, each passes the swap test: swap the suburb name and it no longer makes sense, because it has local photos, jobs, testimonials or details. Fail if they are copy-paste doorway pages. Mark N/A if there are none. |
| Internal links | 3 | Service pages link to each other and to the contact page; every key page within three clicks of the homepage; descriptive anchor text. |

## C. Content quality and E-E-A-T (30 points)

Start with Google's who, how and why test from its helpful content guidance:
- **Who** made this? A real business and real people are visible.
- **How** was it made? First-hand experience shows: real jobs, real photos.
- **Why** does it exist? To help a customer decide, not to fill a page for search.

| Check | Points | Pass when |
|-------|--------|-----------|
| Experience | 6 | Real job photos, project examples or case studies. Fail if only stock images. |
| Expertise | 5 | Owner or team bio, licences, qualifications, years in trade. |
| Authority | 4 | Memberships (Master Builders, Master Plumbers, chamber of commerce), awards, press, or mentions on other sites. |
| Trust | 6 | ABN shown, real contact details, privacy policy, real testimonials or reviews with names, clear pricing or quote process. Trust matters most of the four. |
| Depth | 5 | Service pages answer what it is, who it is for, the process, the area served, and common questions. Fail for thin pages of a few lines. Word count is a guide, not a target. |
| Writing quality | 4 | Clear, specific, plain English at about grade 6 to 8. Partial or fail for generic AI-sounding copy (check against `unslop-writing`), spelling errors, or outdated content. |

Also note freshness: the newest blog post or update date, and any page with information that is clearly out of date (old prices, past events, old staff).

## D. Schema (10 points)

Use `seo/references/schema-guide.md`.

| Check | Points | Pass when |
|-------|--------|-----------|
| LocalBusiness | 5 | Present, correct subtype, NAP matches GBP, `areaServed` for service area businesses, `sameAs` to GBP and socials. |
| Valid | 3 | No errors in the Rich Results Test or validator; no placeholder text. |
| Page-level | 2 | Service pages have Service schema; blog posts have Article or BlogPosting. No HowTo. |

## E. AI search readiness (10 points)

Use `seo/references/geo-checks.md` for detail.

| Check | Points | Pass when |
|-------|--------|-----------|
| Crawler access | 3 | Googlebot, Bingbot, OAI-SearchBot, Claude-SearchBot and PerplexityBot all allowed. |
| Answer-first content | 4 | Service pages open with a direct, quotable answer; question-style headings; FAQs. |
| Entity clarity | 3 | Who, what and where are stated plainly on the homepage and About page, consistent with GBP. |

If DataForSEO LLM mention tools are available, note whether AI tools mention the business for its main service and area. Report it; do not score it.

## F. Conversion (10 points)

| Check | Points | Pass when |
|-------|--------|-----------|
| Clear CTA | 3 | One obvious next step (call, quote, book) above the fold on mobile. |
| Contact paths work | 3 | Form submits (do not submit real enquiries on a prospect's site; check it renders and has no errors), phone link works, booking link works if present. |
| Proof near the CTA | 2 | Reviews, star rating or guarantees near the call to action. |
| Analytics | 2 | GA4 or another analytics tag present (check the page source). Note Search Console verification if visible. |

## Output for this part

- Score out of 100, with the six area scores.
- A table of every check: area, check, result, evidence.
- The website's top three fixes.
