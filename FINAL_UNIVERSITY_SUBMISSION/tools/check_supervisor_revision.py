"""Checks of the supervisor revision of 6 December 2026 (instructions, Section 3, items 1-8 and 10).

Read-only. Inputs: thesis/src/*.md, thesis/front/*, the FINAL_v3 PDF and DOCX, and (for the citation comparison) the
FINAL_v2 sources at commit ae59972. Output: validation_logs/supervisor_revision_check.json. Exit 1 on any failure.
"""
import json, os, re, subprocess, sys, zipfile
from pathlib import Path

D = Path(__file__).resolve().parents[1]
T = D / "thesis"
NAME = os.environ.get("REM_THESIS_NAME", "REM_Thesis_Submission_2026_FINAL_v3")
PDF, DOCX = T / f"{NAME}.pdf", T / f"{NAME}.docx"
CH = {f"ch{i}": (T / "src" / f"ch{i}.md").read_text(encoding="utf-8") for i in range(1, 7)}
APX = (T / "src" / "appendices.md").read_text(encoding="utf-8")
FRONT = {p.name: p.read_text(encoding="utf-8") for p in (T / "front").glob("*") if p.suffix in (".md", ".json")}
ALL = dict(CH, appendices=APX, **FRONT)
R = {}


def res(key, ok, detail):
    R[key] = {"ok": bool(ok), "detail": detail}


pdf_text = subprocess.run(["pdftotext", str(PDF), "-"], capture_output=True, text=True).stdout
pdf_layout = subprocess.run(["pdftotext", "-layout", str(PDF), "-"], capture_output=True, text=True).stdout

# 1. "establish" in the sources and in the PDF text
hits = [(k, m.group(0)) for k, t in ALL.items() for m in re.finditer(r"(?i)\w*establish\w*", t)]
pdf_hits = re.findall(r"(?i)\w*establish\w*", pdf_text)
res("1_establish", not hits and not pdf_hits, {"sources": hits, "pdf": pdf_hits})

# 2. British forms of the G1 list (exceptions: reference titles, code spans, the guide's heading 'Acknowledgement')
sys.path.insert(0, str(D / "tools"))
BRIT = ["analysed", "analyse", "behaviour", "behavioural", "behaviourally", "canonicalisation", "characterised",
        "maximise", "minimise", "minimises", "minimising", "normalised", "optimised", "organisation", "organise",
        "organises", "recognise", "recognised", "recognises", "summarise", "summarised", "summarises", "labelled",
        "labelling", "labour", "favour", "catalogue", "modelled", "modelling", "towards", "centre", "colour", "judgement",
        "whilst", "amongst", "defence"]
brit = [(k, w) for k, t in ALL.items() for w in BRIT if re.search(r"\b%s\b" % w, re.sub(r"`[^`]*`", "", t), re.I)]
body_pdf = pdf_text.split("\nReferences\n")[0] + ("\n".join(pdf_text.split("\nAppendices\n")[1:]) if "\nAppendices\n" in pdf_text else "")
code = "\n".join(re.findall(r"```(.*?)```", CH["ch3"], re.S))          # the pseudocode body is frozen (exception)
body_pdf = "\n".join(l for l in body_pdf.split("\n") if not (l.strip() and l.strip() in code))
brit_pdf = sorted({w for w in BRIT if re.search(r"\b%s\b" % w, body_pdf, re.I)})
res("2_american_spelling", not brit and not brit_pdf, {"sources": brit, "pdf_outside_references": brit_pdf})

