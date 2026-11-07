---
name: content-asset-creator
description: "Builds branded, self-contained HTML content assets (reports, landing pages, comparison sheets, one-pagers) for Avera Co or its clients from structured content. Use when asked for a lead magnet, industry report, one-pager, comparison sheet, landing page asset, or printable PDF-ready page."
metadata:
  version: 2.0.0
---

# Content Asset Creator

Turn structured content into a clean, branded page: a report, landing page, comparison sheet or one-pager. Output a single self-contained HTML file that can be hosted or printed to PDF. When working in claude.ai, publish it as an artifact so the user can view and share it.

## Inputs

- **Asset type** (required): `report`, `landing-page`, `comparison`, `one-pager`.
- **Content** (required): title, sections, stats, narrative, CTA. Ask for anything missing.
- **Brand** (optional): for Avera Co, follow the `avera-brand` skill for palette, fonts, logo and tone (Onyx black with white/silver neutrals, green as an accent only, never a large fill). Never use the retired Tech on Demand blue palette or Playfair/Inter fonts. Take exact values from that skill rather than restating them here. For a client, ask for their brand or read it from their site. Never guess colours or fonts; use neutral defaults and say so if no brand source exists.
- **Destination:** artifact, HTML file, or both.

## Asset types

### Report (2 to 3 pages)
Data-forward. Lead stat, narrative sections, stat grid, comparison table, CTA.

### Landing page
One page: headline, value points, proof, a single CTA (booking link, contact, or email capture).

### Comparison
Side-by-side: two options, approaches or plans, with clear rows and a recommendation.

### One-pager
Dense quick reference: a checklist, how-to, or service summary.

## Content structure

Describe the content as sections before building:

```yaml
type: one-pager
title: "[Title]"
subtitle: "[One line]"
brand:
  name: "[Avera Co or client]"
  primary_color: "[from the avera-brand skill, or the client brand]"
  accent_color: "[from the avera-brand skill, or the client brand]"
  font: "[from the avera-brand skill, or the client brand]"
  logo_url: "[from the avera-brand skill, or the client brand]"
sections:
  - type: hero-stat
    stat: "[number]"
    label: "[what it means]"
    source: "[real source]"
  - type: narrative
    title: "[Heading]"
    body: "[Copy]"
  - type: stat-grid
    stats:
      - { value: "[x]", label: "[label]" }
  - type: comparison-table
    headers: ["", "Option A", "Option B"]
    rows:
      - ["[row]", "[a]", "[b]"]
  - type: cta
    headline: "[Headline]"
    body: "[One line]"
    button_text: "[Action]"
    button_url: "[URL]"
footer:
  text: "[Footer, sources]"
```

Section types: `hero-stat`, `narrative`, `stat-grid`, `comparison-table`, `chart` (inline SVG or CSS), `photo` (real image with caption), `cta`, `footer`.

## Build

1. Confirm content and brand.
2. Write one HTML file with all styles inline or in a `<style>` block. Use system fonts or Google Fonts only. No build step.
3. Build charts with inline SVG or CSS.
4. Add print styles so it prints cleanly to PDF:

```css
@media print {
  .page-break { page-break-before: always; }
  body { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
}
```

5. Add Open Graph meta tags (title, description, image) for pages that will be shared.
6. Make it work on a phone: single column below ~640px, no horizontal scroll.
7. Save the file where the user asks, or publish as an artifact.
8. For a PDF, tell the user to open it in a browser and print to PDF, or convert it with a local tool if one is available.

## Avera rules

- Copy is minimal, short and to the point. Apply the `unslop-writing` and `stop-slop` skills. No em dashes.
- Prefer genuine photos of real work over decorative graphics, icons and stock imagery.
- Use the taglines "A more connected way to work" or "From found to paid" only where they fit; never Tech on Demand taglines.
- Frame Avera assets around **Get Found, Get Booked, Get Paid** where it fits.
- Never invent stats, prices, testimonials or client results. Every stat needs a source line. Leave a visible placeholder if the user has not supplied one.

## Tips

- Keep reports to 2 or 3 pages. Busy owners will not read more.
- Lead with the most useful or surprising real number.
- One takeaway per section.
- The CTA should follow from the content, not feel bolted on.
- Test print preview before sending a PDF.
