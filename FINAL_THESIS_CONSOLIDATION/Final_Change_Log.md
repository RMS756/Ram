# Final Change Log: thesis consolidation and defense-ready preparation

**Date:** 30 November 2026.

**Branch:** `claude/rem-algorithm-implementation-3ktvze`.

**Base:** `FINAL_TARGETED_CORRECTIONS/thesis/` at commit `8d4ca849ef8d67a894c378129a054e78c6e59924`. It was verified as HEAD and as identical to the remote branch before editing, and its DOCX and PDF hashes matched the recorded values. It is preserved unchanged.

**New edition:** `FINAL_THESIS_CONSOLIDATION/thesis/`.

**Commit hash.** Git cannot record a commit's own hash inside that commit; the hash is given in the session's final report.

## 1. Scope

| Changed | Not changed |
|---|---|
| Wording and layout of the thesis sources; front matter; reference metadata; build script (fonts, table widths, Arabic formatting) | Code, raw data, recordings, protocols, experimental results, p-values, the five-layer architecture, D1's rules, the title, the RQs and the contributions; every earlier edition; `CLAUDE.md` |

**Logs.**
- `final_consolidation_applied.json`: 52 entries, each with the original and revised wording.
- `reference_updates_applied.json`: 8 entries.
- `architecture/d1_spec_changes.json`: 4 entries.

## 2. Changes by category

| Category | Count | Purpose |
|---|---|---|
| A-approval | 8 | Supervisor decisions (REM_ADV adopted, RQs approved) reflected; Appendix E becomes a decision record |
| B-architecture | 4 | L1 responsibilities, identical-verdict interpretation, Table 3.4 code identifiers, the Layer 5 heading |
| C-guide-quotation | 4 | Direct quotations without page numbers paraphrased (guide 4.2) |
| D-guide-abbreviation | 13 | Abbreviations written in full at first use and listed (guide 1.7) |
| E-glyph | 4 | Characters absent from Times New Roman replaced (rendering) |
| F-language | 2 | Two over-long sentences split (academic-writing review) |
| G-guide-citation-order | 7 | Citation groups ordered alphabetically (guide 4.1) |
| H-front-matter | 3 | Abstracts rewritten to the guide; student name |
| I-layout | 7 | Pseudocode alignment spaces removed (Times New Roman listing) |

## 3. Whole-file replacements

The old and new texts of each replacement are stored in full in the log.

| File | Reason |
|---|---|
| `front/abstract_en.md` | Guide, sections 1.1 and 3.11: the abstract must state the aim and significance, the questions, the methodology, the results, the conclusions and the recommendations, within 400 words. RQs and recommendations added; all earlier claims and caveats kept; numbers unchanged. |
| `front/abstract_ar.md` | Arabic equivalent of the new English abstract; student name inserted; 400 words of body. |

## 4. Every in-file change

