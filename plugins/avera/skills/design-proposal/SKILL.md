---
name: design-proposal
description: "Builds website design proposals (3 directions with palettes, fonts and reference screenshots) and standalone HTML/CSS sections for review. Use for \"design inspo\", \"moodboard\", \"design directions\", \"site refresh\", \"design this section\", \"hero section\" or \"show me some design options\"."
---

# Design Proposal

Three design directions with real reference screenshots, then the full flow from pick to build-ready sections. Used by Avera Co for its own site and for client web design work.

## The flow

```
1. INTAKE          understand the brief
2. PROPOSAL        3 directions, screenshots, HTML/PDF
3. DIRECTION PICK  client chooses one
4. BRIEF           lock the chosen direction in a 1-pager
5. SITEMAP         map the pages
6. COPY            hero, value props, CTAs
7. DESIGN PROMPT   build-ready design spec
7B. SECTIONS       standalone HTML/CSS per section, reviewed one by one
8. BUILD           build from approved sections
```

Do not skip phases. Tell the user which phase you are in.

## Core principle: every choice has a purpose

- **Screenshots** match the direction's look, not just its keywords.
- **Palette**: each colour earns a role (primary, secondary, accent, background, text).
- **Fonts**: heading and body complement each other.
- **Reference sites** each demonstrate something specific about the direction.
- **The 3 directions** are genuinely distinct. If two feel similar, replace one.

If you can't say why a choice is there, cut it.

Apply the user's anti-slop copy rules and design taste guidance (the `stop-slop` skill if installed) to all copy and design output.

## Phase 1: Intake

Ask these in one message before starting. Skip any already answered by a brand doc, the Company brain or earlier conversation.

1. **Who's it for?** Audience, industry, what visitors should feel or do.
2. **What's broken about the current site?** Generic, dated, off-brand, confusing?
3. **Three words** that should describe the new site.
4. **A site you love and one you hate.** References beat adjectives.
5. **Anything off the table?** Colours, styles, approaches to avoid.
6. **Existing brand assets?** Logo, colours, anything staying.

For Avera Co's own site, take brand values, logo rules and taglines from the `avera-brand` skill instead of asking question 6.

For an existing client, search the Company brain connector (`search` / `query` for the client name) for prior briefs, brand notes and decisions before asking.

## Phase 2: Proposal

### Step 1: Pick references

Choose 3 reference sites per direction (9 total). Use `references/direction-archetypes.md` for starting archetypes.

Curation rules:
- Dark direction: refs must be genuinely dark sites, captured with dark mode forced.
- Light direction: refs must be clean and restrained.
- If a reference doesn't visually match, drop it and find another.

### Step 2: Capture screenshots

If Python and Playwright are already available, use the capture script pattern in `references/screenshot-capture.md`. Save to a local `screenshots/` folder in the working directory as `d1r1-desktop.png`, `d1r1-mobile.png` and so on.

Check every file: anything under 10KB is probably a blank or error page. Recapture or swap the site.

If no browser automation is available, list the 9 reference URLs with one line on why each was chosen and ask the user to capture or approve them.

### Step 3: Build the proposal HTML

Use the generator script, stored in `references/generate-script.md`. Extract it, then run it:

```bash
sed -n '/^````javascript$/,/^````$/{//!p}' ${CLAUDE_PLUGIN_ROOT}/skills/design-proposal/references/generate-script.md > generate.js
node generate.js \
  --topic "Client Name website refresh" \
  --prepared-by "Avera Co" \
  --client "Client Name" \
  --directions "$(cat directions.json)" \
  --output design-proposal-client-2026-11-07.html
```

`directions.json` is an array of 3 objects: `name`, `vibe`, `palette` (`[{hex, name}]` x5), `fonts` (`{heading:{name,family}, body:{name,family}}`), `mood` (2 to 3 sentences, longer overflows), `screenshots` (data URIs or base64 strings). Embed screenshots as base64 so the file is self-contained. Run without `--directions` to get a placeholder scaffold.

Without Node, write the same layout directly as an HTML artifact. The generator loads Google Fonts for every font named in the directions.

The proposal document itself carries Avera Co branding from the official tokens (see the `avera-brand` skill): Onyx `#0F0F0F` ink, Avera Green `#01452C` accents, White `#FEFEFE` / `#F0F0F0` surfaces, Silver `#E8E8E8` borders, muted `#636363`, Poppins headings, Oxygen body, 6px radius. They sit in a config block at the top of `generate.js` labelled **Avera brand values: confirm against the Avera brand guide**; override with `--brand-json` only if the tokens change. Green stays an accent, never a page or header fill. Tech on Demand's blue palette and Playfair/Inter fonts are retired.

