---
name: gmb-post
description: "Writes Avera Co Google Business Profile posts with a CTA button, image choice and posting time, ready for a human to publish. Use when asked for a GMB post, GBP post, Google Business post, Google My Business update, Google listing post, or adapting Facebook copy for Google."
metadata:
  version: 2.0.0
---

# GMB Post

Write one Google Business Profile post for Avera Co (or a client business, if the user names one) from the information given. Pair it with a real photo where possible, a CTA button and a recommended posting time.

There is no Google Business Profile posting connector. Produce ready-to-post copy for a person to publish. Never claim a post is live or scheduled. Gemma approves the exact copy, image and time before it goes out.

## Inputs

Capture these. Ask only for the one that blocks drafting; choose sensible defaults for the rest.

- Topic or source information.
- Target date (Melbourne time).
- Post type: `update`, `offer` or `event`.
- Audience: service business owners, trades and local businesses. No residential content.
- Must-include details: service, date, phone, URL, suburb, offer terms, event details.
- CTA button: `Book`, `Call now`, `Learn more`, or none.
- Asset preference: existing photo, new photo to take, or no preference.

## Before drafting

Do these quietly. Return the draft, or the blocker.

1. Follow the `avera-brand` skill for voice and visuals. Search the company brain for the relevant service page.
2. Apply the `unslop-writing` and `stop-slop` skills while drafting.
3. Check the month's content calendar (company brain, Google Drive or SharePoint). Note the planned GMB topic for the date and nearby Facebook and email topics. Carry on if there is no calendar.
4. Check recent GMB coverage from the calendar or posts the user pastes. If the same angle went out recently, change the angle or ask before repeating.
5. Verify any client or job detail against the source. Do not repeat unverifiable names, ages, family details, dollar amounts, suburbs or outcomes. Keep clients anonymous unless Gemma gives permission to name them.

## Copy rules

- Voice: minimal, short, to the point. Local, practical, plain English, no jargon. Confirm tone against the `avera-brand` skill.
- Lead with a reason to care, not a slogan.
- Focus on one thing: a service, a client result, a local business problem, a seasonal reminder or an event.
- Write for someone searching locally. GMB is discovery. Trim Facebook stories down rather than copying them.
- Name the service and the area naturally (Torquay, Surf Coast, Geelong) where it is true. No keyword stuffing.
- Tie to Avera's pillars where it fits: **Get Found, Get Booked, Get Paid**.
- Short paragraphs, easy to copy and paste. Bullets only if a list of services needs them.
- Aim for roughly 80 to 200 words. Put the key point in the first two lines because Google truncates the preview.
- One CTA button at most, matched to the intent.
- Event posts need a verified date. If the date is unconfirmed, write it as an update or ask for the date. Never use a placeholder date.
- No public pricing unless Gemma supplies it.
- No em dashes, fake urgency, unsupported claims, corporate filler or AI phrasing. Never use "car chat".
- Do not reuse a Facebook or email angle without adapting it for search intent.

## Images

Use a genuine photo first. In order:

1. A real Avera photo: Brayden with a client, a client's live site or booking page on a phone, a real outcome.
2. A screenshot of the original review, for testimonial posts, when readable and approved.
3. An existing simple graphic for the same campaign.
4. A designed graphic only when nothing real fits. Keep it plain and in Avera's palette (follow the `avera-brand` skill: Onyx black with green as an accent, never a large fill). Never the old Tech on Demand blue palette.

Search Google Drive or SharePoint for candidates if those connectors are available, or ask the user. Never claim a photo exists without seeing it. See `references/image-selection.md` for what makes a good GBP photo and how to name files.

## Timing

Use the calendar's time when it has one. Otherwise extract the helper (see `references/choose-gmb-post-time-script.md`) and run it:

```bash
sed -n '/^````python$/,/^````$/{//!p}' ${CLAUDE_PLUGIN_ROOT}/skills/gmb-post/references/choose-gmb-post-time-script.md > choose-gmb-post-time.py
python3 choose-gmb-post-time.py --date YYYY-MM-DD --post-type update
```

Add `--json` for structured output. The heuristic it applies:

- Tuesday to Thursday: late morning.
- Monday and Friday: business-hours morning.
- Saturday: morning.
- Sunday: late afternoon, light community posts only.
- Offers go slightly earlier, events slightly later.
- If today's slots have passed, flag that tomorrow is cleaner.

When Facebook and GMB go out the same morning, stagger them, for example Facebook 9:30am and GMB 10am.

## Workflow

1. Capture inputs.
2. Run the "Before drafting" checks.
3. Draft one post.
4. Pick the image or describe the photo to take.
5. Get the posting time.
6. Send to Gemma for approval of copy, image and time together.
7. If Gemma changes anything, update and ask again. Discussion is not approval.
8. After approval, give the final block for whoever posts it.

## Output

```markdown
Google post:
[copy]

CTA button: [Book / Call now / Learn more / none]
Image: [file name or link, or the photo to take]
Post time: [day, date, time, Melbourne]

Gemma, approve this copy, image and time?
```

## Error handling

- Missing topic: ask for it.
- Missing date: use today's Melbourne date only if the user asked for today; otherwise ask.
- No suitable photo: describe the photo to take, or ask Gemma whether a simple graphic is acceptable.
- Approval is vague: ask Gemma to confirm the exact copy, image and time.

## References

- Image selection and naming: `references/image-selection.md`
- Timing helper: `references/choose-gmb-post-time-script.md`
