# generate.js

Generates the 3-direction HTML moodboard for a design proposal.

The plugin directory accepts only Markdown, text, JSON, YAML and images, so this script is stored here as a fenced block. Write it to a working file before running it:

```bash
sed -n '/^````javascript$/,/^````$/{//!p}' ${CLAUDE_PLUGIN_ROOT}/skills/design-proposal/references/generate-script.md > generate.js
```

Edit the copy if a value needs changing; never edit this reference for a one-off run.

````javascript
/**
 * design-proposal: Generate a 3-direction HTML moodboard
 *
 * Usage:
 *   node generate.js --topic "website refresh" [--client "Client"] [--prepared-by "Avera Co"]
 *                    [--brand-json brand.json] [--output out.html]
 *
 * Outputs a self-contained HTML moodboard to stdout or --output path.
 * Directions and palettes are passed in via --directions (JSON string).
 * If no --directions, generates a placeholder scaffold.
 */

'use strict';
const fs = require('fs');

// ═══════════════════════════════════════════════════════════════════════════
// Avera brand values: confirm against the Avera brand guide
// Official Avera Co tokens v1.0 (see the avera-brand skill). These style the
// proposal document itself (header, labels, footer), not the client
// directions. Onyx/White surfaces only; Green for accents, never large fills.
// Override with --brand-json brand.json if the tokens change.
// ═══════════════════════════════════════════════════════════════════════════
const AVERA_BRAND = {
  black: '#0F0F0F',        // Onyx: ink, header text
  green: '#01452C',        // Avera Green: accents, direction numbers
  white: '#FEFEFE',        // page background
  surface: '#F0F0F0',      // panels
  border: '#E8E8E8',       // Silver: borders, dividers
  muted: '#636363',        // muted text
  headingFont: 'Poppins',  // display / headings
  font: 'Oxygen',          // body
};
// ═══════════════════════════════════════════════════════════════════════════

function resolveBrand(overridePath) {
  const brand = { ...AVERA_BRAND };
  if (overridePath) Object.assign(brand, JSON.parse(fs.readFileSync(overridePath, 'utf8')));
  return brand;
}

function parseArgs(argv) {
  const args = argv.slice(2);
  const get = (flag) => {
    const inline = args.find(a => a.startsWith(`${flag}=`));
    if (inline) return inline.slice(flag.length + 1);
    const idx = args.indexOf(flag);
    if (idx > -1 && args[idx + 1]) return args[idx + 1];
    return null;
  };
  return {
    topic: get('--topic') || 'Website Redesign',
    output: get('--output') || null,
    directions: get('--directions') ? JSON.parse(get('--directions')) : null,
    preparedBy: get('--prepared-by') || 'Avera Co',
    client: get('--client') || '',
    brandJson: get('--brand-json'),
  };
}

