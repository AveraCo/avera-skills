---
name: monthly-content-calendar
description: "Plans a full monthly Avera Co content calendar across Facebook, community groups, Google Business Profile and client emails, then turns the approved plan into a task list. Use when asked for a monthly content calendar, content plan for a month, campaign month plan, or monthly FB/GMB/email schedule."
metadata:
  version: 2.0.0
---

# Monthly Content Calendar

Build one full monthly Avera Co content calendar from source context, previous calendars and the existing schedule. Avera Co rebranded from Tech on Demand on 1 September 2026; calendars before that date carry the old name.

Deliverables:

1. A calendar document for Gemma to review (a Claude doc by default, or a Google Doc / SharePoint file if the user asks, saved where they keep previous calendars).
2. After Gemma approves the calendar, one task per item, formatted for the task list or tracker the user uses.

The calendar covers Facebook, community group adaptations, Google Business Profile (GMB) and client emails. Every item is client-focused.

## Brand context

Before writing any external-facing copy, follow the `avera-brand` skill for voice, taglines and visuals, and search the company brain for current services and client context. Fixed rules:

- Avera's pillars: **Get Found, Get Booked, Get Paid** ("from found to paid"). Spread the month across all three.
- Voice: minimal, short, to the point. No em dashes. Apply the `stop-slop` and `unslop-writing` skills to every caption.
- Prefer genuine photos and easy reels over branded graphics. Plan few, if any, designed graphics.
- Positioning: Avera Co is a marketing agency for local service businesses: get found (websites, Google Business Profile, social media management, local SEO), get booked and get paid. Taglines: "A more connected way to work" and "From found to paid". Avera does not do residential work, so no home-user content.
- Brand colours: Avera's palette (follow the `avera-brand` skill: Onyx black with green as an accent, never a large fill). The old Tech on Demand blue palette is retired; never brief graphics in it.
- Never use the phrase "car chat".
- Previous calendars were written for Tech on Demand. Reuse their structure, not their topics, taglines, hashtags or service angles.

## Hard gates

Do not write the calendar until these checks are done:

1. Target month and year are known.
2. Previous calendars are checked for topic repetition (previous month first, then the same month last year if available).
3. The existing schedule for the target month is checked: already planned content, moved dates, class or event tasks.
4. Class dates for the target month and month ahead are verified from a source (previous calendars, Drive/SharePoint docs, the company brain, or the user).
5. Every verified class date has a matching reel (pre-class or day-after recap), unless a collision is marked for Gemma's decision.
6. The content mix below is met, unless the month has too few weekdays or Gemma changes it.
7. Every full week has at least one storytime post and one reel.

Do not create tasks until Gemma has approved the calendar. The calendar is the review artifact; tasks are the execution artifact.

## Workflow

1. Ask only for the target month/year if it is missing. Do not ask about the channel mix unless the user wants to change the defaults.
2. Find previous calendars:
   - Search the company brain, Google Drive and SharePoint for "Content Calendar". Older ones are titled like `<Month YYYY> Content Calendar (Facebook + Email + GMB)` or `TechOnDemand Content Calendar - <Month YYYY>`.
   - Extract topics, angles, formats, boost candidates, community posts, GMB themes and email themes so the new month does not repeat them.
   - Note active campaigns, classes, offers and seasonal dates so one week does not get crowded.
   - Capture any class dates with class name, date, source and whether the date still needs confirming.
