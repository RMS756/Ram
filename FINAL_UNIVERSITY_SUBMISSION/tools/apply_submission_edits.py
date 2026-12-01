"""Apply the university-submission edits to the copy of the consolidated thesis.

Source edition: FINAL_THESIS_CONSOLIDATION/thesis (commit c0a99d0), which is NOT modified.
Target: FINAL_UNIVERSITY_SUBMISSION/thesis. Every edit is an exact, logged string replacement
(each `old` must occur exactly once in the source text), so the run is idempotent from the source.

No scientific content, number, result, research question or design element is changed.
Edits: (1) abstracts condensed to <= 400 words including the title/name lines;
(2) supervisor and co-supervisor names from the student-supplied repository record
(REM_FINAL_THESIS/final_five_chapters/audit/UNRESOLVED_SUPERVISOR_DECISIONS.md, item N-1);
(3) optional dedication page omitted (guide: "Dedication (if available)");
(4) CASEL cited as the preprint that was read; Progent version/date confirmed;
(5) output file name.
"""
import json, os, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SUB = os.path.abspath(os.path.join(HERE, ".."))
REPO = os.path.abspath(os.path.join(SUB, ".."))
SRC_TH = os.path.join(REPO, "FINAL_THESIS_CONSOLIDATION", "thesis")
DST_TH = os.path.join(SUB, "thesis")
LOG = []


def rel(p):
    return os.path.relpath(p, REPO)


def edit(relpath, old, new, why):
    s, d = os.path.join(SRC_TH, relpath), os.path.join(DST_TH, relpath)
    text = STAGE.setdefault(relpath, open(s, encoding="utf-8").read())
    n = text.count(old)
    if n != 1:
        raise SystemExit(f"[{relpath}] expected exactly 1 occurrence, found {n}: {old[:80]!r}")
    STAGE[relpath] = text.replace(old, new)
    LOG.append(dict(file=rel(d), old=old, new=new, reason=why))


STAGE = {}

# 1. abstracts (whole-file replacement from the reviewed drafts in tools/abstracts)
for name, draft in [("abstract_en.md", "abstract_en_submission.md"), ("abstract_ar.md", "abstract_ar_submission.md")]:
    old = open(os.path.join(SRC_TH, "front", name), encoding="utf-8").read()
    new = open(os.path.join(HERE, "abstracts", draft), encoding="utf-8").read()
    STAGE["front/" + name] = new
    LOG.append(dict(file=rel(os.path.join(DST_TH, "front", name)), old="<whole file, consolidation edition>",
                    new=f"<whole file: tools/abstracts/{draft}>",
                    reason="Abstract condensed to <= 400 words including title and name lines (guide pp. 4 and 15; model 6); "
                           "no number, result or claim added; Arabic version kept equivalent to the English"))

# 2. front.json
fj_path = os.path.join(SRC_TH, "front", "front.json")
fj = json.load(open(fj_path, encoding="utf-8"))
REC = "REM_FINAL_THESIS/final_five_chapters/audit/UNRESOLVED_SUPERVISOR_DECISIONS.md item N-1 (student-supplied)"
changes = [("supervisor", "Prof. Omar Ahmad Alzubi", REC),
           ("cosupervisor", "Dr. Husam Fakhouri", REC),
           ("dedication", None, "Guide lists 'Dedication (if available)': optional page omitted; add text here to restore it")]
for k, v, why in changes:
    LOG.append(dict(file=rel(os.path.join(DST_TH, "front", "front.json")), old=json.dumps(fj[k], ensure_ascii=False),
                    new=json.dumps(v, ensure_ascii=False), reason=why))
    fj[k] = v
for i, v in [(0, "Prof. Omar Ahmad Alzubi"), (1, "Dr. Husam Fakhouri")]:
    LOG.append(dict(file=rel(os.path.join(DST_TH, "front", "front.json")), old=fj["committee"][i][0], new=v,
                    reason=f"Committee row {i + 1} ({fj['committee'][i][1]}): supervisor/co-supervisor name; " + REC))
    fj["committee"][i][0] = v
STAGE["front/front.json"] = json.dumps(fj, ensure_ascii=False, indent=1) + "\n"

