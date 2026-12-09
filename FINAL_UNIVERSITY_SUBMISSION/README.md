# University Submission Package: REM Thesis

*Runtime Evaluation and Mitigation (REM): A Security Framework for Financial AI Agents*, by Rawan Al-Lahham. Al-Balqa Applied University, Faculty of Graduate Studies.

**Date:** 1 December 2026. **Base:** `FINAL_THESIS_CONSOLIDATION/` at commit `c0a99d0`, left unchanged.

## Verdicts

- **Official university submission: NOT READY.**
- **Academic and defense readiness: READY WITH DISCLOSED LIMITATIONS** (`ACADEMIC_REVIEW/FINAL_ACADEMIC_REVIEW_REPORT.md`; `ACADEMIC_REVIEW/14_FINAL_DEFENSIBILITY_MATRIX.md`).

Mandatory criteria still failing:
1. **PDF fonts.** The PDF embeds Liberation Serif and DejaVu Sans, not Times New Roman and Simplified Arabic. It must be exported where those fonts are installed (`10_Word_Export_Instructions.md`) and pass `tools/verify_pdf_fonts.py`.
2. **15 placeholders.** University logo (3: cover, English abstract, Arabic abstract); degree title; month and year; defense date; three committee names; five ranks and specializations; acknowledgement (`02_Placeholder_Closure_Report.md`).
3. **Unconfirmed personal details.** Arabic spelling of the student's name «روان اللحام». Supervisor and co-supervisor names and titles, filled from the student's repository record, including "Husam" versus "Hussam".
4. **Faculty confirmations** (`01_Formatting_Compliance_Report.md` §3).
5. **Physical deposit requirements**: binding, CDs, signatures, forms (`08_Student_Submission_Checklist.md`).

Everything that could be completed with the available files and tools has been completed and checked.

**Academic review (1 December 2026).** See `ACADEMIC_REVIEW/`: research gap matrix, RQ traceability, claim audit, REM_ADV consistency audit, defense preparation and the final academic review report. Wording edits A1–A8 were applied, then the final-closure edits B1–B7: the per-backbone RQ3 analysis (Appendix C, Tables C.7–C.9), clarifications on exclusions, data history, the replay assumption and statistical families. The DOCX was rebuilt: 139 pages, 122 excluding appendices. No stored result, RQ or design element changed. Verdicts: academic and defense readiness **ready with disclosed limitations**; official submission **NOT READY** (`ACADEMIC_REVIEW/11_FINAL_THESIS_READINESS_CHECKLIST.md`).

**Final scientific integrity audit and language revision (1 December 2026).** See `ACADEMIC_REVIEW/12`–`17`. The audit classifies stage 4 as a development-informed re-evaluation of the same recordings (not held out, not confirmatory), discloses the single ambiguous M1/M2 episode behind REM_ADV's zero M3 count, and makes 23 evidence-backed corrections (C01–C23). A logged language revision (H01–H61) follows, checked automatically to preserve every number, citation, table, heading, caption and qualifier. The revised edition is `thesis/REM_Thesis_Submission_2026_HUMANIZED.docx` (140 pages; 123 excluding appendices); the `74b0d88` edition is kept unchanged as the backup. All 886 tests were rerun and pass. Verdicts: academic and defense readiness **READY WITH DISCLOSED LIMITATIONS**; official submission **NOT READY** (`ACADEMIC_REVIEW/15_FINAL_SUBMISSION_BLOCKERS.md`).

