"""Build the final thesis (DOCX + PDF) to the Al-Balqa Applied University thesis guide.

usage: python3 FINAL_THESIS_CONSOLIDATION/thesis/tools/build_thesis.py
(final consolidated edition, 30 Nov 2026; copied from the targeted-corrections edition at commit 8d4ca84. Changes:
 OUT; code and identifier styles in Times New Roman; Arabic abstract in Simplified Arabic 14 pt / 16 pt heading with
 1.5 line spacing (guide, items 3-5); table column widths with a measured minimum for the longest unbreakable word.)
(university-submission edition, 1 Dec 2026; copied from FINAL_THESIS_CONSOLIDATION at commit c0a99d0; changes: OUT, optional dedication)
(targeted-corrections edition, 30 Nov 2026; copied from the audited edition at commit c38aa25; only OUT and this header differ)
(final corrected edition, 30 Nov 2026; copied from the REM_ADV edition at commit 253c645; only OUT and this header differ)
(REM_ADV edition, 30 Nov 2026; copied from the 29 Nov edition, whose build is unchanged; only OUT and this header differ)

Layout implemented (guide; see REM_FINAL_RESEARCH_AND_THESIS_2026/FORMATTING_CHECKLIST.md):
  A4; Times New Roman 12 pt body, 14 pt bold main headings; double line spacing in the text (tables single-spaced);
  margins 3.5 cm on the binding (left) side and 2.5 cm elsewhere; each chapter starts on a new page; table captions
  bold above tables, figure captions bold below figures; page numbers at the top centre; preliminary pages in lower-case
  Roman numerals (cover counted, not numbered); main text in Arabic numerals from Chapter One; the opening page of every
  chapter and major division is counted but not numbered. TOC / lists are tables with page numbers filled from a first
  rendering (two passes; page positions read from the PDF outline and from caption text).
Rendering: pandoc 3.9 (pypandoc), LibreOffice. The DOCX declares Times New Roman (English) and Simplified Arabic
  (Arabic). LibreOffice embeds those fonts in the PDF only if they are installed; otherwise it substitutes
  (Liberation Serif, FreeSerif). Check the PDF with tools/verify_pdf_fonts.py; see BUILD_INSTRUCTIONS.md.
"""
import html
import json
import os
import re
import subprocess
import sys
import zipfile

import pypandoc
from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

T = os.path.dirname(os.path.abspath(__file__))
TH = os.path.abspath(os.path.join(T, ".."))
PROJ = os.path.abspath(os.path.join(TH, ".."))
ROOT = os.path.abspath(os.path.join(PROJ, ".."))
SRC, FRONT, BUILD = os.path.join(TH, "src"), os.path.join(TH, "front"), os.path.join(TH, "build")
os.makedirs(BUILD, exist_ok=True)
OUT = os.path.join(TH, "REM_Thesis_Submission_2026_FINAL_v3")
ARFONT = "Simplified Arabic"
P = pypandoc.get_pandoc_path()
FONT = "Times New Roman"
TITLE = "Runtime Evaluation and Mitigation (REM): A Security Framework for Financial AI Agents"
CHAPTERS = ["ch1", "ch2", "ch3", "ch4", "ch5", "ch6"]
LINE = 480          # double spacing (twips per line / 240)

# ------------------------------------------------------------------ reference document
ref0 = os.path.join(BUILD, "default_reference.docx")
open(ref0, "wb").write(subprocess.run([P, "--print-default-data-file", "reference.docx"], capture_output=True, check=True).stdout)
doc = Document(ref0)


def setfont(style, size, bold=None, italic=None):
    rpr = style.element.get_or_add_rPr()
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts")
        rpr.insert(0, rf)
    for a in list(rf.attrib):
        del rf.attrib[a]
    for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rf.set(qn(a), FONT)
    style.font.size = Pt(size)
    szcs = rpr.find(qn("w:szCs"))
    if szcs is None:
        szcs = OxmlElement("w:szCs")
        rpr.append(szcs)
    szcs.set(qn("w:val"), str(int(size * 2)))
    style.font.color.rgb = RGBColor(0, 0, 0)
    if bold is not None:
        style.font.bold = bold
    if italic is not None:
        style.font.italic = italic


st = doc.styles
for n in ("Normal", "Body Text", "First Paragraph"):
    setfont(st[n], 12)
    pf = st[n].paragraph_format
    pf.line_spacing = 2.0
    pf.space_before, pf.space_after = Pt(0), Pt(0)
    pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf.first_line_indent = Cm(1.0) if n == "Body Text" else Cm(0)
st["First Paragraph"].paragraph_format.first_line_indent = Cm(1.0)
setfont(st["Compact"], 10.5)
st["Compact"].paragraph_format.line_spacing = 1.0
st["Compact"].paragraph_format.space_after = Pt(1)
st["Compact"].paragraph_format.first_line_indent = Cm(0)
st["Compact"].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
if "List Text" not in [s.name for s in st]:
    _ls = st.add_style("List Text", WD_STYLE_TYPE.PARAGRAPH)
    _ls.base_style = st["Normal"]
_ls = st["List Text"]
setfont(_ls, 12)
_ls.paragraph_format.line_spacing = 2.0
_ls.paragraph_format.first_line_indent = Cm(0)
_ls.paragraph_format.space_after = Pt(0)
_ls.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
for n, sz in (("Heading 1", 14), ("Heading 2", 14), ("Heading 3", 12), ("Heading 4", 12)):
    setfont(st[n], sz, bold=True, italic=(n == "Heading 4"))
    pf = st[n].paragraph_format
    pf.keep_with_next = True
    pf.line_spacing = 1.5
    pf.space_before = Pt(18 if n == "Heading 1" else 12)
    pf.space_after = Pt(12 if n == "Heading 1" else 6)
    pf.first_line_indent = Cm(0)
    pf.alignment = WD_ALIGN_PARAGRAPH.CENTER if n == "Heading 1" else WD_ALIGN_PARAGRAPH.LEFT
