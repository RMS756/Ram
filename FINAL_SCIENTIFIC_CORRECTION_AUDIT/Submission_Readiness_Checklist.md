# Submission Readiness Checklist: corrected REM_ADV thesis

**Date:** 30 November 2026.

**Edition:** `thesis/REM_Thesis_Final_Corrected_2026.docx` and `.pdf`.

## Readiness classification

| Purpose | Classification | Reason |
|---|---|---|
| **Review by the supervisor (Dr. Omar)** | **Ready for supervisor review** | Scientific corrections are applied and verified. Numbers are re-checked against the records. Tests pass. Cross-references and citations are complete. Remaining items are listed below |
| **Official submission to the Faculty of Graduate Studies** | **Not ready for submission** | Three blockers: the PDF font is not Times New Roman (non-compliant); placeholders remain on the cover, committee, declaration, dedication, acknowledgement and Arabic abstract pages; supervisor decisions and 10 reference items still need manual verification |

## A. Completed in this audit (by Claude)

| # | Item | Status |
|---|---|---|
| A1 | D1 overclaims corrected (provenance, transaction integrity, intent, authorization and semantic equivalence kept apart) | Done (SC-1) |
| A2 | Post-hoc comparisons labelled everywhere | Done (SC-2) |
| A3 | Development-data framing; protocols "committed before the scored run", not independent confirmation | Done (SC-3) |
| A4 | Trust policy stated as an integrity assumption; record poisoning stated as not evaluated | Done (SC-4) |
| A5 | Layer responsibilities; REM_ADV = Advisory Configuration (text, tables, Figure 3.1, appendices, freeze documents) | Done (SC-5) |
| A6 | Tests (886/26/1) distinguished from integration requirements (23 of 27) | Done (SC-6) |
| A7 | Factual slip; cautious language; scope of the 0% result and of the L5 effect | Done (SC-7 to SC-9) |
| A8 | English and Arabic abstracts rewritten and equivalent (400 and 386 words) | Done |
| A9 | Reference audit of 52 entries; 3 metadata corrections (zhan2025 pages, jia2025 pages, CASEL published version) | Done |
| A10 | Figure 3.1 caption no longer splits across pages | Done (FMT-1) |
| A11 | Rebuild; 92 number checks; record verification; post-hoc family; 6 test suites; cross-reference and citation checks | Done; all pass |
| A12 | Page count: 115 excluding appendices (limit 170) | Done |
| A13 | Audit trail: `tools/apply_corrections.py`, `corrections_applied.json`, `Final_Change_Log.md` | Done |

## B. Requires student input

**Do not let anyone invent these.**

| # | Item | Where | Note |
|---|---|---|---|
| B1 | Student's full name as registered | Cover, abstract page, declaration, Arabic abstract (`front/front.json` → `student`; `front/abstract_ar.md`) | — |
| B2 | Degree title as approved by the Faculty | Cover (`degree`) | — |
| B3 | Month and year of submission | Cover (`month_year`) | — |
| B4 | University logo | Cover and abstract page | Official file needed |
| B5 | Dedication (optional) | `dedication` | Write it or remove the page |
| B6 | Acknowledgement | `acknowledgement` | The guide limits its scope |
| B7 | Signature on the declaration | Printed copy | — |
| B8 | **Regenerate the PDF with Times New Roman embedded** | Open the DOCX in Microsoft Word on a machine with Times New Roman → Save As PDF (embed fonts) → run `pdffonts` and confirm TimesNewRoman | **Blocker for submission.** Alternatively, allow `ttf-mscorefonts-installer` to be installed in this environment and rebuild. That install was denied here |
| B9 | Check the formatting items marked "Requires confirmation" against the official guide: inline-code font, Arabic font, Heading 3 size, table text size and spacing, whether the abstract's title lines count | `University_Formatting_Compliance_Report.md` | The guide PDF was not available to this audit |

## C. Requires supervisor confirmation

| # | Item | Source |
|---|---|---|
| C1 | Supervisor's and co-supervisor's names and ranks, as approved (Dr. Omar's full name and title were not supplied and were **not** invented) | `front.json`; Arabic abstract |
| C2 | Confirm REM_ADV as the thesis framework, replacing REM v1.0's learned decision engine and the Modify verdict. Update `CLAUDE.md` accordingly | Appendix E; freeze consistency report §6 |
| C3 | Approve the research questions (Section 1.6), currently proposed wording | Appendix E |
| C4 | The three blocked design items: operation-substitution mapping, duplicate window, currency schema. They remain unimplemented, and the thesis reports them as gaps | Chapter 3 §3.9; Appendix E |
| C5 | The declared values inherited from REM v1.0, and the Holm (1979) record | Appendix E |
| C6 | Agree that the post-hoc framing of the comparisons with NEXUS, spotlighting and repeat-user-prompt is acceptable as reported | Table 5.9 |

## D. Requires university confirmation

| # | Item |
|---|---|
| D1 | Examination committee: names, ranks, specializations, external examiner (5 placeholder rows) |
| D2 | Defense date (committee page) |
| D3 | Final format check by the Faculty of Graduate Studies against the 2024 guide |

## E. Unresolved technical and verification items

| # | Item | Action |
|---|---|---|
| E1 | 10 reference items need manual verification: chen2025, elkan2001, guo2017, holm1979, good2005 (author), eu2024, owasp2025, li2025drift (third author), shi2026 (v3 date), and the cited CASEL sentence in its published version | `Reference_Verification_Report.md` §2 |
| E2 | The DOCX's rendering in Times New Roman has not been verified (no TNR in this environment) | Visual check in Word (B8) |
| E3 | Evidence is development-data evidence from offline replay. No live, adaptive-attacker or deployment evaluation was performed | Stated in the thesis; not fixable by editing |
| E4 | Four integration requirements are not met (IT09, IT12, IT13, IT24) | Documented limitations; not fixable without supervisor design decisions (C4) |

## F. Final sign-off sequence

1. The supervisor reviews this edition, with C1–C6.
2. The student completes B1–B7 and B9.
3. The student regenerates the PDF with Times New Roman embedded (B8) and re-runs `pdffonts`.
4. Manual reference checks (E1).
5. University details (D1–D3) after the defense.
