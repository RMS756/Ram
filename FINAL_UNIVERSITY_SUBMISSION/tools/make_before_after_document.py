"""Before/after document for the supervisor (revision of 6 December 2026).

'Before' is the edition the supervisor reviewed: FINAL (commit 474a044). 'After' is FINAL_v3, the current sources.
Texts are copied verbatim from the Markdown sources and rendered, not retyped. Output:
SUPERVISOR_REVISION_2026-12-06/Before_After_for_Supervisor.docx and .pdf. Read-only towards the thesis.
"""
import os, re, subprocess
from pathlib import Path

import pypandoc
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor, Cm

D = Path(__file__).resolve().parents[1]
OUTDIR = D / "SUPERVISOR_REVISION_2026-12-06"
OUT = OUTDIR / "Before_After_for_Supervisor.docx"
BEFORE = "474a044"


def old(p):
    return subprocess.run(["git", "show", f"{BEFORE}:FINAL_UNIVERSITY_SUBMISSION/thesis/{p}"], capture_output=True,
                          text=True, cwd=D, check=True).stdout


def new(p):
    return (D / "thesis" / p).read_text(encoding="utf-8")


def sec(t, n):
    m = re.search(r"^## %s .*?(?=^## |\Z)" % re.escape(n), t, re.M | re.S)
    return m.group(0).strip()


def body(t):
    """Drop the section heading; turn inner headings into bold paragraphs; cut the traceability table of 1.6."""
    t = re.sub(r"^## .*\n+", "", t.strip(), count=1)
    t = t.split("\n\nTable 1.2 traces")[0].split("\n\nTable 1.1 traces")[0]
    t = re.sub(r"^#{3,} (.+)$", r"**\1**", t, flags=re.M)
    return t.strip()


def ab(t):
    t = re.sub(r"^\*\[[^\]]*\]\*\s*$", "", t, flags=re.M)        # logo placeholder line
    return t.strip()


def block(label, style, text, rtl=False):
    inner = f"::: {{dir=rtl}}\n{text}\n:::" if rtl else text
    return f"**{label}**\n\n::: {{custom-style=\"{style}\"}}\n{inner}\n:::\n"


o1, n1 = old("src/ch1.md"), new("src/ch1.md")
rq_old = re.findall(r"^- \*\*(RQ\d)[.:]\*\* (.+)$", sec(o1, "1.6"), re.M)
rq_new = dict(re.findall(r"^- \*\*(RQ\d)[.:]\*\* (.+)$", sec(n1, "1.6"), re.M))
rq_tab = "\n".join(f"| {k} | {v} | {rq_new[k]} |" for k, v in rq_old)

rq_detail = re.search(r"All three questions concern.*?alone\.", sec(n1, "1.6"), re.S).group(0)
B, A = "Before: the edition you reviewed (FINAL, 1 December 2026)", "After: revised edition (FINAL_v3, 9 December 2026)"
md = f"""---
title: "Revisions requested at the review meeting of 6 December 2026"
subtitle: "Runtime Evaluation and Mitigation (REM): A Security Framework for Financial AI Agents — text before and after"
---

This document shows the passages whose wording changed in substance after the review meeting of 6 December 2026. For
each passage, the text of the edition you reviewed (FINAL, 1 December 2026) is followed by the text of the revised
edition (FINAL_v3, 9 December 2026). Both texts are copied from the thesis sources without retyping. Section and table
numbers inside the revised text are those of FINAL_v3. No number, result, statistical conclusion, D1 rule, layer role,
protocol or reference entry was changed.

# Overview of the structural changes

| Item | Before (FINAL) | After (FINAL_v3) |
|---|---|---|
| Chapter headings | "CHAPTER THREE: THE PROPOSED REM FRAMEWORK AND THE D1 ALGORITHM" (one line, capitals) | "Chapter Three" on one line, the title below in Title Case: "The Proposed REM Framework" |
| Chapter Four title | Research Methodology and Experimental Design | Framework Methodology (Section 4.1: Framework design) |
| Chapter openings | Most chapters started directly with Section x.1 | Every chapter opens with a short overview paragraph |
| Research questions (Section 1.6) | RQ1 and RQ2 in long form; "The supervisor has approved all three" | RQ1 and RQ2 shortened, with their operational detail in the following sentence; RQ3 unchanged; the approval sentence deleted |
| Objectives (Section 1.5) | Seven | Five (1 + 2 and 5 + 6 merged; no content dropped) |
| Scope and limitations (Section 1.8) | One section, mixed | 1.8.1 Scope and 1.8.2 Limitations; the limitations of this thesis formerly in Chapter Two moved here |
| Tables | 29 numbered tables; many tables without number or title | 66 tables, all numbered, titled and introduced in the text before them |
| Captions | Bold, with a period after the number, long explanations | Not bold, no period after the number, short titles; explanations in a note under the table |
| Bold run-in headings ("Data.", "Scope." ...) | Throughout | Removed: merged into the sentence, turned into "Label:", or deleted |
| "Established" / "What is (not) established" | Used | Removed throughout |
| Chapter Five | "5.1 Reading the results"; headings "RQ1: ...", "RQ2: ...", "RQ3: ..."; "Answer to RQ1" | Former 5.1 is the chapter introduction; 5.1 Experiment implementation and verification; headings "Results: ..."; answers begin "Based on these results, ..."; tables explained |
| Section 3.9 | What REM_ADV does not do | Limitations of REM_ADV |
| Section 6.5 | Recommendations for practice | Practical recommendations |
| Section 6.7 | Concluding remarks | Deleted |
| Spelling | Mixed British and American | American throughout |
| Supervisor's name | Prof. Omar Ahmad Alzubi | Prof. Omar Ahmed Alzubi |

# Research questions at a glance (Section 1.6)

| | Before (FINAL) | After (FINAL_v3) |
|---|---|---|
{rq_tab}

In FINAL_v3, the operational detail removed from RQ1 and RQ2 follows the questions: "{rq_detail}"

# Abstract (English)

{block(B, "Before Text", ab(old("front/abstract_en.md")))}
{block(A, "After Text", ab(new("front/abstract_en.md")))}
# Abstract (Arabic)

{block(B, "Before Text", ab(old("front/abstract_ar.md")), rtl=True)}
{block(A, "After Text", ab(new("front/abstract_ar.md")), rtl=True)}
# Section 1.4 Research gap

{block(B, "Before Text", body(sec(o1, "1.4")))}
{block(A, "After Text", body(sec(n1, "1.4")))}
# Section 1.5 Aim and objectives

{block(B, "Before Text", body(sec(o1, "1.5")))}
{block(A, "After Text", body(sec(n1, "1.5")))}
# Section 1.6 Research questions

{block(B, "Before Text", body(sec(o1, "1.6")))}
{block(A, "After Text", body(sec(n1, "1.6")))}
# Section 1.7 Contributions

{block(B, "Before Text", body(sec(o1, "1.7")))}
{block(A, "After Text", body(sec(n1, "1.7")))}
# Section 1.8 Scope and limitations

{block(B, "Before Text", body(sec(o1, "1.8")))}
{block(A, "After Text", body(sec(n1, "1.8")))}
# Section 6.7 Concluding remarks (deleted)

{block(B, "Before Text", body(sec(old("src/ch6.md"), "6.7")))}
**After (FINAL_v3)**

::: {{custom-style="After Text"}}
Section 6.7 no longer exists. Chapter Six ends with Section 6.6 (Future work), which closes with one sentence: "Each of
these lines of work would extend the evidence of this thesis beyond recorded, static attacks on one banking suite." No
number was removed with Section 6.7; the limits it alluded to are stated in Sections 1.8.2 and 6.3.
:::
"""
src = OUTDIR / "Before_After_for_Supervisor.md"
src.write_text(md, encoding="utf-8")
pypandoc.convert_text(md, "docx", format="markdown+pipe_tables+fenced_divs", outputfile=str(OUT))