for n in ("Table Caption", "Image Caption", "Caption"):
    setfont(st[n], 12, bold=False, italic=False)   # supervisor, 6 Dec 2026 (G6): captions not bold; deviation from guide item 10 recorded
    pf = st[n].paragraph_format
    pf.line_spacing = 1.15
    pf.space_before, pf.space_after = Pt(6), Pt(6)
    pf.first_line_indent = Cm(0)
    pf.alignment = WD_ALIGN_PARAGRAPH.CENTER if n == "Image Caption" else WD_ALIGN_PARAGRAPH.LEFT
st["Table Caption"].paragraph_format.keep_with_next = True
for n in ("Source Code", "Verbatim Char"):          # guide item 3: Times New Roman throughout
    try:
        setfont(st[n], 11)
        if n == "Source Code":                       # algorithm listings: left-aligned, single-spaced, no indent
            setfont(st[n], 10.5)
            _pf = st[n].paragraph_format
            _pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
            _pf.line_spacing = 1.15
            _pf.first_line_indent = Cm(0)
            _pf.space_before, _pf.space_after = Pt(0), Pt(0)
        if n == "Verbatim Char":                     # inline identifiers take the size of the surrounding text
            _sz = st[n].element.rPr.find(qn("w:sz"))
            if _sz is not None:
                st[n].element.rPr.remove(_sz)
            _szcs = st[n].element.rPr.find(qn("w:szCs"))
            if _szcs is not None:
                st[n].element.rPr.remove(_szcs)
    except KeyError:
        pass
if "Reference" not in [s.name for s in st]:
    rs = st.add_style("Reference", WD_STYLE_TYPE.PARAGRAPH)
    rs.base_style = st["Normal"]
rs = st["Reference"]
setfont(rs, 12)
rs.paragraph_format.line_spacing = 2.0
rs.paragraph_format.left_indent = Cm(1.27)
rs.paragraph_format.first_line_indent = Cm(-1.27)          # hanging indent ("five spaces")
rs.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
for name, align in (("Centered", WD_ALIGN_PARAGRAPH.CENTER), ("Arabic", WD_ALIGN_PARAGRAPH.RIGHT)):
    if name not in [s.name for s in st]:
        s = st.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
        s.base_style = st["Normal"]
    s = st[name]
    setfont(s, 12)
    s.paragraph_format.alignment = align
    s.paragraph_format.first_line_indent = Cm(0)
    s.paragraph_format.line_spacing = 2.0
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
sec.left_margin, sec.right_margin, sec.top_margin, sec.bottom_margin = Cm(3.5), Cm(2.5), Cm(2.5), Cm(2.5)
sec.header_distance, sec.footer_distance = Cm(1.25), Cm(1.25)
sec.different_first_page_header_footer = True
hp = sec.header.paragraphs[0]
hp.alignment = WD_ALIGN_PARAGRAPH.CENTER
for kind, txt in (("begin", None), ("instr", " PAGE "), ("separate", None), ("text", "1"), ("end", None)):
    r = hp.add_run()
    r.font.name, r.font.size = FONT, Pt(12)
    if kind == "instr":
        e = OxmlElement("w:instrText")
        e.set(qn("xml:space"), "preserve")
        e.text = txt
        r._r.append(e)
    elif kind == "text":
        r.text = txt
    else:
        e = OxmlElement("w:fldChar")
        e.set(qn("w:fldCharType"), kind)
        r._r.append(e)
sec.first_page_header.paragraphs[0].text = ""
for f in (sec.footer, sec.first_page_footer):
    f.paragraphs[0].text = ""
doc.core_properties.title = TITLE
doc.core_properties.author = ""
REF = os.path.join(BUILD, "reference.docx")
doc.save(REF)


# ------------------------------------------------------------------ helpers for raw OpenXML
def run(text, size=12, bold=False, italic=False, rtl=False):
    rpr = (f'<w:rFonts w:ascii="{FONT}" w:hAnsi="{FONT}" w:cs="{FONT}"/>' + ("<w:b/><w:bCs/>" if bold else "") +
           ("<w:i/>" if italic else "") + (f'<w:rtl/>' if rtl else "") + f'<w:sz w:val="{int(size * 2)}"/><w:szCs w:val="{int(size * 2)}"/>')
    return f'<w:r><w:rPr>{rpr}</w:rPr><w:t xml:space="preserve">{html.escape(text, quote=False)}</w:t></w:r>'


def para(runs, align="center", after=0, line=360, rtl=False, page_break=False, keep=False):
    ppr = (("<w:keepNext/>" if keep else "") + ("<w:pageBreakBefore/>" if page_break else "") + ("<w:bidi/>" if rtl else "") +
           f'<w:spacing w:before="0" w:after="{after}" w:line="{line}" w:lineRule="auto"/><w:ind w:firstLine="0"/><w:jc w:val="{align}"/>')
    return f"<w:p><w:pPr>{ppr}</w:pPr>{''.join(runs)}</w:p>"


def raw(xml):
    return "```{=openxml}\n" + xml + "\n```\n"


def marker(name):
    return raw(f"<w:p><w:r><w:t>@@{name}@@</w:t></w:r></w:p>")


PAGEBREAK = raw('<w:p><w:r><w:br w:type="page"/></w:r></w:p>')


