---
name: output-review
description: "Pre-send quality check for any draft (email, proposal, social post, report, web copy) before it goes to a client, Brayden or Gemma. Use when asked to \"review this before I send\", \"check this draft\", \"is this ready to send\" or \"quality check this\"."
metadata:
  version: 2.0.0
---

# Output Review

Check a draft before it leaves the building. Fix what you can, flag what needs a human call, and keep the verdict short.

## When to Use

- "Review this before I send" / "check this draft" / "is this ready to go"
- Before any email, proposal, quote, social post, report or website copy goes to a client
- Before work goes to Brayden or Gemma for sign-off
- When asked to proof or tighten something Claude or the user wrote

## Gather Context First

1. Find the original request or brief. If the user didn't give it, ask what the draft is meant to achieve and who it's for.
2. Note the audience: client, prospect, Brayden or Gemma, or the public.
3. If the draft names a client, project, price or date, check it against the source (the email thread, the brief, the Company brain connector, or the files the user shared). Don't guess.

## Checks

Run every check. Skip none for short drafts.

### 1. Alignment
- Does it do what was asked, for the right person?
- Is the ask or next step obvious to the reader?

### 2. Accuracy
- Are names, dates, prices, scope, links and contact details correct?
- Is any claim unverified? Mark it or remove it.
- Has anything been invented to fill a gap?

### 3. Avera voice
Avera Co (averaco.com.au, formerly Tech on Demand) writes minimal, short and plain.
- Cut it to the fewest words that still carry the point.
- Remove every em dash. Use a comma, full stop, colon or brackets.
- Remove AI filler: "designed to", "helps you", "seamless", "tailored", "elevate", "unlock", "no surprises, ever", stacked "clear, simple, no gotchas".
- Remove "it's not X, it's Y" reveals, triple lists for rhythm, and sentences that trail into extra comma clauses.
- Use Australian spelling (organise, colour, licence as a noun).
- Old brand check: no "Tech on Demand" or "TechOnDemand" unless the text is explaining the rebrand.

### 4. Completeness
- Does it answer every question the recipient asked?
- Are attachments, links, prices or dates that are mentioned actually included?
- Is there a clear next step or call to action?

### 5. Risks
Flag, don't fix, anything that commits Avera Co:
- Pricing, discounts, scope changes or deadlines
- Legal, privacy or compliance statements
- Promises about outcomes, uptime or results
- Anything sensitive about a client or person
- Credentials, passwords or internal IDs in the text (remove these and tell the user)

## Verdict

Pick one:

| Verdict | Meaning |
|---|---|
| **Ready to send** | Passes every check. |
| **Send after fixes** | Small issues. Claude has fixed them; show the corrected draft. |
| **Needs rework** | Wrong direction or missing core content. Say what to change and why. |
| **Needs a decision** | A risk item needs Brayden or Gemma to decide. Name the decision. |

## Output Format

Keep it under about 150 words plus the corrected draft.

```
Verdict: <Ready to send | Send after fixes | Needs rework | Needs a decision>

Fixes:
- <what changed, in a few words>

Flags:
- <risk or decision needed, or "None">

<corrected draft, if fixes were made>
```

Be specific. Write "change 'next week' to 'Tuesday 12 Nov'", not "clarify the date".

## Don'ts

- Don't change the meaning of the draft. If the message itself is wrong, say so and let the user decide.
- Don't decide pricing, scope or strategy. Flag it.
- Don't pad the review with praise or a summary of the draft.
