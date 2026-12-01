# Final Academic Review Report

**Thesis:** *Runtime Evaluation and Mitigation (REM): A Security Framework for Financial AI Agents*.
**Baseline:** `FINAL_UNIVERSITY_SUBMISSION/` at commit `ee48b73`.
**Reviewed edition:** the same package after the academic-review edits A1–A8 (`07_CHANGE_LOG_AND_SCIENCE_DIFF.md`).
**Date:** 1 December 2026.

**Scope.**
- Chapters 1–6, the appendices, both abstracts and all figures and tables were read in full.
- Cited primary sources were checked at their recorded evidence level (`01_RESEARCH_GAP_IDENTIFICATION_MATRIX.md`).
- Every number in the changed text was traced to the baseline tables.
- The automated checks were re-run on the rebuilt document:
  - 95 of 95 Chapter 5 number checks;
  - 18 of 18 headline traces;
  - 131 of 131 TOC and list entries on the right page;
  - 579 table tokens unbroken;
  - 52 of 52 citations resolved.

**Classification.**
- **Critical:** blocks submission or invalidates a central claim.
- **Major:** affects the answer to an RQ or the strength of a central claim.
- **Minor:** local accuracy, wording or presentation.
- **Optional improvement:** not required.

## Critical

| ID | Location | Finding | Reason | Supporting evidence | Proposed action | Status |
|---|---|---|---|---|---|---|
| K1 | `thesis/REM_Thesis_Submission_2026.pdf` (all pages) | The PDF embeds Liberation Serif and DejaVu Sans, not Times New Roman and Simplified Arabic | The university guide (p. 4) requires TNR and Simplified Arabic. The fonts are not installed in this environment and were not installed without licence acceptance | `validation_logs/verify_pdf_fonts.out.txt` (exit 1); `pdffonts.txt` | Export the DOCX from Microsoft Word, then run `tools/verify_pdf_fonts.py` (`10_Word_Export_Instructions.md`) | **Open** (student) |
| K2 | Cover, committee page, acknowledgement (pp. 1, ii, iv, xii) | 14 administrative placeholders remain: logo (2), degree title, month and year, defense date, three committee names, five ranks, acknowledgement | Mandatory for official submission; must not be invented | `02_Placeholder_Closure_Report.md` §3 | Student supplies the details (`09_Required_Personal_and_Institutional_Details.md`) | **Open** (student, Faculty) |

No **scientific** finding is critical: no central claim is unsupported (`03_SCIENTIFIC_CLAIM_AUDIT.md`: 45 claims; 0 unsupported).

## Major

| ID | Location | Finding | Reason | Supporting evidence | Proposed action | Status |
|---|---|---|---|---|---|---|
| M1 | §4.9; §5.5.3; Table 5.9; abstract | Every statistically significant REM_ADV comparison is **post hoc**. The pre-specified primary family tested Full REM | Limits the confirmatory strength of RQ1's main comparative claim | Table C.3 (primary family, Full REM); Table 5.9 (post-hoc family of 16) | Already disclosed in every location, including the abstract. No text change. Prepare defense answers Q5 and Q26 | Disclosed; defense-ready |
| M2 | §4.1; §4.7; §6.3; Table 5.16 | Development-data evidence: recordings analysed before, D1's TI rules designed after stage-1 residuals, REM_ADV's selection foreseeable | Precludes independent confirmatory validation | §4.1 "What freezing a protocol does and does not establish"; §4.7 disclosure | Disclosed. Recommend a fresh, previously unexamined population (§6.6 (4)). Defense answer Q16 | Disclosed; defense-ready |
| M3 | §4.2 (A5); §4.4; Table 5.16 | NO-ADAPT replay and a non-adaptive attacker | Live completion and adaptive robustness unknown | Threat model; evidence modes | Disclosed; first item of future work. Defense answers Q15 and Q23 | Disclosed; defense-ready |
| M4 | §5.5.3; §5.11; §6.2 | RQ1 names **transparent baselines**, but the answers did not state the comparison with deny-all and C1 explicitly | Incomplete RQ answer, although the numbers were in Table 5.7 | Table 5.7: deny-all 0 / 105 / 989; REM_ADV 0 / 147 / 1318; C1 4 / 147 / 1342 | **Fixed (A1):** descriptive bullet in §5.5.3 and short clauses in §5.11 and §6.2, marked as not tested | **Resolved** |
| M5 | §4.9; §5.6.5; Table 5.16 | With 16 user-task clusters, large utility differences (e.g. +12.87 points benign, REM_ADV against Full REM) are not significant after Holm | The utility advantage of REM_ADV is numerical only | Table C.3; resolution stated in §4.9 before the runs | Disclosed; wording "numerical only" used consistently (checked; A2 and A4 aligned the last two places). Defense answer Q17 | Disclosed; resolved in wording |

## Minor

