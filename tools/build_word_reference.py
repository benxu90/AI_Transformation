#!/usr/bin/env python3
"""Build the two style sheets for the Word copies.

word-reference.docx is for the contract drafts. word-reference-compact.docx has
smaller margins and type, for the pages meant to fit on one sheet.

Run from the repository folder, only when you want to change the look:

    python3 tools/build_word_reference.py

It needs pandoc and the python-docx package. make_word_copies.py then uses the
file it writes. The fonts are Calibri, which Word has, with a fallback that
LibreOffice and Google Docs choose for themselves.
"""

import copy
import pathlib
import subprocess

import docx
from docx.enum.text import WD_LINE_SPACING
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Inches, Mm, Pt, RGBColor

HERE = pathlib.Path(__file__).resolve().parent
# name of the file, body size in points, page margin in inches
VARIANTS = [
    ("word-reference.docx", 11, 1.0),
    ("word-reference-compact.docx", 10, 0.75),
]
INK = RGBColor(0x1D, 0x1E, 0x21)   # charcoal
BRAND = "DDB300"                    # dark yellow, the brand colour: one line under the title
BODY_FONT = "Calibri"


def set_font(style, size, bold=None, color=INK, italic=None):
    font = style.font
    font.name = BODY_FONT
    font.size = Pt(size)
    font.color.rgb = color
    if bold is not None:
        font.bold = bold
    if italic is not None:
        font.italic = italic
    # Word reads the East Asian and complex-script names separately.
    rpr = style.element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = parse_xml(f"<w:rFonts {nsdecls('w')}/>")
        rpr.insert(0, rfonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rfonts.set(qn(attr), BODY_FONT)
    for attr in ("w:asciiTheme", "w:hAnsiTheme", "w:cstheme", "w:eastAsiaTheme"):
        if rfonts.get(qn(attr)) is not None:
            del rfonts.attrib[qn(attr)]


def spacing(style, before, after, line=None, keep_with_next=None):
    fmt = style.paragraph_format
    fmt.space_before = Pt(before)
    fmt.space_after = Pt(after)
    if line is not None:
        fmt.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
        fmt.line_spacing = line
    if keep_with_next is not None:
        fmt.keep_with_next = keep_with_next


def build(filename, body, margin):
    OUT = HERE / filename
    default = subprocess.run(
        ["pandoc", "--print-default-data-file", "reference.docx"],
        check=True, capture_output=True,
    ).stdout
    OUT.write_bytes(default)
    document = docx.Document(str(OUT))
    # Look styles up by id, which does not depend on how the name is capitalised.
    styles = {style.style_id: style for style in document.styles}

    set_font(styles["Normal"], body)
    for style_id in ("BodyText", "FirstParagraph"):
        set_font(styles[style_id], body)
        spacing(styles[style_id], 0, 6, line=1.1)
    # A paragraph that follows a table or a list gets a little room above it.
    styles["FirstParagraph"].paragraph_format.space_before = Pt(5)
    set_font(styles["Compact"], body)
    spacing(styles["Compact"], 1, 1, line=1.08)
    set_font(styles["BlockText"], body)
    spacing(styles["BlockText"], 4, 4, line=1.12)

    set_font(styles["Title"], 20, bold=True)
    spacing(styles["Title"], 0, 10)
    set_font(styles["Heading1"], body + 6, bold=True)
    spacing(styles["Heading1"], 0, 8 if margin >= 1 else 6, keep_with_next=True)
    set_font(styles["Heading2"], body + 2, bold=True)
    spacing(styles["Heading2"], 12 if margin >= 1 else 8, 3, keep_with_next=True)
    set_font(styles["Heading3"], 11.5, bold=True)
    spacing(styles["Heading3"], 10, 3, keep_with_next=True)

    styles["VerbatimChar"].font.name = "Consolas"
    styles["VerbatimChar"].font.size = Pt(10)
    styles["Hyperlink"].font.color.rgb = INK
    styles["Hyperlink"].font.underline = True

    # One dark yellow line under the title of the page.
    properties = styles["Heading1"].element.get_or_add_pPr()
    for old in properties.findall(qn("w:pBdr")):
        properties.remove(old)
    properties.insert_element_before(parse_xml(
        f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="12" w:space="4" w:color="{BRAND}"/></w:pBdr>'),
        "w:shd", "w:tabs", "w:suppressAutoHyphens", "w:kinsoku", "w:wordWrap", "w:overflowPunct",
        "w:topLinePunct", "w:autoSpaceDE", "w:autoSpaceDN", "w:bidi", "w:adjustRightInd", "w:snapToGrid",
        "w:spacing", "w:ind", "w:contextualSpacing", "w:mirrorIndents", "w:suppressOverlap", "w:jc",
        "w:textDirection", "w:textAlignment", "w:textboxTightWrap", "w:outlineLvl", "w:divId", "w:cnfStyle",
        "w:rPr", "w:sectPr", "w:pPrChange")

    # Tables: thin rules, a shaded header row that repeats, and some padding.
    table = styles["Table"].element
    for child in list(table):
        if child.tag in (qn("w:tblPr"), qn("w:tblStylePr")):
            table.remove(child)
    table.append(parse_xml(
        f"""<w:tblPr {nsdecls('w')}>
              <w:tblInd w:w="0" w:type="dxa"/>
              <w:tblBorders>
                <w:top w:val="single" w:sz="4" w:space="0" w:color="B8B8BB"/>
                <w:left w:val="single" w:sz="4" w:space="0" w:color="B8B8BB"/>
                <w:bottom w:val="single" w:sz="4" w:space="0" w:color="B8B8BB"/>
                <w:right w:val="single" w:sz="4" w:space="0" w:color="B8B8BB"/>
                <w:insideH w:val="single" w:sz="4" w:space="0" w:color="DADADA"/>
                <w:insideV w:val="single" w:sz="4" w:space="0" w:color="DADADA"/>
              </w:tblBorders>
              <w:tblCellMar>
                <w:top w:w="60" w:type="dxa"/>
                <w:left w:w="100" w:type="dxa"/>
                <w:bottom w:w="60" w:type="dxa"/>
                <w:right w:w="100" w:type="dxa"/>
              </w:tblCellMar>
            </w:tblPr>"""))
    table.append(parse_xml(
        f"""<w:tblStylePr {nsdecls('w')} w:type="firstRow">
              <w:rPr><w:b/></w:rPr>
              <w:tblPr/>
              <w:trPr><w:tblHeader/></w:trPr>
              <w:tcPr>
                <w:shd w:val="clear" w:color="auto" w:fill="F4F4F5"/>
                <w:vAlign w:val="bottom"/>
              </w:tcPr>
            </w:tblStylePr>"""))

    # Word checks the spelling as Australian English.
    for language in document.styles.element.iter(qn("w:lang")):
        language.set(qn("w:val"), "en-AU")

    # A4 paper.
    section = document.sections[0]
    section.page_width = Mm(210)
    section.page_height = Mm(297)
    for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(section, side, Inches(margin))

    document.save(str(OUT))
    print(f"wrote {OUT}")


def main():
    for filename, body, margin in VARIANTS:
        build(filename, body, margin)


if __name__ == "__main__":
    main()
