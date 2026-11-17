---
name: lead-finder
description: "Finds new cold-outreach leads from a suburb and a service (e.g. \"plumbers Torquay\"): pulls local businesses with a weak Google presence, finds a published email and the owner's name, and loads them into the GHL Outreach pipeline ready for the search-check email. Use for \"find leads\", \"find me 20 landscapers in Ocean Grove\", \"more leads\" or \"fill the pipeline\"."
---

# Lead finder

Input is two things: **suburb + service** ("concreters Armstrong Creek", "electricians Bacchus Marsh"). Output is a batch of researched leads in the GoHighLevel **Outreach** pipeline, each with a published email, its source, the owner's name where findable, and the hook for the search-check email.

Everything runs on connectors that already exist: DataForSEO, GoHighLevel and the company brain. **It doesn't need anyone's laptop:** DataForSEO fetches websites and Google results server-side, so a run works from a phone or a scheduled task. The built-in browser is an optional extra (Google's local results view, Facebook pages) when it happens to be available; never wait on it.

## Before you start

Read these company brain pages (`get_page`) once per session. They are the source of truth and this skill doesn't repeat them:
- `processes/outreach-lead-research`: scoring stages, financial tiers, priority A/B/C, business categories and pitch order, GHL field rules, Facebook read-only rules.
- `processes/search-check-outreach`: the email template, variants A to E and the Spam Act rules.

If the user gives only a suburb or only a service, ask for the other. Default batch size is 15 leads per run; the user can ask for more.

Expect roughly a third to a half of small trades to have no published email. They still go into GHL as **call only** leads, so a run is never wasted. A narrow suburb with few businesses (e.g. "plumbers Torquay" gives about 10 candidates) finishes early: offer the next suburb along rather than widening the radius.

## 1. Set up the run

1. Map the service to its search term and Google category ids, and the suburb to a centre and radius, using `references/services-and-suburbs.md`.
2. Pull the **Maps top 3** for `"[term] [suburb]"` with DataForSEO `serp_organic_live_advanced` (location `Victoria,Australia`, depth 10). Record each top-3 name and review count. This is the hook for every lead in the run.
3. Set the **review ceiling** to the highest review count in the top 3. There's no fixed cut-off: a business with 60 reviews is still a lead if the leader has 115 and it isn't on the map. Anyone with at least as many reviews as the #3 is a strong variant C lead ("you've got more reviews than #3 and still don't show").

## 2. Collect candidates

1. **DataForSEO listings:** call `business_data_business_listings_search` with the category ids, `location_coordinate` = `lat,lng,radius`, filter `[["rating.votes_count","<",CEILING]]`, limit 10. The connector returns 10 per call: page with `offset` 0, 10, 20... until you have about 3x the batch size or `total_count` runs out.
2. **Optional, browser only:** Google's local results view (`https://www.google.com/search?q=[term]+[suburb]&udm=local`) lists profiles DataForSEO misses. If the browser is available, add those businesses (name, phone, website, reviews) to an `extra.csv`. Skip this step otherwise.
3. Merge and rank with the script, passing the saved tool-result files and the top 3:
   ```
   python3 ${CLAUDE_PLUGIN_ROOT}/skills/lead-finder/scripts/build_candidates.py \
     --lat LAT --lng LNG --radius KM --top3 "Name:count;Name:count;Name:count" \
     [--extra extra.csv] --out candidates.csv FILES...
   ```
   It drops permanently closed businesses, the top 3 themselves, duplicates, and anything outside the radius or at or above the ceiling. It sorts best prospects first (fewest reviews, no website, social-only or template site, unclaimed) and flags `beats-a-top3`.
4. Drop franchises and national chains and anything clearly not a local service business.

## 3. Skip anyone Avera already knows

For each candidate, run GHL `search-contacts-advanced` with `query` set to the phone number (local `04...` or `+61...` both match), then the business name. Skip any match, whatever pipeline or tag it's in. Also skip names on the `unsubscribed` tag or DND. Note how many were skipped.

## 4. Research each lead (fast pass)

Work down the ranked list until the batch is full. For each lead, about 3 to 5 tool calls:

1. **Email (required).** Find an address the business publishes itself, in this order:
   - its website, via DataForSEO `on_page_instant_pages` (server-side, no laptop, no approvals) with `enable_javascript: true` and this `custom_js`:
     ```
     meta = {emails: [...new Set(document.documentElement.innerHTML.match(/[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}/g)||[])].join(','), social: [...document.querySelectorAll('a')].map(a=>a.href).filter(h=>/facebook|instagram/.test(h)).join(',')}
     ```
     Run it on the home page, then `/contact` or `/contact-us` if nothing came back. The result's `custom_js_response` holds the emails and social links; `meta` holds the title, H1, description and load time for the website score. Ignore placeholders like `support@example.com`, image file names and the web designer's address;
   - Google results that show the business's own page with an email: DataForSEO `serp_organic_live_advanced` for `"[business]" [suburb] email`. Only use an address shown on a page the business controls (its site, its Facebook page), never a directory;
   - its Facebook page About / Contact info, only if the browser is available (read-only rules from the brain page).

   Record the exact URL and today's date as the **email source**. Skip addresses from directories it doesn't control, scraped lists or guesses. Skip any source that says no unsolicited email. No published email = mark the lead **call only** (see step 5) and move on.
2. **Owner's first name.** Look in this order: the site's About page (`on_page_instant_pages` or `on_page_content_parsing` on `/about`), the Google profile description ("Established in 1999 by owner Darrin Page"), then DataForSEO `serp_organic_live_advanced` for `[business] [suburb] reviews` and `[business] facebook` without quotes (snippets can carry owner replies "Thanks, Paul", review text naming them, or the business's own posts "you deal directly with Paul"; quoted "owner" searches mostly return unrelated ABN pages), then ABN Lookup or the builder's register for a matching name. Name-finding is the one step that works noticeably better in the browser (Google's AI overview and Facebook posts), so if no name turns up without it, write "Unknown" and the email opens "Hi there"; don't hold the lead back. Set Owner name confidence **Confirmed** (the business says it) or **Likely** (reviews, directories). Never guess from the business name alone.
3. **Presence check.** Website kind (none, social-only, template subdomain, parked, own domain) and a quick 1 to 5 score, reviews total and newest review date, socials found and roughly how active. Use the brain process's bands; don't do a full audit.
4. **Proof detail.** One specific fact for the email: years trading, suburbs in their job photos, a parked domain, two websites, an unclaimed profile, a near-namesake.
5. **Variant.** Pick the search-check variant that fits: E if there's a specific problem (parked domain, broken site, unclaimed profile, near-namesake), C if they have more reviews than someone in the top 3, D when their strength is clear, A or B otherwise. Spread A to E across the batch.

Verify everything you state. Automated page summaries can invent details; if a fact matters for the email, confirm it on the page itself.

## 5. Write to GHL

Once per run, look up the Outreach pipeline and its stage ids with `get-pipelines`, and the opportunity custom field ids with `get-custom-fields` (query `model: opportunity`). Match both by name; never hard-code ids. Pass custom fields as `{"id": ..., "fieldValue": ...}`: GHL silently ignores fields passed by `key`. After the first opportunity, read it back (`search-opportunity` with `q`) to confirm the fields stuck.

For each lead:
1. `create-contact`: business name as companyName, owner first/last name (Confirmed or Likely only), email, phone, website, tags `outreach`, `lead-finder`, `cold-outreach`, source `Lead finder: [service] [suburb]`, and the contact custom field **Next step** (look up its id with `get-custom-fields`, model contact) set to one plain line: `Send search-check email, variant [X] ([hook])` for email leads, `Call [name]: [hook]` for call-only leads. Every lead must leave the run with a Next step.
2. `create-note` on the contact, one note:
   ```
   Lead finder ([service] [suburb], [date])
   Email source: [URL], checked [date]
   Owner: [name] ([confidence], from [where])
   Google: [n] reviews, newest [date/relative]; claimed/unclaimed
   Website: [kind, score, one-line reason]
   Socials: [links, activity]
   Maps top 3 for "[term] [suburb]": [A (n)], [B (n)], [C (n)]
   Hook: [proof detail]
   Variant: [A-E]
   ```
3. `create-opportunity` in Outreach, status open, name = business name, stage **Ready to contact** (or **To research** for call-only leads, with tag `call-only`). Fill: Business category, Priority, Primary pitch, Secondary pitch, Suggested pitch (one line: variant + hook), Financial tier and Tier confidence if known, Owner name confidence, Google reviews total, Website score, Social activity, Researched on. Assign per the brain process (Social media primary pitch to Gemma, everything else to Brayden).

Use an idempotency key per write (`lf-[cid or phone]-[step]`) so a re-run doesn't create duplicates.

## 6. Report back

One table, best first: business, owner, suburb, reviews, website kind, email source (domain only), variant, priority. Below it, one line each for: skipped as already in GHL, call-only leads, and anything that needs a judgement call (franchise, outside the area, looks like it already has an agency, better suited to Gemma).

Then offer the next step in one line: drafting the batch in Outlook with the search-check template. When drafting, follow `processes/search-check-outreach` exactly (voice DNA check, no signature, unsubscribe line, rotate variants) and remind the user to send only after checking each email source.

## Save what you learn

Add one fact to the company brain per run (`remember`, entity "Avera Co outreach pipeline"): suburb, service, leads added, call-only count, skipped count. If a suburb or service needs a different radius or categories than the reference file, update the reference file in this repo.

## Rules

- Only published business addresses. Never buy, scrape or guess emails. Record the source for every email (the burden of proof is on Avera under the Spam Act).
- Facebook through the signed-in browser is read-only: never like, comment, follow, message or accept prompts.
- Never send emails from this skill. It loads leads and drafts; a person sends.
- No credentials, ids or client personal data in this skill's files.