def toc_table(rows, head=("Subject", "Page")):
    """Two-column bordered table; subject cell has a dot-leader tab to the cell edge (guide models 3-4)."""
    W1, W2 = 8000, 1000
    b = '<w:tblBorders>' + "".join(f'<w:{s} w:val="single" w:sz="4" w:space="0" w:color="000000"/>' for s in ("top", "left", "bottom", "right")) + '</w:tblBorders>'
    out = [f'<w:tbl><w:tblPr><w:tblW w:w="{W1 + W2}" w:type="dxa"/><w:jc w:val="center"/>{b}<w:tblLayout w:type="fixed"/></w:tblPr>'
           f'<w:tblGrid><w:gridCol w:w="{W1}"/><w:gridCol w:w="{W2}"/></w:tblGrid>']

    def cell(w, content, align="left", tab=False, bold=False, bottom=False):
        ppr = (f'<w:tabs><w:tab w:val="right" w:leader="dot" w:pos="{w - 150}"/></w:tabs>' if tab else "") + \
              f'<w:spacing w:before="20" w:after="20" w:line="260" w:lineRule="auto"/><w:ind w:firstLine="0"/><w:jc w:val="{align}"/>'
        rs = run(content, 11, bold=bold) + ('<w:r><w:tab/></w:r>' if tab else "")
        bd = '<w:tcBorders><w:bottom w:val="single" w:sz="4" w:space="0" w:color="000000"/></w:tcBorders>' if bottom else ""
        return f'<w:tc><w:tcPr><w:tcW w:w="{w}" w:type="dxa"/>{bd}</w:tcPr><w:p><w:pPr>{ppr}</w:pPr>{rs}</w:p></w:tc>'
    out.append("<w:tr><w:trPr><w:tblHeader/></w:trPr>" + cell(W1, head[0], bold=True, bottom=True) + cell(W2, head[1], "center", bold=True, bottom=True) + "</w:tr>")
    for title, page, level in rows:
        ind = "    " * level
        out.append("<w:tr><w:trPr><w:cantSplit/></w:trPr>" + cell(W1, ind + title, tab=True) + cell(W2, page, "center") + "</w:tr>")
    out.append("</w:tbl>")
    return "".join(out)


def list_table(rows, head):
    """Number | Caption | Page table (guide lists of tables / figures / appendices)."""
    W = (1100, 6900, 1000)
    b = '<w:tblBorders>' + "".join(f'<w:{s} w:val="single" w:sz="4" w:space="0" w:color="000000"/>' for s in ("top", "left", "bottom", "right", "insideH", "insideV")) + '</w:tblBorders>'
    out = [f'<w:tbl><w:tblPr><w:tblW w:w="{sum(W)}" w:type="dxa"/><w:jc w:val="center"/>{b}<w:tblLayout w:type="fixed"/></w:tblPr>'
           '<w:tblGrid>' + "".join(f'<w:gridCol w:w="{w}"/>' for w in W) + '</w:tblGrid>']

    def c(w, t, align, bold=False):
        return (f'<w:tc><w:tcPr><w:tcW w:w="{w}" w:type="dxa"/></w:tcPr><w:p><w:pPr><w:spacing w:before="20" w:after="20" w:line="260" w:lineRule="auto"/>'
                f'<w:ind w:firstLine="0"/><w:jc w:val="{align}"/></w:pPr>{run(t, 11, bold=bold)}</w:p></w:tc>')
    out.append("<w:tr><w:trPr><w:tblHeader/></w:trPr>" + c(W[0], head[0], "center", True) + c(W[1], head[1], "center", True) + c(W[2], head[2], "center", True) + "</w:tr>")
    for num, cap, page in rows:
        out.append("<w:tr><w:trPr><w:cantSplit/></w:trPr>" + c(W[0], num, "center") + c(W[1], cap, "left") + c(W[2], page, "center") + "</w:tr>")
    out.append("</w:tbl>")
    return "".join(out)


# ------------------------------------------------------------------ sources and entry collection
def read(p):
    return open(p, encoding="utf-8").read()


chap_md = {c: read(os.path.join(SRC, c + ".md")) for c in CHAPTERS}
refs_md, appx_md = read(os.path.join(SRC, "references.md")), read(os.path.join(SRC, "appendices.md"))
front = json.load(open(os.path.join(FRONT, "front.json"), encoding="utf-8"))
ab_en, ab_ar = read(os.path.join(FRONT, "abstract_en.md")).strip(), read(os.path.join(FRONT, "abstract_ar.md")).strip()
abbr = read(os.path.join(FRONT, "abbreviations.md")).strip()


def strip_attr(h):
    return re.sub(r"\s*\{[^}]*\}\s*$", "", h).strip()


def collect():
    toc, lot, lof, loa = [], [], [], []
    for c in CHAPTERS:
        for m in re.finditer(r"^(#{1,2}) (.+)$", chap_md[c], flags=re.M):
            toc.append((strip_attr(m.group(2)), len(m.group(1)) - 1))
        for m in re.finditer(r"^Table: Table (\d+\.\d+) (.+)$", chap_md[c], flags=re.M):
            lot.append((m.group(1), m.group(2).strip()))
        for m in re.finditer(r"^!\[Figure (\d+\.\d+) ([^\]]+)\]", chap_md[c], flags=re.M):
            lof.append((m.group(1), m.group(2).strip()))
    toc.append(("References", 0))
    toc.append(("Appendices", 0))
    for m in re.finditer(r"^## (Appendix ([A-Z])[:.] .+)$", appx_md, flags=re.M):
        loa.append((m.group(2), strip_attr(m.group(1)).split(": ", 1)[1]))
    for m in re.finditer(r"^Table: Table ([A-Z]\.\d+) (.+)$", appx_md, flags=re.M):
        lot.append((m.group(1), m.group(2).strip()))
    toc.append(("Abstract (in Arabic)", 0))
    return toc, lot, lof, loa