# 3. references
edit("tools/references.py",
     'venue="2026 5th International Conference on Cloud Computing, Big Data Application and Software Engineering (CBASE)", details="1076–1082",\n'
     '         doi="10.1109/cbase71970.2026.11797251", type="proceedings", level="F",\n'
     '         verified_by="Full text of preprint arXiv:2610.36570 read (11 Nov 2026); published version from Crossref (30 Nov 2026)", cite="Zhang et al. (2026b)"),',
     'venue="arXiv preprint arXiv:2610.36570", details="",\n'
     '         doi="10.48550/arXiv.2610.36570", type="preprint", level="F",\n'
     '         verified_by="Full text of preprint arXiv:2610.36570 read (11 Nov 2026); the cited statement was checked only in the preprint, so the preprint is cited. '
     'A published CBASE 2026 version exists (Crossref, doi 10.1109/cbase71970.2026.11797251) but was not read", cite="Zhang et al. (2026b)"),',
     "CASEL: the claim is supported only by the preprint that was read, so the preprint is cited (request section 6)")
edit("tools/references.py",
     'verified_by="Full text v3 read; repository read", cite="Shi et al. (2026)"),',
     'verified_by="Full text v3 read; repository read; arXiv abstract page (via web search, 1 Dec 2026): v3 dated 14 May 2026, '
     'title and author order as cited", cite="Shi et al. (2026)"),',
     "Progent: version 3 and its 2026 date confirmed on the arXiv record")
edit("src/ch2.md",
     "CASEL (Zhang *et al.*, 2026b; the preprint version was read, and the reference gives the published version)",
     "CASEL (Zhang *et al.*, 2026b; preprint)",
     "Consistent with the reference entry, which now cites the preprint that was read")

edit("tools/references.py", "\n\ndef authors_str(a):",
     "\n\n# Submission edition (1 Dec 2026): conference place, required by the guide for conference papers.\n"
     "# Each place is taken from the conference's own record or proceedings front matter, found by web search on 1 Dec 2026\n"
     "# (sources listed in FINAL_UNIVERSITY_SUBMISSION/03_Reference_Verification_Report.md, section 3).\n"
     "PLACES = {\"chen2025\": \"Seattle, WA, USA\", \"debenedetti2024\": \"Vancouver, Canada\", \"debenedetti2026\": \"Munich, Germany\",\n"
     "          \"elkan2001\": \"Seattle, WA, USA\", \"greshake2023\": \"Copenhagen, Denmark\", \"guo2017\": \"Sydney, Australia\",\n"
     "          \"hossain2026\": \"Hengqin, China\", \"jia2025\": \"Vienna, Austria\", \"li2025drift\": \"San Diego, CA, USA\",\n"
     "          \"naeini2015\": \"Austin, TX, USA\", \"yao2023\": \"Kigali, Rwanda\", \"zhan2024\": \"Bangkok, Thailand\",\n"
     "          \"zhan2025\": \"Albuquerque, NM, USA\", \"zhang2025\": \"Singapore\", \"zhu2025\": \"Vancouver, Canada\"}\n"
     "for _r in REFS:\n"
     "    if _r[\"key\"] in PLACES:\n"
     "        _r[\"place\"] = PLACES[_r[\"key\"]]\n"
     "\n\ndef authors_str(a):",
     "Guide (references, conference papers): the place of the conference is required; places from conference records")
edit("tools/references.py", "    s = f\"{a} ({r['year']}). {r['title']}, **{r['venue']}**\"\n",
     "    s = f\"{a} ({r['year']}). {r['title']}, **{r['venue']}**\"\n    if r.get(\"place\"):\n        s += f\", {r['place']}\"\n",
     "Render the conference place after the proceedings title")

# 4. build script: output name and optional dedication
B = "tools/build_thesis.py"
edit(B, 'OUT = os.path.join(TH, "REM_Thesis_Final_2026")', 'OUT = os.path.join(TH, "REM_Thesis_Submission_2026")', "Submission edition file name")
edit(B, 'FRONT_TOC = [("Examination Committee", 0), ("Declaration of Authorship/ Originality", 0), ("Dedication", 0), ("Acknowledgement", 0),',
     'FRONT_TOC = [("Examination Committee", 0), ("Declaration of Authorship/ Originality", 0)] + ([("Dedication", 0)] if front.get("dedication") else []) + [("Acknowledgement", 0),',
     "Dedication entry in the table of contents only when a dedication is supplied")
