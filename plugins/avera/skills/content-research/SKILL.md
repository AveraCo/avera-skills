---
name: content-research
description: "Researches high-performing social posts in Avera Co's niches, extracts the hooks that made them work, and turns each into a reusable template with an Avera angle. Use when asked for content research, viral content, hook research, a swipefile, top posts in a niche, or content ideas from what is working."
metadata:
  version: 2.0.0
---

# Content Research

Find the best-performing recent posts in Avera Co's niches, pull out the hooks, and turn each into a fill-in-the-blank template Avera can adapt.

## Niches

Pick 2 or 3 per run and rotate so runs do not repeat:

Core (Avera's pillars: **Get Found, Get Booked, Get Paid**):

- small business websites / getting found on Google
- local business marketing
- trades and service business growth
- online booking for service businesses
- invoicing and getting paid on time
- AI automation small business

Secondary (Tech on Demand-era niches; use only where Avera still offers the service, confirm against the `avera-brand` skill):

- IT support small business
- cybersecurity tips

## Process

### 1. Search

Look for top posts from roughly the last week (or the window the user names).

- If a browser tool such as Claude in Chrome is available and the user is signed in to X, search with: `https://x.com/search?q={query} min_faves:300 -filter:replies&src=typed_query&f=top`. Adjust `min_faves` per niche (100 for narrow niches, 500 for broad ones).
- Otherwise use web search, for example "best performing posts [niche] this week", and fetch articles or threads that collect top posts.
- LinkedIn and Facebook public posts are fair game when found through search.

Capture the top 5 posts per niche.

### 2. Extract

For each post record:

- Author and handle.
- Full text.
- Engagement (likes, reposts, views, bookmarks where visible).
- Hook: the first one or two sentences that stopped the scroll.
- Structure: list, story, contrarian, how-to, stat-lead, question.
- Why it worked: one sentence.

Skip pure self-promotion and thread starters with no standalone value. Prefer posts with a high bookmark-to-like ratio; those are save-worthy.

### 3. Template

Turn each hook into a fill-in-the-blank template, then write an Avera angle.

- Original hook: "52% of businesses don't know where to start with AI"
- Template: "[Surprising stat]% of [audience] don't know where to start with [topic]"
- Avera angle: "[real, sourced stat] of [local audience] still [problem Avera solves]"

Only fill a stat into an Avera angle when you have a source for it. Otherwise leave the placeholder and name the source needed.

Write Avera angles in Avera's voice: minimal, short, to the point, no em dashes. Prefer angles that work as an easy reel or a storytime post with a genuine photo over ones that need a designed graphic. Aim angles at service business owners first.

### 4. Save

Ask where the user keeps the swipefile. Default: add entries to the company brain swipefile page (search for it first; create it with `put_page` only if none exists and the user agrees). A Claude doc is the fallback.

Entry format:

```markdown
## [Date] [Niche]

### @handle: [likes] likes, [reposts] reposts, [views] views

Original: [full text]

Link: [URL]

Hook type: [list / story / contrarian / how-to / stat-lead / question]

Template: [fill-in-the-blank version]

Avera angle: [adaptation]

Why it worked: [one sentence]
```

### 5. Digest

Finish with a short digest in chat:

```markdown
# Content Research Digest: [Date]

Hooks found: [N]
Best template: [the strongest one]
Suggested first post: [ready-to-adapt Avera version]

All templates:
1. [template]
2. [template]
```

## Notes

- If X search is blocked or needs sign-in you do not have, say so and fall back to web search.
- Never copy someone else's post as Avera content. Templates borrow structure, not words.
- Pass strong ideas to the `facebook-post-creation` or `monthly-content-calendar` skills when the user wants to use them.