TOC, LOT, LOF, LOA = collect()
FRONT_TOC = [("Examination Committee", 0), ("Declaration of Authorship/ Originality", 0)] + ([("Dedication", 0)] if front.get("dedication") else []) + [("Acknowledgement", 0),
             ("Table of Contents", 0), ("List of Tables", 0), ("List of Figures", 0), ("List of Abbreviations", 0),
             ("List of Appendices", 0), ("Abstract", 0)]


def build_markdown(pages):
    def pg(key):
        return pages.get(key, "00")
    f = front
    cover = raw("".join([
        para([run("[University logo — to be inserted by the author]", 10, italic=True)], after=600),
        para([run(TITLE, 16, bold=True)], after=480, line=360),
        para([run("By", 14, bold=True)], after=120),
        para([run(f["student"], 14, bold=True)], after=480),
        para([run("Supervisor", 14, bold=True)], after=120),
        para([run(f["supervisor"], 14, bold=True)], after=360),
        para([run("Co-supervisor", 14, bold=True)], after=120),
        para([run(f["cosupervisor"], 14, bold=True)], after=600),
        para([run("This Thesis was Submitted in Partial Fulfillment of the Requirements for the Master's Degree in " + f["degree"], 14, bold=True)], after=600),
        para([run("Faculty of Graduate Studies", 14, bold=True)], after=120),
        para([run("Al-Balqa Applied University", 14, bold=True)], after=120),
        para([run("Salt – Jordan", 14, bold=True)], after=120),
        para([run(f["month_year"], 14, bold=True)], after=0),
    ]))
    committee_rows = []
    for name, role, rank in f["committee"]:
        committee_rows.append(para([run(f"{name}, {role}", 12)], align="left", after=0, line=480))
        committee_rows.append(para([run(rank, 12), run("\t" + "." * 36, 12)], align="left", after=240, line=480))
    committee = raw(para([run(f"This thesis ({TITLE}) was successfully defended and approved on " + f["defense_date"], 12)], align="both", after=360, line=480) +
                    para([run("Examination Committee", 12, bold=True), run("\t\t\t\t\t\tSignature", 12, bold=True)], align="left", after=240) +
                    "".join(committee_rows))
    decl = raw(para([run(f"I, ({f['student']}), declare that all the information contained in this thesis ({TITLE}), under the supervision of "
                         f"({f['supervisor']} and {f['cosupervisor']}), is my personal production during my studies at Al-Balqa Applied University. "
                         "I also declare that this thesis has not previously been submitted in whole or in part as a requirement for an academic "
                         "degree, and I accept all the resulting responsibilities in the event that it is proven otherwise. I also authorize the "
                         "university to have the right to copy the dissertation in whole or in part for the purposes of scientific research and "
                         "exchange with educational and research institutions and universities.", 12)], align="both", after=480, line=480) +
               para([run("Name:", 12, bold=True)], after=240) + para([run("Signature:", 12, bold=True)], after=0))
    toc_rows = [(t, pg("H:" + t), l) for t, l in FRONT_TOC[1:]] if False else []
    toc_rows = [(t, pg("H:" + t), l) for t, l in FRONT_TOC] + [(t, pg("H:" + t), l) for t, l in TOC]
    abstract_head = raw("".join([
        para([run("[University logo — to be inserted by the author]", 10, italic=True)], after=240),
        para([run(TITLE, 14, bold=True)], after=120), para([run("By", 12, bold=True)], after=60),
        para([run(f["student"], 12, bold=True)], after=120), para([run("Supervisor", 12, bold=True)], after=60),
        para([run(f["supervisor"], 12, bold=True)], after=120), para([run("Co-supervisor", 12, bold=True)], after=60),
        para([run(f["cosupervisor"], 12, bold=True)], after=360)]))
    parts = [cover, PAGEBREAK,
             "# Examination Committee {.unnumbered}\n\n", committee, PAGEBREAK,
             "# Declaration of Authorship/ Originality {.unnumbered}\n\n", decl, PAGEBREAK,
             *(["# Dedication {.unnumbered}\n\n", f["dedication"] + "\n\n", PAGEBREAK] if f.get("dedication") else []),
             "# Acknowledgement {.unnumbered}\n\n", f["acknowledgement"] + "\n\n", PAGEBREAK,
             "# Table of Contents {.unnumbered}\n\n", raw(toc_table(toc_rows)), PAGEBREAK,
             "# List of Tables {.unnumbered}\n\n", raw(list_table([(n, c, pg("T:" + n)) for n, c in LOT], ("Number", "Table Caption", "Page"))), PAGEBREAK,
             "# List of Figures {.unnumbered}\n\n", raw(list_table([(n, c, pg("F:" + n)) for n, c in LOF], ("Number", "Figure Caption", "Page"))), PAGEBREAK,
             "# List of Abbreviations {.unnumbered}\n\n", abbr + "\n\n", PAGEBREAK,
             "# List of Appendices {.unnumbered}\n\n", raw(list_table([(n, c, pg("A:" + n)) for n, c in LOA], ("Number", "Appendix Title", "Page"))), PAGEBREAK,
             "# Abstract {.unnumbered}\n\n", abstract_head, ab_en + "\n\n"]
    body = []
    for c in CHAPTERS:
        body += [marker("SECT:" + c), chap_md[c] + "\n\n"]
    body += [marker("SECT:references"), "# References {.unnumbered}\n\n", refs_md + "\n\n",
             marker("SECT:appendices"), "# Appendices {.unnumbered}\n\n", appx_md + "\n\n",
             marker("SECT:arabic"), "# الملخص {.unnumbered}\n\n", ab_ar + "\n"]
    return "".join(parts) + "".join(body)


