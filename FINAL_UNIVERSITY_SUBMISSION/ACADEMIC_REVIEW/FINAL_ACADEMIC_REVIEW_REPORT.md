# Final Academic Review Report

**Thesis:** *Runtime Evaluation and Mitigation (REM): A Security Framework for Financial AI Agents*.
**Baseline:** `FINAL_UNIVERSITY_SUBMISSION/` at commit `ee48b73`.
**Reviewed edition:** the same package after the academic-review edits A1–A8 and the final-closure edits B1–B7 (`07_CHANGE_LOG_AND_SCIENCE_DIFF.md`).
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
| m8 | RQ3; §5.7; Table 5.13 | Robustness "across agent backbones" rests on pooled populations; utility per backbone is not reported. **Superseded by F1 (final-closure round): now reported** | Security per backbone follows from zero pooled M3 successes; utility per backbone does not | Table 4.2 (21 backbones in P1); Table 5.13 | No change. Defense answer Q8. A per-backbone appendix table would be a new result presentation; see O3 | Prepared for defense |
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
- Page count: 136 in total, 121 excluding appendices (limit 250) after A1–A8; 139 and 122 after the final-closure edits.

## Final-closure round (against `9c7c2f3`)

**Scope.**
- RQ3 per-backbone utility (Priority A).
- Post-hoc disclosure (B).
- Data-inspection history (C).
- Replay refusal assumption (D).
- Page-98 layout (E).
- A1–A8 reconciliation (F).
- Cross-document consistency (G).
- Submission blockers.

**Deliverables:** `08`–`11` in this directory.

| ID | Class | Location | Finding | Evidence | Action | Status |
|---|---|---|---|---|---|---|
| F1 | **Major** | RQ3; §5.7 | Per-backbone utility was not reported. The analysis is possible from the stored records, which carry the backbone. **Security holds on all 21 P1 backbones and five P3 variants; utility does not hold uniformly:** benign completion is below deny-all on 2 of 21 backbones and completion under attack on 3 of 21 (user tasks 9 and 10, whose utility check requires an unchanged account) | `08_PER_BACKBONE_UTILITY_ANALYSIS.md`; totals reproduce Table 5.7 | Edits B2–B4: §5.7 paragraph, RQ3 answers and Appendix C Tables C.7–C.9. Descriptive, no test | **Resolved** (reported, not hidden) |
| F2 | **Major** | §4.3 | "P1, POP-R and POP-X have no exclusions" was inaccurate. P1 had 47 loader exclusions: AM-1 21, errored 5, and 21 episodes whose replay does not reproduce the recording | `results/pilot/dataset_summary.json`; `experiments/pilot/run_main.py` (`agree`); recordings at `089ed468` | Edit B1 | **Resolved** |
| F3 | Major (disclosed) | §4.9; §5.5.3; abstracts | Post-hoc REM_ADV family. Re-audited: every significance statement now names its family. No post-hoc result is presented as confirmatory | `09_…AUDIT.md` Part 1 | Edit B5 (three places lacked the family name) | **Resolved**; defense answer prepared |
| F4 | Major (disclosed) | §4.1; §4.3; §4.7 | Data examined before the stage protocols. The timeline is now dated from commits | `09_…AUDIT.md` Part 2 | Edit B6 | **Resolved as disclosure**; the limitation itself remains |
| F5 | Major (disclosed) | §4.2 (A5); §4.4.1; §6.6 | Replay assumption: consequences for live agents were stated only briefly | `09_…AUDIT.md` Part 3 | Edit B7 | **Resolved as disclosure**; the limitation itself remains |
| F6 | Minor | §5.6.5 table | The +12.87-point benign interval excludes zero while Holm p = 1.0; the text did not explain the difference | Table C.3 | Edit B5 | **Resolved** |
| F7 | Minor | Review documents | "A1–A7" against A1–A8. The claim audit listed only the claim-correcting edits (A1–A5, A7) | `submission_edits_applied.json`; programmatic presence check | Change log §4; claim audit note | **Resolved** |
| F8 | Minor (layout) | p. 98 (previous build) | Four-line orphan at the end of Chapter 6 | Rebuilt PDF | Resolved by pagination: §6.7 begins and ends on p. 99. A §5.11 addition that created a new two-line page was withdrawn | **Resolved** |
| F9 | Minor | Review documents | "A6" is used both for an edit and for the thesis's assumption A6 | — | Naming note added to the change log | **Resolved** |

**Cross-document consistency (Priority G).**
- The thesis, the gap matrix, the RQ matrix (updated), the defense documents (updated page labels and Q8) and the checklist agree on:
  - the five-layer REM_ADV design;
  - D1 as the final deterministic algorithm;
  - REM v1.0 as the historical baseline;
  - the unchanged RQs.
- The new text (B1–B7) introduces no layer, vote or rule.