function buildHtml(topic, directions, preparedBy, client, brand) {
  // Load the brand fonts plus every font named in the directions.
  // One <link> per family so a bad name or weight can't break the others.
  // Brand weights are known-valid; direction fonts load their default weight.
  const brandWeights = { Poppins: '400;600;700', Oxygen: '300;400;700' };
  const names = new Set([brand.headingFont, brand.font]);
  directions.forEach(d => { names.add(d.fonts.heading.name); names.add(d.fonts.body.name); });
  const fontLinks = [...names].map(n => {
    const w = brandWeights[n] ? `:wght@${brandWeights[n]}` : '';
    return `<link href="https://fonts.googleapis.com/css2?family=${n.replace(/ /g, '+')}${w}&display=swap" rel="stylesheet">`;
  }).join('\n  ');
  const date = new Date().toLocaleDateString('en-AU', { day: 'numeric', month: 'long', year: 'numeric' });

  const directionHtml = directions.map((d, i) => {
    const swatches = d.palette.map(c => `
      <div class="swatch" style="background:${c.hex}" title="${c.name}">
        <span class="swatch-label">${c.hex}</span>
      </div>`).join('');

    const screenshots = (d.screenshots || []).map(s => {
      if (s.startsWith('data:') || s.startsWith('http')) {
        return `<div class="ref-img"><img src="${s}" alt="reference" /></div>`;
      }
      // base64 without prefix
      return `<div class="ref-img"><img src="data:image/jpeg;base64,${s}" alt="reference" /></div>`;
    }).join('');

    return `
    <section class="direction" id="dir-${i+1}">
      <div class="dir-header">
        <span class="dir-num">0${i+1}</span>
        <div>
          <h2 class="dir-name">${d.name}</h2>
          <p class="dir-vibe">${d.vibe}</p>
        </div>
      </div>

      <div class="dir-body">
        <div class="dir-left">
          <div class="section-label">Colour Palette</div>
          <div class="palette">${swatches}</div>

          <div class="section-label" style="margin-top:2rem">Typography</div>
          <div class="type-demo">
            <div class="type-heading" style="font-family:${d.fonts.heading.family}">${d.fonts.heading.name}</div>
            <div class="type-body" style="font-family:${d.fonts.body.family}">${d.fonts.body.name}</div>
            <div class="type-sample" style="font-family:${d.fonts.heading.family}">Aa Bb Cc 123</div>
            <div class="type-sample body" style="font-family:${d.fonts.body.family}">The quick brown fox jumps over the lazy dog.</div>
          </div>

          <div class="section-label" style="margin-top:2rem">Direction</div>
          <p class="mood-text">${d.mood}</p>
        </div>

        <div class="dir-right">
          <div class="section-label">References</div>
          <div class="refs">${screenshots || '<div class="ref-placeholder">Screenshots embedded at runtime</div>'}</div>
        </div>
      </div>
    </section>`;
  }).join('\n    <div class="divider"></div>\n');

  return `<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Design Proposal: ${topic}</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  ${fontLinks}
  <style>
    *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
    :root {
      --bg: ${brand.white};
      --surface: ${brand.surface};
      --ink: ${brand.black};
      --ink-muted: ${brand.muted};
      --accent: ${brand.green};
      --border: ${brand.border};
      --radius: 6px;
    }
    body { background: var(--bg); color: var(--ink); font-family: '${brand.font}', system-ui, sans-serif; min-height: 100vh; }

    /* Header */
    .header { padding: 3rem 4rem 2rem; border-bottom: 1px solid var(--border); display: flex; justify-content: space-between; align-items: flex-end; }
    .header-label { font-size: 0.7rem; letter-spacing: 0.15em; text-transform: uppercase; color: var(--ink-muted); margin-bottom: 0.5rem; }
    .header h1 { font-size: 2rem; font-weight: 600; font-family: '${brand.headingFont}', sans-serif; letter-spacing: -0.02em; }
    .header-meta { text-align: right; font-size: 0.8rem; color: var(--ink-muted); line-height: 1.8; }

    /* Directions */
    .direction { padding: 3.5rem 4rem; }
    .dir-header { display: flex; align-items: flex-start; gap: 1.5rem; margin-bottom: 2.5rem; }
    .dir-num { font-size: 3.5rem; font-weight: 600; color: var(--accent); font-family: '${brand.headingFont}', sans-serif; line-height: 1; flex-shrink: 0; }
    .dir-name { font-size: 1.6rem; font-weight: 600; font-family: '${brand.headingFont}', sans-serif; letter-spacing: -0.02em; margin-bottom: 0.3rem; }
    .dir-vibe { font-size: 0.9rem; color: var(--ink-muted); font-style: italic; }

    .dir-body { display: grid; grid-template-columns: 340px 1fr; gap: 3rem; }
    .dir-left { display: flex; flex-direction: column; }
    .dir-right { }

    .section-label { font-size: 0.65rem; letter-spacing: 0.15em; text-transform: uppercase; color: var(--ink-muted); margin-bottom: 0.75rem; }

    /* Palette */
    .palette { display: flex; gap: 0.5rem; height: 56px; }
    .swatch { flex: 1; border-radius: 6px; position: relative; cursor: default; transition: flex 0.2s; }
    .swatch:hover { flex: 2; }
    .swatch-label { position: absolute; bottom: 6px; left: 50%; transform: translateX(-50%); font-size: 0.6rem; color: rgba(255,255,255,0.85); white-space: nowrap; font-family: monospace; text-shadow: 0 1px 2px rgba(0,0,0,0.4); opacity: 0; transition: opacity 0.2s; }
    .swatch:hover .swatch-label { opacity: 1; }

    /* Typography */
    .type-demo { background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius); padding: 1.25rem; }
    .type-heading { font-size: 1.1rem; font-weight: 500; margin-bottom: 0.2rem; }
    .type-body { font-size: 0.75rem; color: var(--ink-muted); margin-bottom: 0.75rem; }
    .type-sample { font-size: 1.4rem; font-weight: 400; margin-bottom: 0.25rem; }
    .type-sample.body { font-size: 0.8rem; color: var(--ink-muted); line-height: 1.6; }

    /* Mood */
    .mood-text { font-size: 0.88rem; line-height: 1.75; color: var(--ink-muted); }

    /* References */
    .refs { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 1rem; }
    .ref-img { border-radius: var(--radius); overflow: hidden; border: 1px solid var(--border); aspect-ratio: 16/10; background: var(--border); }
    .ref-img img { width: 100%; height: 100%; object-fit: cover; object-position: top; display: block; }
    .ref-placeholder { height: 160px; border: 1px dashed var(--border); border-radius: var(--radius); display: flex; align-items: center; justify-content: center; font-size: 0.8rem; color: var(--ink-muted); }

    .divider { height: 1px; background: var(--border); margin: 0 4rem; }

    /* Footer */
    .footer { padding: 2rem 4rem; border-top: 1px solid var(--border); display: flex; justify-content: space-between; align-items: center; font-size: 0.75rem; color: var(--ink-muted); }

    @media (max-width: 900px) {
      .header, .direction { padding: 2rem; }
      .dir-body { grid-template-columns: 1fr; }
      .divider { margin: 0 2rem; }
    }
  </style>
</head>
<body>
  <header class="header">
    <div>
      <div class="header-label">Design Proposal</div>
      <h1>${topic}</h1>
    </div>
    <div class="header-meta">
      <div>3 Design Directions</div>
      <div>${date}</div>
      <div>Prepared by ${preparedBy}</div>
    </div>
  </header>

  <main>
    ${directionHtml}
  </main>

  <footer class="footer">
    <span>${client ? client + ' / ' : ''}${preparedBy}. Confidential</span>
    <span>Review all 3 directions and share which resonates</span>
  </footer>
</body>
</html>`;
}