TEXT_W_PT = (21.0 - 3.5 - 2.5) / 2.54 * 72          # text width between the margins
CELL_PAD_PT = 11.8                                   # left + right cell margins (2 x 108 twips = 10.8 pt) + 1 pt
TABLE_PT = 10.5                                      # "Compact" table text


def _metric_font(bold):
    from PIL import ImageFont
    for p in (["/usr/share/fonts/truetype/msttcorefonts/Times_New_Roman" + ("_Bold" if bold else "") + ".ttf"] +
              ["/usr/share/fonts/truetype/liberation/LiberationSerif-" + ("Bold" if bold else "Regular") + ".ttf"]):
        if os.path.exists(p):
            return ImageFont.truetype(p, 1000)
    return None


_MF = {}


def text_pt(s, bold=False, size=TABLE_PT):
    if bold not in _MF:
        _MF[bold] = _metric_font(bold)
    f = _MF[bold]
    return (f.getlength(s) * size / 1000) if f else len(s) * size * 0.5


def unbreakable(cell):
    c = re.sub(r"\*\*|\*|`", "", cell)
    c = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", c)
    toks = []
    for w in c.split():
        toks += [t for t in re.split(r"(?<=[-–/])", w) if t]
    return toks


WIDTH_WARNINGS = []
SMALL_TABLES = {}                                    # header text -> reduced table font size (guide item 4)


def widths(md, budget=88):
    L = md.split("\n")
    i = 0
    while i < len(L):
        if L[i].startswith("|") and i + 1 < len(L) and re.match(r"^\|(\s*:?-+:?\s*\|)+\s*$", L[i + 1]):
            j = i + 2
            while j < len(L) and L[j].startswith("|"):
                j += 1
            rows = [[c.strip() for c in r.strip().strip("|").split("|")] for r in [L[i]] + L[i + 2:j]]
            n = len(rows[0])
            if n >= 2 and all(len(r) == n for r in rows):
                lo, want = [], []
                for k in range(n):
                    cells = [r[k] for r in rows]
                    word = max(max((len(x) for c in cells[1:] for x in c.split()), default=1),
                               max((round(len(x) * 1.3) for x in cells[0].split()), default=1))
                    longest = max(len(c) for c in cells)
                    lo.append(min(word, 18) + 2)
                    want.append(max(min(longest, 70) - word, 0))
                spare = max(budget - sum(lo), 0)
                tw = sum(want) or 1
                w = [lo[k] + spare * want[k] / tw for k in range(n)]
                tot = sum(w)
                pct = [100 * x / tot for x in w]
                # measured minimum: the longest unbreakable word of each column must fit on one line
                need = []
                for k in range(n):
                    m = max([text_pt(t, bold=True) for t in unbreakable(rows[0][k])] +
                            [text_pt(t, bold=r[k].startswith("**")) for r in rows[1:] for t in unbreakable(r[k])] + [0])
                    need.append(100 * (m + CELL_PAD_PT) / TEXT_W_PT)
                size = TABLE_PT
                while sum(need) > 100 and size > 8.5:
                    size -= 0.5
                    need = []
                    for k in range(n):
                        m = max([text_pt(t, bold=True, size=size) for t in unbreakable(rows[0][k])] +
                                [text_pt(t, bold=r[k].startswith("**"), size=size) for r in rows[1:] for t in unbreakable(r[k])] + [0])
                        need.append(100 * (m + CELL_PAD_PT) / TEXT_W_PT)
                if size < TABLE_PT:
                    SMALL_TABLES[re.sub(r"[*`]", "", " ".join(rows[0]))] = size
                if sum(need) > 100:
                    WIDTH_WARNINGS.append((L[i][:60], round(sum(need), 1)))
                    pct = [100 * x / sum(need) for x in need]
                else:
                    for _ in range(20):
                        short = [k for k in range(n) if pct[k] < need[k] - 1e-9]
                        if not short:
                            break
                        deficit = sum(need[k] - pct[k] for k in short)
                        for k in short:
                            pct[k] = need[k]
                        slack = {k: pct[k] - need[k] for k in range(n) if k not in short and pct[k] > need[k]}
                        st_ = sum(slack.values()) or 1
                        for k, v in slack.items():
                            pct[k] -= deficit * v / st_
                L[i + 1] = "|" + "|".join("-" * max(3, round(10 * x)) for x in pct) + "|"
            i = j
        else:
            i += 1
    return "\n".join(L)


def pandoc(md, out):
    md = widths(md)
    src = os.path.join(BUILD, "thesis.md")
    open(src, "w", encoding="utf-8").write(md)
    subprocess.run([P, "-f", "markdown+pipe_tables+raw_attribute+fenced_divs+bracketed_spans+lists_without_preceding_blankline", src, "--resource-path", ":".join([TH, PROJ, ROOT]),
                    "--reference-doc", REF, "--columns", "20", "-M", "lang=en-US", "-o", out], check=True, cwd=TH)


SECT_RE = re.compile(r"<w:p>(?:(?!<w:p>).)*?@@SECT:(\w+)@@.*?</w:p>", re.S)


