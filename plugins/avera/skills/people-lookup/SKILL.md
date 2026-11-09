---
name: people-lookup
description: "Looks up people and clients in Avera Co's Company brain: contacts, roles, client background, projects and history. Use when asked \"who is X\", \"what do we know about X\", \"what's X's email\", \"remind me about this client\" or before a meeting or call with someone."
metadata:
  version: 2.0.0
---

# People Lookup

Find what Avera Co already knows about a person or client. The source of truth is the Company brain MCP connector.

## Where Things Live

The Company brain holds pages by slug. Common patterns:

| Type | Typical slug |
|---|---|
| A person (client contact, supplier, friend of the business) | `people/<name>` |
| A client business | `clients/<name>` |

These are starting points. Follow whatever conventions the existing pages use.

## How to Look Someone Up

1. **Search first.** Use the Company brain `search` (or `query`) tool with the person's name. Try variants: first name only, full name, nickname, business name, email domain.
2. **Open the best match** with `get_page`. Check it's the right person before using it.
3. **Follow links.** A person page often links to their client page and the reverse. Check backlinks or linked pages for projects, meetings and history.
4. **Check related sources if needed.** For recent contact, look at email or calendar through the Microsoft 365 connector, or meeting notes through Granola, if those are connected.

If several people share a name, list the candidates with one line each and ask which one.

## Answering

- Lead with the answer: who they are, how they connect to Avera Co, and the detail asked for.
- Say where it came from and how current it looks (page date or last update).
- If the brain has nothing, say so plainly. Don't fill gaps from guesswork.
- If what you find looks out of date or contradicts something the user just said, point it out and offer to update the page (see the people-updates skill).

## Privacy

- Share only what the request needs.
- Never surface credentials, passwords, ID numbers or bank details, even if a page holds them. Tell the user the page needs cleaning up instead.
- Be careful with personal details (health, family matters) in anything client-facing.