const { topic, output, directions: inDirs, preparedBy, client, brandJson } = parseArgs(process.argv);
const brand = resolveBrand(brandJson);

// Default scaffold directions if none provided
const directions = inDirs || [
  {
    name: "Editorial Minimal",
    vibe: "Clean, confident, lots of breathing room",
    palette: [
      { hex: "#F7F5F2", name: "Warm White" },
      { hex: "#1A1A1A", name: "Deep Black" },
      { hex: "#C9B99A", name: "Sand" },
      { hex: "#E5E2DC", name: "Stone" },
      { hex: "#8B7355", name: "Tobacco" }
    ],
    fonts: { heading: { name: "Libre Baskerville", family: "'Libre Baskerville', serif" }, body: { name: "Work Sans", family: "'Work Sans', sans-serif" } },
    mood: "Stripped back to what matters. Strong typographic hierarchy, generous white space, and a warm neutral palette that signals confidence without noise. For brands that let their work speak.",
    screenshots: []
  },
  {
    name: "Bold Modern",
    vibe: "High contrast, energetic, unapologetic",
    palette: [
      { hex: "#0A0A0A", name: "Void" },
      { hex: "#FF4D00", name: "Ember" },
      { hex: "#F5F5F5", name: "Off White" },
      { hex: "#1E1E1E", name: "Charcoal" },
      { hex: "#FFEDE6", name: "Blush" }
    ],
    fonts: { heading: { name: "Space Grotesk", family: "'Space Grotesk', sans-serif" }, body: { name: "IBM Plex Sans", family: "'IBM Plex Sans', sans-serif" } },
    mood: "Punchy and direct. Dark backgrounds with high-contrast type and a single vibrant accent. The kind of site that makes you stop scrolling. Works for brands that want to own the room.",
    screenshots: []
  },
  {
    name: "Soft Studio",
    vibe: "Warm, creative, approachable",
    palette: [
      { hex: "#FAF7F4", name: "Cream" },
      { hex: "#3D3530", name: "Dark Espresso" },
      { hex: "#E8D5C4", name: "Peach Dust" },
      { hex: "#B5977E", name: "Clay" },
      { hex: "#7A6456", name: "Bark" }
    ],
    fonts: { heading: { name: "Fraunces", family: "'Fraunces', serif" }, body: { name: "Sora", family: "'Sora', sans-serif" } },
    mood: "Warm and human. Earthy tones, organic shapes, and a serif headline font that feels handcrafted. For teams who want their site to feel like a studio, not a SaaS dashboard.",
    screenshots: []
  }
];

const html = buildHtml(topic, directions, preparedBy, client, brand);

if (output) {
  fs.writeFileSync(output, html, 'utf8');
  console.log(output);
} else {
  process.stdout.write(html);
}
````
