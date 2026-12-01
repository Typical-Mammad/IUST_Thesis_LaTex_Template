#!/usr/bin/env python3
"""
Phase 1 Word Template Specification Extractor for XePersian Thesis Conversion.
Inspects a .docx thesis template and writes a structured `template_spec.md`.

Usage:
    python extract_template_spec.py template-projeh1402.docx
"""

import sys
from pathlib import Path
from collections import Counter, defaultdict
import docx
from docx.oxml.ns import qn


def emu_to_cm(val):
    return round(val / 360000, 2) if val is not None else None


def half_pt_to_pt(val):
    if val is None:
        return None
    try:
        return round(int(val) / 2, 1)
    except (ValueError, TypeError):
        return None


def twips_to_pt(val):
    if val is None:
        return None
    try:
        return round(int(val) / 20, 1)
    except (ValueError, TypeError):
        return None


def extract_rpr_info(rPr):
    """Extract Latin and Complex-Script (Persian) font name, size, and bold from w:rPr."""
    info = {
        "latin_font": None,
        "cs_font": None,
        "latin_size_pt": None,
        "cs_size_pt": None,
        "bold": None,
        "bold_cs": None,
    }
    if rPr is None:
        return info

    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is not None:
        info["latin_font"] = rFonts.get(qn("w:ascii")) or rFonts.get(qn("w:hAnsi"))
        info["cs_font"] = rFonts.get(qn("w:cs"))

    sz = rPr.find(qn("w:sz"))
    if sz is not None:
        info["latin_size_pt"] = half_pt_to_pt(sz.get(qn("w:val")))

    szCs = rPr.find(qn("w:szCs"))
    if szCs is not None:
        info["cs_size_pt"] = half_pt_to_pt(szCs.get(qn("w:val")))

    b = rPr.find(qn("w:b"))
    if b is not None:
        info["bold"] = b.get(qn("w:val")) not in ("0", "false")

    bCs = rPr.find(qn("w:bCs"))
    if bCs is not None:
        info["bold_cs"] = bCs.get(qn("w:val")) not in ("0", "false")

    return info


def extract_ppr_info(pPr):
    """Extract spacing, indentation, alignment, and RTL (bidi) from w:pPr."""
    info = {
        "rtl": None,
        "align": None,
        "space_before_pt": None,
        "space_after_pt": None,
        "line_spacing": None,
        "first_line_indent_cm": None,
    }
    if pPr is None:
        return info

    bidi = pPr.find(qn("w:bidi"))
    if bidi is not None:
        info["rtl"] = bidi.get(qn("w:val")) not in ("0", "false")

    jc = pPr.find(qn("w:jc"))
    if jc is not None:
        info["align"] = jc.get(qn("w:val"))

    spacing = pPr.find(qn("w:spacing"))
    if spacing is not None:
        info["space_before_pt"] = twips_to_pt(spacing.get(qn("w:before")))
        info["space_after_pt"] = twips_to_pt(spacing.get(qn("w:after")))
        line = spacing.get(qn("w:line"))
        rule = spacing.get(qn("w:lineRule"), "auto")
        if line is not None:
            if rule == "auto":
                info["line_spacing"] = f"{round(int(line) / 240, 2)}x (auto)"
            else:
                info["line_spacing"] = f"{twips_to_pt(line)}pt ({rule})"

    ind = pPr.find(qn("w:ind"))
    if ind is not None:
        fl = ind.get(qn("w:firstLine"))
        if fl is not None:
            # 1 twip = 1/567 cm
            info["first_line_indent_cm"] = round(int(fl) / 567, 2)

    return info


def has_page_field(header_or_footer):
    """Check if header/footer XML contains a PAGE field."""
    xml = header_or_footer._element.xml
    return "PAGE" in xml


def has_border(header_or_footer):
    """Check if any paragraph in header/footer has a horizontal border rule."""
    for p in header_or_footer.paragraphs:
        pPr = p._p.find(qn("w:pPr"))
        if pPr is not None and pPr.find(qn("w:pBdr")) is not None:
            return True
    return False


def has_image(paragraph):
    """Check if a paragraph contains an inline/anchored image."""
    xml = paragraph._p.xml
    return ("<w:drawing" in xml) or ("<w:pict" in xml)


