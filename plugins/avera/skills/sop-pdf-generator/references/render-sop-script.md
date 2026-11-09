# render-sop.py

Renders a branded Avera Co SOP from markdown to HTML/PDF.

The plugin directory accepts only Markdown, text, JSON, YAML and images, so this script is stored here as a fenced block. Write it to a working file before running it:

```bash
sed -n '/^````python$/,/^````$/{//!p}' ${CLAUDE_PLUGIN_ROOT}/skills/sop-pdf-generator/references/render-sop-script.md > render-sop.py
```

Edit the copy if a value needs changing; never edit this reference for a one-off run.

````python
"""
SOP PDF Generator: branded Avera Co PDFs from markdown.

Usage:
    python3 render-sop.py input.md output.pdf --title "Title" --owner "Name" --category "Ops"
    python3 render-sop.py input.md output.html --html-only
"""

import argparse
import json
import re
import sys
from pathlib import Path
from datetime import datetime

# ═════════════════════════════════════════════════════════════════════════════
# Avera brand values: confirm against the Avera brand guide
# Official Avera Co tokens v1.0 (see the avera-brand skill,
# references/avera-tokens-v1.0.md). Onyx and White surfaces only; Green is for
# accents, rules and heading accents, never large fills. Override per run with
# --brand-json if the tokens change.
# ═════════════════════════════════════════════════════════════════════════════
BRAND = {
    "name": "Avera Co",
    "accent": "#01452C",       # Avera Green: section labels, links, note box rules
    "dark": "#0F0F0F",         # Onyx: cover background, table headers, body ink
    "light": "#F0F0F0",        # White: text on the dark cover
    "rule": "#D6D6D6",         # Silver: dividers and table rules
    "white": "#FEFEFE",        # White: page background
    "font_heading": "Poppins",     # display / headings
    "font_accent": "Poppins",      # small caps subheadings, table headers
    "font_body": "Oxygen",         # body
}
# ═════════════════════════════════════════════════════════════════════════════

HEX_RE = re.compile(r"^#[0-9A-Fa-f]{6}$")


def check_brand(brand: dict) -> None:
    missing = [k for k, v in brand.items() if str(v).startswith("AVERA_")]
    if missing:
        sys.exit(
            "Avera brand values not set: " + ", ".join(missing) + ".\n"
            "Set them from the Avera brand guide in the Company brain, either in the BRAND "
            "block at the top of render-sop.py or with --brand-json brand.json."
        )
    for key in ("accent", "dark", "light", "rule", "white"):
        if not HEX_RE.match(str(brand[key])):
            sys.exit(f"Brand value {key} must be a #RRGGBB hex colour, got {brand[key]!r}")


def font_link(brand: dict) -> str:
    families = []
    for key in ("font_heading", "font_accent", "font_body"):
        weights = "400;700" if brand[key] == "Oxygen" else "300;400;500;600;700"
        fam = "family=" + brand[key].replace(" ", "+") + ":wght@" + weights
        if fam not in families:
            families.append(fam)
    return "https://fonts.googleapis.com/css2?" + "&".join(families) + "&display=swap"


def _rgb(hex_colour: str) -> str:
    h = hex_colour.lstrip("#")
    return ",".join(str(int(h[i:i + 2], 16)) for i in (0, 2, 4))