# 3. captions
probs = []
for k, t in dict(CH, appendices=APX).items():
    L = t.split("\n")
    for i, l in enumerate(L):
        if l.startswith("|") and (i == 0 or not L[i - 1].startswith("|")):
            j = i - 1
            while j >= 0 and not L[j].strip():
                j -= 1
            if j < 0 or not L[j].startswith("Table: Table "):
                probs.append((k, i + 1, "table without caption", l[:60]))
        if l.startswith("Table: ") and not re.match(r"^Table: Table [A-E0-9]+\.\d+ [^.*]", l):
            probs.append((k, i + 1, "caption format (period after number or bold)", l[:80]))
        if l.startswith("![") and not re.match(r"^!\[Figure \d+\.\d+ [^.*]", l):
            probs.append((k, i + 1, "figure caption format", l[:80]))
        if l == "```" and sum(x.startswith("```") for x in L[:i]) % 2 == 0:   # opening fence of a code block (not raw openxml)
            if not any(x.startswith("Algorithm 1 ") for x in L[max(0, i - 3):i]):
                probs.append((k, i + 1, "pseudocode without 'Algorithm 1' caption", ""))
with zipfile.ZipFile(DOCX) as z:
    styles = z.read("word/styles.xml").decode()
cap_bold = []
for sid in ("TableCaption", "ImageCaption", "Caption"):
    m = re.search(r'<w:style [^>]*w:styleId="%s".*?</w:style>' % sid, styles, re.S)
    if m and re.search(r"<w:b/>|<w:b w:val=\"(1|true)\"/>", m.group(0)):
        cap_bold.append(sid)
res("3_captions", not probs and not cap_bold, {"problems": probs, "bold_caption_styles": cap_bold})

# 4. every table, figure and algorithm is referred to in the text before (or at) its position
REF = re.compile(r"\b(Tables?|Figures?|Algorithm)\s+((?:(?:[A-E]|\d+)(?:\.\d+)?)(?:(?:\s*(?:,|and|to|–)\s*)(?:(?:[A-E]|\d+)(?:\.\d+)?))*)")


def expand(kind, lst):
    toks = re.split(r"(\s*(?:,|and|to|–)\s*)", lst)
    out, prev, rng = [], None, False
    for x in toks:
        if re.fullmatch(r"\s*(to|–)\s*", x):
            rng = True
            continue
        if re.fullmatch(r"\s*(,|and)\s*", x) or not x.strip():
            continue
        if rng and prev and "." in x and x.split(".")[0] == prev.split(".")[0]:
            a, b = int(prev.split(".")[1]), int(x.split(".")[1])
            out += [f"{x.split('.')[0]}.{n}" for n in range(a + 1, b + 1)]
        else:
            out.append(x)
        prev, rng = x, False
    return out


unref = []
for k, t in dict(CH, appendices=APX).items():
    L = t.split("\n")
    seen = set()
    for i, l in enumerate(L):
        cap = re.match(r"^(?:Table: (Table) |!\[(Figure) |(Algorithm) )((?:[A-E]|\d+)(?:\.\d+)?) ", l)
        body = l if not (l.startswith("Table: ") or l.startswith("![")) else ""
        for m in REF.finditer(body):
            kind = m.group(1).rstrip("s")
            for n in expand(kind, m.group(2)):
                seen.add((kind, n))
        if cap:
            kind = cap.group(1) or cap.group(2) or cap.group(3)
            if (kind, cap.group(4)) not in seen and not (kind == "Algorithm"):
                unref.append((k, f"{kind} {cap.group(4)}"))
            if kind == "Algorithm" and ("Algorithm", "1") not in seen:
                unref.append((k, "Algorithm 1"))
res("4_referred_before_position", not unref, unref)

# 5. no heading followed directly by a heading, a table or a figure
cons = []
for k, t in CH.items():
    L = [l for l in t.split("\n") if l.strip()]
    for a, b in zip(L, L[1:]):
        if a.startswith("#") and (b.startswith("#") or b.startswith("|") or b.startswith("Table: ") or b.startswith("![")):
            cons.append((k, a[:60], b[:60]))
res("5_heading_followed_by_text", not cons, cons)

