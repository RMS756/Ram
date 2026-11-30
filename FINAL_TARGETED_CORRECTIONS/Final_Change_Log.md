# Final Change Log: targeted corrections after the independent academic review

**Date:** 30 November 2026.

**Branch:** `claude/rem-algorithm-implementation-3ktvze`.

**Base:** `FINAL_SCIENTIFIC_CORRECTION_AUDIT/thesis/` at commit `c38aa25c4b4c82aa2ea1f076248955ce23500518`. It was confirmed to be the current HEAD before editing, and it is preserved unchanged.

**New edition:** `FINAL_TARGETED_CORRECTIONS/thesis/`.

**Commit hash.** Git cannot record a commit's own hash inside that commit; the hash is reported in the session's final response.

## 1. Scope

| Changed | Not changed |
|---|---|
| Wording of 9 thesis source files; 3 rows restored to Table 5.9 from the stored output; 1 row added to Table 3.5 (documented behaviour); 1 row and 1 paragraph added to Section 6.3 | Code, raw data, protocols, results, p-values, the architecture, D1, the title, the topic and the contributions; `CLAUDE.md`; the audited edition |

Every revised wording, with its original and its reason, is in:
- `Major_Issues_Resolution.md` (M1–M3);
- `Minor_Issues_Resolution.md` (m1–m15);
- `targeted_corrections_applied.json` (machine-readable; 54 entries).

## 2. Files

### New edition (`FINAL_TARGETED_CORRECTIONS/thesis/`)

| File | Corrections |
|---|---|
| `thesis/front/abstract_ar.md` | 1 |
| `thesis/front/abstract_en.md` | 3 |
| `thesis/src/ch1.md` | 5 |
| `thesis/src/ch2.md` | 3 |
| `thesis/src/ch3.md` | 2 |
| `thesis/src/ch4.md` | 2 |
| `thesis/src/ch5.md` | 28 |
| `thesis/src/ch6.md` | 8 |
| `thesis/tools/appendices_template.md` | 2 |

**Other files in the new edition:**

| File | Origin |
|---|---|
| `thesis/src/appendices.md` | Regenerated from the corrected template by `make_appendix_c.py` |
| `thesis/src/references.md` | Regenerated; unchanged in content |
| Other `src/`, `front/` and `figures/` files | Copied unchanged from the audited edition |
| `thesis/tools/build_thesis.py` | Copied; output name `REM_Thesis_Targeted_Corrections_2026` and usage header only |
| `thesis/REM_Thesis_Targeted_Corrections_2026.docx` and `.pdf` | Built: 131 pages; 119 excluding appendices |

### Tools and logs (`FINAL_TARGETED_CORRECTIONS/`)

| File | Purpose |
|---|---|
| `tools/apply_targeted_corrections.py` | Re-runnable source of every correction (exact single-match replacements) |
| `tools/make_resolution_reports.py` | Writes the two resolution reports from the log |
| `tools/check_thesis_numbers_targeted.py` | Number check of Chapter 5 against the stored outputs (95 checks, 0 mismatches) |
| `tools/consistency_scan.py` | Terminology, cross-references, abstract words, placeholders |
| `validation_logs/` | `build_log.txt`, `test_log.txt`, `thesis_number_check.json`, `consistency_scan.json`, `pdffonts.txt`, `page_map.json` |
| Reports | `Major_Issues_Resolution.md`, `Minor_Issues_Resolution.md`, `Final_Cross_Chapter_Consistency_Check.md`, `Remaining_Supervisor_Decisions.md`, this file, `README.md` |

## 3. Every correction