CSS_TEMPLATE = """
*,*::before,*::after{{box-sizing:border-box;margin:0;padding:0}}
:root{{--brand-accent:{accent};--brand-dark:{dark};--brand-light:{light};--brand-rule:{rule};--white:{white};}}
body{{font-family:'{font_body}',sans-serif;background:{white};color:{dark};-webkit-font-smoothing:antialiased;font-size:13px;line-height:1.7}}
.cover{{min-height:100vh;background:{dark};display:flex;flex-direction:column;justify-content:center;padding:64px;position:relative;overflow:hidden;page-break-after:always}}
.cover::before{{content:'';position:absolute;inset:0;background:radial-gradient(ellipse at 70% 30%, rgba({accent_rgb},0.15) 0%, transparent 60%);pointer-events:none}}
.cover-top{{display:flex;align-items:center;gap:16px;margin-bottom:auto;}}
.cover-tag{{font-size:10px;letter-spacing:.2em;text-transform:uppercase;color:rgba({light_rgb},0.5);font-family:'{font_body}',sans-serif;}}
.cover-center{{margin-top:auto;margin-bottom:auto;}}
.cover-eyebrow{{font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:rgba({light_rgb},0.4);margin-bottom:20px;font-family:'{font_body}',sans-serif}}
.cover-title{{font-family:'{font_heading}',sans-serif;font-size:64px;font-weight:600;color:{light};line-height:1.05;margin-bottom:16px}}
.cover-title em{{font-style:italic;color:{light}}}
.cover-sub{{font-size:15px;color:rgba({light_rgb},0.55);max-width:480px;line-height:1.7;margin-bottom:48px}}
.cover-meta{{display:flex;gap:48px;padding-top:32px;border-top:1px solid rgba(255,255,255,0.08)}}
.cover-meta-item{{color:rgba({light_rgb},0.45);font-size:12px}}
.cover-meta-item strong{{display:block;color:rgba({light_rgb},0.7);font-size:11px;letter-spacing:.1em;text-transform:uppercase;margin-bottom:4px;font-weight:500}}
.content{{padding:48px 64px 0}}
.section{{padding:40px 0;border-bottom:1px solid {rule};page-break-inside:avoid}}
.section:last-child{{border-bottom:none}}
.section-label{{font-size:10px;letter-spacing:.2em;text-transform:uppercase;color:{accent};margin-bottom:16px;font-weight:600}}
.section h2{{font-family:'{font_heading}',sans-serif;font-size:36px;font-weight:600;color:{dark};line-height:1.15;margin-bottom:20px}}
.section h3{{font-family:'{font_accent}',sans-serif;font-size:14px;font-weight:700;color:{dark};margin-bottom:12px;letter-spacing:.02em;text-transform:uppercase}}
.section p{{font-size:13px;color:#0F0F0F;margin-bottom:12px}}
.section ol,.section ul{{margin-left:20px;margin-bottom:16px;font-size:13px;color:#0F0F0F}}
.section li{{margin-bottom:8px}}
.steps{{display:flex;flex-direction:column;gap:16px;margin-bottom:24px}}
.step{{display:flex;align-items:flex-start;gap:16px}}
.step-num{{flex-shrink:0;width:28px;height:28px;border-radius:50%;background:{accent};color:#fff;font-family:'{font_accent}',sans-serif;font-size:13px;font-weight:700;display:flex;align-items:center;justify-content:center;line-height:1;}}
.step-body{{font-size:13px;color:#0F0F0F}}
.step-body strong{{color:{dark}}}
.holiday-table{{width:100%;border-collapse:collapse;margin-bottom:24px;font-size:12px}}
.holiday-table th{{background:{dark};color:{light};text-align:left;padding:10px 14px;font-family:'{font_accent}',sans-serif;font-size:10px;letter-spacing:.15em;text-transform:uppercase;font-weight:600}}
.holiday-table td{{padding:8px 14px;border-bottom:1px solid {rule};color:#0F0F0F}}
.holiday-table tr:nth-child(even){{background:rgba({accent_rgb},0.02)}}
.note-box{{background:rgba({accent_rgb},0.04);border-left:3px solid {accent};padding:16px 20px;margin-bottom:20px;border-radius:0 6px 6px 0}}
.note-box p{{margin:0;font-size:13px;color:#0F0F0F}}
.note-box strong{{color:{accent};font-weight:600}}
.checklist{{display:grid;grid-template-columns:1fr 1fr;gap:6px 28px;margin-bottom:24px}}
.checklist-item{{display:flex;align-items:center;gap:10px;font-size:12px;color:#0F0F0F;padding:4px 0}}
.checkbox{{width:14px;height:14px;border:1.5px solid {accent};border-radius:3px;flex-shrink:0}}
.blank-row td{{color:#636363;font-style:italic}}
.escalation{{background:{dark};padding:24px 28px;border-radius:12px;margin-top:16px}}
.escalation p{{margin:0;color:rgba({light_rgb},0.7);font-size:13px}}
.escalation strong{{color:{light}}}
.page-footer{{margin-top:40px;padding:20px 64px;border-top:1px solid {rule};display:flex;justify-content:space-between;align-items:center;font-size:10px;color:#636363;}}
@media print{{body{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}}}
"""