def extract_spec(docx_path: Path, out_path: Path):
    doc = docx.Document(str(docx_path))
    lines = []

    lines.append(f"# Thesis Template Specification (`{docx_path.name}`)\n")
    lines.append(
        f"- **Total Sections:** {len(doc.sections)}\n"
        f"- **Total Paragraphs:** {len(doc.paragraphs)}\n"
        f"- **Total Tables:** {len(doc.tables)}\n"
    )

    # ------------------------------------------------------------------
    # 1. Page Setup
    # ------------------------------------------------------------------
    lines.append("## 1. Page Setup\n")
    s0 = doc.sections[0]
    lines.append(
        f"- **Paper Size (Section 1):** {emu_to_cm(s0.page_width)} cm × {emu_to_cm(s0.page_height)} cm\n"
        f"- **Margins (Top / Bottom / Left / Right / Gutter):** "
        f"{emu_to_cm(s0.top_margin)} / {emu_to_cm(s0.bottom_margin)} / "
        f"{emu_to_cm(s0.left_margin)} / {emu_to_cm(s0.right_margin)} / "
        f"{emu_to_cm(s0.gutter)} cm\n"
        f"- **Header / Footer Distance (Section 1):** "
        f"{emu_to_cm(s0.header_distance)} cm / {emu_to_cm(s0.footer_distance)} cm\n"
    )

    # Check if any section differs from Section 1 in page size or margins
    margin_diffs = []
    for idx, s in enumerate(doc.sections, start=1):
        dims = (
            emu_to_cm(s.page_width),
            emu_to_cm(s.page_height),
            emu_to_cm(s.top_margin),
            emu_to_cm(s.bottom_margin),
            emu_to_cm(s.left_margin),
            emu_to_cm(s.right_margin),
            emu_to_cm(s.gutter),
        )
        dims0 = (
            emu_to_cm(s0.page_width),
            emu_to_cm(s0.page_height),
            emu_to_cm(s0.top_margin),
            emu_to_cm(s0.bottom_margin),
            emu_to_cm(s0.left_margin),
            emu_to_cm(s0.right_margin),
            emu_to_cm(s0.gutter),
        )
        if dims != dims0:
            margin_diffs.append((idx, dims))

    if margin_diffs:
        lines.append("- **Sections with Different Margins/Size:**")
        for idx, dims in margin_diffs:
            lines.append(f"  - Section {idx}: {dims}")
    else:
        lines.append("- All sections share the same paper size and margins.\n")

    # ------------------------------------------------------------------
    # 2. Typography & Styles
    # ------------------------------------------------------------------
    lines.append("## 2. Typography & Styles\n")
    used_styles = Counter(p.style.name for p in doc.paragraphs if p.style)
    lines.append("### Used Paragraph Styles\n")
    lines.append(
        "| Style Name | Count | Persian Font (`cs`) | Persian Size (pt) | Latin Font | Latin Size (pt) | Bold (`cs`) | Alignment | RTL | Line Spacing | Space Before/After (pt) | First-Line Indent (cm) |"
    )
    lines.append("|---|---:|---|---:|---|---:|---|---|---|---|---|---|")

    for style_name, count in used_styles.most_common():
        style = doc.styles[style_name]
        rPr = style._element.find(qn("w:rPr"))
        pPr = style._element.find(qn("w:pPr"))
        rinfo = extract_rpr_info(rPr)
        pinfo = extract_ppr_info(pPr)
        lines.append(
            f"| {style_name} | {count} | {rinfo['cs_font'] or '-'} | "
            f"{rinfo['cs_size_pt'] or '-'} | {rinfo['latin_font'] or '-'} | "
            f"{rinfo['latin_size_pt'] or '-'} | {rinfo['bold_cs']} | "
            f"{pinfo['align'] or '-'} | {pinfo['rtl']} | "
            f"{pinfo['line_spacing'] or '-'} | "
            f"{pinfo['space_before_pt'] or '-'}/{pinfo['space_after_pt'] or '-'} | "
            f"{pinfo['first_line_indent_cm'] or '-'} |"
        )
    lines.append("")

    # Also summarize direct run-level font overrides actually observed in paragraphs
    cs_fonts_seen = Counter()
    latin_fonts_seen = Counter()
    cs_sizes_seen = Counter()
    for p in doc.paragraphs:
        if not p.text.strip():
            continue
        for run in p.runs:
            rPr = run._r.find(qn("w:rPr"))
            rinfo = extract_rpr_info(rPr)
            if rinfo["cs_font"]:
                cs_fonts_seen[rinfo["cs_font"]] += 1
            if rinfo["latin_font"]:
                latin_fonts_seen[rinfo["latin_font"]] += 1
            if rinfo["cs_size_pt"]:
                cs_sizes_seen[rinfo["cs_size_pt"]] += 1

    lines.append("### Direct Run-Level Font Overrides Observed\n")
    lines.append(f"- **Persian (`cs`) fonts:** {dict(cs_fonts_seen.most_common(10))}")
    lines.append(f"- **Latin fonts:** {dict(latin_fonts_seen.most_common(10))}")
    lines.append(f"- **Persian (`cs`) font sizes (pt):** {dict(cs_sizes_seen.most_common(10))}\n")

    # ------------------------------------------------------------------
    # 3. Headers, Footers & Numbering
    # ------------------------------------------------------------------
    lines.append("## 3. Headers, Footers & Numbering\n")
    lines.append(
        "| Section | Header Dist (cm) | Footer Dist (cm) | Diff 1st Page | Page Num Format | Start | Header Text | Header Border | Footer PAGE Field |"
    )
    lines.append("|---:|---:|---:|---|---|---|---|---|---|")

    for idx, s in enumerate(doc.sections, start=1):
        pgNum = s._sectPr.find(qn("w:pgNumType"))
        fmt = pgNum.get(qn("w:fmt")) if pgNum is not None else "decimal (inherited)"
        start = pgNum.get(qn("w:start")) if pgNum is not None else "-"
        h_text = " / ".join(p.text.strip() for p in s.header.paragraphs if p.text.strip())
        if not h_text and s.header.is_linked_to_previous:
            h_text = "(linked to prev)"
        h_border = "Yes" if has_border(s.header) else "No"
        f_page = "Yes" if has_page_field(s.footer) else "No"
        lines.append(
            f"| {idx} | {emu_to_cm(s.header_distance)} | {emu_to_cm(s.footer_distance)} | "
            f"{s.different_first_page_header_footer} | {fmt or 'decimal'} | {start or '-'} | "
            f"{h_text or '-'} | {h_border} | {f_page} |"
        )
    lines.append("")

    # ------------------------------------------------------------------
    # 4. Document Structure (Outline & Visual Elements)
    # ------------------------------------------------------------------
    lines.append("## 4. Document Structure & Visual Elements\n")
    section_idx = 1
    lines.append(f"### Section {section_idx}")
    for p in doc.paragraphs:
        txt = p.text.strip()
        style_name = p.style.name if p.style else ""
        if has_image(p):
            lines.append("- `[Embedded Image — Needs visual confirmation for exact sizing/placement]`")
        if txt:
            is_heading = (
                "Heading" in style_name
                or "Title" in style_name
                or style_name.startswith("TOC") is False and len(txt) < 70 and (
                    txt.startswith(("فصل", "چکيده", "چکیده", "فهرست", "مراجع", "پيوست", "پیوست", "Abstract", "Iran University", "تأييديه", "مجوز", "تقديم", "تشكر"))
                )
            )
            if is_heading:
                lines.append(f"- **[{style_name}]** {txt}")

        # Detect section break attached to this paragraph
        pPr = p._p.find(qn("w:pPr"))
        if pPr is not None and pPr.find(qn("w:sectPr")) is not None:
            section_idx += 1
            lines.append(f"\n### Section {section_idx}")

    lines.append("\n### Notes Requiring Visual Confirmation")
    lines.append("- Persian title page logo placement, spacing, and font sizes `[Needs visual confirmation]`")
    lines.append("- Besmellah calligraphy image sizing and vertical centering `[Needs visual confirmation]`")
    lines.append("- Approval & license pages checkbox/signature alignment `[Needs visual confirmation]`")
    lines.append("- English title page (back cover) layout and logo placement `[Needs visual confirmation]`\n")

    out_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"Successfully wrote {out_path} ({out_path.stat().st_size} bytes)")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python extract_template_spec.py <path_to_template.docx> [output_spec.md]")
        sys.exit(1)
    in_file = Path(sys.argv[1])
    out_file = Path(sys.argv[2]) if len(sys.argv) >= 3 else Path("template_spec.md")
    extract_spec(in_file, out_file)
