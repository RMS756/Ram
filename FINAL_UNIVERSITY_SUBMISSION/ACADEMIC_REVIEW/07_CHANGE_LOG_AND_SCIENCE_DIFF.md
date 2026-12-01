# Change Log and Scientific-Content Diff

**Contents.**
- Part 1: academic-review round (edits A1–A8, against `ee48b73`).
- Part 2: final-closure round (edits B1–B7, against `9c7c2f3`), with the reconciliation of all edits.

**Naming.** "Edit A1–A8" and "edit B1–B7" are review edits. They are unrelated to the thesis's threat-model **assumptions A1–A6** (§4.2) and to arm names such as B0.

# Part 1: Academic-review round

**Baseline:** commit `ee48b73`. **Mechanism:** the edits are added to `FINAL_UNIVERSITY_SUBMISSION/tools/apply_submission_edits.py` (section 5, "Academic-review edits"). Each is an exact, logged string replacement, recorded in `submission_edits_applied.json` (35 edits in total, 15 of them from this round). The full rebuild and every check run with `tools/rebuild_and_check.sh`.

## 1. Thesis edits

| ID | File / location | Old → new (abridged) | Reason |
|---|---|---|---|
| A1 | `ch5.md` §5.5.3 "Answer to RQ1" | New bullet: "**Transparent baselines.** REM_ADV matched deny-all's attack success (zero for both) while completing 147 rather than 105 of the 334 benign tasks, and 1,318 rather than 989 tasks under attack (Table 5.7). Provenance authorization alone (C1) completed as many benign tasks but let four attributable attacks through. These are point estimates: no test against deny-all or C1 was part of a declared family." | RQ1 names transparent baselines; the answer did not state the comparison |
| A1 | `ch5.md` §5.11 | New sub-bullet: matches deny-all's zero attack success with more completed tasks; unlike C1, no attack through (point estimates, not tested) | As above |
| A1 | `ch6.md` §6.2 | New bullet: "It matched the trivial deny-all baseline's zero attack success while completing more tasks (147 against 105 of 334 benign tasks; descriptive, not tested)." | As above |
| A2 | `ch5.md` §5.11 RQ2 | "reduce completion" → "reduce completion in the point estimates (not statistically significant after Holm adjustment)" | Qualifier aligned with §5.6.5 and §6.2 |
| A3 | `ch5.md` §5.7 | "NEXUS let 49 of its 49 attacks through in the recurring-payment category" → "All 49 of NEXUS's successful attacks were recurring-payment hijacks (49 of the 50 that succeed without defense in that category)" | Ambiguous wording |
| A4 | `ch5.md` §5.10.4 | "it keeps more completed tasks than most" → "in point estimates, it keeps more completed tasks than most comparators (no completion difference is statistically significant after Holm adjustment)" | Over-reading of non-significant differences |
| A5 | `ch2.md` §2.7.1, §2.8.2, §2.11.1 | NEXUS: "repository states … no gain in binary detection" → "repository reports the same binary-detection F1 as its rule-only baseline on its main evaluations" (§2.11.1 adds "with a small, non-significant gain on R-Judge") | Precision against the repository text |
| A6 | `ch2.md` Table 2.3 and its lead sentence | Limitations marked *(this review)*, *(authors: …)* or *(public issue reports)*; G3 adds "Validated only on static benchmarks (authors: Narisetty *et al.*)" | Separate authors' stated limitations from the thesis's observations |
| A7 | `ch5.md` §5.1 | "92 checks" → "95 checks" | Current check script |
| A8 | `ch2.md` §2.1 | "Abstract only" → "Abstract or bibliographic record only … (background works … checked against their bibliographic records)" | Exact evidence level |

**Not changed:**
- research questions;
- abstracts;
- figures;
- references;
- appendices;
- Chapters 1, 3 and 4;
- any table value, statistic or result.

## 2. Scientific-content diff against `ee48b73`

Full machine output: `scientific_content_diff_vs_ee48b73.txt`.

| Item | Change |
|---|---|
| `ch1.md`, `ch3.md`, `ch4.md`, `appendices.md`, `references.md` | 0 lines |
| `ch2.md` | 16 changed lines (A5, A6, A8): wording of literature descriptions only |
| `ch5.md` | 10 changed lines (A1–A4, A7) |
| `ch6.md` | 1 added line (A1) |
| Abstracts, front matter, figures | Identical |
| Numbers in added lines | All already reported in the baseline. The only new token, "1,318", is Table 5.7's "1318" with a thousands separator |