def postprocess(path):
    z = zipfile.ZipFile(path)
    F = {n: z.read(n) for n in z.namelist()}
    z.close()
    X = F["word/document.xml"].decode()
    body_sect = re.findall(r"<w:sectPr\b.*?</w:sectPr>", X, flags=re.S)[-1]
    hdr = "".join(re.findall(r"<w:headerReference[^>]*/>", body_sect))
    ftr = "".join(re.findall(r"<w:footerReference[^>]*/>", body_sect))
    geo = "".join(re.findall(r"<w:(?:pgSz|pgMar|cols|docGrid)\b[^>]*/>", body_sect))

    def sect(fmt, start=None):
        s = f' w:start="{start}"' if start is not None else ""
        return f'<w:sectPr>{hdr}{ftr}<w:type w:val="nextPage"/>{geo}<w:pgNumType w:fmt="{fmt}"{s}/><w:titlePg/></w:sectPr>'
    names = [m.group(1) for m in SECT_RE.finditer(X)]
    # the marker before chapter 1 closes the preliminary section; later markers close the previous main section
    props = {}
    prev = None
    for n in names:
        props[n] = sect("lowerRoman", 1) if prev is None else sect("decimal", 1 if prev == "ch1" else None)
        prev = n
    X = SECT_RE.sub(lambda m: f'<w:p><w:pPr>{props[m.group(1)]}<w:spacing w:before="0" w:after="0" w:line="20" w:lineRule="exact"/></w:pPr></w:p>', X)
    X = X[:X.rindex(body_sect)] + sect("decimal") + X[X.rindex(body_sect) + len(body_sect):]
    # front matter heading 1 (not first): each starts on a new page through explicit breaks; no extra break needed.
    # Arabic abstract: right-to-left paragraphs after the last marker
    i = X.rfind(">الملخص<")
    if i > 0:
        j = X.rfind("<w:p>", 0, i)
        tail = X[j:]
        tail = re.sub(r"<w:pPr>", "<w:pPr><w:bidi/>", tail)
        tail = re.sub(r"<w:p>(?!<w:pPr>)", "<w:p><w:pPr><w:bidi/></w:pPr>", tail)
        tail = re.sub(r"<w:rPr>", "<w:rPr><w:rtl/>", tail)
        X = X[:j] + tail
    # list items outside tables: 12 pt double-spaced "List Text" instead of pandoc's tight "Compact"
    sid = re.search(r'<w:style w:type="paragraph"[^>]*w:styleId="([^"]+)"[^>]*>\s*<w:name w:val="List Text"', F["word/styles.xml"].decode())
    lid = sid.group(1) if sid else "ListText"
    parts = re.split(r"(<w:tbl>.*?</w:tbl>)", X, flags=re.S)
    for k in range(0, len(parts), 2):
        parts[k] = re.sub(r'<w:pStyle w:val="Compact" ?/>((?:(?!</w:pPr>).)*<w:numPr>)', f'<w:pStyle w:val="{lid}"/>\\1', parts[k], flags=re.S)
    X = "".join(parts)
    F["word/document.xml"] = X.encode()
    s = F["word/settings.xml"].decode()
    if "<w:evenAndOddHeaders" in s:
        s = re.sub(r"<w:evenAndOddHeaders[^>]*/>", "", s)
    F["word/settings.xml"] = s.encode()
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as zo:
        for n in sorted(F, key=lambda n: (n != "[Content_Types].xml", n)):
            zo.writestr(n, F[n])


