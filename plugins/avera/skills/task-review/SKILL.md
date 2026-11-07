---
name: task-review
description: "Reviews a task list against Avera Co's current goals to kill drift and flag misaligned, stale, duplicate, blocked or overdue work. Use when asked to \"review my tasks\", \"what should I drop\", \"audit the task list\", \"what's stale\" or \"are we working on the right things\"."
metadata:
  version: 2.0.0
---

# Task Review

Check the task list against what Avera Co is actually trying to achieve. Cut what doesn't serve a goal, flag what's stuck, and keep the result short.

## When to Use

- "Review my tasks" / "audit the list" / "what's stale" / "what should I drop"
- Weekly or monthly planning
- After goals or priorities change
- When the list feels too long to act on

## Step 1: Get the Tasks

Use whatever the user has:
- A list pasted into the chat
- A Claude Tasks artifact
- Microsoft To Do or Planner through the Microsoft 365 connector
- A spreadsheet, doc or other tracker the user points to

For each task, note: name, owner, status, due date, last update, and any notes. If a field is missing, work without it rather than asking for every gap.

## Step 2: Get the Goals

Search the Company brain connector for current goals and priorities (try "goals", "priorities", "quarter", "strategy"). Read the most recent pages that come back and note their dates.

If you can't find current goals, or they look out of date, say so and ask the user for the top three priorities before judging alignment. Don't invent goals.

## Step 3: Assess Each Task

| Flag | Meaning | Suggested action |
|---|---|---|
| **Aligned** | Clearly serves a current goal | Keep |
| **Drifting** | Could serve a goal with a change in scope | Redirect: say what to change |
| **Misaligned** | Serves no current goal | Kill: give a one-line reason |
| **Stale** | No movement in 14 or more days | Flag: ask if it's still wanted |
| **Overdue** | Past its due date and not done | Flag: re-date, delegate or drop |
| **Duplicate** | Same outcome as another task | Merge into one |
| **Blocked** | Waiting on someone or something | Name the blocker and who can clear it |
| **Unclear** | Can't tell what done looks like | Ask the owner to define it |

Also check whether any goal has no tasks against it. That gap is worth a line.

## Step 4: Report

Silent when green: if everything is aligned and moving, say so in one line.

Otherwise:

```
Goals used: <source page and date>

Kill:
- <task>: <reason>
Redirect:
- <task>: <what to change>
Flag:
- <task>: <stale | overdue | blocked | unclear>, <detail>
Merge:
- <task> into <task>
Gaps:
- <goal with no tasks>
```

Keep each line to one sentence. Leave out aligned tasks.

## Making Changes

Only change the tracker when the user asks. Then:
- Close or edit tasks one by one, adding a short comment with the reason where the tracker allows it.
- Confirm what you changed at the end.

## Don'ts

- Don't kill tasks involving money, client commitments or legal matters. Flag them for Brayden or Gemma.
- Don't create new tasks unless asked.
- Don't set priorities. Surface the trade-off and let the user decide.
