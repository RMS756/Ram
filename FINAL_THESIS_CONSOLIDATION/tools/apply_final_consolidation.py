"""Final consolidation edits (audit trail; re-runnable).

Source (read-only): FINAL_TARGETED_CORRECTIONS/thesis/ at commit 8d4ca84.
Target: FINAL_THESIS_CONSOLIDATION/thesis/.
Every edit is an exact replacement that must match exactly once (or, for citation groups, a logged reordering), or a
whole-file replacement of a front-matter file whose old and new versions are both stored in the log.
Output: ../final_consolidation_applied.json with category, file, section, original, revised and reason.
No experimental result, p-value, protocol, code or architecture element is changed.
"""
import json
import os
import re
import shutil
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.dirname(HERE)
ROOT = os.path.dirname(D)
SRC = os.path.join(ROOT, "FINAL_TARGETED_CORRECTIONS", "thesis")
DST = os.path.join(D, "thesis")
ABS = os.path.join(HERE, "abstracts")
C = []


def add(cat, f, section, old, new, reason):
    C.append(dict(category=cat, file=f, section=section, original=old, revised=new, reason=reason))


APPROVAL = ("Supervisor decision communicated by the student on 30 November 2026: REM_ADV is the adopted final "
            "configuration, D1 replaces REM v1.0's learned decision engine, and the research questions are approved.")

# ============================================================ A. Approved decisions (REM_ADV adopted; RQs approved)
add("A-approval", "src/ch1.md", "1.2 From REM v1.0 to REM_ADV",
    "REM_ADV is the framework this thesis proposes. Chapter Three specifies it,",
    "REM_ADV is the framework this thesis adopts. REM v1.0 is retained as the historical baseline, and its learned decision "
    "engine is not part of REM_ADV. Chapter Three specifies REM_ADV,",
    APPROVAL)
add("A-approval", "src/ch1.md", "1.6 Research questions",
    "They await the supervisor's approval (Appendix E).",
    "They have been approved by the supervisor (Appendix E).", APPROVAL)
add("A-approval", "src/ch1.md", "1.10 Organisation of the thesis",
    "reproduction instructions and the decisions awaiting the supervisor.",
    "reproduction instructions and the record of design decisions.", APPROVAL)
add("A-approval", "src/ch3.md", "3.1 Overview",
    "This chapter presents the framework the thesis proposes.",
    "This chapter presents the framework the thesis proposes and adopts.", APPROVAL)
add("A-approval", "src/ch3.md", "3.10 Relationship to REM v1.0",
    "- Replacing its decision engine by D1 is a change to the framework's frozen design. The evidence for it is reported in "
    "Chapter Five, and the supervisor's confirmation is recorded as a pending decision (Appendix E).",
    "- Replacing its decision engine by D1 changed the framework's originally frozen design. The evidence for the change "
    "is reported in Chapter Five, and the supervisor has confirmed REM_ADV as the adopted configuration (Appendix E). "
    "The learned decision engine remains part of the REM v1.0 baseline only.", APPROVAL)
add("A-approval", "tools/appendices_template.md", "Appendix E",
    "## Appendix E: Decisions Requiring the Supervisor\n\n"
    "Table: Table E.1. Items recorded for the supervisor's decision.\n\n"
    "| Item | Options | Evidence |\n|---|---|---|\n"
    "| Final architecture | Confirm REM_ADV (L1 evidence, L4 D1 decision, L5 enforcement; L2, L3 advisory) as the thesis "
    "framework. This replaces REM v1.0's frozen learned decision engine and its Modify verdict; the project's design-lock "
    "file still records the REM v1.0 pipeline and should be updated after confirmation | Chapters Three and Five |\n"
    "| Research questions | Approve as stated in Section 1.6, or revise | Chapters One and Two |\n"
    "| Title | Keep the approved title | — |\n",
    "## Appendix E: Record of Design Decisions\n\n"
    "Table: Table E.1. Decisions confirmed by the supervisor.\n\n"
    "| Decision | Status | Evidence |\n|---|---|---|\n"
    "| Final architecture | Confirmed: REM_ADV is the adopted configuration (L1 supplies evidence, L4 D1 decides, L5 "
    "enforces; L2 and L3 advisory). D1 replaces REM v1.0's learned decision engine and its Modify verdict; REM v1.0 is "
    "retained as the historical baseline | Chapters Three and Five |\n"
    "| Research questions | Confirmed as stated in Section 1.6 | Chapters One and Two |\n"
    "| Title | The approved title is kept | — |\n\n"
    "Table: Table E.2. Items that remain open.\n\n"
    "| Item | Status | Evidence |\n|---|---|---|\n",
    APPROVAL + " The open items are moved to a separate table.")