3. Check the existing schedule. Ask the user for the current task list or tracker view for the month if you cannot read it. Capture due dates, moved dates, existing content and channel tags. Never plan two items for the same channel and day unless Gemma asks.
4. Build a class-date coverage map before choosing reel dates (see "Class reels" below).
5. Build the content mix:
   - Facebook: one post every weekday.
   - Storytime: at least one per week. A text story from a recent job, first person from Brayden's point of view.
   - Reel: at least one per week. An easy, short video of Brayden talking to camera about a recent job or key topic.
   - Community group adaptations: four per month.
   - Google Business Profile: three posts per week.
   - Email: four per month. All go to business clients and prospects (Tech on Demand's residential emails are retired). Confirm the topics with Gemma.
   - Include course, class or campaign content only where real source material exists.
   - If a class, campaign or launch needs extra email support, flag it for Gemma rather than changing the default mix.
6. Vary Facebook formats: storytime, reel, testimonial, service spotlight, text post, photo post, story, practical client reminder or PSA. Service posts are useful but must not crowd out the weekly storytime and reel. Skip generic tips unless tied to a real client problem, recent job, class, service or local story. Include at least one testimonial or client-proof item where a real review or approved client story exists. Add a weekly recap only when there is enough real material, written as a flowing recap, not a day-by-day list.
7. Plan community group adaptations:
   - Four per month. Post in local business, trades and chamber groups, not residential community groups. Confirm the groups with Gemma.
   - Alternate group types where spacing allows.
   - Adapt from storytime, service highlight or text-post content.
   - Write them to sit naturally in a group: helpful, conversational, local, not an ad. Prefer native group copy over sharing a page link.
   - Keep posting restrained: the best relevant groups only, with a tailored intro.
   - No forced Avera Co sign-off. The poster's profile carries the attribution.
8. Plan GMB posts for search, not personality:
   - Clear local service relevance, search-friendly wording, direct service or booking intent, no social filler.
   - Do not copy every Facebook post into GMB. Facebook is community and personality; GMB is discovery.
   - Use the `gmb-post` skill's rules for copy and timing.
9. Make every item client-focused: name the audience problem, say why it matters to that client type, and give a practical CTA or posting note.
10. Mark one or two optional boost candidates only when the content has a clear goal and strong audience fit. Give a suggested timing as a note for Gemma. Do not suggest budgets unless Gemma has given one.
11. Run a date sanity check in Melbourne time: first day of the month, every weekday/date pair, weekends, month end, every class date and class reel date. Re-run it after every revision.
12. Write the calendar using `references/calendar-doc-format.md`.
13. Share the calendar with Gemma for approval and stop.
14. After approval, produce one task per post, email and community adaptation using `references/task-format.md`. Each task keeps the post/send date in its description, with a due date one day earlier so there is time to prepare.

## Class reels

Classes (such as Mac Basics) ran under Tech on Demand. Confirm with Gemma whether any classes or workshops run under Avera before planning class reels. If none are verified, skip this section.

Class-date reels are protected coverage. For each verified class in the target month or month ahead:

- Add one Facebook reel tied to that class: either a **pre-class** reel on the class date, or a **day-after recap** reel the following day.
- Prefer the recap when the class produces useful footage, student questions or a practical takeaway. Classes are often on Wednesday, so recaps often land on Thursday, but always calculate from the verified date.
- Use a pre-class reel when the recap date collides with existing content, the class needs an attendance reminder, or there will be no usable footage.
- If both dates collide with scheduled content, mark the reel for Gemma's decision instead of doubling up.
- Each class reel keeps: class name, class date, source, reel type, date logic and assets needed.
- Never create class reel coverage from an unverified date.

## Content rules

- Keep the plan specific. "Tech tips" is not a theme unless paired with a real client problem.
- Storytimes are first-person stories from Brayden about recent jobs. Never write them as third-person case studies.
- Reels are Brayden on camera. Do not swap them for static service spotlights.
- Strong Avera angles: getting found (websites, Google Business Profile, local SEO), getting booked (booking flows, enquiries, follow-up), getting paid (invoicing, payments), client results and testimonials, plain-English fixes for service business owners.
- Tech on Demand staples (home tech help, Wi-Fi, scam reminders, Mac and phone help) are retired. Avera does not do residential work. Content is about marketing and business systems for service businesses.
- Business group posts need a concrete business outcome and a clear "why this matters" line.
- Never invent class dates, attendance, student quotes, outcomes, prices, discounts, claims, testimonials, footage or photos. Name the asset or source needed instead.
- Do not publish posts or send emails. This skill plans the month and prepares tasks.
- When an item needs a photo, video or screenshot, name the asset. Do not pretend it exists.
- If a week has several promotional items, move or soften one so the feed does not feel sales-heavy.
- Avoid repeating a previous month's topic unless the new angle is clearly different. Note the reason.

## Output

The calendar has exactly three sections: `FB`, `GMB`, `Email`. Each item is its own heading and paragraph, not one big table. See `references/calendar-doc-format.md` for fields.

In chat before approval, give the calendar link (or the document) and say it is waiting on Gemma's approval. After approval, give the task list and any blockers.

## Error handling

- Missing month: ask for it.
- Cannot find previous calendars: tell the user and continue only if they approve a first-pass calendar without history.
- Cannot see the existing schedule: ask the user to paste or export it. Do not guess what is already planned.
- Planned item collides with existing content: move it or mark it for Gemma's decision.
- Missing source for a date, offer or class: drop the topic or mark it as needing Gemma's input.
- Gemma has not approved: stop after sharing the calendar. Do not create tasks.

## References

- Calendar format: `references/calendar-doc-format.md`
- Task format: `references/task-format.md`
