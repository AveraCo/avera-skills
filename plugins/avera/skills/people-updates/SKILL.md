---
name: people-updates
description: "Captures and updates information about people and clients in Avera Co's Company brain without creating duplicates. Use when the user mentions someone new, shares new details about a contact or client, or says \"remember this about X\", \"update X's details\" or \"add this client\"."
metadata:
  version: 2.0.0
---

# People Updates

Keep the Company brain accurate about the people and clients Avera Co works with. Update the existing page when there is one. Create a page only when there isn't.

## When to Update

- The user mentions someone new: client contact, prospect, supplier, partner, collaborator
- New details come up: role, business, contact preference, project, how we met
- Something changes: new job, new business name, moved, new email
- A meeting or call produces something worth keeping about the person

If it's unclear whether the user wants it saved, ask once.

## Where Things Live

| Type | Typical slug |
|---|---|
| A person | `people/<name>` |
| A client business | `clients/<name>` |

Follow the conventions you find in existing pages (slug format, headings, tags). Use lowercase, hyphenated slugs, e.g. `people/jane-smith`, `clients/smith-pty-ltd`.

## How to Update

### 1. Search before writing
Search the Company brain for the name and its variants (first name, full name, business name, email domain). Open likely matches with `get_page`.

### 2. If a page exists
- Read the whole page first.
- Add the new detail under the right section, or correct the old value. Don't add a second copy of a fact.
- If new info contradicts the page, replace it and note the change with the date, e.g. "Email updated 7 Nov 2026 (was jane@old.com.au)".
- Write back with `put_page`, keeping everything else as it was.

### 3. If no page exists
Create one with `put_page`:

```markdown
# Jane Smith

- **Role:** Office manager, Smith Pty Ltd
- **Relationship:** Client contact since Oct 2026
- **Contact:** jane@smith.com.au, prefers email
- **Linked:** clients/smith-pty-ltd

## Notes
- 7 Nov 2026: Wants the site refresh before Christmas. (Source: call with Brayden)
```

Link person and client pages to each other where the connector supports links.

### 4. Confirm
Tell the user in one line what was added or changed, and on which page.

## What to Capture

Useful:
- Role, business, and how they connect to Avera Co
- Preferred contact method and best times
- Projects, services and key dates
- Preferences and decisions that affect future work
- Where the info came from

## Never Store

- Passwords, logins, API keys or any other credentials
- Tax file numbers, licence or passport numbers, Medicare numbers or other ID numbers
- Bank account or card details
- Sensitive personal matters (health, family, finances) unless the user explicitly asks and it's needed for the work

If the user shares any of these, don't save them and say why. Point credentials to the password manager instead.

## Habits

- Date every new entry.
- Note the source (call, email, meeting, the user told you).
- Keep entries short and factual.