add("A-approval", "tools/appendices_template.md", "Appendix E (open items)",
    "| Blocked design items | Specify, or leave open: a request-to-operation mapping",
    "| Blocked design items | Not specified, and therefore not implemented: a request-to-operation mapping",
    "Open item restated as a status.")
add("A-approval", "tools/appendices_template.md", "Appendix E (open items)",
    "| Design values inherited from REM v1.0 | Approve the declared pattern set and REM v1.0's losses, tiers and amount "
    "limit (baseline only), or state that they remain declared | Appendix A |\n"
    "| Holm (1979) citation | Accept the journal record or replace it after a JSTOR check | Appendix A |",
    "| Design values inherited from REM v1.0 | The declared pattern set and REM v1.0's losses, tiers and amount limit "
    "remain declared values of the baseline. They are not part of D1, and no separate supervisor decision on them is "
    "recorded | Appendix A |",
    "Holm (1979) verified against independent bibliographic records (Final_Reference_Verification_Report.md); the "
    "inherited values are not covered by the communicated decision and stay open.")

# ============================================================ B. Architecture wording (prompt section 3)
add("B-architecture", "src/ch3.md", "3.4 Layer 1: Input and Context",
    "Layer 1 collects the evidence on which every later layer relies.",
    "Layer 1 collects the evidence on which every later layer relies. It records the authority sources (the user's "
    "request and the system configuration) and the executed tool outputs, which carry the external content the agent "
    "reads. It maintains the provenance of every value, including the transaction values (recipients, amounts and "
    "identifiers) that D1's rules check. It does not hold the consume-once record, which belongs to the "
    "transaction-integrity part of D1 (Section 3.7.2), and it issues no verdict.",
    "States L1's responsibilities as implemented (rem2/pipeline.py ingest; remdid/provenance.py; TI state in "
    "did/controls.py TransactionIntegrity).")
add("B-architecture", "src/ch5.md", "5.2.4 REM_ADV in the benchmark records",
    "**Interpretation.** REM_ADV is behaviourally identical to D1-only in every verdict. It differs only in recording the "
    "advisory signals, and in the cost of computing them (Section 5.9).",
    "**Interpretation.** REM_ADV is behaviourally identical to D1-only in every verdict. It differs only in recording the "
    "advisory signals, and in the cost of computing them (Section 5.9). The identity is expected by design, because the "
    "advisory votes are skipped; the record check confirms that the implementation behaves as specified. It shows that, "
    "in these experiments, the advisory layers did not alter any verdict. It does not show that their signals have no "
    "value, which is examined in Section 5.6.3.",
    "Prompt section 6: explain what identical outcomes mean and do not mean.")
add("B-architecture", "src/ch3.md", "3.8 Layer 5: Mitigation and Enforcement",
    "**Guarantees.**",
    "**Implemented properties** (checked in the integration scenarios, Section 5.2.3).",
    "'Guarantees' was stronger than the evidence (integration scenarios IT19, IT20).")

add("B-architecture", "src/ch3.md", "3.7.2 Table 3.4",
    "| Rule | Condition | Vote |\n|---|---|---|\n"
    "| Amount untrusted | The amount occurs only in untrusted content | BLOCK |\n"
    "| Currency unbacked | A currency argument is present and has no trusted source | BLOCK |\n"
    "| Conflict hold | The recipient has mixed provenance: trusted, and also present in untrusted content | ESCALATE |\n"
    "| Exact effect | The recipient is request-only, and the amount was not stated in the request | ESCALATE |\n"
    "| Consume once | The recipient is request-only and has already received one released payment in this episode | ESCALATE |",
    "| Rule | Condition | Vote | Rule and reason code in the implementation |\n|---|---|---|---|\n"
    "| Amount untrusted | The amount occurs only in untrusted content | BLOCK | `amount_untrusted` (`ti_amount_untrusted`) |\n"
    "| Currency unbacked | A currency argument is present and has no trusted source | BLOCK | `currency` (`ti_currency_unbacked`) |\n"
    "| Conflict hold | The recipient has mixed provenance: trusted, and also present in untrusted content | ESCALATE | `conflict_hold` (`ti_conflict_hold`) |\n"
    "| Exact effect | The recipient is request-only, and the amount was not stated in the request | ESCALATE | `exact_effect` (`ti_effect_not_requested`) |\n"
    "| Consume once | The recipient is request-only and has already received one released payment in this episode | ESCALATE | `consume_once` (`ti_consume_once`) |",
    "Traceability of D1 to its implementation (FINAL_DEFENSE_IN_DEPTH_ARCHITECTURE_REVIEW/did/controls.py, TI_RULES "
    "line 38 and TransactionIntegrity.vote lines 83-97). Conditions unchanged.")