def finalize(path):
    """Arabic abstract (guide items 3-5): Simplified Arabic for complex script, 14 pt text, 16 pt heading,
    1.5 line spacing, right-to-left. Uses python-docx so that every element is inserted in schema order."""
    d = Document(path)
    from docx.text.paragraph import Paragraph as _P   # submission edition: a page-break paragraph directly after a table
    for _p in list(d.element.body.iterchildren(qn("w:p"))):   # is replaced by "page break before" on the next paragraph,
        _prev, _next = _p.getprevious(), _p.getnext()       # so that a table ending at the foot of a page leaves no blank page
        while _next is not None and _next.tag in (qn("w:bookmarkStart"), qn("w:bookmarkEnd")):
            _next = _next.getnext()
        _brs = _p.findall(".//" + qn("w:br"))
        if (len(_brs) == 1 and _brs[0].get(qn("w:type")) == "page" and not "".join(_p.itertext()).strip()
                and _prev is not None and _prev.tag == qn("w:tbl") and _next is not None and _next.tag == qn("w:p")):
            _P(_next, None).paragraph_format.page_break_before = True
            _p.getparent().remove(_p)
    for _tr in d.element.body.iter(qn("w:tr")):        # submission edition: no table row is split across two pages
        _trPr = _tr.get_or_add_trPr()
        if _trPr.find(qn("w:cantSplit")) is None:
            _cs = OxmlElement("w:cantSplit")
            _after = [e for e in _trPr if e.tag in {qn(x) for x in ("w:trHeight", "w:tblHeader", "w:tblCellSpacing", "w:jc", "w:hidden", "w:ins", "w:del", "w:trPrChange")}]
            _after[0].addprevious(_cs) if _after else _trPr.append(_cs)
    for _tbl in d.tables:                             # short tables (<= 18 rows) are kept on one page
        if len(_tbl.rows) <= 18:
            for _row in _tbl.rows[:-1]:
                for _c in _row.cells:
                    for _q in _c.paragraphs:
                        _q.paragraph_format.keep_with_next = True
    for _q in d.paragraphs:                           # a figure stays with its caption (caption below)
        if _q._p.findall(".//" + qn("w:drawing")):
            _q.paragraph_format.keep_with_next = True
    for _tbl in d.tables:                             # a table caption (above) stays with its table
        _cap = _tbl._tbl.getprevious()
        while _cap is not None and _cap.tag in (qn("w:bookmarkStart"), qn("w:bookmarkEnd")):
            _cap = _cap.getprevious()
        if _cap is not None and _cap.tag == qn("w:p") and "".join(_cap.itertext()).strip().startswith("Table "):
            _P(_cap, None).paragraph_format.keep_with_next = True
    from docx.enum.text import WD_BREAK   # supervisor revision, 6 Dec 2026
    for _q in d.paragraphs:               # G8: "Chapter Three" on one line, the title on the next
        _m = re.match(r"^(Chapter (?:One|Two|Three|Four|Five|Six)): (.+)$", _q.text.strip())
        if _m and _q.style.name.startswith("Heading 1") and _q.runs:
            for _r in _q.runs[1:]:
                _r._r.getparent().remove(_r._r)
            _q.runs[0].text = _m.group(1)
            _q.runs[0].add_break(WD_BREAK.LINE)
            _q.runs[0].add_text(_m.group(2))
    for _tbl in d.tables:                 # G6: table notes, 10 pt, justified, with a rule under the table
        _n = _tbl._tbl.getnext()
        while _n is not None and _n.tag in (qn("w:bookmarkStart"), qn("w:bookmarkEnd")):
            _n = _n.getnext()
        if _n is not None and _n.tag == qn("w:p") and "".join(_n.itertext()).startswith("Note:"):
            _np = _P(_n, None)
            _np.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            _np.paragraph_format.first_line_indent = Cm(0)
            _np.paragraph_format.line_spacing = 1.0
            _np.paragraph_format.space_before, _np.paragraph_format.space_after = Pt(3), Pt(12)
            for _r in _np.runs:
                _r.font.size = Pt(10)
            _tp = _tbl._tbl.tblPr
            _b = _tp.find(qn("w:tblBorders"))
            if _b is None:
                _b = OxmlElement("w:tblBorders")
                _after = [e for e in _tp if e.tag in {qn(x) for x in ("w:shd", "w:tblLayout", "w:tblCellMar", "w:tblLook", "w:tblCaption", "w:tblDescription")}]
                _after[0].addprevious(_b) if _after else _tp.append(_b)
            for _e in _b.findall(qn("w:bottom")):
                _b.remove(_e)
            _bot = OxmlElement("w:bottom")
            for _k, _v in (("w:val", "single"), ("w:sz", "6"), ("w:space", "0"), ("w:color", "000000")):
                _bot.set(qn(_k), _v)
            _b.append(_bot)
    _inref = False
    for _q in d.paragraphs:               # C3-12: Algorithm 1 caption stays with its pseudocode; R-1: references justified
        _tx = _q.text.strip()
        if _tx.startswith("Algorithm 1 "):
            _q.paragraph_format.keep_with_next = True
            _q.paragraph_format.first_line_indent = Cm(0)
        if _q.style.name.startswith("Heading 1"):
            _inref = _tx == "References"
        elif _inref and _tx:
            _q.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    try:                                             # pandoc adds "Source Code" only at conversion time
        sc = d.styles["Source Code"]
        setfont(sc, 10.5)
        _pf = sc.paragraph_format
        _pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
        _pf.line_spacing = 1.15
        _pf.first_line_indent = Cm(0)
        _pf.space_before, _pf.space_after = Pt(0), Pt(0)
    except KeyError:
        pass
    ps = d.paragraphs
    idx = max((i for i, p in enumerate(ps) if p.text.strip() == "الملخص"), default=None)
    if idx is None:
        d.save(path)
        return
    for tbl in d.tables:
        try:
            head = " ".join(c.text.strip() for c in tbl.rows[0].cells)
        except Exception:
            continue
        size = SMALL_TABLES.get(head)
        if size:
            for row in tbl.rows:
                for c in row.cells:
                    for p in c.paragraphs:
                        for r in p.runs:
                            r.font.size = Pt(size)
                            rPr = r._r.get_or_add_rPr()
                            for e in rPr.findall(qn("w:szCs")):
                                rPr.remove(e)
                            szcs = OxmlElement("w:szCs")
                            szcs.set(qn("w:val"), str(int(size * 2)))
                            rPr.find(qn("w:sz")).addnext(szcs)
    for k, p in enumerate(ps[idx:]):
        pPr = p._p.get_or_add_pPr()
        for b in pPr.findall(qn("w:bidi")):
            pPr.remove(b)
        bidi = OxmlElement("w:bidi")
        pPr.insert_element_before(bidi, "w:adjustRightInd", "w:snapToGrid", "w:spacing", "w:ind", "w:contextualSpacing",
                                  "w:mirrorIndents", "w:suppressOverlap", "w:jc", "w:textDirection", "w:textAlignment",
                                  "w:textboxTightWrap", "w:outlineLvl", "w:divId", "w:cnfStyle", "w:rPr", "w:sectPr",
                                  "w:pPrChange")
        if k > 0:
            p.paragraph_format.line_spacing = 1.5
        if 0 < k < 6 and p.runs and p.runs[0].bold:      # submission edition: title, researcher and supervisor lines centred (guide model 6)
            p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.first_line_indent = Cm(0)
        size = 16 if k == 0 else 14
        for r in p.runs:
            rPr = r._r.get_or_add_rPr()
            for t in ("w:rtl",):
                for e in rPr.findall(qn(t)):
                    rPr.remove(e)
            r.font.name = FONT
            rf = rPr.find(qn("w:rFonts"))
            rf.set(qn("w:cs"), ARFONT)
            r.font.size = Pt(size)
            for e in rPr.findall(qn("w:szCs")):
                rPr.remove(e)
            szcs = OxmlElement("w:szCs")
            szcs.set(qn("w:val"), str(size * 2))
            rPr.find(qn("w:sz")).addnext(szcs)
            r.font.rtl = True
            if k == 0 or r.bold:
                bcs = rPr.find(qn("w:bCs"))
                if bcs is None:
                    bcs = OxmlElement("w:bCs")
                    rPr.find(qn("w:b")).addnext(bcs) if rPr.find(qn("w:b")) is not None else None
    d.save(path)


