#!/usr/bin/env python3
"""Build zh-Hant and zh-Hans (equal, first-class) Office samples.

Derived from references/office-derivations.md and references/cjk-typography.md.
Not original masters. Output: samples/cjk/wenrun-cjk-{zh-Hant,zh-Hans}.{pptx,docx,xlsx}

Font mapping (references/cjk-typography.md):
  latin / digits : Inter
  zh-Hant        : Noto Sans TC   (eastAsia / a:ea; theme script "Hant")
  zh-Hans        : Noto Sans SC   (eastAsia / a:ea; theme script "Hans")
Language tags: zh-TW for zh-Hant, zh-CN for zh-Hans.
No font is embedded.
"""

from __future__ import annotations

import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.page import PageMargins
from pptx import Presentation
from pptx.dml.color import RGBColor as PptRGB
from pptx.oxml.ns import qn as pqn
from pptx.util import Inches as PInches, Pt as PPt

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "samples" / "cjk"

INK, INK2, PAPER, SKY, CARD, LINE = "3D3833", "6E675E", "F8F6EF", "B9DDF1", "FCFCF9", "E9E7E0"
LATIN = "Inter"

SCRIPTS = {
    "zh-Hant": {"ea": "Noto Sans TC", "lang": "zh-TW", "theme_script": "Hant"},
    "zh-Hans": {"ea": "Noto Sans SC", "lang": "zh-CN", "theme_script": "Hans"},
}

TEXT = {
    "zh-Hant": {
        "title": "溫潤設計：繁體中文排版樣本",
        "sub": "同一套色與字級，繁體與簡體並列，不分主從。",
        "body": "正文使用 Noto Sans TC，拉丁字母與數字使用 Inter。行高 1.85，標題字距 0。標點使用全形：「求史實，明邏輯，見真相」。數字 2026 年 12 月 15 日與 English 混排時共用同一條基線。",
        "h2": "色彩與用途",
        "table": [("名稱", "色值", "用途"), ("暖紙白", "#F8F6EF", "紙面"), ("淺天空藍", "#B9DDF1", "資訊標籤"), ("荷花粉", "#F4DDE7", "強調標籤"), ("淡紫", "#CDBFE0", "光暈、裝飾")],
        "note": "若電腦沒有 Noto Sans TC，閱讀程式會改用系統字（Windows：Microsoft JhengHei；macOS：PingFang TC），那不是另一個指定字型。",
        "sheet": "溫潤",
        "amount": "金額",
    },
    "zh-Hans": {
        "title": "温润设计：简体中文排版样本",
        "sub": "同一套色与字级，简体与繁体并列，不分主从。",
        "body": "正文使用 Noto Sans SC，拉丁字母与数字使用 Inter。行高 1.85，标题字距 0。标点使用全形：“求史实，明逻辑，见真相”。数字 2026 年 12 月 15 日与 English 混排时共用同一条基线。",
        "h2": "色彩与用途",
        "table": [("名称", "色值", "用途"), ("暖纸白", "#F8F6EF", "纸面"), ("浅天空蓝", "#B9DDF1", "信息标签"), ("荷花粉", "#F4DDE7", "强调标签"), ("淡紫", "#CDBFE0", "光晕、装饰")],
        "note": "若电脑没有 Noto Sans SC，阅读程序会改用系统字（Windows：Microsoft YaHei；macOS：PingFang SC），那不是另一个指定字体。",
        "sheet": "温润",
        "amount": "金额",
    },
}


def pptx_fonts(run, script):
    rpr = run._r.get_or_add_rPr()
    rpr.set("lang", SCRIPTS[script]["lang"])
    rpr.set("altLang", "en-US")
    for tag, face in (("a:latin", LATIN), ("a:ea", SCRIPTS[script]["ea"]), ("a:cs", LATIN)):
        node = rpr.find(pqn(tag))
        if node is None:
            node = rpr.makeelement(pqn(tag), {})
            rpr.append(node)
        node.set("typeface", face)


def build_pptx(path, script):
    t = TEXT[script]
    prs = Presentation()
    prs.slide_width, prs.slide_height = PInches(13.333), PInches(7.5)
    blank = prs.slide_layouts[6]
    for title, lines, size in ((t["title"], [t["sub"]], 21), (t["h2"], [t["body"], t["note"]], 10.5)):
        s = prs.slides.add_slide(blank)
        s.background.fill.solid()
        s.background.fill.fore_color.rgb = PptRGB.from_string(PAPER)
        chip = s.shapes.add_shape(1, PInches(0.6), PInches(0.55), PInches(1.2), PInches(0.12))
        chip.fill.solid(); chip.fill.fore_color.rgb = PptRGB.from_string(SKY); chip.line.fill.background()
        box = s.shapes.add_textbox(PInches(0.6), PInches(0.9), PInches(12.1), PInches(1.2))
        p = box.text_frame.paragraphs[0]; r = p.add_run(); r.text = title
        r.font.size = PPt(size if size > 11 else 21); r.font.bold = True; r.font.color.rgb = PptRGB.from_string(INK)
        pptx_fonts(r, script)
        body = s.shapes.add_textbox(PInches(0.6), PInches(2.3), PInches(12.1), PInches(4.4))
        tf = body.text_frame; tf.word_wrap = True
        for i, line in enumerate(lines):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.line_spacing = 1.85
            r = p.add_run(); r.text = line
            r.font.size = PPt(10.5 if i == 0 else 9); r.font.color.rgb = PptRGB.from_string(INK if i == 0 else INK2)
            pptx_fonts(r, script)
    # theme east-asian font for this script
    for part in prs.part.package.iter_parts():
        if "theme" in str(part.partname):
            from lxml import etree
            root = etree.fromstring(part.blob)
            for fs in root.iter(pqn("a:fontScheme")):
                for grp in ("a:majorFont", "a:minorFont"):
                    g = fs.find(pqn(grp))
                    g.find(pqn("a:latin")).set("typeface", LATIN)
                    g.find(pqn("a:ea")).set("typeface", SCRIPTS[script]["ea"])
                    for f in g.findall(pqn("a:font")):
                        if f.get("script") == SCRIPTS[script]["theme_script"]:
                            f.set("typeface", SCRIPTS[script]["ea"])
            part._blob = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
    prs.save(path)