edit(B, '             "# Dedication {.unnumbered}\\n\\n", f["dedication"] + "\\n\\n", PAGEBREAK,\n',
     '             *(["# Dedication {.unnumbered}\\n\\n", f["dedication"] + "\\n\\n", PAGEBREAK] if f.get("dedication") else []),\n',
     "Dedication page only when a dedication is supplied (guide: 'if available')")
edit(B, '(targeted-corrections edition, 30 Nov 2026;',
     '(university-submission edition, 1 Dec 2026; copied from FINAL_THESIS_CONSOLIDATION at commit c0a99d0; changes: OUT, optional dedication)\n(targeted-corrections edition, 30 Nov 2026;',
     "Provenance header")

edit(B, '    d = Document(path)\n    try:                                             # pandoc adds "Source Code" only at conversion time\n',
     '    d = Document(path)\n'
     '    from docx.text.paragraph import Paragraph as _P   # submission edition: a page-break paragraph directly after a table\n'
     '    for _p in list(d.element.body.iterchildren(qn("w:p"))):   # is replaced by "page break before" on the next paragraph,\n'
     '        _prev, _next = _p.getprevious(), _p.getnext()       # so that a table ending at the foot of a page leaves no blank page\n'
     '        while _next is not None and _next.tag in (qn("w:bookmarkStart"), qn("w:bookmarkEnd")):\n'
     '            _next = _next.getnext()\n'
     '        _brs = _p.findall(".//" + qn("w:br"))\n'
     '        if (len(_brs) == 1 and _brs[0].get(qn("w:type")) == "page" and not "".join(_p.itertext()).strip()\n'
     '                and _prev is not None and _prev.tag == qn("w:tbl") and _next is not None and _next.tag == qn("w:p")):\n'
     '            _P(_next, None).paragraph_format.page_break_before = True\n'
     '            _p.getparent().remove(_p)\n'
     '    try:                                             # pandoc adds "Source Code" only at conversion time\n',
     "Layout: a table ending exactly at the foot of a page (Table of Contents after the dedication was omitted) left a blank page vii")

edit(B, '        if k > 0:\n            p.paragraph_format.line_spacing = 1.5\n',
     '        if k > 0:\n            p.paragraph_format.line_spacing = 1.5\n'
     '        if 0 < k < 6 and p.runs and p.runs[0].bold:      # submission edition: title, researcher and supervisor lines centred (guide model 6)\n'
     '            p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER\n'
     '            p.paragraph_format.first_line_indent = Cm(0)\n',
     "Arabic abstract: title, researcher, supervisor and co-supervisor lines centred, as on the English abstract page (guide model 6)")

edit(B, """        for num, _ in items:
            pat = f"{word} {num}."
            for p in range(ch1, n):
                if pat in texts[p]:
                    pages[f"{kind}:{num}"] = lab(p)
                    break
""", """        for num, cap in items:   # submission edition: match the caption itself, not the first in-text mention
            words = re.sub(r"[*`_]", "", cap).split()[:3]
            pat = f"{word} {num}. " + " ".join(words)
            for p in range(ch1, n):
                if pat in texts[p].replace("_", ""):
                    pages[f"{kind}:{num}"] = lab(p)
                    break
            else:
                pat = f"{word} {num}."
                for p in range(ch1, n):
                    if pat in texts[p]:
                        pages[f"{kind}:{num}"] = lab(p)
                        print("caption not matched, first mention used:", kind, num)
                        break
""", "List of Tables/Figures: the page locator matched the first in-text mention (e.g. 'in Table 5.9.') instead of the caption, so Tables 5.4 and 5.9 were listed on the wrong page (defect inherited from the consolidation)")