## 3. Rebuilt document and checks

| Check | Result |
|---|---|
| Pages | 136 in total; **121 excluding appendices** (was 120; limit 250) |
| Chapter 5 numbers against stored outputs | 95 checks, 0 failures |
| Headline traces | 18 of 18 |
| TOC and lists | 131 entries, 0 wrong pages |
| Table tokens | 579, 0 broken |
| Citations | 52 cited, 0 uncited, 0 unmatched |
| PDF fonts | **NOT COMPLIANT** (unchanged; Liberation Serif and DejaVu Sans substitutes) |

**DOCX and PDF.**
- The DOCX was regenerated: `thesis/REM_Thesis_Submission_2026.docx`. Its formatting was verified by the checks above, and it declares the required fonts.
- The PDF is a **layout preview only**. Its fonts are not verified as compliant, so it is not presented as a final PDF.


# Part 2: Final-closure round (against `9c7c2f3`)

## 4. Reconciliation of all review edits (A1–A8, B1–B7)

**The A1–A7 discrepancy.**
- The academic-review round made **eight** edits, A1–A8. All eight are logged in `submission_edits_applied.json` and present in the sources (verified programmatically: every logged new text occurs in its file).
- The source of the "A1–A7" reading was `03_SCIENTIFIC_CLAIM_AUDIT.md` §8, which listed "A1–A5 and A7". That was the subset that corrected *claims*; A6 and A8 corrected evidence-level wording in Chapter 2, not claims.
- The audit now says so explicitly, and every count in the README and reports reads "A1–A8".

| Edit | Thesis section | Description | Purpose | Evidence applied | Changes scientific meaning? |
|---|---|---|---|---|---|
| A1 | §5.5.3; §5.11; §6.2 | Transparent-baseline comparison stated (deny-all 0 / 105 / 989 against REM_ADV 0 / 147 / 1,318; C1 four attacks); "not tested" | Complete RQ1's answer from numbers already in Table 5.7 | Present in `ch5.md` (2 places) and `ch6.md` | No: states existing results; marked descriptive |
| A2 | §5.11 (RQ2) | "reduce completion in the point estimates (not statistically significant after Holm adjustment)" | Qualifier alignment | Present in `ch5.md` | No: removes an overstatement |
| A3 | §5.7 | NEXUS recurring-payment sentence reworded (49 of 50) | Remove ambiguity | Present in `ch5.md` | No |
| A4 | §5.10.4 | "in point estimates … not significant" | Remove over-reading | Present in `ch5.md` | No: removes an overstatement |
| A5 | §2.7.1; §2.8.2; §2.11.1 | NEXUS repository statement made precise | Source accuracy | Present in `ch2.md` (3 places) | No |
| A6 | §2.12.1, Table 2.3 | Limitations marked *(authors)*, *(this review)* or *(public issue reports)* | Separate stated limits from observations | Present in `ch2.md` (4 places) | No |
| A7 | §5.1 | "92 checks" → "95 checks" | Current script count | Present in `ch5.md` | No (verification count only) |
| A8 | §2.1 | "Abstract or bibliographic record only" | Exact evidence level | Present in `ch2.md` | No |
| B1 | §4.3, "Validity rule" | Loader exclusions of P1 stated (AM-1 21; errored 5; replay disagreement 21 = 19 attacked + 2 benign). POP-R and POP-X derive from P1. No further exclusion in stage 4 | **Methodological clarification:** the old wording "P1, POP-R and POP-X have no exclusions" was true only of the stage-4 run | Present in `ch4.md`; counts traced in `08_…ANALYSIS.md` §3 | No result changes. It corrects an inaccurate description of the data |
| B2 | §5.7, new paragraph "By agent backbone" | Per-backbone security and utility summary, including the two backbones below deny-all and the task 9/10 mechanism | **New descriptive analysis from existing data** (RQ3) | Present in `ch5.md` | Adds a qualification: the utility advantage is not uniform across backbones. No pooled result changes |
| B3 | §5.7 "Answer to RQ3"; §6.2 RQ3 | Per-backbone qualification of the RQ3 answer | Same as B2 | Present in `ch5.md` and `ch6.md` | As B2 |
| B4 | Appendix C, new §C.6, Tables C.7–C.9 | Generated count tables per backbone | **New descriptive analysis from existing data** | Template edit plus generated `appendices.md`; Tables C.7–C.9 in the List of Tables | As B2 |
| B5 | Table 5.11 (2 cells); §5.6.5 table (2 rows); §5.10.4 | Family of each significance statement named; interval-versus-test discrepancy at +12.87 explained | **Methodological clarification** (Priority B) | Present in `ch5.md` (5 places) | No: no value changes |
| B6 | §4.3 | Dated data history: P1 and P2 from October 2026; P3 from 11 November; POP-R and POP-X from 27 November; protocols on 29–30 November | **Methodological clarification** (Priority C) | Present in `ch4.md` | No |
| B7 | §4.4.1; §6.6 (3) | Consequences of the replay assumption (retry, reformulate, other tool, abandon or recover), and future evaluation of post-refusal behaviour | **Methodological clarification** (Priority D) | Present in `ch4.md` and `ch6.md` | No: states an untested limitation |