**Final-submission round (1 December 2026; branch `claude/rem-thesis-final-submission`).** Stage 4 is classified in §4.1 as a development-informed re-evaluation of previously used recordings; a check of all published banking recordings found no unused population with a financial injection goal, so no independent evaluation was possible. The disputed M1/M2 episode was traced: the agent never received the injected text, which is why M3 excludes it (the previous round's 'requested transaction' explanation was wrong and is corrected). New Table C.10 reports M1/M2/M3 with unique-recording counts; Track B is disclosed as a subset of P1. Both abstracts were rewritten; 85 further editing changes; Platt (2000) title corrected. Edition `thesis/REM_Thesis_Submission_2026_FINAL.docx` (144 pages; 126 excluding appendices). Tests rerun: 886 passed. Verdicts unchanged: academic and defense readiness **READY WITH DISCLOSED LIMITATIONS**; official submission **NOT READY** (fonts; 15 placeholders).

**Supervisor revision (9 December 2026; branch `claude/rem-algorithm-implementation-3ktvze`, from `ae59972`).** The supervisor's notes from the review meeting of 6 December 2026 are applied as a logged layer (`tools/apply_supervisor_revision_2026_12_06.py`; 227 S-edits plus passes; `supervisor_revision_edits.json`). The changes: American spelling; no bold run-in labels; every table numbered, titled and introduced (36 tables newly numbered, all renumbered); non-bold captions with table notes; two-line Title Case chapter headings; a chapter overview for every chapter; 'establish' removed; self-diminishing phrasing removed, with the limitations kept neutral in 1.8.2, 3.9, 5.9.5 and 6.3; RQ labels removed from the Chapter Five headings and its sections renumbered (the former 5.1 is now the chapter introduction); RQ1 and RQ2 shortened (decision 6 in `CLAUDE.md`); objectives merged from seven to five; Chapter Three titled 'The Proposed REM Framework' and Chapter Four 'Framework Methodology'; §6.7 deleted; the supervisor's name spelled 'Ahmed'; both abstracts rewritten. No number, result, D1 rule, layer role, protocol or reference entry changed. Edition `thesis/REM_Thesis_Submission_2026_FINAL_v3.docx` (158 pages; 139 excluding appendices). Reports in Arabic: `SUPERVISOR_REVISION_2026-12-06/` (edit log, before/after, open items, verification). Verdicts unchanged: academic and defense readiness **READY WITH DISCLOSED LIMITATIONS**; official submission **NOT READY** (fonts; placeholders; non-bold captions to be confirmed with the Faculty).

## Contents

| # | Deliverable | Path |
|---|---|---|
| 0 | **Editable thesis (DOCX), FINAL_v3 edition (current)**: FINAL_v2 plus the supervisor revision of 6 December 2026 (`SUPERVISOR_REVISION_2026-12-06/`); preview PDF alongside, **fonts non-compliant, do not submit** | `thesis/REM_Thesis_Submission_2026_FINAL_v3.docx` / `.pdf` |
| 1 | **Editable thesis (DOCX), FINAL_v2 edition** (kept unchanged): FINAL plus the editorial-standard revision (explicit rationale, interpretation and traceability; `ACADEMIC_REVIEW/18_EDITORIAL_STANDARD_REVIEW.md`); fonts declared correctly | `thesis/REM_Thesis_Submission_2026_FINAL_v2.docx` |
| 1a | FINAL edition (commit `474a044`), kept unchanged | `thesis/REM_Thesis_Submission_2026_FINAL.docx` / `.pdf` |
| 2 | **Preview** PDF of the FINAL_v2 edition: layout final, **fonts non-compliant, do not submit** | `thesis/REM_Thesis_Submission_2026_FINAL_v2.pdf` |
| 2b | Previous revised edition (commit `9dc4047`), kept unchanged | `thesis/REM_Thesis_Submission_2026_HUMANIZED.docx` / `.pdf` |
| 2a | Previous edition (commit `74b0d88`), kept unchanged as the backup | `thesis/REM_Thesis_Submission_2026.docx` / `.pdf` |
| 3 | Formatting compliance report (all guide requirements) | `01_Formatting_Compliance_Report.md` |
| 4 | Placeholder closure report and missing-information register | `02_Placeholder_Closure_Report.md` |
| 5 | Reference verification report (52 entries) | `03_Reference_Verification_Report.md` |
| 6 | Consistency report | `04_Consistency_Report.md` |
| 7 | PDF font verification output | `05_PDF_Font_Verification.md`; `validation_logs/verify_pdf_fonts.out.txt`, `pdffonts.txt`, `pdf_font_verification.json` |
| 8 | Document QC report, including defects found and fixed | `06_Document_QC_Report.md` |
| 9 | Change log | `07_Change_Log.md`; `submission_edits_applied.json` |
| 10 | Student submission checklist | `08_Student_Submission_Checklist.md` |
| 11 | Required personal and institutional details | `09_Required_Personal_and_Institutional_Details.md` |
| 12 | User-side build and Word export instructions | `10_Word_Export_Instructions.md` |
| 13 | Sources, build tools, figures, architecture | `thesis/`, `tools/`, `architecture/` |
| 14 | Validation logs | `validation_logs/` |
| 15 | Integrity manifest | `INTEGRITY_MANIFEST.sha256` |

## Key results

| Item | Result |
|---|---|
| Pages | **158** in total; **139 excluding appendices** (limit 250; FINAL_v3 edition). FINAL_v2: 146 and 128 |
| Abstracts | English 398 words, Arabic 396 words, title and name lines included (limit 400) |
| Fonts (PDF) | **NOT COMPLIANT** (DOCX declares the correct fonts) |
| References | 52 of 52 verified, 0 flagged. 28 with source content read (7 full text, 20 abstract, 1 repository); 24 checked against bibliographic records only. Progent v3 (14 May 2026) confirmed; CASEL now cited as the preprint read; conference places added |
| TOC and lists | 131 entries, all pointing to the right page (2 wrong entries inherited from the consolidation fixed) |
| Tables | 0 broken numbers in 579 checked; no row split across pages; Table 5.9's 16 rows on one page |
| Numbers | 95 of 95 Chapter 5 checks; 18 of 18 headline traces |
| Software tests | 886 passed, 26 skipped, 1 expected failure |
| Science | Chapters 1 and 3–6 and the appendices unchanged. Ch. 2 changes one table note; references change CASEL and add places. Abstracts are condensed with the same numbers. Figures 5.1 and 5.2 are relabelled only (`validation_logs/scientific_content_diff.txt`) |

## Reproduce

```
FINAL_UNIVERSITY_SUBMISSION/tools/rebuild_and_check.sh     # from the repository root
cd FINAL_UNIVERSITY_SUBMISSION && sha256sum -c INTEGRITY_MANIFEST.sha256
```

The software tests need the project's virtual environment (`FINAL_THESIS_CONSOLIDATION/BUILD_INSTRUCTIONS.md` §4).