def font_cleanup(path):
    """Guide item 3: no text in a font other than Times New Roman (English) or Simplified Arabic (Arabic).
    Bullet glyphs defined in Symbol, Courier New or Wingdings become Times New Roman glyphs; theme fonts become
    Times New Roman so that no style falls back to the template's Aptos."""
    z = zipfile.ZipFile(path)
    F = {n: z.read(n) for n in z.namelist()}
    z.close()
    glyph = {"Symbol": "\u2022", "Courier New": "\u25e6", "Wingdings": "\u25aa"}

    def lvl(m):
        b = m.group(0)
        for fnt, ch in glyph.items():
            if f'w:ascii="{fnt}"' in b:
                b = re.sub(r'<w:lvlText w:val="[^"]*"/>', f'<w:lvlText w:val="{ch}"/>', b)
                b = b.replace(f'"{fnt}"', f'"{FONT}"')
        return b
    if "word/numbering.xml" in F:
        F["word/numbering.xml"] = re.sub(r"<w:lvl\b.*?</w:lvl>", lvl, F["word/numbering.xml"].decode(), flags=re.S).encode()
    for n in [n for n in F if n.startswith("word/theme/")]:
        F[n] = re.sub(r'(<a:(?:latin|ea|cs) typeface=")[^"]*(")', r"\1" + FONT + r"\2", F[n].decode()).encode()
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as zo:
        for n in sorted(F, key=lambda n: (n != "[Content_Types].xml", n)):
            zo.writestr(n, F[n])


def to_pdf(docx):
    prof = "file://" + os.path.join(BUILD, "lo_profile")
    subprocess.run(["soffice", f"-env:UserInstallation={prof}", "--headless", "--convert-to", "pdf", "--outdir", os.path.dirname(docx), docx],
                   check=True, capture_output=True, timeout=900)
    return docx[:-5] + ".pdf"


def roman(n):
    vals = [(1000, "m"), (900, "cm"), (500, "d"), (400, "cd"), (100, "c"), (90, "xc"), (50, "l"), (40, "xl"), (10, "x"), (9, "ix"), (5, "v"), (4, "iv"), (1, "i")]
    out = ""
    for v, s in vals:
        while n >= v:
            out += s
            n -= v
    return out


def locate(pdf):
    from pypdf import PdfReader
    rd = PdfReader(pdf)
    n = len(rd.pages)
    texts = [re.sub(r"\s+", " ", (p.extract_text() or "")) for p in rd.pages]
    outline = []

    def walk(items):
        for it in items:
            if isinstance(it, list):
                walk(it)
            else:
                try:
                    outline.append((re.sub(r"\s+", " ", it.title).strip(), rd.get_destination_page_number(it)))
                except Exception:
                    pass
    walk(rd.outline)
    head = {}
    for t, p in outline:
        head.setdefault(t, p)
    ch1 = next(p for t, p in outline if t.startswith("Chapter One"))
    norm = lambda s: re.sub(r"[\s:]+", " ", s).strip().lower()  # noqa: E731
    for t, p in outline:                     # two-line chapter headings (G8): match without the colon
        head.setdefault(norm(t), p)
    lab = lambda p: roman(p + 1) if p < ch1 else str(p - ch1 + 1)  # noqa: E731
    pages = {}
    for t, _ in FRONT_TOC + TOC:
        key = t if t != "Abstract (in Arabic)" else "الملخص"
        if key in head or norm(key) in head:
            pages["H:" + t] = lab(head[key] if key in head else head[norm(key)])
    for kind, items in (("T", LOT), ("F", LOF)):
        word = "Table" if kind == "T" else "Figure"
        for num, cap in items:   # submission edition: match the caption itself, not the first in-text mention
            words = re.sub(r"[*`_]", "", cap).split()[:3]
            pat = f"{word} {num} " + " ".join(words)
            for p in range(ch1, n):
                if pat in texts[p].replace("_", ""):
                    pages[f"{kind}:{num}"] = lab(p)
                    break
            else:
                pat = f"{word} {num} "
                for p in range(ch1, n):
                    if pat in texts[p]:
                        pages[f"{kind}:{num}"] = lab(p)
                        print("caption not matched, first mention used:", kind, num)
                        break
    for num, title in LOA:
        for t, p in outline:
            if t.startswith(f"Appendix {num}"):
                pages[f"A:{num}"] = lab(p)
                break
    refs_p = head.get("References")
    appx_p = head.get("Appendices")
    ar_p = head.get("الملخص")
    stats = {"pdf_pages": n, "preliminary_pages": ch1, "chapter1_pdf_index": ch1 + 1,
             "pages_excluding_appendices": (appx_p if appx_p is not None else n) + ((n - ar_p) if ar_p is not None else 0),
             "pages_including_appendices": n, "appendix_pages": ((ar_p if ar_p is not None else n) - appx_p) if appx_p is not None else 0,
             "references_start_label": lab(refs_p) if refs_p is not None else None}
    return pages, stats


if __name__ == "__main__":
    pages = {}
    for it in range(3):
        md = build_markdown(pages)
        docx = OUT + ".docx"
        pandoc(md, docx)
        postprocess(docx)
        finalize(docx)
        font_cleanup(docx)
        pdf = to_pdf(docx)
        new, stats = locate(pdf)
        print("pass", it + 1, stats, flush=True)
        if new == pages:
            break
        pages = new
    json.dump({"pages": pages, "stats": stats}, open(os.path.join(BUILD, "page_map.json"), "w"), indent=1, ensure_ascii=False)
    missing = [k for k in ["H:" + t for t, _ in FRONT_TOC + TOC] + ["T:" + n for n, _ in LOT] + ["F:" + n for n, _ in LOF] if k not in pages]
    print("unlocated entries:", missing)
    print("tables set in a smaller font:", SMALL_TABLES)
    print("tables whose unbreakable words cannot all fit:", WIDTH_WARNINGS)