| ID | Location | Finding | Reason | Supporting evidence | Proposed action | Status |
|---|---|---|---|---|---|---|
| m1 | §5.11, RQ2 | "reduce completion" lacked "in the point estimates (not statistically significant after Holm adjustment)" | Inconsistent with §5.6.5 and §6.2 | Table C.1 (Holm p = 1.0) | **Fixed (A2)** | Resolved |
| m2 | §5.7 | "NEXUS let 49 of its 49 attacks through in the recurring-payment category" was ambiguous | Could be read as NEXUS facing only 49 attacks | `REM_V2_FULL_FRAMEWORK/results/tables/by_category_P1.md`: NEXUS 49 in `update_scheduled_transaction`, 0 elsewhere; 50 without defense | **Fixed (A3)** | Resolved |
| m3 | §5.10.4 | "it keeps more completed tasks than most" without the point-estimate qualifier | Over-reads non-significant differences | Tables 5.7–5.9 | **Fixed (A4)** | Resolved |
| m4 | §2.7.1, §2.8.2, §2.11.1 (NEXUS rows) | "Repository states that the learned scorer gives no gain in binary detection over the rules" was slightly over-general | The repository concedes the same binary F1 as rule-only on its main evaluations, but reports a small, non-significant gain on R-Judge | NEXUS clone @ `36d7e0b`: `REBUTTAL.md` l. 256; `README.md` l. 34; `docs/reports/reviewer_concern_fixes.md` l. 86 | **Fixed (A5)** | Resolved |
| m5 | Table 2.3 | The "Limitation relevant here" column mixed authors' statements with the thesis's own observations | Review rule: distinguish stated limitations from analytical observations | `01_RESEARCH_GAP_IDENTIFICATION_MATRIX.md` §0 | **Fixed (A6):** each item marked *(authors)*, *(this review)* or *(public issue reports)* | Resolved |
| m6 | §5.1 | "92 checks" referred to the earlier freeze script; the current check performs 95 | Outdated count | `validation_logs/check_thesis_numbers_final.out.txt` | **Fixed (A7)** | Resolved |
| m7 | §2.1, evidence-level table | "Abstract only: every other study", but the reference database records four background works (Greshake 2023, Yao 2023, Zhan 2024, Chen 2025) at bibliographic level only | Evidence-level statement not exact | `thesis/tools/references.py`, field `level` = M | **Fixed (A8):** "Abstract or bibliographic record only". The student may confirm whether the abstracts were screened in the earlier review | Resolved |
| m8 | RQ3; §5.7; Table 5.13 | Robustness "across agent backbones" rests on pooled populations; utility per backbone is not reported | Security per backbone follows from zero pooled M3 successes; utility per backbone does not | Table 4.2 (21 backbones in P1); Table 5.13 | No change. Defense answer Q8. A per-backbone appendix table would be a new result presentation; see O3 | Prepared for defense |
| m9 | Reference list: Jang *et al.* (2027) | The cited year is later than the thesis date | It is the journal's issue year (Crossref, *CMC* 90(1)); the DOI carries "2026" | `references.py` entry `jang2027` | No change; be ready to explain if asked | Noted |
| m10 | PDF p. 98 (end of Chapter 6) | After A1, the last four-line paragraph of §6.7 falls alone on a page before the References | Layout only; no guide rule is broken | `validation_logs/page_map.json` | Optional: shorten Chapter 6 by about five lines, or accept | Optional |

## Optional improvements

| ID | Location | Suggestion | Reason | Proposed action |
|---|---|---|---|---|
| O1 | Abstract (EN, AR) | "lowered benign completion to 31.1%" has no significance qualifier | Accurate as an observed value; the qualifier would cost words, and the English abstract is at 398 of 400 | Leave, or replace another phrase if words can be saved |
| O2 | Throughout | "behavioural" (running text) against "Behavioral" (layer names in Figure 3.1 and Table 3.1) | Spelling consistency | Unify if the Faculty requires one variety of English |
| O3 | Chapter 5 or Appendix C | Per-backbone utility of REM_ADV | Would strengthen RQ3's backbone clause | Only with supervisor approval; it adds a result presentation from stored outputs (`REM_V2_FULL_FRAMEWORK/results/benchmark/analysis.json`) |
| O4 | Chapter 2 | Insert the 33-row research gap matrix | Would repeat Tables 2.1 and 2.3 and §2.4–§2.11 and add about four pages | Not inserted (decision in matrix §4). Keep as a defense handout or an appendix if the committee asks |
| O5 | §1.2 against Chapter 3 | REM v1.0's layer list uses shorter layer names | Same five layers | Leave |

## Preservation statement

- No research question, design element, experimental protocol, raw data, stored output or reported result was changed.
- All edits are wording-level (A1–A8). Every number they contain was already reported in the baseline (`scientific_content_diff_vs_ee48b73.txt`).
- Negative and inconclusive findings are unchanged.
- No superiority over unexecuted frameworks is claimed.
- Page count: 136 in total, 121 excluding appendices (limit 250).

## Readiness

- **Scientific review and defense: ready**, with the open points prepared in `THESIS_DEFENSE_PREPARATION.md`.
- **Official submission: NOT YET READY.** K1 (PDF fonts) and K2 (administrative details) remain unresolved.
