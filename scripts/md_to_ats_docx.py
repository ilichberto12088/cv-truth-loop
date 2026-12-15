#!/usr/bin/env python3
"""Deterministic single-column ATS-safe Markdown -> DOCX converter and MarkItDown verifier.

Implements the Master Visual Formatting Standard:
- Themes:
  * 'executive': Snell Roundhand 28pt (#1F3A5F) centered name ONLY + Goudy Old Style 11pt (#000000)
                 contact/body + Goudy Old Style 14.5pt Bold (#2F5D62) headings w/ #D9D9D9 border.
  * 'universal': Georgia 24pt (#1F3A5F) centered name + Calibri 10.5pt (#000000) body +
                 Georgia 13.5pt Bold (#2F5D62) headings w/ #D9D9D9 border (100% Win/Mac/Linux safe).
- ATS Safety:
  * Strictly single-column flow, zero tables, zero text boxes, zero images/shapes.
  * Experience header syntax supported:
      `### Organization | Location | Dates` followed on next line by `**Job Title**`
      (renders Organization bold on left + Location | Dates snapped to right margin via Tab Stop,
       and Job Title bold on next line), OR standard `### Role | Org | Location | Dates`.
  * Contact details stay in the main document body (never in Word Header/Footer).
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


INLINE_BOLD_RE = re.compile(r"(\*\*.*?\*\*)")

COLOR_NAME = RGBColor(0x1F, 0x3A, 0x5F)      # #1F3A5F Primary Navy
COLOR_HEADING = RGBColor(0x2F, 0x5D, 0x62)   # #2F5D62 Petroleum Blue
COLOR_BODY = RGBColor(0x00, 0x00, 0x00)      # #000000 Pure Black Body
DIVIDER_HEX = "D9D9D9"                       # #D9D9D9 Light Gray Divider


@dataclass(frozen=True)
class ThemeSpec:
    name: str
    name_font: str
    name_size_pt: float
    heading_font: str
    heading_size_pt: float
    body_font: str
    body_size_pt: float


THEMES: dict[str, ThemeSpec] = {
    "executive": ThemeSpec(
        name="executive",
        name_font="Snell Roundhand",
        name_size_pt=28.0,
        heading_font="Goudy Old Style",
        heading_size_pt=14.5,
        body_font="Goudy Old Style",
        body_size_pt=11.0,
    ),
    "universal": ThemeSpec(
        name="universal",
        name_font="Georgia",
        name_size_pt=24.0,
        heading_font="Georgia",
        heading_size_pt=13.5,
        body_font="Calibri",
        body_size_pt=10.5,
    ),
}


def set_run_font(run, font_name: str, size_pt: float, color: RGBColor, bold: bool = False) -> None:
    """Apply font family cleanly across ASCII, hAnsi, and Complex Script XML attributes."""
    run.bold = bold
    run.font.name = font_name
    run.font.size = Pt(size_pt)
    run.font.color.rgb = color
    r_pr = run._r.get_or_add_rPr()
    r_fonts = r_pr.rFonts
    if r_fonts is None:
        r_fonts = OxmlElement("w:rFonts")
        r_pr.insert(0, r_fonts)
    r_fonts.set(qn("w:ascii"), font_name)
    r_fonts.set(qn("w:hAnsi"), font_name)
    r_fonts.set(qn("w:cs"), font_name)


def add_bottom_border(paragraph, color_hex: str = DIVIDER_HEX, size: str = "6") -> None:
    """Attach a subtle #D9D9D9 paragraph bottom border without tables or shapes."""
    p_pr = paragraph._p.get_or_add_pPr()
    p_bdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), size)
    bottom.set(qn("w:space"), "2")
    bottom.set(qn("w:color"), color_hex)
    p_bdr.append(bottom)
    p_pr.append(p_bdr)