**The page-98 paragraph (Priority E).**
- No edit was needed.
- After B1–B7 the pagination changed: §6.7 now begins at the top of page 99 and is complete on it, and no page in Chapters 1–6 holds a stray line.
- One edit was tried and **withdrawn**: a per-backbone clause in §5.11. It pushed two lines of §5.11 onto a page of their own. The same qualification already appears in the §5.7 RQ3 answer and in §6.2.

## 5. Scientific-content diff against `9c7c2f3`

Full output: `scientific_content_diff_vs_9c7c2f3.txt`.

| Item | Changed lines | Kind |
|---|---|---|
| `ch1.md`, `ch2.md`, `ch3.md`, `references.md` | 0 | — |
| `ch4.md` | 6 (B1, B6, B7) | Methodological clarification |
| `ch5.md` | 13 (B2, B3, B5) | B2 and B3: new descriptive analysis from existing data; B5: methodological clarification |
| `ch6.md` | 3 (B3, B7) | Descriptive analysis; methodological clarification |
| `appendices.md` | 73 (B4: §C.6, Tables C.7–C.9) | New descriptive analysis from existing data |
| Abstracts, front matter, figures, RQs | Identical | — |

**Numbers.**
- Every new number is either:
  - a per-backbone count from `validation_logs/per_backbone_analysis.json`;
  - a loader-exclusion count (`results/pilot/dataset_summary.json`; `experiments/pilot/run_main.py` `agree`);
  - a date from the git history.
- No stored result was changed. The per-backbone totals reproduce Table 5.7.

## 6. Rebuilt document and checks (final-closure round)

| Check | Result |
|---|---|
| Pages | 139 in total; **122 excluding appendices** (limit 250) |
| Chapter 5 numbers against stored outputs | 95 checks, 0 failures |
| Headline traces | 18 of 18 |
| TOC and lists | 134 entries, 0 wrong pages (Tables C.7–C.9 added) |
| Table tokens | 606 checked, 0 broken |
| Tables too wide for their columns | None |
| Citations | 52 cited, 0 uncited, 0 unmatched |
| Software tests | 886 passed, 26 skipped, 1 expected failure |
| PDF fonts | **NOT COMPLIANT** (Liberation Serif and DejaVu Sans; neither required font is installed here) |

**DOCX and PDF.**
- The DOCX was regenerated, and its layout was verified by the checks above.
- The PDF remains a layout preview only.

---

# Part 3: Final scientific integrity audit and language revision (against `74b0d88`)

**Script:** `tools/apply_final_audit_and_humanization.py`, which runs after `apply_submission_edits.py`. Every edit is logged in `final_audit_humanization_edits.json`.
**Output:** `thesis/REM_Thesis_Submission_2026_HUMANIZED.docx` (140 pages; 123 excluding appendices).
**Backup:** the `74b0d88` edition, `thesis/REM_Thesis_Submission_2026.docx`, is kept unchanged.

## 7. Edits of this round