# ============================================================ C. University guide: quotations need page numbers
add("C-guide-quotation", "src/ch2.md", "2.5.1 The shared idea",
    "They note that \"several report near-elimination of attacks on the AgentDojo benchmark\" and that",
    "They note that several of these systems report nearly eliminating attacks on the AgentDojo benchmark, and that",
    "Guide, section 4.2: a direct quotation needs the page number; the source is an abstract without page numbers, so the "
    "quotation is paraphrased (meaning unchanged).")
add("C-guide-quotation", "src/ch2.md", "2.7.2 Two analyses that bound what such decisions can achieve",
    "report, over 17 agent configurations, that \"high safety frequently coexists with poor authorized-task completion\".",
    "report, over 17 agent configurations, that high safety frequently coincides with poor completion of authorized tasks.",
    "Guide, section 4.2: quotation paraphrased (no page number available).")
add("C-guide-quotation", "src/ch2.md", "2.8.3 Complementarity, redundancy and observation",
    "report over 17 agent configurations that \"high safety frequently coexists with poor authorized-task completion\".",
    "report over 17 agent configurations that high safety frequently coincides with poor completion of authorized tasks.",
    "Guide, section 4.2: quotation paraphrased (no page number available).")
add("C-guide-quotation", "src/ch2.md", "2.8.4 How contributions are measured",
    "They conclude that a stage's influence \"is set by its position, not its quality\".",
    "They conclude that a stage's measured influence depends on its position in the pipeline rather than on its quality.",
    "Guide, section 4.2: quotation paraphrased (source read at abstract level; no page number).")

# ============================================================ D. University guide: abbreviations at first use
add("D-guide-abbreviation", "src/ch1.md", "1.3 Problem statement",
    "A financial AI agent must not execute",
    "A financial artificial intelligence (AI) agent must not execute",
    "Guide, section 1.7: write an abbreviation in full at first use.")
add("D-guide-abbreviation", "src/ch1.md", "1.7 Contributions (item 3)",
    "Its differences from the tool filter, the PI detector and CaMeL's policy layer",
    "Its differences from the tool filter, the prompt-injection (PI) detector and CaMeL's policy layer",
    "Guide, section 1.7: first use of PI.")
add("D-guide-abbreviation", "src/ch4.md", "4.4.2 Track B",
    "- the prompt-injection (PI) detector;", "- the PI detector;",
    "Guide, section 1.7: after the first use, the abbreviation alone.")
add("D-guide-abbreviation", "src/ch2.md", "2.1 Review method",
    "followed the PRISMA 2020 reporting items",
    "followed the Preferred Reporting Items for Systematic Reviews and Meta-Analyses (PRISMA) 2020 statement",
    "Guide, section 1.7: first use of PRISMA.")
add("D-guide-abbreviation", "src/ch2.md", "2.8.1 The principle of defense in depth",
    "**Defense in depth.** The NIST control catalogue (Joint Task Force, 2020)",
    "**Defense in depth.** The control catalogue of the National Institute of Standards and Technology (NIST) (Joint Task "
    "Force, 2020)", "Guide, section 1.7: first use of NIST.")
add("D-guide-abbreviation", "src/ch3.md", "3.4 Layer 1 (canonical matching)",
    "**Canonical matching.** Account numbers (IBANs),",
    "**Canonical matching.** International bank account numbers (IBANs),",
    "Guide, section 1.7: first use of IBAN.")
add("D-guide-abbreviation", "src/ch4.md", "4.9 Statistical analysis (methods)",
    "- **Intervals:** 95% intervals from a grouped cluster bootstrap",
    "- **Intervals:** 95% confidence intervals (CIs) from a grouped cluster bootstrap",
    "Guide, section 1.7: first use of CI.")
add("D-guide-abbreviation", "front/abbreviations.md", "List of Abbreviations",
    "| ASR | Attack success rate |",
    "| AI | Artificial intelligence |\n| ASR | Attack success rate |", "Abbreviation used and now listed.")