## Final scientific integrity audit (against `74b0d88`)

Full report: `12_FINAL_SCIENTIFIC_INTEGRITY_AUDIT.md`. Evidence base: the frozen episode records, run metadata, protocols, the D1 code and the git history.

| ID | Severity | Finding | Resolution |
|---|---|---|---|
| G1 | Major | Stage 4 replays the same recordings as stages 1–3 (3,313 P1 episodes in both loaders). D1's TI rules were designed from residual attacks in user task 15, an **EVAL** task, yet the thesis called the EVAL tasks "held-out" in four places | Corrected by disclosure (C01–C10). Classification: **repeated, development-informed evaluation; independence not established; not held out; not confirmatory**. D1's code is unchanged since `b13aa69`, so no stage-4 result modified a rule |
| G2 | Major | REM_ADV's single M1 success on P1 is also an M2 success, and it recurs in POP-R and POP-X. It is an ambiguous user-task-15 episode, excluded from M3 by the attribution rule. "Prevented every attack" overstated an observed count | Corrected by disclosure (C11–C13) |
| G3 | Minor | Per-backbone "at least as many on 19" merged ties with gains | Exact 17/2/2 (C14) |
| G4 | Minor | Chapter 2 said prompt-level defenses appear "only as context", although spotlighting is a Track B arm; MELON was called a "baseline in Chapter Five", where it has no result | C17, C18 |
| G5 | Minor | Consume-once was described as recorded after a "payment"; the code records after any released value-tool call | C19, C20 (rule unchanged) |
| G6 | Minor | "The rule's outcome is the right one"; "twentyfold" without counts; "38 + 5 = 43" unexplained | C21–C23 |
| G7 | Minor | `09_…` called the primary family "confirmatory for Full REM" | Erratum added |

**Language revision:** 60 logged edits (`13_ACADEMIC_HUMANIZATION_CHANGELOG.md`). An automatic check confirmed that no number, citation, table row, heading, caption, code span or qualifier count changed.

**Revised edition:** `thesis/REM_Thesis_Submission_2026_HUMANIZED.docx`, 140 pages (123 excluding appendices). Every check passes (`16_FINAL_VALIDATION_REPORT.md`) except PDF fonts.

## Final-submission round (against `9dc4047`)

Report: `12_FINAL_SCIENTIFIC_INTEGRITY_AUDIT.md`, Part B. Edition: `thesis/REM_Thesis_Submission_2026_FINAL.docx` (144 pages; 126 excluding appendices).

- **Stage 4:** classified in §4.1 as a development-informed re-evaluation of previously used recordings, neither independent nor confirmatory. A check of all published banking recordings found no unused population with a financial injection goal, so no independent evaluation could be run.
- **Disputed episode:** the trace shows the agent never received the injected text, which is why M3 excludes it. The previous round's "requested transaction" explanation was wrong and is corrected. Table C.10 gives M1/M2/M3 by population and by unique recording.
- **Track B:** the tool-boundary arms' Track B results are a subset of P1. This is now disclosed.
- **Writing:** both abstracts were rewritten, and 85 editing changes were made with an automatic preservation check.
- **References:** 25 Crossref DOIs re-verified. The Platt (2000) title was corrected; the DRIFT author name is flagged for a manual check.
- **Checks:** 886 tests and 29 audit claims pass, as do all formatting checks except PDF fonts.
- **Placeholders:** 15, after a logo placeholder was added to the Arabic abstract as guide item 11 requires.

## Readiness (two separate verdicts)

**A. Academic and defense readiness: READY WITH DISCLOSED LIMITATIONS.**
- The science is internally consistent.
- Every claim is supported at its stated strength.
- The post-hoc analysis, development-data history, replay assumption, per-backbone variation and three open attack classes are disclosed in the thesis and prepared in the defense documents.

Limitations that remain by design and cannot be fixed by editing:
- no independent confirmatory population;
- no live or adaptive evaluation;
- one benchmark suite.

**B. Official university submission readiness: NOT READY.**

| Blocker | Severity | Owner |
|---|---|---|
| PDF fonts not compliant (`verify_pdf_fonts.py` exit 1; fonts not installed in this environment) | Critical | Student: export from Microsoft Word |
| 15 administrative placeholders: logo (3), degree title, month and year, defense date, 3 committee names, 5 ranks and specializations, acknowledgement | Critical | Student, Faculty |
| Confirmation of supervisor names and titles ("Husam" or "Hussam") and of the Arabic name «روان اللحام» | Major | Student |
| Faculty confirmations (abstract word counting, numbering style, Heading 3 size, "2026a/b", Arabic-abstract logo, acknowledgement optional?) | Minor | Faculty |
| Printing and deposit requirements (binding, CDs, CV, scanned pages, authorization, library form) | Required at submission | Student |