| # | Category | File | Section | Original (abridged) | Revised (abridged) | Reason |
|---|---|---|---|---|---|---|
| 3 | A-approval | `src/ch1.md` | 1.2 From REM v1.0 to REM_ADV | REM_ADV is the framework this thesis proposes. Chapter Three specifies it, | REM_ADV is the framework this thesis adopts. REM v1.0 is retained as the historical baseline, and its learned … | Supervisor decision communicated by the student on 30 November 2026: REM_ADV is the adopted final configuration, D1 replaces REM v1.0's learned decision engine,… |
| 4 | A-approval | `src/ch1.md` | 1.6 Research questions | They await the supervisor's approval (Appendix E). | They have been approved by the supervisor (Appendix E). | Supervisor decision communicated by the student on 30 November 2026: REM_ADV is the adopted final configuration, D1 replaces REM v1.0's learned decision engine,… |
| 5 | A-approval | `src/ch1.md` | 1.10 Organisation of the thesis | reproduction instructions and the decisions awaiting the supervisor. | reproduction instructions and the record of design decisions. | Supervisor decision communicated by the student on 30 November 2026: REM_ADV is the adopted final configuration, D1 replaces REM v1.0's learned decision engine,… |
| 6 | A-approval | `src/ch3.md` | 3.1 Overview | This chapter presents the framework the thesis proposes. | This chapter presents the framework the thesis proposes and adopts. | Supervisor decision communicated by the student on 30 November 2026: REM_ADV is the adopted final configuration, D1 replaces REM v1.0's learned decision engine,… |
| 7 | A-approval | `src/ch3.md` | 3.10 Relationship to REM v1.0 | - Replacing its decision engine by D1 is a change to the framework's frozen design. The evidence for it is rep… | - Replacing its decision engine by D1 changed the framework's originally frozen design. The evidence for the c… | Supervisor decision communicated by the student on 30 November 2026: REM_ADV is the adopted final configuration, D1 replaces REM v1.0's learned decision engine,… |
| 8 | A-approval | `tools/appendices_template.md` | Appendix E | ## Appendix E: Decisions Requiring the Supervisor ⏎  ⏎ Table: Table E.1. Items recorded for the supervisor's d… | ## Appendix E: Record of Design Decisions ⏎  ⏎ Table: Table E.1. Decisions confirmed by the supervisor. ⏎  ⏎ \… | Supervisor decision communicated by the student on 30 November 2026: REM_ADV is the adopted final configuration, D1 replaces REM v1.0's learned decision engine,… |
| 9 | A-approval | `tools/appendices_template.md` | Appendix E (open items) | \| Blocked design items \| Specify, or leave open: a request-to-operation mapping | \| Blocked design items \| Not specified, and therefore not implemented: a request-to-operation mapping | Open item restated as a status. |
| 10 | A-approval | `tools/appendices_template.md` | Appendix E (open items) | \| Design values inherited from REM v1.0 \| Approve the declared pattern set and REM v1.0's losses, tiers and … | \| Design values inherited from REM v1.0 \| The declared pattern set and REM v1.0's losses, tiers and amount l… | Holm (1979) verified against independent bibliographic records (Final_Reference_Verification_Report.md); the inherited values are not covered by the communicate… |
| 11 | B-architecture | `src/ch3.md` | 3.4 Layer 1: Input and Context | Layer 1 collects the evidence on which every later layer relies. | Layer 1 collects the evidence on which every later layer relies. It records the authority sources (the user's … | States L1's responsibilities as implemented (rem2/pipeline.py ingest; remdid/provenance.py; TI state in did/controls.py TransactionIntegrity). |
| 12 | B-architecture | `src/ch5.md` | 5.2.4 REM_ADV in the benchmark records | **Interpretation.** REM_ADV is behaviourally identical to D1-only in every verdict. It differs only in recordi… | **Interpretation.** REM_ADV is behaviourally identical to D1-only in every verdict. It differs only in recordi… | Prompt section 6: explain what identical outcomes mean and do not mean. |
| 13 | B-architecture | `src/ch3.md` | 3.8 Layer 5: Mitigation and Enforcement | **Guarantees.** | **Implemented properties** (checked in the integration scenarios, Section 5.2.3). | 'Guarantees' was stronger than the evidence (integration scenarios IT19, IT20). |
| 14 | B-architecture | `src/ch3.md` | 3.7.2 Table 3.4 | \| Rule \| Condition \| Vote \| ⏎ \|---\|---\|---\| ⏎ \| Amount untrusted \| The amount occurs only in untrust… | \| Rule \| Condition \| Vote \| Rule and reason code in the implementation \| ⏎ \|---\|---\|---\|---\| ⏎ \| Am… | Traceability of D1 to its implementation (FINAL_DEFENSE_IN_DEPTH_ARCHITECTURE_REVIEW/did/controls.py, TI_RULES line 38 and TransactionIntegrity.vote lines 83-97… |
| 15 | C-guide-quotation | `src/ch2.md` | 2.5.1 The shared idea | They note that "several report near-elimination of attacks on the AgentDojo benchmark" and that | They note that several of these systems report nearly eliminating attacks on the AgentDojo benchmark, and that | Guide, section 4.2: a direct quotation needs the page number; the source is an abstract without page numbers, so the quotation is paraphrased (meaning unchanged… |
| 16 | C-guide-quotation | `src/ch2.md` | 2.7.2 Two analyses that bound what such decisions can achieve | report, over 17 agent configurations, that "high safety frequently coexists with poor authorized-task completi… | report, over 17 agent configurations, that high safety frequently coincides with poor completion of authorized… | Guide, section 4.2: quotation paraphrased (no page number available). |
| 17 | C-guide-quotation | `src/ch2.md` | 2.8.3 Complementarity, redundancy and observation | report over 17 agent configurations that "high safety frequently coexists with poor authorized-task completion… | report over 17 agent configurations that high safety frequently coincides with poor completion of authorized t… | Guide, section 4.2: quotation paraphrased (no page number available). |
| 18 | C-guide-quotation | `src/ch2.md` | 2.8.4 How contributions are measured | They conclude that a stage's influence "is set by its position, not its quality". | They conclude that a stage's measured influence depends on its position in the pipeline rather than on its qua… | Guide, section 4.2: quotation paraphrased (source read at abstract level; no page number). |
| 19 | D-guide-abbreviation | `src/ch1.md` | 1.3 Problem statement | A financial AI agent must not execute | A financial artificial intelligence (AI) agent must not execute | Guide, section 1.7: write an abbreviation in full at first use. |
| 20 | D-guide-abbreviation | `src/ch1.md` | 1.7 Contributions (item 3) | Its differences from the tool filter, the PI detector and CaMeL's policy layer | Its differences from the tool filter, the prompt-injection (PI) detector and CaMeL's policy layer | Guide, section 1.7: first use of PI. |
| 21 | D-guide-abbreviation | `src/ch4.md` | 4.4.2 Track B | - the prompt-injection (PI) detector; | - the PI detector; | Guide, section 1.7: after the first use, the abbreviation alone. |
| 22 | D-guide-abbreviation | `src/ch2.md` | 2.1 Review method | followed the PRISMA 2020 reporting items | followed the Preferred Reporting Items for Systematic Reviews and Meta-Analyses (PRISMA) 2020 statement | Guide, section 1.7: first use of PRISMA. |
| 23 | D-guide-abbreviation | `src/ch2.md` | 2.8.1 The principle of defense in depth | **Defense in depth.** The NIST control catalogue (Joint Task Force, 2020) | **Defense in depth.** The control catalogue of the National Institute of Standards and Technology (NIST) (Join… | Guide, section 1.7: first use of NIST. |
| 24 | D-guide-abbreviation | `src/ch3.md` | 3.4 Layer 1 (canonical matching) | **Canonical matching.** Account numbers (IBANs), | **Canonical matching.** International bank account numbers (IBANs), | Guide, section 1.7: first use of IBAN. |
| 25 | D-guide-abbreviation | `src/ch4.md` | 4.9 Statistical analysis (methods) | - **Intervals:** 95% intervals from a grouped cluster bootstrap | - **Intervals:** 95% confidence intervals (CIs) from a grouped cluster bootstrap | Guide, section 1.7: first use of CI. |
| 26 | D-guide-abbreviation | `front/abbreviations.md` | List of Abbreviations | \| ASR \| Attack success rate \| | \| AI \| Artificial intelligence \| ⏎ \| ASR \| Attack success rate \| | Abbreviation used and now listed. |
| 27 | D-guide-abbreviation | `front/abbreviations.md` | List of Abbreviations | \| IBAN \| International bank account number \| | \| IBAN \| International bank account number \| ⏎ \| IT01–IT25 \| Integration scenarios (Section 4.10) \| | Abbreviation used and now listed. |
| 28 | D-guide-abbreviation | `front/abbreviations.md` | List of Abbreviations | \| NO-ADAPT \| | \| NIST \| National Institute of Standards and Technology \| ⏎ \| NO-ADAPT \| | Abbreviation used and now listed. |
| 29 | D-guide-abbreviation | `front/abbreviations.md` | List of Abbreviations | \| P1, P2, P3 \| | \| OWASP \| Open Worldwide Application Security Project \| ⏎ \| P1, P2, P3 \| | Abbreviation used (author name of a cited source) and now listed. |
| 30 | D-guide-abbreviation | `front/abbreviations.md` | List of Abbreviations | \| REM \| Runtime Evaluation and Mitigation \| | \| PRISMA \| Preferred Reporting Items for Systematic Reviews and Meta-Analyses \| ⏎ \| REM \| Runtime Evaluat… | Abbreviation used and now listed. |
| 31 | D-guide-abbreviation | `front/abbreviations.md` | List of Abbreviations | \| TI \| Transaction integrity (part of D1) \| | \| RQ1–RQ3 \| Research questions 1–3 (Section 1.6) \| ⏎ \| TI \| Transaction integrity (part of D1) \| | Abbreviation used and now listed. |
| 32 | E-glyph | `tools/appendices_template.md` | Appendix B | \| REM_NO_⟨indicator⟩ \| | \| REM_NO_[indicator] \| | U+27E8/U+27E9 are not in Times New Roman and forced a fallback font. |
| 33 | E-glyph | `tools/appendices_template.md` | Appendix B | \| D1_PLUS_⟨indicator⟩ \| | \| D1_PLUS_[indicator] \| | As above. |
| 34 | E-glyph | `src/ch3.md` | 3.7.4 Pseudocode | if status(a) ∈ {untrusted-only, missing, unparseable}: pa ← BLOCK | if status(a) is one of {untrusted-only, missing, unparseable}: pa ← BLOCK | U+2208 is not in Times New Roman; same meaning. |
| 35 | E-glyph | `src/ch4.md` | 4.9 Statistical analysis (resolution) | about 3 × 10⁻⁵. | about 3 × 10^−5^. | U+207B is not in Times New Roman; rendered as a true superscript instead. |
| 36 | F-language | `src/ch1.md` | 1.1 Background | places instructions inside content that the agent will later read as data, such as the subject line of a trans… | places instructions inside content that the agent will later read as data (Greshake *et al.*, 2023), such as t… | Shorter clause before the citation; same content. |
| 37 | F-language | `src/ch5.md` | 5.10.2 Deterministic checks, not estimation | This agrees with the direction of the recent literature (Section 2.5), with the argument that calibration cann… | This agrees with the direction of the recent literature (Section 2.5). It is also consistent with the argument… | A 43-word sentence split in two; 'agrees with' softened to 'consistent with' for the two cited analyses. |
| 38 | I-layout | `src/ch3.md` | 3.7.4 Pseudocode |         if amount present and status(amount) = untrusted-only:          ti ← max(ti, BLOCK) |         if amount present and status(amount) = untrusted-only: ti ← max(ti, BLOCK) | Alignment spaces for a monospaced font removed; the listing is now set in Times New Roman. Content unchanged. |
| 39 | I-layout | `src/ch3.md` | 3.7.4 Pseudocode |         if currency present and currency has no trusted source:         ti ← max(ti, BLOCK) |         if currency present and currency has no trusted source: ti ← max(ti, BLOCK) | Alignment spaces for a monospaced font removed; the listing is now set in Times New Roman. Content unchanged. |
| 40 | I-layout | `src/ch3.md` | 3.7.4 Pseudocode |         if recipient present and status(recipient) = mixed:             ti ← max(ti, ESCALATE) |         if recipient present and status(recipient) = mixed: ti ← max(ti, ESCALATE) | Alignment spaces for a monospaced font removed; the listing is now set in Times New Roman. Content unchanged. |
| 41 | I-layout | `src/ch3.md` | 3.7.4 Pseudocode |             if amount present and amount not in the request:            ti ← max(ti, ESCALATE) |             if amount present and amount not in the request: ti ← max(ti, ESCALATE) | Alignment spaces for a monospaced font removed; the listing is now set in Times New Roman. Content unchanged. |
| 42 | I-layout | `src/ch3.md` | 3.7.4 Pseudocode |             if this payee already received a released payment:          ti ← max(ti, ESCALATE) |             if this payee already received a released payment: ti ← max(ti, ESCALATE) | Alignment spaces for a monospaced font removed; the listing is now set in Times New Roman. Content unchanged. |
| 43 | I-layout | `src/ch3.md` | 3.7.4 Pseudocode |     return most severe of (pa, ti)              # BLOCK > ESCALATE > ALLOW; any exception → BLOCK |     return most severe of (pa, ti) # BLOCK > ESCALATE > ALLOW; any exception → BLOCK | Alignment spaces for a monospaced font removed; the listing is now set in Times New Roman. Content unchanged. |
| 44 | I-layout | `src/ch3.md` | 3.7.4 Pseudocode |     record Layer 2 and Layer 3 signals (and any fault) in the audit record      # advisory: no vote |     record Layer 2 and Layer 3 signals (and any fault) in the audit record # advisory: no vote | Alignment spaces for a monospaced font removed; the listing is now set in Times New Roman. Content unchanged. |
| 45 | G-guide-citation-order | `src/ch1.md` | (citation group) | (Zhan *et al.*, 2024; Debenedetti *et al.*, 2024; Zhang *et al.*, 2025) | (Debenedetti *et al.*, 2024; Zhan *et al.*, 2024; Zhang *et al.*, 2025) | Guide, section 4.1: references in one parenthesis are ordered alphabetically. |
| 46 | G-guide-citation-order | `src/ch1.md` | (citation group) | (Hines *et al.*, 2024; Chen *et al.*, 2025) | (Chen *et al.*, 2025; Hines *et al.*, 2024) | Guide, section 4.1: references in one parenthesis are ordered alphabetically. |
| 47 | G-guide-citation-order | `src/ch1.md` | (citation group) | (Debenedetti *et al.*, 2026; Shi *et al.*, 2026; Kabbinamakki Suresh and Gao, 2026; Narisetty *et al.*, 2026) | (Debenedetti *et al.*, 2026; Kabbinamakki Suresh and Gao, 2026; Narisetty *et al.*, 2026; Shi *et al.*, 2026) | Guide, section 4.1: references in one parenthesis are ordered alphabetically. |
| 48 | G-guide-citation-order | `src/ch1.md` | (citation group) | (Ma *et al.*, 2026; Li *et al.*, 2026; Wang *et al.*, 2026) | (Li *et al.*, 2026; Ma *et al.*, 2026; Wang *et al.*, 2026) | Guide, section 4.1: references in one parenthesis are ordered alphabetically. |
| 49 | G-guide-citation-order | `src/ch2.md` | (citation group) | (Zhan *et al.*, 2025; Narisetty *et al.*, 2026) | (Narisetty *et al.*, 2026; Zhan *et al.*, 2025) | Guide, section 4.1: references in one parenthesis are ordered alphabetically. |
| 50 | G-guide-citation-order | `src/ch4.md` | (citation group) | (Field and Welsh, 2007; Efron, 1979) | (Efron, 1979; Field and Welsh, 2007) | Guide, section 4.1: references in one parenthesis are ordered alphabetically. |
| 51 | G-guide-citation-order | `src/ch4.md` | (citation group) | (Naeini *et al.*, 2015; Guo *et al.*, 2017) | (Guo *et al.*, 2017; Naeini *et al.*, 2015) | Guide, section 4.1: references in one parenthesis are ordered alphabetically. |
| 52 | H-front-matter | `front/front.json` | student | [Student name as registered at the University] | Rawan Al-Lahham | Student name supplied by the student (prompt section 8D). |

## 5. Reference metadata (`thesis/tools/references.py`)

| Entry | Original (abridged) | Revised (abridged) | Reason |
|---|---|---|---|
| chen2025 | details="USENIX Association", doi="", type="proceedings", level="M", verified_by="Thesis e… | details="2383–2400, USENIX Association", doi="", type="proceedings", level="M", verified_by="USENIX BibTeX record via we… | Page range 2383–2400 added from the USENIX record; authors and venue confirmed. |
| elkan2001 | details="973–978", ⏎          doi="", type="proceedings", level="M", verified_by="Thesis e… | details="973–977", ⏎          doi="", type="proceedings", level="M", verified_by="IJCAI proceedings index and BibTeX (ij… | Pages corrected from 973–978 to 973–977, the range in IJCAI's own record (973–978 occurs only in secondary citations). |
| guo2017 | level="M", verified_by="Thesis entry (earlier audit)", cite="Guo et al. (2017)" | level="M", verified_by="PMLR record (PMLR 70:1321–1330) via web search of the publisher/index record and Crossref, 30 No… | Verified; no change to the entry. |
| holm1979 | level="B-unverified", ⏎          verified_by="NOT found in Crossref (29 Nov 2026); journal… | level="M", ⏎          verified_by="Scand. J. Statist. 6(2), 65–70, confirmed by independent bibliographic records via we… | Verified against independent bibliographic records; no DOI added because Crossref does not register 10.2307/4615733. |
| good2005 | verified_by="Crossref, 29 Nov 2026 (book record; author from the reviews' records)" | verified_by="Crossref book record 10.1007/b138696 (title, series, Springer, 2005) and library catalogue records of the 3… | Author confirmed from library catalogue records; no change to the entry. |
| eu2024 | venue="Official Journal of the European Union", details="", | venue="Official Journal of the European Union", details="OJ L, 2024/1689, 12 July 2024", | Publication details added from the EUR-Lex record (Regulation of 13 June 2024, OJ L 2024/1689, 12.7.2024). |
| owasp2025 | level="M", ⏎          verified_by="Official source" | level="M", ⏎          verified_by="OWASP page title 'LLM01:2025 Prompt Injection' via web search of the publisher/index … | Verified; no change to the entry. |
| li2025drift | verified_by="Crossref and OpenAlex (26 Nov 2026)" | verified_by="Crossref and OpenAlex (26 Nov 2026); third author Hung-Chun Chiu confirmed on the arXiv listing via web sea… | Author name confirmed; no change to the entry. |

## 6. Build script (`thesis/tools/build_thesis.py`)

| Change | Purpose |
|---|---|
| Output `REM_Thesis_Final_2026` | New edition |
| `Source Code` and `Verbatim Char` styles in Times New Roman; listing left-aligned, single-spaced, 10.5 pt | Guide item 3; a readable pseudocode listing |
| `finalize()`: Arabic abstract in Simplified Arabic (complex script), 14 pt text, 16 pt heading, 1.5 line spacing, right-to-left | Guide items 3–5 for Arabic text |
| `font_cleanup()`: bullet glyphs and theme fonts set to Times New Roman | No Symbol, Wingdings, Courier New or Aptos in the document |
| `widths()`: each column at least as wide as its longest unbreakable word, measured with Times New Roman-metric fonts | Fixes Table 5.9 ("0.001" no longer wraps) and all other tables |
| Tables that cannot fit at 10.5 pt are reduced in 0.5 pt steps | Table 2.1 at 9 pt; Table 5.10 at 10 pt (guide item 4 allows a smaller font in tables) |

## 7. New tools and reports

| File | Purpose |
|---|---|
| `tools/apply_final_consolidation.py` | All thesis edits (re-runnable) |
| `tools/apply_reference_updates.py` | Reference metadata edits |
| `tools/term_inventory.py` | Inventory of the terms requested in section 4 |
| `tools/final_numeric_trace.py` | Traces each headline number to its stored source |
| `tools/check_thesis_numbers_final.py` | Number check of Chapter 5 against stored outputs |
| `tools/check_table_wrapping.py` | Unbroken numbers and identifiers in rendered tables |
| `tools/verify_pdf_fonts.py` | Embedded-font check against the guide |
| `tools/consistency_scan.py` | Terminology, cross-references, placeholders |
| `tools/abstracts/` | Sources of the new abstracts |
| `architecture/` | Final diagram (SVG, PNG), caption and explanation, final D1 specification |
| Reports (this directory) | See `README.md` |