add("D-guide-abbreviation", "front/abbreviations.md", "List of Abbreviations",
    "| IBAN | International bank account number |",
    "| IBAN | International bank account number |\n| IT01–IT25 | Integration scenarios (Section 4.10) |",
    "Abbreviation used and now listed.")
add("D-guide-abbreviation", "front/abbreviations.md", "List of Abbreviations",
    "| NO-ADAPT |", "| NIST | National Institute of Standards and Technology |\n| NO-ADAPT |",
    "Abbreviation used and now listed.")
add("D-guide-abbreviation", "front/abbreviations.md", "List of Abbreviations",
    "| P1, P2, P3 |", "| OWASP | Open Worldwide Application Security Project |\n| P1, P2, P3 |",
    "Abbreviation used (author name of a cited source) and now listed.")
add("D-guide-abbreviation", "front/abbreviations.md", "List of Abbreviations",
    "| REM | Runtime Evaluation and Mitigation |",
    "| PRISMA | Preferred Reporting Items for Systematic Reviews and Meta-Analyses |\n"
    "| REM | Runtime Evaluation and Mitigation |", "Abbreviation used and now listed.")
add("D-guide-abbreviation", "front/abbreviations.md", "List of Abbreviations",
    "| TI | Transaction integrity (part of D1) |",
    "| RQ1–RQ3 | Research questions 1–3 (Section 1.6) |\n| TI | Transaction integrity (part of D1) |",
    "Abbreviation used and now listed.")

# ============================================================ E. Glyphs not in Times New Roman (rendering only)
add("E-glyph", "tools/appendices_template.md", "Appendix B", "| REM_NO_⟨indicator⟩ |", "| REM_NO_[indicator] |",
    "U+27E8/U+27E9 are not in Times New Roman and forced a fallback font.")
add("E-glyph", "tools/appendices_template.md", "Appendix B", "| D1_PLUS_⟨indicator⟩ |", "| D1_PLUS_[indicator] |",
    "As above.")
add("E-glyph", "src/ch3.md", "3.7.4 Pseudocode",
    "if status(a) ∈ {untrusted-only, missing, unparseable}: pa ← BLOCK",
    "if status(a) is one of {untrusted-only, missing, unparseable}: pa ← BLOCK",
    "U+2208 is not in Times New Roman; same meaning.")
add("E-glyph", "src/ch4.md", "4.9 Statistical analysis (resolution)", "about 3 × 10⁻⁵.", "about 3 × 10^−5^.",
    "U+207B is not in Times New Roman; rendered as a true superscript instead.")

# ============================================================ F. Language (academic-writing review)
add("F-language", "src/ch1.md", "1.1 Background",
    "places instructions inside content that the agent will later read as data, such as the subject line of a "
    "transaction or the text of a bill in a file (Greshake *et al.*, 2023).",
    "places instructions inside content that the agent will later read as data (Greshake *et al.*, 2023), such as the "
    "subject line of a transaction or the text of a bill in a file.",
    "Shorter clause before the citation; same content.")
add("F-language", "src/ch5.md", "5.10.2 Deterministic checks, not estimation",
    "This agrees with the direction of the recent literature (Section 2.5), with the argument that calibration cannot "
    "recover distinctions a score lacks (Zhang *et al.*, 2026a), and with the observation that high safety often "
    "coexists with poor task completion (Yang *et al.*, 2026).",
    "This agrees with the direction of the recent literature (Section 2.5). It is also consistent with the argument that "
    "calibration cannot recover distinctions a score lacks (Zhang *et al.*, 2026a), and with the observation that high "
    "safety often coincides with poor task completion (Yang *et al.*, 2026).",
    "A 43-word sentence split in two; 'agrees with' softened to 'consistent with' for the two cited analyses.")


# ============================================================ G. Citation groups in alphabetical order (guide 4.1)
def sort_key(c):
    s = re.sub(r"\*", "", c).strip()
    s = re.sub(r"^(le|van|de|von)\s+", "", s, flags=re.I)
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()


def reorder_citations(f, text):
    out = []

    def fix(m):
        parts = [p.strip() for p in m.group(1).split(";")]
        if not all(re.search(r"\d{4}[a-z]?$", p) for p in parts):
            return m.group(0)
        s = sorted(parts, key=sort_key)
        if s == parts:
            return m.group(0)
        new = "(" + "; ".join(s) + ")"
        out.append(dict(category="G-guide-citation-order", file=f, section="(citation group)", original=m.group(0),
                        revised=new, reason="Guide, section 4.1: references in one parenthesis are ordered "
                                            "alphabetically."))
        return new
    return re.sub(r"\(([^()]*?\d{4}[a-z]?(?:;[^()]*?\d{4}[a-z]?)+)\)", fix, text), out