# 6. no paragraph starting with a bold phrase ending in a period; no paragraph or heading starting with a question
runin, quest = [], []
for k, t in dict(CH, appendices=APX).items():
    for l in t.split("\n"):
        if re.match(r"^\*\*[^*\n]+\.\*\*", l):
            runin.append((k, l[:70]))
        s = re.sub(r"^#+\s+[\d.]*\s*", "", l).strip()
        if not s or s.startswith(("|", "-", "*", "!", "Table:", "```")) or re.match(r"^\d+\.", s):
            continue
        first = re.split(r"(?<=[.?!:])\s", s, 1)[0]
        if first.endswith("?"):
            quest.append((k, l[:90]))
res("6_runin_and_questions", not runin and not quest, {"runin": runin, "question_openers": quest})

# 7. no Chapter Five heading contains "RQ"
rq = [l for l in CH["ch5"].split("\n") if l.startswith("#") and "RQ" in l]
res("7_no_RQ_in_ch5_headings", not rq, rq)

# 8. every Section / Table / Figure / Algorithm reference resolves
heads = set(re.findall(r"^#+\s+(\d+(?:\.\d+)*)\s", "\n".join(CH.values()), re.M))
tabs = set(re.findall(r"^Table: Table ((?:[A-E]|\d+)\.\d+) ", "\n".join(ALL.values()), re.M))
figs = set(re.findall(r"^!\[Figure (\d+\.\d+) ", "\n".join(CH.values()), re.M))
apps = set(re.findall(r"^#+\s+Appendix ([A-E])", APX, re.M))
algs = {"1"} if re.search(r"^Algorithm 1 ", CH["ch3"], re.M) else set()
bad = []
SEC = re.compile(r"\bSections?\s+(\d+\.\d+(?:\.\d+)?(?:(?:,\s*|\s+and\s+|\s+to\s+|\s*–\s*)\d+\.\d+(?:\.\d+)?)*)")
for k, t in ALL.items():
    for m in SEC.finditer(t):
        for n in re.findall(r"\d+\.\d+(?:\.\d+)?", m.group(1)):
            if n not in heads:
                bad.append((k, "Section", n))
    for m in REF.finditer(t):
        kind = m.group(1).rstrip("s")
        pool = {"Table": tabs, "Figure": figs, "Algorithm": algs}[kind]
        for n in expand(kind, m.group(2)):
            if n not in pool and not (kind == "Table" and re.fullmatch(r"[A-E]\.\d+", n) and n in tabs):
                bad.append((k, kind, n))
    for n in re.findall(r"Appendix ([A-E])\b", t):
        if n not in apps:
            bad.append((k, "Appendix", n))
res("8_references_resolve", not bad, sorted(set(bad)))

# 10. the set of cited works is unchanged against FINAL_v2 (author, year pairs in the text)
CITE = re.compile(r"([A-Z][^\s(),;*]+)(?: \*et al\.\*)?(?:, | \()((?:19|20)\d\d[ab]?)\b")
old = ""
for i in range(1, 7):
    old += subprocess.run(["git", "show", f"ae59972:FINAL_UNIVERSITY_SUBMISSION/thesis/src/ch{i}.md"], capture_output=True,
                          text=True, cwd=D).stdout
old_c, new_c = set(CITE.findall(old)), set(CITE.findall("\n".join(CH.values())))
res("10_cited_works_unchanged", old_c == new_c, {"removed": sorted(old_c - new_c), "added": sorted(new_c - old_c)})

# identifiers broken across lines in the PDF (C3-2)
broken = [l.strip() for l in pdf_layout.split("\n") if re.search(r"\bREM_AD\s*$|\bREM_\s*$|\b[A-Za-z]+_\s*$", l)]
res("C3-2_no_broken_identifiers", not broken, broken[:20])

# supervisor's name (A1)
res("A1_name", "Ahmad" not in pdf_text and "Prof. Omar Ahmed Alzubi" in pdf_text, {"Ahmad_in_pdf": "Ahmad" in pdf_text})

out = D / "validation_logs" / "supervisor_revision_check.json"
out.write_text(json.dumps(R, indent=1, ensure_ascii=False), encoding="utf-8")
for k, v in R.items():
    print(("PASS " if v["ok"] else "FAIL ") + k)
sys.exit(0 if all(v["ok"] for v in R.values()) else 1)