# ── Markdown → HTML ─────────────────────────────────────────────────────────

def parse_frontmatter(md_text: str) -> tuple[dict, str]:
    """Extract YAML-like frontmatter from markdown."""
    fm = {}
    if md_text.startswith("---"):
        parts = md_text.split("---", 2)
        if len(parts) >= 3:
            for line in parts[1].strip().splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    fm[k.strip()] = v.strip().strip('"').strip("'")
            return fm, parts[2].strip()
    return fm, md_text


def md_to_html(md: str) -> str:
    """Convert markdown to HTML with SOP styling."""
    lines = md.splitlines()
    html_lines = []
    in_table = False
    table_rows = []
    in_list = False
    list_items = []
    list_ordered = False

    def flush_table():
        nonlocal in_table, table_rows
        if not table_rows:
            return
        html_lines.append('<table class="holiday-table">')
        html_lines.append("<thead><tr>" + "".join(f"<th>{c}</th>" for c in table_rows[0]) + "</tr></thead>")
        html_lines.append("<tbody>")
        for row in table_rows[1:]:
            html_lines.append("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>")
        html_lines.append("</tbody></table>")
        in_table = False
        table_rows = []

    def flush_list():
        nonlocal in_list, list_items, list_ordered
        if not list_items:
            return
        tag = "ol" if list_ordered else "ul"
        html_lines.append(f"<{tag}>")
        for item in list_items:
            html_lines.append(f"<li>{item}</li>")
        html_lines.append(f"</{tag}>")
        in_list = False
        list_items = []
        list_ordered = False

    for raw in lines:
        line = raw.rstrip()
        if not line:
            if in_table:
                flush_table()
            if in_list:
                flush_list()
            html_lines.append("")
            continue

        # Note / warning blocks
        if line.startswith("> "):
            note_text = line[2:]
            html_lines.append(f'<div class="note-box"><p>{inline_md(note_text)}</p></div>')
            continue

        # Table
        if "|" in line:
            if not in_table:
                in_table = True
                table_rows = []
            cells = [c.strip() for c in line.split("|")]
            cells = [c for c in cells if c or c == ""]
            if cells and not all(set(c) <= set("-|: ") for c in cells):
                table_rows.append(cells)
            continue
        elif in_table:
            flush_table()

        # Headers
        if line.startswith("# "):
            if in_list:
                flush_list()
            html_lines.append(f'<div class="section"><div class="section-label">Section</div><h2>{inline_md(line[2:])}</h2>')
            continue
        if line.startswith("## "):
            if in_list:
                flush_list()
            html_lines.append(f'<h3>{inline_md(line[3:])}</h3>')
            continue
        if line.startswith("### "):
            if in_list:
                flush_list()
            html_lines.append(f'<h3>{inline_md(line[4:])}</h3>')
            continue

        # Ordered list
        match = re.match(r"^(\d+)\.\s+(.*)", line)
        if match:
            if not in_list:
                in_list = True
                list_ordered = True
                list_items = []
            list_items.append(inline_md(match.group(2)))
            continue

        # Unordered list
        if line.startswith("- ") or line.startswith("* "):
            if not in_list:
                in_list = True
                list_ordered = False
                list_items = []
            list_items.append(inline_md(line[2:]))
            continue

        if in_list:
            flush_list()

        # Paragraph
        html_lines.append(f"<p>{inline_md(line)}</p>")

    if in_table:
        flush_table()
    if in_list:
        flush_list()

    # Close any open section divs (simple heuristic)
    result = "\n".join(html_lines)
    # Add closing </div> for sections
    result = result.replace("</h2>", "</h2>")
    return result