def docx_fonts(rpr_owner, script):
    rpr = rpr_owner.get_or_add_rPr()
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts"); rpr.append(rf)
    rf.set(qn("w:ascii"), LATIN); rf.set(qn("w:hAnsi"), LATIN)
    rf.set(qn("w:eastAsia"), SCRIPTS[script]["ea"]); rf.set(qn("w:cs"), LATIN)
    lang = rpr.find(qn("w:lang"))
    if lang is None:
        lang = OxmlElement("w:lang"); rpr.append(lang)
    lang.set(qn("w:val"), "en-US"); lang.set(qn("w:eastAsia"), SCRIPTS[script]["lang"])


def add_p(doc, text, size, script, bold=False, color=INK, style=None):
    p = doc.add_paragraph(style=style) if style else doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.85
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    r = p.add_run(text); r.font.size = Pt(size); r.bold = bold; r.font.color.rgb = RGBColor.from_string(color)
    docx_fonts(r._r, script)
    return p


def build_docx(path, script):
    t = TEXT[script]
    doc = Document()
    for sec in doc.sections:
        sec.left_margin = sec.right_margin = sec.top_margin = sec.bottom_margin = Inches(0.5)
    bg = OxmlElement("w:background"); bg.set(qn("w:color"), PAPER)
    doc.element.insert(0, bg); doc.settings.element.append(OxmlElement("w:displayBackgroundShape"))
    normal = doc.styles["Normal"]
    normal.font.size = Pt(10.5)
    docx_fonts(normal.element, script)
    add_p(doc, t["title"], 21, script, bold=True)
    add_p(doc, t["sub"], 10.5, script, color=INK2)
    add_p(doc, t["h2"], 15, script, bold=True)
    add_p(doc, t["body"], 10.5, script)
    rows = t["table"]
    tbl = doc.add_table(rows=len(rows), cols=3)
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            cell = tbl.cell(i, j); cell.text = ""
            p = cell.paragraphs[0]; r = p.add_run(val); r.font.size = Pt(10.5); r.font.color.rgb = RGBColor.from_string(INK)
            docx_fonts(r._r, script)
            if i == 0:
                shd = OxmlElement("w:shd"); shd.set(qn("w:val"), "clear"); shd.set(qn("w:fill"), SKY)
                cell._tc.get_or_add_tcPr().append(shd)
    add_p(doc, t["note"], 9, script, color=INK2)
    # 避頭尾: set kinsoku and overflow punctuation explicitly instead of relying on the default.
    st = doc.settings.element
    for tag in ("w:kinsoku", "w:overflowPunct"):
        if st.find(qn(tag)) is None:
            st.append(OxmlElement(tag))
    doc.core_properties.language = SCRIPTS[script]["lang"]
    doc.save(path)


def build_xlsx(path, script):
    t = TEXT[script]
    wb = Workbook(); ws = wb.active; ws.title = t["sheet"]
    ea = SCRIPTS[script]["ea"]
    # Excel has one font name per cell style. Use the script's CJK face so Han glyphs are right;
    # Latin and digits then use that CJK face's Latin glyphs. Noted as a gap in cjk-typography.md.
    head = Font(name=ea, size=10.5, color=INK)
    body = Font(name=ea, size=10.5, color=INK)
    quiet = Font(name=ea, size=9, color=INK2)
    rows = [list(r) for r in t["table"]]
    rows[0].append(t["amount"])
    for r_i, row in enumerate(rows, 1):
        for c_i, val in enumerate(row, 1):
            c = ws.cell(r_i, c_i, val)
            c.font = head if r_i == 1 else body
            c.alignment = Alignment(wrap_text=True, vertical="center")
            if r_i == 1:
                c.fill = PatternFill("solid", fgColor=SKY)
        if r_i > 1:
            n = ws.cell(r_i, 4, (r_i - 1) * 1234.5); n.number_format = "#,##0.00"; n.font = body
            n.alignment = Alignment(horizontal="right")
    note_row = len(rows) + 2
    ws.cell(note_row, 1, t["note"]).font = quiet
    # The note is longer than column A. Left unmerged it is clipped at the page edge
    # when printed or exported to PDF, so merge it across the table and wrap it.
    ws.merge_cells(start_row=note_row, start_column=1, end_row=note_row, end_column=4)
    ws.cell(note_row, 1).alignment = Alignment(wrap_text=True, vertical="top")
    ws.row_dimensions[note_row].height = 32
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 1
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_options.horizontalCentered = True
    ws.freeze_panes = "A2"
    for col, wdt in zip("ABCD", (18, 14, 22, 14)):
        ws.column_dimensions[col].width = wdt
    ws.page_margins = PageMargins(left=0.5, right=0.5, top=0.5, bottom=0.5)
    wb.save(path)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for script in SCRIPTS:
        for ext, fn in (("pptx", build_pptx), ("docx", build_docx), ("xlsx", build_xlsx)):
            p = OUT / ("wenrun-cjk-" + script + "." + ext)
            fn(p, script)
            print(p.relative_to(ROOT))


if __name__ == "__main__":
    sys.exit(main())