| Group | IDs | Kind | Changes scientific meaning? | Evidence | Record |
|---|---|---|---|---|---|
| Independence of stage 4 / EVAL split | C01–C10 | Methodological clarification | **Narrows claims.** "Held-out" removed where D1 is involved; stage 4 classified as a development-informed re-evaluation. No result changes | Split manifest; DiD report 02; `run_meta.json`; git log | `12_…` §2 |
| Zero observed successes | C11–C13 | Methodological clarification (new disclosure from existing data) | **Narrows claims.** "Prevented every attack" became an observed count; the M2 count and the POP-R/POP-X copies are disclosed. No result changes | `episodes.jsonl.gz` (`verify_audit_claims.py` B1a–B1d) | `12_…` §3 |
| Per-backbone wording | C14 | Clarification | No. Exact 17/2/2 instead of "at least as many on 19" | `per_backbone_analysis.json` | `12_…` §4 |
| Post-refusal behaviour | C15–C16 | Limitation and future work | No (limitation stated more fully) | — | `12_…` §5 |
| Comparison descriptions | C17–C18 | Correction of inaccurate description | No result changes; corrects how two literature items are described | Tables 4.4, 5.8 | `12_…` §6 |
| D1 consume-once wording | C19–C20 | Correction to match the implementation | No. The rule is unchanged; its description is now exact | `did/controls.py` | `12_…` §7 |
| Interpretation wording | C21–C23 | Removal of an overstatement; traceability | No | §5.6.5 | `12_…` §9 |
| Language revision | H01–H61 (60 edits; H39 withdrawn) | Editorial | **No.** The automatic preservation check passed on all six chapters | `humanization_preservation.json` | `13_…` |

## 8. Scientific-content diff against `74b0d88`

`scientific_content_diff_vs_74b0d88.txt` (the unified diff of `thesis/src`):

| File | Lines added / removed | Classification |
|---|---|---|
| ch1.md | +8 / −40 | Editorial (H01–H07); methodological clarification (C09) |
| ch2.md | +21 / −41 | Editorial (H08–H20, H49, H56); clarification (C04, C17, C18) |
| ch3.md | +12 / −35 | Editorial (H21–H29, H57); correction to match the implementation (C19, C20) |
| ch4.md | +12 / −27 | Editorial (H30–H35, H50, H58); methodological clarification (C01–C03) |
| ch5.md | +25 / −49 | Editorial (H36–H44, H51, H52, H54, H55, H59–H61); methodological clarification (C05–C07, C10–C12, C14, C21–C23) |
| ch6.md | +9 / −16 | Editorial (H45–H48, H53); methodological clarification (C08, C13, C15, C16) |
| Abstracts, references, tables, figures, appendices, front matter | unchanged | — |

**Not changed:**
- any stored result or number in a table;
- any research question, objective or the title;
- D1 or the architecture;
- any protocol or reference.

**New analysis from existing data:** none, beyond the recount of REM_ADV's M2 and POP-R/POP-X M1 counts, which were stored but not previously reported.

## 9. Checks

See `16_FINAL_VALIDATION_REPORT.md`. All checks pass except PDF fonts (NOT COMPLIANT). All 886 tests were rerun and pass.

---

# Part 4: Final-submission round (against `9dc4047`)

**Branch:** `claude/rem-thesis-final-submission`.
**Script:** `tools/apply_final_submission_revision.py`, which runs after the Part 3 script. Every edit is logged in `final_submission_revision_edits.json`.
**Output:** `thesis/REM_Thesis_Submission_2026_FINAL.docx` (144 pages; 126 excluding appendices).
**Kept unchanged:** the `9dc4047` and `74b0d88` editions.

| Group | IDs | Kind | Changes scientific meaning? |
|---|---|---|---|
| Stage-4 characterisation; check for an untouched population | F01–F06 | Methodological clarification | **Narrows claims.** Classifies stage 4 as a development-informed re-evaluation; records that no independent population exists |
| Disputed M1/M2 episode | F07–F11, F14, F22 | Correction (including of the previous round's wording) | **Corrects the explanation.** M3 excludes the episode because the payload was never received. No result changes |
| Track B overlap with P1 | F12, F13 | Disclosure | No result changes; clarifies that Track B adds no new episodes for the tool-boundary arms |
| Absolute wording | F15, F16, F21 | Removes overstatement | Narrows claims |
| Per-backbone counts | F17, F18 | Clarification from existing data | No |
| Limitations in §6.3; future work | F19, F20 | Disclosure | No |
| Table C.10 (Appendix C.7) | F23 | New table from existing records | No new result: stored M1/M2/M3 counts shown by population, with unique-recording totals |
| Platt (2000) reference | F24 | Bibliographic correction (Crossref) | No |
| Editing pass | E101–E701 (85) | Editorial | **No**: preservation check passed on every file |
| Abstracts | `abstract_*_final.md` | Rewritten | Reflect F01–F24. Both ≤ 400 words |
| Arabic abstract logo placeholder | — | Format (guide item 11) | No |

**Diff:** `scientific_content_diff_vs_9dc4047.txt`.
