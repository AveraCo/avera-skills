---
name: avera-skill-authoring
description: Creates or updates Avera Co skills in the shared AveraCo/avera-skills repo so every staff member gets them. Use when asked to make a new skill, turn a workflow into a skill, save this as a skill, update or fix an Avera skill, or "add this to our skills repo".
---

# Avera skill authoring

All Avera Co skills live in one place: the GitHub repo **AveraCo/avera-skills**, plugin `avera`, folder `plugins/avera/skills/<skill-name>/`. Staff get them by installing the `avera` plugin from that marketplace. Never save an Avera skill only to one person's account or a local folder; it must land in the repo.

For the craft of writing a skill (structure, progressive disclosure, trigger descriptions, test prompts, evals), load the built-in `skill-creator` skill and follow it. This skill adds the Avera rules and the repo workflow on top.

## 1. Decide: new skill or update

- Read the skill list in the repo first (`plugins/avera/skills/`). If an existing skill covers the job, update it instead of adding an overlapping one.
- One skill per job. If a request mixes two jobs, propose two skills.

## 2. Gather the material

- Capture the actual procedure from the conversation, the user's notes or a worked example: steps, decisions, templates, checks, pitfalls.
- Search the company brain for related decisions, policies and prices. Use only facts the user or the brain confirms; never invent Avera prices, policies or client details.

## 3. Write it to Avera conventions

- Folder and `name`: kebab-case, identical. Frontmatter is `name` and `description` only (optional harmless `metadata`).
- `description`: third person, under ~300 characters, says what it does and lists the phrases people actually use ("Use when asked for ...").
- Body: imperative instructions to Claude, under ~2,500 words; long detail, templates and examples go in `references/`; standalone helper scripts go in `scripts/` and are referenced as `${CLAUDE_PLUGIN_ROOT}/skills/<skill>/scripts/<file>`.
- Brand: anything visual or customer-facing follows the `avera-brand` skill. Point to it; don't copy hex codes or fonts into the new skill. Avera is a marketing agency for local service businesses; no residential or Tech on Demand framing.
- Writing: apply `stop-slop` / `unslop-writing`. No em dashes.
- Tools: refer to connectors by what they do (company brain, Google Drive, Microsoft 365, DataForSEO). If a step needs an app with no connector, have Claude draft the output for a person or drive the web UI through a browser.
- Never put credentials, API keys, tokens, account or file IDs, or client personal data in a skill.

## 4. Check before shipping

1. `name` matches the folder; description reads well and triggers on realistic requests.
2. No secrets, IDs, em dashes, retired brand values or agent-era references (Mattermost, ClickUp agent workbench, /opt paths, agent names).
3. Any kept script runs or at least compiles (`python3 -m py_compile`).
4. If Claude Code is available, run `claude plugin validate plugins/avera`.
5. Try the skill on one or two real prompts (skill-creator's test step) when time allows.

## 5. Ship it

- **With repo access** (Claude Code, or a session with the repo attached): create a branch `skill/<skill-name>`, add or edit the skill, bump the patch version in `plugins/avera/.claude-plugin/plugin.json` (minor for a new skill), add the skill to the table in `README.md`, commit with a one-line summary of what changed, push and open a pull request. Brayden or Gemma approves and merges. Staff pick up the change when the plugin updates.
- **Without repo access**: produce the complete skill folder as a zip (or full file contents) with a short note of where it goes, and tell the user it still needs adding to AveraCo/avera-skills. Don't present it as live for the team until it's merged.

## 6. Tell the user

One or two lines: what the skill does, its trigger phrases, and whether it is merged, waiting on a PR, or still needs adding to the repo.