# ------------------------------------------------------------------ layout
d = Document(str(OUT))
for s in d.styles:
    try:
        f = s.font
    except AttributeError:
        continue
    f.name = "Times New Roman"
    rpr = s.element.get_or_add_rPr()
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts")
        rpr.insert(0, rf)
    for k in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rf.set(qn(k), "Times New Roman" if k != "w:cs" else "Simplified Arabic")
    for k in ("w:asciiTheme", "w:hAnsiTheme", "w:cstheme", "w:eastAsiaTheme"):
        if rf.get(qn(k)) is not None:
            del rf.attrib[qn(k)]
d.styles["Normal"].font.size = Pt(11)
for n, sz in (("Title", 18), ("Subtitle", 12), ("Heading 1", 14)):
    if n in [s.name for s in d.styles]:
        d.styles[n].font.size = Pt(sz)
        d.styles[n].font.color.rgb = RGBColor(0, 0, 0)
for name, col in (("Before Text", RGBColor(0x59, 0x59, 0x59)), ("After Text", RGBColor(0, 0, 0))):
    if name in [s.name for s in d.styles]:
        st = d.styles[name]
        st.font.color.rgb = col
        pPr = st.element.get_or_add_pPr()
        bdr = OxmlElement("w:pBdr")
        left = OxmlElement("w:left")
        for k, v in (("w:val", "single"), ("w:sz", "18"), ("w:space", "8"),
                     ("w:color", "A6A6A6" if name == "Before Text" else "1F4E79")):
            left.set(qn(k), v)
        bdr.append(left)
        pPr.append(bdr)
        st.paragraph_format.left_indent = Cm(0.6)
for sec_ in d.sections:
    sec_.page_width, sec_.page_height = Cm(21), Cm(29.7)
    sec_.left_margin = sec_.right_margin = Cm(2.2)
    sec_.top_margin = sec_.bottom_margin = Cm(2.2)
for t in d.tables:
    t.style = d.styles["Table"] if "Table" in [s.name for s in d.styles] else t.style
    tblPr = t._tbl.tblPr
    b = OxmlElement("w:tblBorders")
    for e in ("top", "left", "bottom", "right", "insideH", "insideV"):
        x = OxmlElement(f"w:{e}")
        for k, v in (("w:val", "single"), ("w:sz", "4"), ("w:space", "0"), ("w:color", "808080")):
            x.set(qn(k), v)
        b.append(x)
    tblPr.append(b)
    for row in t.rows:
        for c in row.cells:
            for p in c.paragraphs:
                for r in p.runs:
                    r.font.size = Pt(9.5)
for p in d.paragraphs:
    if p.style.name in ("Before Text", "After Text") and p._p.pPr is not None and p._p.pPr.find(qn("w:bidi")) is not None:
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
d.save(str(OUT))
subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(OUTDIR), str(OUT)], check=True,
               capture_output=True, timeout=300)
print("written", OUT, OUT.with_suffix(".pdf"))