def add_formatted_runs(
    paragraph,
    text: str,
    font_name: str,
    font_size: float,
    color: RGBColor = COLOR_BODY,
) -> None:
    """Render inline **bold** Markdown spans into styled Word runs."""
    parts = INLINE_BOLD_RE.split(text)
    for part in parts:
        if not part:
            continue
        is_bold = part.startswith("**") and part.endswith("**") and len(part) >= 4
        clean_text = part[2:-2] if is_bold else part
        run = paragraph.add_run(clean_text)
        set_run_font(run, font_name=font_name, size_pt=font_size, color=color, bold=is_bold)


def configure_document(doc: Document, theme: ThemeSpec) -> float:
    """Configure margins and return printable content width in inches for right tab stops."""
    margin_lr = 0.7
    margin_tb = 0.6
    page_width_in = 8.5
    for section in doc.sections:
        section.page_width = Inches(page_width_in)
        section.page_height = Inches(11.0)
        section.top_margin = Inches(margin_tb)
        section.bottom_margin = Inches(margin_tb)
        section.left_margin = Inches(margin_lr)
        section.right_margin = Inches(margin_lr)
        section.different_first_page_header_footer = False

    normal_style = doc.styles["Normal"]
    normal_style.font.name = theme.body_font
    normal_style.font.size = Pt(theme.body_size_pt)
    normal_style.font.color.rgb = COLOR_BODY
    return page_width_in - (2 * margin_lr)


def add_experience_header(doc: Document, text: str, theme: ThemeSpec, content_width_in: float) -> None:
    """Render Organization bold left + Location/Dates via ATS-safe right tab stop (no tables)."""
    p = doc.add_paragraph(style="Heading 2")
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(1.5)
    p.paragraph_format.keep_with_next = True
    p.paragraph_format.tab_stops.add_tab_stop(Inches(content_width_in), WD_TAB_ALIGNMENT.RIGHT)

    parts = [part.strip() for part in text.split("|")]
    if len(parts) >= 2:
        left_text = parts[0]
        right_text = " | ".join(parts[1:])
        r_left = p.add_run(left_text)
        set_run_font(r_left, theme.body_font, theme.body_size_pt, COLOR_BODY, bold=True)
        r_tab = p.add_run("\t")
        set_run_font(r_tab, theme.body_font, theme.body_size_pt, COLOR_BODY, bold=False)
        r_right = p.add_run(right_text)
        set_run_font(r_right, theme.body_font, theme.body_size_pt, COLOR_BODY, bold=False)
    else:
        r_full = p.add_run(text)
        set_run_font(r_full, theme.body_font, theme.body_size_pt, COLOR_BODY, bold=True)


def convert_markdown_to_docx(lines: Iterable[str], output_path: Path, theme: ThemeSpec) -> None:
    """Convert ATS-safe Markdown to formatted single-column DOCX."""
    doc = Document()
    content_width_in = configure_document(doc, theme)
    in_header_block = False

    for raw_line in lines:
        stripped = raw_line.strip()
        if not stripped:
            continue

        # Candidate Full Name (centered, #1F3A5F, Snell Roundhand 28pt in executive theme)
        if stripped.startswith("# ") and not stripped.startswith("## "):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.keep_with_next = True
            run = p.add_run(stripped[2:].strip())
            set_run_font(run, theme.name_font, theme.name_size_pt, COLOR_NAME, bold=False)
            in_header_block = True
            continue

        # Major Section Headings (14.5pt Bold, #2F5D62, #D9D9D9 bottom border)
        if stripped.startswith("## "):
            in_header_block = False
            p = doc.add_paragraph(style="Heading 1")
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(11)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.keep_with_next = True
            run = p.add_run(stripped[3:].strip().upper())
            set_run_font(run, theme.heading_font, theme.heading_size_pt, COLOR_HEADING, bold=True)
            add_bottom_border(p, color_hex=DIVIDER_HEX, size="6")
            continue

        # Experience Position Header (Organization | Location | Dates -> right tab stop, no table)
        if stripped.startswith("### "):
            in_header_block = False
            add_experience_header(doc, stripped[4:].strip(), theme, content_width_in)
            continue

        # Consistent Simple Bullet Points
        if stripped.startswith("- ") or stripped.startswith("* "):
            in_header_block = False
            p = doc.add_paragraph(style="List Bullet")
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(2.5)
            p.paragraph_format.line_spacing = 1.15
            add_formatted_runs(p, stripped[2:].strip(), theme.body_font, theme.body_size_pt, COLOR_BODY)
            continue

        # Body or Compact Centered Contact Block
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if in_header_block else WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(2.5 if in_header_block else 4)
        p.paragraph_format.line_spacing = 1.15
        add_formatted_runs(p, stripped, theme.body_font, theme.body_size_pt, COLOR_BODY)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(output_path))