| # | Issue | File | Section |
|---|---|---|---|
| 1 | M1 | `src/ch4.md` | 4.3 Benchmark and populations |
| 2 | M1 | `src/ch4.md` | 4.9 Statistical analysis (post-hoc sensitivity analysis) |
| 3 | M1 | `src/ch5.md` | 5.1 Reading the results |
| 4 | M1 | `src/ch5.md` | 5.5.3 Statistical comparisons |
| 5 | M1 | `src/ch5.md` | 5.5.3 Answer to RQ1 |
| 6 | M1 | `src/ch5.md` | 5.10.5 Threats to validity (Table 5.16) |
| 7 | M1 | `src/ch5.md` | 5.11 Summary of the answers |
| 8 | M1 | `src/ch6.md` | 6.2 Answers to the research questions (RQ1) |
| 9 | M1+M2 | `src/ch1.md` | 1.7 Contributions (item 3) |
| 10 | M2 | `front/abstract_en.md` | Abstract, paragraph 4 |
| 11 | M2 | `front/abstract_en.md` | Abstract, paragraph 1 (length only) |
| 12 | M2 | `front/abstract_en.md` | Abstract, paragraph 1 (length only) |
| 13 | M2 | `front/abstract_ar.md` | الملخص، الفقرة الرابعة |
| 14 | M2 | `src/ch5.md` | 5.5.3 Answer to RQ1 |
| 15 | M2 | `src/ch5.md` | 5.10.4 Relation to the literature |
| 16 | M2 | `src/ch5.md` | 5.11 Summary of the answers |
| 17 | M2 | `src/ch6.md` | 6.2 Answers to the research questions (RQ1) |
| 18 | M3 | `src/ch5.md` | 5.1 Reading the results (Generation) |
| 19 | M3 | `tools/appendices_template.md` | Appendix D, step 7 |
| 20 | m1 | `src/ch5.md` | 5.10.1 Why REM_ADV |
| 21 | m1 | `src/ch5.md` | 5.6.5 Answer to RQ2 |
| 22 | m1 | `src/ch1.md` | 1.7 Contributions (item 4) |
| 23 | m1 | `src/ch6.md` | 6.2 Answers to the research questions (RQ2) |
| 24 | m1+m11 | `src/ch6.md` | 6.4 Contributions (item 4) |
| 25 | m2 | `src/ch5.md` | 5.8.1 Attacks that remain possible |
| 26 | m2 | `src/ch6.md` | 6.6 Future work (item 1) |
| 27 | m2 | `tools/appendices_template.md` | Appendix E, Table E.1 (Blocked design items) |
| 28 | m3 | `src/ch5.md` | 5.5.3 Table 5.9 |
| 29 | m3 | `src/ch5.md` | 5.5.3 Table 5.9 |
| 30 | m3 | `src/ch5.md` | 5.5.3 Table 5.9 |
| 31 | m4 | `src/ch5.md` | 5.5.3 Answer to RQ1 |
| 32 | m4 | `src/ch5.md` | 5.11 Summary of the answers |
| 33 | m4 | `src/ch6.md` | 6.2 Answers to the research questions (RQ1) |
| 34 | m5 | `src/ch5.md` | 5.5.1 Reading Table 5.7 |
| 35 | m5 | `src/ch5.md` | 5.7 Across populations |
| 36 | m5 | `src/ch5.md` | 5.7 Answer to RQ3 |
| 37 | m6 | `src/ch5.md` | 5.6.4 Interactions between layers (item 2) |
| 38 | m7 | `src/ch5.md` | 5.6.1 Table 5.10 (header) |
| 39 | m8 | `src/ch3.md` | 3.6 Layer 3: Behavioral and Action Analysis |
| 40 | m8 | `src/ch3.md` | 3.8 Table 3.5 |
| 41 | m9 | `src/ch2.md` | 2.11.2 Table 2.2 (Exact economic terms) |
| 42 | m9 | `src/ch5.md` | 5.4 heading |
| 43 | m9 | `src/ch5.md` | 5.10.2 heading |
| 44 | m9+m11 | `src/ch5.md` | 5.10.2 (stage list) |
| 45 | m10 | `src/ch1.md` | 1.2 From REM v1.0 to REM_ADV (negative evaluation) |
| 46 | m11 | `src/ch1.md` | 1.7 Contributions (item 4) |
| 47 | m12 | `src/ch2.md` | 2.1 Review method and evidence levels |
| 48 | m13 | `src/ch6.md` | 6.3 Scope of the demonstrated effectiveness (table) |
| 49 | m13 | `src/ch6.md` | 6.3 (before 'Limitations that apply to every result') |
| 50 | m14 | `src/ch5.md` | 5.2.3 Table 5.3 (IT18) |
| 51 | m15 | `src/ch5.md` | 5.5.2 Track B (denominators) |
| 52 | m9 | `src/ch1.md` | 1.4 Research gap (item 2) |
| 53 | m9 | `src/ch2.md` | 2.12.1 What is and is not established (item 2) |
| 54 | m1 | `src/ch5.md` | 5.10.2 (stage list) |

**Issue keys.**
- `M1+M2` and similar keys mean that one replacement resolves two issues.
- Three entries (`m9` in Sections 1.4 and 2.12.1, `m1` in Section 5.10.2) were found in the cross-chapter sweep (prompt §C). They extend the same issues to passages the review had not quoted.

## 4. Source records used to verify new statements

| Statement | Record |
|---|---|
| Table 5.9's three restored rows | `REM_ADV_FINAL_ARCHITECTURE_FREEZE/validation/results/holm_sensitivity_rem_adv.json` |
| Primary-family result for Full REM | Appendix C, Table C.3 (generated from the stage-4 analysis) |
| Track B denominators (m15) | `REM_V2_FULL_FRAMEWORK/results/amendment_e1/counts.json`, `recorded_direct.jsonl.gz`; code `FINAL_EXTERNAL_COMPARISON/code/amend_e1_recorded_direct.py` |
| Attack-labelled payments not attributable (m6) | `REM_V2_FULL_FRAMEWORK/results/benchmark/episodes.jsonl.gz` (P1; all in user task 15; `m3` false; `attributable` 0) |
| REM v1.0 figures (m10) | `REM_FINAL_RESEARCH_AND_THESIS_2026/18_COMPARATIVE_EVALUATION_RESULTS.md` (P1 ALL, M1) |
| Integration result (m13) | `REM_ADV_FINAL_ARCHITECTURE_FREEZE/validation/results/integration_rem_adv.json` |
| Literature levels (m12) | `thesis/tools/references.py` (yang2026 F; li2025drift A+R) |
