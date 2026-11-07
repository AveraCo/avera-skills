---
name: facebook-post-creation
description: "Writes on-brand Avera Co Facebook posts with image direction and a posting time, ready for a human to publish. Use when asked for a Facebook post, FB caption, social post, storytime post, reel caption, post variants, repurposing content for Facebook, or a QA check on a Facebook draft."
metadata:
  version: 2.0.0
---

# Facebook Post Creation

Write one on-brand Avera Co Facebook post from a topic, calendar item, job note, transcript or service update. The post text is the main output. Add image or video direction and a recommended posting time so a person can publish it.

There is no Facebook posting connector. Never claim a post is published or scheduled. Gemma approves final copy before it goes out.

## What this skill covers

- Drafting a new post from a topic, calendar item, source note, transcript, service update or seasonal reminder.
- Refining a draft while keeping verified facts and Avera's voice.
- Repurposing approved content into a Facebook-specific angle.
- Variants, only when they test a real difference: hook, angle, CTA, audience or length.
- QA on copy: brand fit, unsupported claims, date accuracy, CTA clarity, recent repeats.
- A publishing handoff: final copy, asset, posting time.

## Before drafting

Do these checks quietly. Do not narrate them to the user. The first reply should be the draft, unless something blocks it.

1. **Topic.** Make sure it is specific enough to write from. If not, ask one question.
2. **Brand context.** Follow the `avera-brand` skill for voice, taglines and visuals. Search the company brain for service or policy pages that relate to the topic.
3. **Writing rules.** Apply the `unslop-writing` and `stop-slop` skills while drafting, not after.
4. **Content calendar.** Search the company brain, Google Drive or SharePoint for the target month's content calendar. If one exists, find the planned topic for that date and the nearby Facebook, GMB and email topics so the angle does not clash. If none exists, carry on.
5. **Recent posts.** Check what was posted recently so the post does not repeat an angle. Ask the user to paste the last 10 or so posts if you have no other way to see them, or search the company brain for logged posts. Never rely on memory alone for post history. If the topic was covered recently, say so and either ask for a fresh angle or write a clearly different one.
6. **Facts.** Verify any date, event, offer or client detail against a source before using it. If you cannot verify it, generalise it or leave it out.

## Voice

- Minimal, short, to the point. Local, helpful, practical. Never corporate.
- Gemma's Tech on Demand-era brief was "friendly local tech guy, slightly professional, no jargon". Keep the no-jargon part; confirm the rest against the `avera-brand` skill.
- Write mainly for service business owners: getting found, getting booked and getting the admin under control. Tie posts to Avera's pillars: **Get Found, Get Booked, Get Paid**.
- Prefer real client results, job stories, services, client problems and local context.
- Avera is a marketing agency for local service businesses and does not do residential work. Don't write home-user or home tech help posts.
- Do not reuse Tech on Demand taglines, hashtags or example posts. If an old post is the source, rewrite it for Avera.
- No em dashes. No hype, fake urgency or unsupported claims.
- Never use the phrase "car chat".
- One clear CTA at most.
- No public pricing unless Gemma supplies it for this post.
- Do not reuse an angle across Facebook, GMB and email. When adapting, change the angle so it suits Facebook.

## Formats

- **Storytime:** a text story from a recent job, first person from Brayden. Open on the moment, not a summary. End on the takeaway for the reader.
- **Reel caption:** short. One line hook, one line context, optional CTA. Brief the reel itself as an easy talking-to-camera video, 30 to 60 seconds.
- **Service spotlight:** name the client problem first, then the service that fixes it.
- **Testimonial:** use the real review text, lightly trimmed. Never invent or polish a quote into something the client did not say.
- **PSA / reminder:** one practical thing the reader can do today.
- **Community group adaptation:** helpful and conversational, no forced Avera Co sign-off.

## Images

Recommend an image only when it strengthens the post.

1. Prefer a genuine photo: Brayden with a client, a client's new site or booking page on a phone, a real before/after. Ask the user for one or describe the shot to take.
2. A short reel beats a designed graphic.
3. Use a branded graphic only when no photo can carry the message. Keep it simple and in Avera's palette (follow the `avera-brand` skill: Onyx black with green as an accent, never a large fill). Never use the old Tech on Demand blue palette.
4. Never describe or caption an image you have not seen. Ask for the image or a description first.
5. Check that photos show no private client details, screens, addresses or faces without permission.

## Posting time

Recommend a time in Melbourne time. Use the content calendar time when one exists. Otherwise:

- Weekday mornings around 9:30am work well for the main page.
- When a GMB post goes out the same morning, stagger them by 30 to 60 minutes (for example Facebook 9:30am, GMB 10am).
- Avoid late night posts.

## Workflow

1. Capture the topic, audience, timing and any must-include details.
2. Run the checks in "Before drafting".
3. Draft one post.
4. Add image or reel direction, or "No image needed".
5. Add a recommended posting time.
6. Hand to Gemma for approval. Treat discussion as discussion, not approval.
7. After approval, give the final handoff block below. If the user keeps a log of approved posts in the company brain, offer to save it there.

## Output

For a normal draft request, return only the post plus the short handoff lines:

```markdown
[Facebook post]

Image: [photo/reel direction, or "No image needed"]
Post time: [day, date, time, Melbourne]
```

Add a coverage note only when the topic repeats something recent or the user asks:

```markdown
Calendar: [planned topic for this date, nearby channel topics, or "no calendar found"]
Recent coverage: [what was checked and any overlap, with dates]
Angle: [fresh angle, or why a repeat is fine]
```

## Error handling

- Missing topic: ask for it.
- Cannot see recent posts: ask the user to paste them. If they decline, draft anyway and say the repeat check was skipped.
- Date uncertainty: verify it or remove it.
- Gemma has not approved: do not present the post as final.

## References

- Lessons from past drafts: `references/examples.md`