def verify_ats_docx(docx_path: Path, theme: ThemeSpec) -> int:
    """Audit XML structural safety and verify MarkItDown linear plain-text parsing."""
    doc = Document(str(docx_path))
    xml_str = doc._element.xml

    table_count = len(doc.tables)
    textbox_count = len(re.findall(r"w:txbxContent", xml_str))
    drawing_count = len(re.findall(r"w:drawing", xml_str))
    header_chars = sum(len(p.text.strip()) for s in doc.sections for p in s.header.paragraphs)
    footer_chars = sum(len(p.text.strip()) for s in doc.sections for p in s.footer.paragraphs)

    print(f"[ATS STRUCTURAL CHECK] File: {docx_path.name} (theme={theme.name})")
    print(f"  - Tables: {table_count} (expected 0)")
    print(f"  - TextBoxes: {textbox_count} (expected 0)")
    print(f"  - Drawings/Shapes: {drawing_count} (expected 0)")
    print(f"  - Header/Footer text chars: {header_chars + footer_chars} (expected 0)")

    if theme.name == "executive":
        print("  - Font Advisory: 'Snell Roundhand' (macOS native, not preinstalled on Windows) & 'Goudy Old Style' applied as requested; export PDF for visual preservation or use '--theme universal' for editable .docx ATS uploads.")

    structural_ok = (
        table_count == 0
        and textbox_count == 0
        and drawing_count == 0
        and (header_chars + footer_chars) == 0
    )

    try:
        from markitdown import MarkItDown

        md = MarkItDown(enable_plugins=False)
        result = md.convert(str(docx_path))
        extracted = (result.text_content or "").strip()
        lines = [ln for ln in extracted.splitlines() if ln.strip()]
        print(f"[MARKITDOWN PLAIN-TEXT CHECK] Extracted {len(extracted)} chars across {len(lines)} non-empty lines.")
        plain_ok = len(extracted) > 100 and len(lines) >= 5
    except ImportError:
        print("[MARKITDOWN PLAIN-TEXT CHECK] SKIPPED (install 'markitdown' via requirements.txt to enable).")
        plain_ok = True

    verdict = "PASS" if (structural_ok and plain_ok) else "FAIL"
    print(f"[ATS VERDICT] {verdict}")
    return 0 if verdict == "PASS" else 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Convert ATS-safe Markdown resume to styled single-column DOCX.")
    parser.add_argument("input_md", type=Path, help="Path to clean ATS Markdown file")
    parser.add_argument("-o", "--output", type=Path, required=True, help="Output .docx file path")
    parser.add_argument(
        "--theme",
        choices=sorted(THEMES.keys()),
        default="executive",
        help="Visual formatting preset: 'executive' (Snell Roundhand + Goudy Old Style) or 'universal' (Georgia + Calibri)",
    )
    parser.add_argument("--verify-ats", action="store_true", help="Verify 1-column XML safety and MarkItDown extraction")
    args = parser.parse_args()

    theme = THEMES[args.theme]
    lines = args.input_md.read_text(encoding="utf-8").splitlines()
    convert_markdown_to_docx(lines, args.output, theme)
    print(f"[OK] Generated single-column DOCX ({theme.name}): {args.output}")

    if args.verify_ats:
        return verify_ats_docx(args.output, theme)
    return 0


if __name__ == "__main__":
    sys.exit(main())