The three directions are the client's options, not Avera's brand. Don't let Avera colours leak into them.

### Step 4: Export and share

- **PDF**: headless Chrome or Playwright `page.pdf()` on the HTML file, A4, backgrounds on.
- **Store**: save to the client's folder via the Google Drive or Microsoft 365 (SharePoint) connector if connected. Name it `Client - Design Refresh Proposal - Month Year.pdf`. Ask the user which folder if it isn't obvious; don't guess.
- If no storage connector is available, give the user the files.

Send-off message for the user to pass on:

```
Design proposal ready.

01 [Direction 1]: [vibe]
02 [Direction 2]: [vibe]
03 [Direction 3]: [vibe]

[link]

Which direction feels right?
```

## Phase 3: Direction pick

Wait for the client to choose. Don't proceed on a guess.

## Phase 4: Brief

Produce a one-page direction brief (Claude Doc, or Google Doc / Word file in the client folder):

- Direction name and one-line vibe
- Palette: 5 swatches with hex and role (primary, accent, bg, text, surface)
- Typography: heading and body fonts with sizing guidance
- Mood: 2 to 3 sentences
- What it is NOT: rejected directions, things to avoid
- Brand assets in play

## Phase 5: Sitemap

Map every page in scope. Typical small-business site:

```
Home
Services (overview)
  Individual service pages if needed
About / Team
Contact
Optional: Blog, Case Studies, Testimonials
```

Confirm scope with the client. Don't assume.

## Phase 6: Copy

Write in the chosen direction's tone. Per page:

- **Hero**: H1 (10 words max), subheadline (1 to 2 sentences), primary CTA label
- **Value props**: 3 to 4 short problem-to-solution statements
- **Social proof**: testimonial framing, stat callouts (real data only)
- **CTA sections**: secondary CTAs, trust copy
- **About**: brand story in the direction's tone
- **Contact**: friction-reducing microcopy

Store alongside the brief.

## Phase 7: Design prompt

Write a build-ready design spec (XML or Markdown) from the brief, with real values, not tokens:

- Colours from the chosen direction and brand
- Typography pairing and scale
- Component styling (buttons, cards, inputs)
- Tone
- What it is NOT

Save as `design-prompt-client-date.xml` next to the other files. Optionally generate mockup images from it to validate with the client before building.

## UI replication (screenshot to code)

When the job is to copy an existing design exactly rather than create one, use `${CLAUDE_PLUGIN_ROOT}/skills/design-proposal/prompts/ui-replication.md` with the screenshot. No creative decisions; match everything.

## Phase 7B: Section design

Take the locked brief (Phase 4) and final copy (Phase 6) and produce each page section as a standalone HTML file for review.

Typical sections:

| Section | Key elements |
|---|---|
| Hero | H1, subheadline, primary CTA, background treatment |
| Social proof | Quotes, ratings, client logos |
| Services grid | Cards or grid, icons or imagery |
| Value props | Problem-to-solution statements |
| About snippet | Brand story, team photo treatment |
| CTA banner | Secondary CTA, trust copy |
| Footer | Nav, contact, legal |

Rules:
- **Standalone**: one self-contained HTML file per section, inline CSS, no external dependencies beyond web fonts.
- **Brand fidelity**: exact hex codes, fonts and tone from the brief.
- **Responsive**: check at 1280px and 390px.
- **Real copy only**: no lorem ipsum.
- **Naming**: `sections/client-section-date.html`, e.g. `sections/acme-hero-2026-11-07.html`.
- Publish each section as an artifact or send a screenshot so the client can review it.

Review flow:
1. Produce one section at a time.
2. Get an explicit approve, change or reject.
3. Revise and resend before moving on.
4. Track approval status. Don't start Phase 8 until all sections are approved.

If a section doesn't apply, flag it ("Skipping testimonials: none yet. Agree?") and get confirmation. Note skipped sections in the build handoff.

Avoid:
- Skipping straight to build
- Bundling sections into one file
- Placeholder copy
- Building while any section is pending
- Silently dropping sections

## Phase 8: Build

Inputs: approved section files, design prompt, copy doc. Build the site (or hand these to whoever builds it), then review against the brief, edit copy, QA before launch, and get sign-off. Avera usually shares progress with clients as Vercel preview links.

## Phone shell spec (mobile screenshots in the proposal)

- `border-radius: 28px` (44px clips screenshots)
- `border: 3px solid #3A3A3C`
- `box-shadow: none`
- No notch or Dynamic Island
- Screen: `border-radius: 26px`, `display: block`

Apply shadows in CSS, never baked into the PNG.
