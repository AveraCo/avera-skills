---
name: proof-of-work-verifier
description: "Verifies a claim that work is done (a task, deployment, DNS or config change, fix) by checking the evidence actually supports it before it is reported as done. Use when asked \"is this done\", \"verify this is finished\", \"check this was deployed\" or \"can I tell the client it's fixed\"."
metadata:
  version: 2.0.0
---

# Verify Claimed Work

Before anyone says "done" to a client, Brayden or Gemma, check the evidence. A claim without proof is not done.

## When to Use

- "Is this done?" / "verify this" / "can I mark this complete?"
- Before telling a client something is live, fixed or delivered
- When Claude itself has just finished a task and is about to report it done
- When reviewing someone else's "done" note, ticket update or handover

## Step 1: Pin Down the Claim

Write the claim in one sentence: what was done, where, and what "done" means.

- Find the original request and its acceptance criteria. If there are none, infer the obvious ones and state them (for a deployment: the change is live on the right URL and nothing else broke).
- If the claim is vague ("sorted the site"), ask what specifically changed.

## Step 2: Collect the Evidence

Good evidence is fresh, specific and checkable later. Look for:

| Claim type | Evidence that counts |
|---|---|
| Website change or deployment | The live or preview URL shows the change; deploy log or commit; check on mobile width if layout changed |
| DNS, email or domain change | A current lookup (dig, nslookup, an online DNS checker) showing the new record; a test email that arrived |
| Bug fix | Steps to reproduce now pass; the error no longer appears in logs |
| Config or account change | Screenshot or export of the setting after the change |
| Document or deliverable | The file exists, is the final version, and is where the recipient can open it |
| Message sent | The sent item, with the right recipient and attachments |

Where Claude has the tools, check it directly: open the URL, run the lookup, read the file, read the logs. Prefer checking over trusting a description.

Weak evidence:
- "Should be working now" or "I think it's fixed"
- A screenshot from before the change, or with no date or URL visible
- A check of the wrong environment (preview when the claim is production, or the reverse)
- Evidence for part of the claim offered as proof of all of it

## Step 3: Check the Criteria

For each acceptance criterion, mark it met, not met, or unverified. Also check:
- Anything that was changed has a record (commit, log, screenshot, sent item).
- Nothing obviously broke next to the change.
- No credentials, passwords or internal IDs are exposed in the evidence. If they are, flag it.

## Step 4: Verdict

| Verdict | When |
|---|---|
| **Approved** | Every criterion is met and the evidence is fresh and specific. |
| **Rejected** | A check fails, the evidence contradicts the claim, or the work doesn't match the request. |
| **Needs more evidence** | It may be done, but the proof is missing, stale or vague. Say exactly what would settle it. |

Some items need a human decision whatever the evidence shows: spending, pricing, scope changes, client commitments, legal or compliance positions. Approve the evidence if it holds up, and name Brayden or Gemma as the person to sign off.

## Output Format

```
Verdict: <Approved | Rejected | Needs more evidence>
Claim: <one sentence>
Checked:
- <criterion>: <met | not met | unverified> (<evidence>)
Reason: <one sentence>
Next step: <none, or who does what>
```

Keep it short. Don't report work as done that you haven't verified, including your own.