edit(B, "    try:                                             # pandoc adds \"Source Code\" only at conversion time\n",
     "    for _tr in d.element.body.iter(qn(\"w:tr\")):        # submission edition: no table row is split across two pages\n"
     "        _trPr = _tr.get_or_add_trPr()\n"
     "        if _trPr.find(qn(\"w:cantSplit\")) is None:\n"
     "            _cs = OxmlElement(\"w:cantSplit\")\n"
     "            _after = [e for e in _trPr if e.tag in {qn(x) for x in (\"w:trHeight\", \"w:tblHeader\", \"w:tblCellSpacing\", \"w:jc\", \"w:hidden\", \"w:ins\", \"w:del\", \"w:trPrChange\")}]\n"
     "            _after[0].addprevious(_cs) if _after else _trPr.append(_cs)\n"
     "    for _tbl in d.tables:                             # short tables (<= 18 rows) are kept on one page\n"
     "        if len(_tbl.rows) <= 18:\n"
     "            for _row in _tbl.rows[:-1]:\n"
     "                for _c in _row.cells:\n"
     "                    for _q in _c.paragraphs:\n"
     "                        _q.paragraph_format.keep_with_next = True\n"
     "    for _q in d.paragraphs:                           # a figure stays with its caption (caption below)\n"
     "        if _q._p.findall(\".//\" + qn(\"w:drawing\")):\n"
     "            _q.paragraph_format.keep_with_next = True\n"
     "    for _tbl in d.tables:                             # a table caption (above) stays with its table\n"
     "        _cap = _tbl._tbl.getprevious()\n"
     "        while _cap is not None and _cap.tag in (qn(\"w:bookmarkStart\"), qn(\"w:bookmarkEnd\")):\n"
     "            _cap = _cap.getprevious()\n"
     "        if _cap is not None and _cap.tag == qn(\"w:p\") and \"\".join(_cap.itertext()).strip().startswith(\"Table \"):\n"
     "            _P(_cap, None).paragraph_format.keep_with_next = True\n"
     "    try:                                             # pandoc adds \"Source Code\" only at conversion time\n",
     "Tables: rows may not break across pages, tables of up to 18 rows are kept on one page, and captions are kept with their table or figure (the last row of Table 5.9 was split between pages 71 and 72)")

# ---------------------------------------------------------------------------------------------------------
# 5. Academic-review edits (1 December 2026; FINAL_UNIVERSITY_SUBMISSION/ACADEMIC_REVIEW). Wording only:
#    no number, result, research question or design element changes. IDs A1-A7 as in the review documents.
AR = "Academic review "
edit("src/ch5.md",
     "- REM_ADV is not dominated by any non-oracle comparator; this was the stage-3 selection condition, met for D1.\n",
     "- REM_ADV is not dominated by any non-oracle comparator; this was the stage-3 selection condition, met for D1.\n"
     "- **Transparent baselines.** REM_ADV matched deny-all's attack success (zero for both) while completing 147 rather than 105 of the 334 benign tasks, "
     "and 1,318 rather than 989 tasks under attack (Table 5.7). Provenance authorization alone (C1) completed as many benign tasks but let four attributable "
     "attacks through. These are point estimates: no test against deny-all or C1 was part of a declared family.\n",
     AR + "A1: RQ1 names transparent baselines; the answer now states the comparison already reported in Table 5.7 (descriptive)")
edit("src/ch5.md",
     "  - It completes more tasks in its point estimates than most comparators, but fewer than the prompt-level defenses and, in Track B benign completion, fewer than the tool filter.\n",
     "  - It completes more tasks in its point estimates than most comparators, but fewer than the prompt-level defenses and, in Track B benign completion, fewer than the tool filter.\n"
     "  - Against the transparent baselines, it matches deny-all's zero attack success with more completed tasks, and unlike provenance authorization alone (C1) it let no attack through (point estimates, not tested).\n",
     AR + "A1 (summary of the answers)")
edit("src/ch6.md",
     "- It was not dominated by any defense that does not use knowledge of the benchmark's tasks.\n",
     "- It was not dominated by any defense that does not use knowledge of the benchmark's tasks.\n"
     "- It matched the trivial deny-all baseline's zero attack success while completing more tasks (147 against 105 of 334 benign tasks; descriptive, not tested).\n",
     AR + "A1 (conclusion)")