def inline_md(text: str) -> str:
    """Convert inline markdown (bold, italic, links)."""
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*(.+?)\*", r"<em>\1</em>", text)
    text = re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2" style="color:' + BRAND["accent"] + '">\1</a>', text)
    return text


def build_html(content_html: str, title: str, owner: str, category: str) -> str:
    """Assemble full HTML document with cover page."""
    category = category or "Operations"
    owner = owner or "Team"
    now = datetime.now().strftime("%B %Y")

    cover_eyebrow = category
    cover_title = title
    cover_sub = "Standard Operating Procedure"

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<link href="{font_link(BRAND)}" rel="stylesheet">
<style>{CSS_TEMPLATE.format(accent_rgb=_rgb(BRAND["accent"]), light_rgb=_rgb(BRAND["light"]), **BRAND)}</style>
</head>
<body>
<div class="cover">
  <div class="cover-top"><div class="cover-tag">{BRAND['name']} · Standard Operating Procedure</div></div>
  <div class="cover-center">
    <div class="cover-eyebrow">{cover_eyebrow}</div>
    <h1 class="cover-title">{cover_title}</h1>
    <p class="cover-sub">{cover_sub}</p>
  </div>
  <div class="cover-meta">
    <div class="cover-meta-item"><strong>Owner</strong>{owner}</div>
    <div class="cover-meta-item"><strong>Last Updated</strong>{now}</div>
  </div>
</div>
<div class="content">
{content_html}
<div class="page-footer">
  <div>{BRAND['name']} · {title} SOP</div>
  <div>{now}</div>
</div>
</div>
</body>
</html>"""


# ── PDF Rendering ────────────────────────────────────────────────────────────

def render_pdf(html_path: Path, pdf_path: Path) -> None:
    """Render HTML to PDF using Playwright."""
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(f"file://{html_path.resolve()}")
        page.wait_for_load_state("networkidle")
        page.wait_for_timeout(2000)
        page.pdf(
            path=str(pdf_path),
            format="A4",
            print_background=True,
            margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
        )
        browser.close()


# ── Main ─────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="SOP PDF Generator")
    parser.add_argument("input", help="Input markdown file")
    parser.add_argument("output", help="Output PDF file")
    parser.add_argument("--title", default="", help="Cover page title")
    parser.add_argument("--owner", default="", help="SOP owner")
    parser.add_argument("--category", default="", help="Category label")
    parser.add_argument("--brand-json", default="", help="JSON file of BRAND values to override the block at the top")
    parser.add_argument("--html-only", action="store_true", help="Write the branded HTML only (no Playwright needed)")
    args = parser.parse_args()

    if args.brand_json:
        BRAND.update(json.loads(Path(args.brand_json).read_text(encoding="utf-8")))
    check_brand(BRAND)

    input_path = Path(args.input)
    output_path = Path(args.output)
    html_path = output_path if args.html_only else output_path.with_suffix(".html")

    if not input_path.exists():
        print(f"Error: {input_path} not found", file=sys.stderr)
        sys.exit(1)

    md_text = input_path.read_text(encoding="utf-8")
    fm, body = parse_frontmatter(md_text)

    title = args.title or fm.get("title", input_path.stem.replace("-", " ").title())
    owner = args.owner or fm.get("owner", "Team")
    category = args.category or fm.get("category", "Operations")

    content_html = md_to_html(body)
    html = build_html(content_html, title, owner, category)
    html_path.write_text(html, encoding="utf-8")

    if args.html_only:
        print(f"HTML saved: {html_path}")
        return

    render_pdf(html_path, output_path)
    print(f"PDF saved: {output_path}")

    # Clean up temp HTML
    html_path.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
````