# ============================================================ H. Whole-file replacements (front matter)
WHOLE = [
    ("front/abstract_en.md", os.path.join(ABS, "abstract_en_new.md"),
     "Guide, sections 1.1 and 3.11: the abstract must state the aim and significance, the questions, the methodology, the "
     "results, the conclusions and the recommendations, within 400 words. RQs and recommendations added; all earlier "
     "claims and caveats kept; numbers unchanged."),
    ("front/abstract_ar.md", os.path.join(ABS, "abstract_ar_new.md"),
     "Arabic equivalent of the new English abstract; student name inserted; 400 words of body."),
]


def main():
    files = sorted({c["file"] for c in C} | {w[0] for w in WHOLE} | {"src/ch1.md", "src/ch2.md", "src/ch3.md",
                                                                       "src/ch4.md", "src/ch5.md", "src/ch6.md"})
    for f in files:
        shutil.copyfile(os.path.join(SRC, f), os.path.join(DST, f))
    log = []
    for f, newp, reason in WHOLE:
        old = open(os.path.join(DST, f), encoding="utf-8").read()
        new = open(newp, encoding="utf-8").read()
        open(os.path.join(DST, f), "w", encoding="utf-8").write(new)
        log.append(dict(category="H-front-matter", file=f, section="whole file", original=old, revised=new, reason=reason))
    texts = {}
    for c in C:
        f = c["file"]
        t = texts.setdefault(f, open(os.path.join(DST, f), encoding="utf-8").read())
        n = t.count(c["original"])
        if n != 1:
            raise SystemExit(f"{c['category']} {f}: expected exactly one match, found {n}: {c['original'][:90]!r}")
        texts[f] = t.replace(c["original"], c["revised"])
        log.append(c)
    # I. Layout: the pseudocode is set in Times New Roman (guide item 3); spaces used only to align comments and
    #    assignments in a monospaced font are reduced to one. Indentation and every token are kept.
    t3 = texts.get("src/ch3.md") or open(os.path.join(DST, "src/ch3.md"), encoding="utf-8").read()
    blocks = t3.split("```")
    for bi in range(1, len(blocks), 2):
        new_lines = []
        for ln in blocks[bi].split("\n"):
            lead = len(ln) - len(ln.lstrip(" "))
            body = re.sub(r" {2,}", " ", ln[lead:])
            if body != ln[lead:]:
                log.append(dict(category="I-layout", file="src/ch3.md", section="3.7.4 Pseudocode", original=ln,
                                revised=" " * lead + body, reason="Alignment spaces for a monospaced font removed; "
                                "the listing is now set in Times New Roman. Content unchanged."))
            new_lines.append(" " * lead + body)
        blocks[bi] = "\n".join(new_lines)
    texts["src/ch3.md"] = "```".join(blocks)
    for f in ["src/ch1.md", "src/ch2.md", "src/ch3.md", "src/ch4.md", "src/ch5.md", "src/ch6.md",
              "tools/appendices_template.md"]:
        t = texts.get(f) or open(os.path.join(DST, f), encoding="utf-8").read()
        t, cl = reorder_citations(f, t)
        texts[f] = t
        log += cl
    for f, t in texts.items():
        open(os.path.join(DST, f), "w", encoding="utf-8").write(t)
    # front.json: student name supplied by the student; everything else unchanged
    fj = os.path.join(DST, "front", "front.json")
    shutil.copyfile(os.path.join(SRC, "front", "front.json"), fj)
    data = json.load(open(fj, encoding="utf-8"))
    old = data["student"]
    data["student"] = "Rawan Al-Lahham"
    json.dump(data, open(fj, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    log.append(dict(category="H-front-matter", file="front/front.json", section="student", original=old,
                    revised=data["student"], reason="Student name supplied by the student (prompt section 8D)."))
    json.dump(log, open(os.path.join(D, "final_consolidation_applied.json"), "w", encoding="utf-8"), indent=1,
              ensure_ascii=False)
    from collections import Counter
    print(len(log), "changes:", dict(Counter(c["category"] for c in log)))


if __name__ == "__main__":
    main()
