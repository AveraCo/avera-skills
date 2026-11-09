---
name: avera-brand
description: "Avera Co's brand identity and design tokens (black and green palette, Poppins/Maitree/Oxygen type, logo rules, voice). Use whenever making anything branded for Avera Co: documents, proposals, PDFs, invoices, social graphics, websites, slides, or when asked \"what are our brand colours/fonts\"."
---

# Avera Co brand

Avera Co (averaco.com.au) is the business brand. Technology on Demand is the parent company; "Tech on Demand" was the old trading brand and its blue/white palette, Playfair/Inter fonts and residential-tech positioning are **retired**. Never use them for Avera work.

The full guides live on Google Drive in **Avera Co / 01 Brand** (Brand Identity Guide V1.0 FINAL, Design System, logo SVGs, webfonts, tokens). Search the company brain for "Avera brand" for history and decisions. Exact tokens are in `references/avera-tokens-v1.0.md`.

## Palette

| Name | Hex | Use |
|---|---|---|
| Onyx (black) | `#0F0F0F` | Text, dark-mode surfaces, strong borders, covers |
| Green | `#01452C` | Actions, links, highlights, rules, focus, small accents |
| Green hover / active | `#013D27` / `#013421` | Button states |
| White | `#F0F0F0` (elevated `#FEFEFE`) | Light-mode surfaces |
| Silver | `#A3A3A3` (subtle `#D6D6D6`, `#E8E8E8`) | Borders, structure, disabled |
| Muted text | `#636363` | Secondary text |
| Error | `#8A2C2C` | Error states only (from the Design System; not in the CSS tokens) |
| Gold | `#E2C044` | Rare, explicitly approved special accent only. Never in logos or routine UI |

Rules:
- Backgrounds/surfaces are only Onyx or White (off-white/charcoal nested surfaces allowed for depth). One continuous mode per page: don't alternate black and white bands.
- Green never fills a page, section, card, header or nav surface. It is an accent.
- Gold: off by default.

## Typography

- Display / headings: **Poppins** (600/700). Bold, commanding, used with restraint.
- Editorial accent: **Maitree** (serif), sparingly.
- Body / UI: **Oxygen** (400).
- Hierarchy from size and spacing before colour or weight. Left aligned, short line lengths (55–75ch), generous whitespace, no centred paragraphs.

## Logo

Four forms (icon, wide, tall, text-only) × four colourways only: Green + Black on White (default, wide), Green + White on Black, Black on White, White on Black. No green-and-gold, stretching, effects, outlines, containers or rebuilt wordmarks. Minimums: wide 120px/32mm, text-only 96px/25mm, tall 80px/22mm, icon 24px/8mm.

## Shape and layout

- Radius 6px default, 12px for elevated panels/modals, pills only for tags/status. No big soft SaaS radii.
- 8px spacing scale. One- and two-column layouts by default; three columns only for short equal-weight items. Avoid card soup.
- Inspiration: Vercel-style editorial restraint, adapted for a local service business.

## Messaging and voice

- Tagline: "A more connected way to work". Line: "From found to paid".
- Pillars: **Get Found** (websites, Google Business Profile, socials), **Get Booked**, **Get Paid**.
- Positioning: Avera Co is a marketing agency for local service businesses. We help them get found (websites, Google Business Profile, social media management, local SEO), get booked and get paid, with the business systems behind that. Avera does not do residential tech support.
- Voice: minimal, short, to the point. Plain Australian English. No em dashes. No hype, no AI-sounding filler.

## When producing branded output

1. Use the palette and fonts above (or the CSS tokens directly for web work).
2. If a deliverable needs a logo file, ask for or fetch the approved SVG from Drive (Avera Co / 01 Brand); never redraw it.
3. If an older template or reference still shows Tech on Demand colours or fonts, replace them with these values.