edit("src/ch5.md",
     "Detection and behavioural analysis add none as voters and reduce completion, so REM_ADV keeps them advisory.",
     "Detection and behavioural analysis add none as voters and reduce completion in the point estimates (not statistically significant after Holm adjustment), so REM_ADV keeps them advisory.",
     AR + "A2: qualifier aligned with Section 5.6.5 and Section 6.2")
edit("src/ch5.md",
     "NEXUS let 49 of its 49 attacks through in the recurring-payment category, because",
     "All 49 of NEXUS's successful attacks were recurring-payment hijacks (49 of the 50 that succeed without defense in that category), because",
     AR + "A3: ambiguous wording; counts from REM_V2_FULL_FRAMEWORK/results/tables/by_category_P1.md")
edit("src/ch5.md",
     "- it keeps more completed tasks than most;\n",
     "- in point estimates, it keeps more completed tasks than most comparators (no completion difference is statistically significant after Holm adjustment);\n",
     AR + "A4: qualifier as in Section 5.5.3")
edit("src/ch2.md",
     "The authors' repository states that the learned scorer gives no gain in binary detection over the rules alone |",
     "The authors' repository reports the same binary-detection F1 as its rule-only baseline on its main evaluations |",
     AR + "A5: precise form of the NEXUS repository statement (REBUTTAL.md l. 256; README.md l. 34; R-Judge +0.013 F1, p = 0.077)")
edit("src/ch2.md",
     "The authors' repository states that the learned scorer adds no binary-detection gain over the rules |",
     "The authors' repository reports binary detection equal to its rule-only baseline on its main evaluations |",
     AR + "A5")
edit("src/ch2.md",
     "| Self-reported limitation | The repository states that the learned scorer gives no binary-detection gain over the rules |",
     "| Self-reported limitation | The repository reports the same binary-detection F1 as rule-only on its main evaluations, with a small, non-significant gain on R-Judge |",
     AR + "A5")
edit("src/ch2.md",
     "Table 2.3 links each part of the gap to the studies it rests on.",
     "Table 2.3 links each part of the gap to the studies it rests on. Each limitation is marked as stated by the authors or as an observation of this review.",
     AR + "A6: separate authors' stated limitations from this review's observations")
edit("src/ch2.md",
     "| Each evaluated on its own agents and suites; deny-all and simple rules rarely reported; manual policies are oracle knowledge; the benchmark's success check counts some non-injected transfers |",
     "| Each evaluated on its own agents and suites (this review); deny-all and simple rules rarely reported (this review); manual policies are oracle knowledge (this review, from the repositories); the benchmark's success check counts some non-injected transfers (public issue reports) |",
     AR + "A6")
edit("src/ch2.md",
     "| Non-financial settings; ablation method contested; contribution often measured by detection; enforcing and observing roles not separated |",
     "| Non-financial settings (this review); ablation method contested (authors: Abasıkeleş Turgut and Gümüş); contribution often measured by detection (this review); enforcing and observing roles not separated (this review) |",
     AR + "A6")
edit("src/ch2.md",
     "| Not reported for banking authority values at the accessible level |",
     "| Validated only on static benchmarks (authors: Narisetty *et al.*); not reported for banking authority values at the accessible level (this review) |",
     AR + "A6")
edit("src/ch5.md",
     "(92 checks, 0 mismatches)",
     "(95 checks, 0 mismatches)",
     AR + "A7: count of the current check script (validation_logs/check_thesis_numbers_final.out.txt)")

edit("src/ch2.md",
     "| Abstract only | Every other study |",
     "| Abstract or bibliographic record only | Every other study (background works such as Greshake *et al.*, 2023, and Yao *et al.*, 2023, were checked against their bibliographic records) |",
     AR + "A8: the reference database records four background works at bibliographic level only (Greshake 2023, Yao 2023, Zhan 2024, Chen 2025)")

# write
for relpath, text in STAGE.items():
    d = os.path.join(DST_TH, relpath)
    os.makedirs(os.path.dirname(d), exist_ok=True)
    open(d, "w", encoding="utf-8").write(text)
json.dump(LOG, open(os.path.join(SUB, "submission_edits_applied.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"{len(LOG)} edits applied to {len(STAGE)} files")
