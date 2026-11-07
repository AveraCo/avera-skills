---
name: google-reviews
description: "Drafts short, on-brand owner replies to Google Business Profile reviews for Avera Co or a client, and flags reviews that need Brayden or Gemma to handle personally. Use when asked to reply to a Google review, draft review responses, handle a bad review, or work through unreplied reviews."
metadata:
  version: 2.0.0
---

# Google Reviews

Draft owner replies to Google reviews for a person to post. There is no Google Business Profile connector, so nothing is posted from here. Brayden or Gemma approves the exact text before it goes up.

## Input

Ask the user to paste the review(s): reviewer name as shown, star rating, full review text, and the date if known. Several at once is fine. Read the full text, not a preview.

## Workflow

1. For each review, pull out: reviewer name, star rating, the service or device mentioned, the problem or outcome, what the reviewer valued (speed, explanation, patience, options), and the tone.
2. Check the review against `references/escalation.md`. If it is high risk, do not draft a final reply. Flag it, say why, and offer a holding reply only if the user asks.
3. Draft a reply using `references/reply-guide.md`.
4. Run the checks at the end of the reply guide.
5. Present the drafts for approval. Treat discussion as discussion; approval means Brayden or Gemma has said yes to the exact wording.

## Output

For each review:

```markdown
**[Reviewer name], [N] stars**
> [first line or two of the review]

Reply:
[draft reply]

Risk: [standard | needs personal attention: reason]
```

End with a one-line summary: how many drafted, how many flagged.

## Rules

- 1 to 3 sentences. Under about 260 characters.
- Use the reviewer's first name as shown on the review. If there is no usable name, open with "Thanks!".
- Mention one specific detail from the review so the reply could not be pasted under any other review.
- Minimal, warm, local. No em dashes. No corporate phrases.
- Never repeat private details from the review (full names of other people, addresses, devices with identifying info, amounts paid).
- Never argue, blame the client, or reveal job details the reviewer did not mention.
- Never offer refunds, discounts or admissions of fault in a public reply. Those go to Brayden or Gemma.

## References

- Reply guide and examples: `references/reply-guide.md`
- Escalation rules: `references/escalation.md`
