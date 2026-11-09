---
name: sop-pdf-generator
description: "Converts a markdown Standard Operating Procedure into a branded Avera Co PDF with a dark cover page, accent-colour headings, styled tables and note boxes. Use for \"brand this SOP\", \"SOP to PDF\", \"make a branded SOP\", \"create a PDF SOP for [person]\" or \"turn this markdown into a PDF\"."
---

# SOP PDF Generator

Turn a markdown SOP into a branded Avera Co PDF ready to hand to staff or clients.

## Output design

- Dark cover page with Avera Co branding, title, category, owner and month
- Accent-colour section labels and links
- Numbered and bulleted lists
- Poppins headings, Oxygen body
- Tables with dark header row and light striping
- Note boxes from `> ` blockquotes
- Footer with brand name, SOP title and date

## Brand values

The script uses the official Avera Co tokens (see the `avera-brand` skill): Onyx `#0F0F0F` cover and table headers, Avera Green `#01452C` for labels, links and rules, White `#F0F0F0` / `#FEFEFE` surfaces, Silver `#D6D6D6` rules, muted text `#636363`, Poppins headings and Oxygen body. They sit in one config block at the top of the script in `references/render-sop-script.md`, labelled **Avera brand values: confirm against the Avera brand guide**.

- If the tokens change, update that block or pass `--brand-json brand.json` with the keys `accent`, `dark`, `light`, `rule`, `white`, `font_heading`, `font_accent`, `font_body`.
- Green is for accents only. Never use it as a page, section or cover fill.
- The cover has no logo image. If the user wants one, use the approved SVG from Drive "Avera Co / 01 Brand" (green + white version on the black cover, no white container).
- Tech on Demand's blue palette and its old fonts are retired. Don't reintroduce them.

## Workflow

1. **Get the SOP.** Pasted markdown, a local file, or a doc fetched through the Google Drive or Microsoft 365 connector. If the source is a Google Doc or Word file, convert it to clean markdown first.
2. **Tidy the markdown** so the renderer picks up structure:
   - `# Heading` starts a section (label + large heading)
   - `## Subheading` / `### Subheading` become small caps headings
   - `1.` numbered lists for steps
   - `-` bullet lists
   - Pipe tables
   - `> Note: ...` or `> Warning: ...` for callouts
   - `**bold**`, `*italic*`, `[text](url)` inline
3. **Add frontmatter** (or pass flags):
   ```yaml
   ---
   title: Your SOP Title
   owner: Person Name
   category: Operations
   ---
   ```
4. **Render**: extract the script from `references/render-sop-script.md`, then run it:
   ```bash
   sed -n '/^````python$/,/^````$/{//!p}' ${CLAUDE_PLUGIN_ROOT}/skills/sop-pdf-generator/references/render-sop-script.md > render-sop.py
   python3 render-sop.py \
     input.md output.pdf \
     --title "SOP Title" --owner "Person Name" --category "Operations"
   ```
   Flags override frontmatter. Title defaults to the filename.
5. **Check the PDF.** Open or rasterise a page or two and confirm the cover, lists and tables look right before handing it over.
6. **Store it** where the user wants: upload through the Google Drive or SharePoint connector if available, otherwise give the user the file. Ask which folder; don't guess.

Edit the SOP text in the user's voice: short, plain, imperative steps, no em dashes.

## Without Playwright

Use `--html-only` to write the branded HTML instead of a PDF:

```bash
python3 render-sop.py input.md output.html --html-only
```

Then print to PDF from any browser (A4, backgrounds on, no margins), or publish it as an artifact for review.

## Prerequisites

- Python 3.10+
- For PDF: Python with Playwright and Chromium already available. If they are missing, tell the user and produce the HTML version instead; do not install software without their go-ahead.
- Internet access at render time (fonts load from Google Fonts)

## Troubleshooting

| Problem | Fix |
|---|---|
| `playwright` not found | Install it as above, or use `--html-only` |
| PDF has default fonts | No internet during render; fonts load from Google Fonts |
| Cover title is the filename | Pass `--title` or add `title:` to frontmatter |
| Steps not numbered | Start each step with `1.`, `2.` at the line start |
| Table looks broken | Check every row has the same number of `|` cells |
