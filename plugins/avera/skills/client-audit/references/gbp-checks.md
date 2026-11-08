# Google Business Profile Checks

Score out of 100 across four areas. Last checked: November 2026. GBP features change often; if a field below no longer exists, mark it N/A and leave it out of the total.

Parts adapted from claude-seo by AgriciDaniel (MIT License). See THIRD_PARTY_NOTICES.md at the repo root.

## Where the data comes from

- **Public listing:** open the business in Google Maps (Claude's browser if available) and read the profile, photos, posts, reviews and owner replies.
- **DataForSEO:** `business_data_business_listings_search` returns category, extra categories, rating, review count, hours, photo count, attributes and whether the listing is claimed, for the business and its competitors. `serp_organic_live_advanced` with an Australian location returns the local pack.
- **GBP Performance** (calls, website clicks, direction requests, searches): only if the client exports it or Avera manages the profile. Never ask for the owner's password.

## A. Profile completeness (40 points)

Each field: **2** = present and done well, **1** = present, **0** = missing. Add up, then scale this area to 40.

| Field | Done well when |
|-------|---------------|
| Claimed and verified | Listing is claimed (owner can manage it). |
| Primary category | The most specific category for the main service (for example "Plumber", not "Contractor"). The wrong primary category is the most common serious mistake. |
| Additional categories | 3 to 5 that match real services. None that the business does not offer. |
| Business name | Real-world name exactly as on signage and the website. No added keywords or suburbs (against Google's guidelines; a suspension risk). |
| Address or service area | Shopfronts: full address matching the website. Service area businesses: address hidden, service areas set to the real suburbs and regions (up to 20). |
| Phone | Local or mobile number matching the website. |
| Website link | Correct URL, ideally with UTM tags so GBP traffic shows in analytics. |
| Hours | Complete, plus public holiday hours. |
| Description | 250 to 750 characters; says what they do, for whom, and where, in plain language. No links or promo codes. |
| Services | Every core service listed, with short descriptions. |
| Products | Used for key services or packages where it makes sense. Mark N/A for businesses where it does not. |
| Photos | 10 or more real photos: logo, cover, team, work, vehicles or premises. |
| Photo recency | New photo in the last 30 days. |
| Attributes | Relevant attributes set (for example online quotes, onsite services, accessibility, payment options). |
| Booking or quote link | Set if the business takes bookings or quote requests online. |
| Social links | Facebook, Instagram and others linked where GBP allows. |

For trades and other service area businesses, count service areas, hours and photos double; customers rely on these most.

## B. Reviews (30 points)

| Check | Points | Pass when |
|-------|--------|-----------|
| Rating | 6 | 4.5 or higher. Partial at 4.0 to 4.4. |
| Volume vs competitors | 6 | Review count at or above the median of the local competitors. Partial within half of it. |
| Recency | 8 | At least one review in the last 30 days and steady new reviews over the last 90 days. Gaps of months are a red flag. |
| Owner replies | 6 | Replies to 80% or more of the last 20 reviews, including negative ones. Partial at 40 to 79%. |
| Reply quality | 4 | Replies are personal, specific, calm, and never reveal private customer details. |

Also look for:
- **Review gating or incentives:** asking only happy customers, or offering a discount for a review without disclosure. Flag under Australian Consumer Law and ACCC guidance, and Google's fake engagement policy.
- **Suspicious patterns:** bursts of five-star reviews from profiles with no history.
- **Themes:** what customers praise and complain about most. These feed the website copy and the sales pitch.
- Reviews needing a reply: hand to the `google-reviews` skill.

Google's public Q&A has been wound back; if it no longer shows on the listing, skip it and check that the website answers common questions instead.

## C. Activity (15 points)

| Check | Points | Pass when |
|-------|--------|-----------|
| Posts | 8 | At least one post per week over the last 30 days. Partial for at least one in the last 30 days. Avera's own target is three per week; see `monthly-content-calendar`. |
| Post quality | 4 | Real photos, a clear offer or update, and a CTA button. Not just reposted stock images. |
| Owner presence | 3 | Updates recent (new photos, hours changes), and any customer-uploaded photos that misrepresent the business flagged for removal. |

Posts do little for ranking directly, but they show customers the business is active and can surface in the listing. Fixes go to the `gmb-post` skill.

## D. Local visibility (15 points)

Pick three core searches in the form "service + suburb" (for example "plumber torquay") and check the local pack with DataForSEO, using the business's main suburb as the location.

| Check | Points | Pass when |
|-------|--------|-----------|
| Local pack presence | 10 | In the top three for at least two of the three searches. Partial for one, or for positions 4 to 10 in the full Maps results. |
| Other listings | 5 | Bing Places and Apple Business Connect claimed and matching GBP. ChatGPT and Copilot lean on Bing for local results, so Bing Places matters. |

Note the limits: one search location is a snapshot. Proximity is the biggest local ranking factor, so results differ across the service area. Say so in the report and suggest a geo-grid check (a paid tool) if local rankings are central to the engagement.

## Australian directories

Check that the business's details match on the directories that matter for its trade. Common ones: Yellow Pages, True Local, Hotfrog, StartLocal, Word of Mouth, and for trades hipages, Oneflare and ServiceSeeking. Report mismatches; do not score each directory.

## Output for this part

- Score out of 100, with the four area scores.
- Completeness table: field, status, fix.
- Review snapshot: rating, count, reviews in the last 90 days, reply rate, top praise and complaint themes, compared with competitors.
- Local pack results for the three searches.
- GBP's top three fixes.
