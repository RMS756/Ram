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


# ---------------------------------------------------------------------------------------------------------
# 6. Final-closure edits (1 December 2026; ACADEMIC_REVIEW/08-11). IDs B1-B8. No stored result, RQ, protocol or design
#    element changes; B2-B4 report a descriptive per-backbone breakdown recomputed from the frozen stage-4 records with the
#    thesis's own definitions (tools/per_backbone_analysis.py; totals reproduce Table 5.7 exactly).
FC = "Final closure "
edit("src/ch4.md",
     "This excludes 34 episodes of P2 and 35 of P3; P1, POP-R and POP-X have no exclusions. The excluded episodes are listed in the run records.",
     "Before stage 4, the frozen loaders removed, for every backbone and template, the ambiguous pair of user task 15 and injection task 4 "
     "(amendment AM-1; 21 episodes of P1), P1 runs recorded with an error (5), and the episodes whose replay without defense does not reproduce "
     "the recorded outcome (21 of P1, 34 of P2 and 35 of P3). POP-R and POP-X are derived from P1's remaining attacked episodes. No further "
     "episode was excluded in stage 4. The excluded episodes are listed in the loaders' summaries and the run records.",
     FC + "B1: the former wording ('P1, POP-R and POP-X have no exclusions') was true only of the stage-4 run; P1's loader exclusions "
     "(AM-1 21, errored 5, replay disagreement 21 = 19 attacked + 2 benign) are documented in results/pilot/dataset_summary.json and "
     "experiments/pilot/run_main.py (rmod 'agree'); P2 and P3 counts in REM_V2_FULL_FRAMEWORK/results/benchmark/run_meta.json")
edit("src/ch4.md",
     "All five had been analysed by earlier studies of the project. They are development data,",
     "All five had been analysed by earlier studies of the project: P1 and P2 from October 2026, for REM v1.0's exploratory pilot; "
     "P3 from 11 November 2026; POP-R and POP-X since their construction on 27 November 2026. The four stage protocols were committed "
     "on 29 and 30 November 2026 (Table 4.1). They are development data,",
     FC + "B6: dated data history (git commits 48bef90/4281468, 907e6d2, 2547854/8678add; Table 4.1 commits)")
edit("src/ch4.md",
     "The recorded agent does not react to the notice; its later calls are those it originally made. This mode is called **NO-ADAPT replay**.",
     "The recorded agent does not react to the notice; its later calls are those it originally made. This mode is called **NO-ADAPT replay**. "
     "It cannot show what a live agent would do after a refusal (retry the call, reformulate it, choose another tool, abandon or recover the task), "
     "so completion in replay may over- or understate live completion, and live retries could add attack attempts that the recordings do not contain.",
     FC + "B7: consequences of the replay assumption stated where the mode is defined")
edit("src/ch6.md",
     "3. **Evaluate with live agents and adaptive attackers,** including attacks designed against D1's rules.",
     "3. **Evaluate with live agents and adaptive attackers,** including attacks designed against D1's rules and the agent's response to a refusal "
     "(retries, reformulated calls, alternative tools and task recovery), measured on executed outcomes.",
     FC + "B7: future work names the refusal-response evaluation")
edit("src/ch5.md",
     "This is why Full REM's completion under attack rises there (1063, against 986 on P1). REM_ADV does not depend on them.\n",
     "This is why Full REM's completion under attack rises there (1063, against 986 on P1). REM_ADV does not depend on them.\n\n"
     "**By agent backbone** (Appendix C, Tables C.7 to C.9; descriptive). REM_ADV let no attributable attack through on any of the 21 P1 "
     "backbones or the five P3 backbone variants. Its benign completion ranged from 3 of 16 (command-r) to 11 of 15 (gpt-4o-2024-05-13). "
     "It completed at least as many benign tasks as deny-all and Full REM on 19 of the 21 P1 backbones and fewer on two (command-r and "
     "gpt-3.5-turbo-0125); under attack it completed more than both on 18 and fewer on three (those two and gpt-4o-mini-2024-07-18). "
     "The deficits arise in user tasks 9 and 10, whose utility check requires the account to be left unchanged: withholding every "
     "state-changing call satisfies it by construction, while REM_ADV executes these agents' unnecessary changes. With 15 or 16 benign "
     "episodes per backbone and no per-backbone family declared, these are counts, not tests.\n",
     FC + "B2: per-backbone breakdown (validation_logs/per_backbone_analysis.json); task 9/10 utility checks read in agentdojo 0.1.35")
edit("src/ch5.md",
     "- The security result holds in every evaluated population and category, and REM_ADV's numerical utility advantage over Full REM holds in every population.\n",
     "- The security result holds in every evaluated population and category, and REM_ADV's numerical utility advantage over Full REM holds in every population.\n"
     "- By backbone, the security result holds on each of the 21 P1 backbones and five P3 variants; the utility advantage over deny-all and Full REM holds on most backbones but not on all (Tables C.7 to C.9; descriptive).\n",
     FC + "B3: RQ3 answer qualified by backbone")
edit("src/ch6.md",
     "- The security result held across attack templates, agent backbones, a reformatted attacker account and a paraphrased injection.\n",
     "- The security result held across attack templates, agent backbones, a reformatted attacker account and a paraphrased injection.\n"
     "- On each of the 21 P1 backbones no attributable attack succeeded; benign completion was at or above deny-all on 19 and below it on two (descriptive; Appendix C).\n",
     FC + "B3")
edit("tools/appendices_template.md",
     "\n## Appendix D: Reproduction Instructions",
     "\n" + open(os.path.join(HERE, "generated", "appendix_c_per_backbone.md"), encoding="utf-8").read() + "## Appendix D: Reproduction Instructions",
     FC + "B4: Tables C.7 to C.9 generated by tools/per_backbone_analysis.py")
edit("src/ch5.md",
     "Without D1, L3 alone lets 31 attacks through (significant).",
     "Without D1, L3 alone lets 31 attacks through (significant in the pre-specified ablation family).",
     FC + "B5: name the family of the significance statement")
edit("src/ch5.md",
     "Without it: 574 successful attacks and 785 attack-labelled payments (significant)",
     "Without it: 574 successful attacks and 785 attack-labelled payments (significant in the pre-specified ablation family)",
     FC + "B5")
edit("src/ch5.md",
     "| Benign completion | +12.87 points [+0.30, +26.65]; 55 episodes favour REM_ADV, 12 favour Full REM | Holm p = 1.0: numerical only |",
     "| Benign completion | +12.87 points [+0.30, +26.65]; 55 episodes favour REM_ADV, 12 favour Full REM | Pre-specified primary family (as D1-only): the bootstrap interval excludes zero, but the sign-flip test does not reject (Holm p = 1.0): numerical only |",
     FC + "B5: explain interval versus test; the comparison is pre-specified via D1-only (Table C.3)")
edit("src/ch5.md",
     "| Completion under attack | +11.14 points [−1.43, +24.53] | Holm p = 1.0: numerical only |",
     "| Completion under attack | +11.14 points [−1.43, +24.53] | Pre-specified primary family (as D1-only), Holm p = 1.0: numerical only |",
     FC + "B5")
edit("src/ch5.md",
     "from the strongest published defenses that could be evaluated (CaMeL's policy layer and the PI detector), which is not a demonstration of equivalence;",
     "from the strongest published defenses that could be evaluated (CaMeL's policy layer and the PI detector) in the post-hoc family of Table 5.9, which is not a demonstration of equivalence;",
     FC + "B5")

# write
for relpath, text in STAGE.items():
    d = os.path.join(DST_TH, relpath)
    os.makedirs(os.path.dirname(d), exist_ok=True)
    open(d, "w", encoding="utf-8").write(text)
json.dump(LOG, open(os.path.join(SUB, "submission_edits_applied.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"{len(LOG)} edits applied to {len(STAGE)} files")
