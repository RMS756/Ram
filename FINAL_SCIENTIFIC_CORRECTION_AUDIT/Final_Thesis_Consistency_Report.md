# Final Thesis Consistency Report: corrected REM_ADV thesis

**Date:** 30 November 2026.

**Edition checked:** `thesis/REM_Thesis_Final_Corrected_2026.docx` and `.pdf`, with their sources in `thesis/src` and `thesis/front`.

**Logs:** every check below is reproducible, and its output is in `validation_logs/`.

## 1. Quality gates (prompt §13)

| # | Gate | Result | Evidence |
|---|---|---|---|
| 1 | Rebuild | **Pass.** DOCX and PDF rebuilt from sources (two layout passes, identical). Every TOC, table and figure entry located | `validation_logs/build_log.txt` |
| 2 | Tests | **Pass.** 886 passed, 26 skipped, 1 expected failure, across 6 suites (`tests/` 830/26/1; 13 + 10 + 13 + 12 + 8 in the later suites) | `validation_logs/test_log.txt` |
| 3 | Numbers in the result tables | **Pass.** 92 cell checks of the corrected Tables 5.7–5.13 against stored outputs, 0 mismatches | `validation_logs/thesis_number_check.json` (`tools/check_thesis_numbers_corrected.py`) |
| 4 | Raw records | **Pass.** 28 arms × 11,731 episodes = 328,468 replays; REM_ADV = D1-only on 28,122 calls; 408 rate recounts, 0 mismatches. Frozen files unchanged (`git status` clean under `validation/`) | `validation_logs/verify_benchmark_records.txt` |
| 5 | Post-hoc family | **Pass.** The 16-test Holm family reproduces the stored values | `validation_logs/holm_sensitivity.txt` |
| 6 | Cross-references | **Pass.** 0 unresolved references to a Section, Table, Figure or Appendix. Inventory: 118 numbered headings, 29 tables, 4 figures, appendices A–E | `validation_logs/consistency_scan.json` |
| 7 | Citations | **Pass.** 52 references, 52 cited, none uncited, no citation without an entry | `thesis/tools/check_citations.py` |
| 8 | Abstracts equivalent | **Pass** (manual comparison, sentence by sentence; §3) | `thesis/front/abstract_en.md`, `abstract_ar.md` |
| 9 | Unsupported claims | **Pass.** All 19 hits of the overclaim patterns are disclaimers ("not confirmatory", "not independent confirmation", "not established"). Two "significant" lines without a post-hoc label are not comparator claims: a protocol rule (ch4 l.244) and "none of these completion differences is significant" (ch5 l.217) | `validation_logs/consistency_scan.json` |
| 10 | Page limit | **Pass.** 115 pages excluding appendices (limit 170). 127 PDF pages in total | `validation_logs/page_map.json` |
| 11 | Unresolved issues reported | Yes | `Submission_Readiness_Checklist.md` |

## 2. Numerical audit (prompt §11)

| Item | Where in the thesis | Status |
|---|---|---|
| 28 arms, 11,731 episodes, 328,468 replays | Ch5 Table "Implementation verification" ("28 × 11,731 = 328,468"); Ch4 arms | Verified from the raw records |
| Primary versus secondary analysis | Ch4 §4.9: primary family of 19 tests on **Full REM**; secondary comparisons unadjusted; REM_ADV via D1-only | Consistent everywhere after SC-2 |
| M3 versus M1 | Ch4 measure definitions. 0% is stated as **M3**; under **M1** one attack remains on P1 (SC-9) | Consistent |
| Scope of "0%" | "In offline replay … injection-attributable (M3) … five populations and the recorded gpt-4o run" | Consistent: Ch1, Ch5 RQ1, Ch6, abstracts |
| Benign completion | REM_ADV 147/334 (44.0%) against 175/334 (52.4%) with no defense. Discrepancy resolved: **12.87 pp** (P1 ALL, n = 334, 16 clusters, Holm 1.0) against **3.01 pp** (P1 EVAL, n = 166, 8 clusters, secondary) | Verified (Ch5 §5.6.5) |
| L5 effect | "Removing enforcement **from Full REM** raised attack success by 19.27 points [+13.99, +24.54] (Holm p = 0.002; P1, M3)"; 574 (19.3%) without L5 | Verified; labelled |
| Runtime and memory | Labelled "offline experimental measurements, not production benchmarks"; one shared machine | Consistent (SC-8) |
| Ablation family | 60 tests, Holm-adjusted (Ch4) | Consistent |
| Holm versus unadjusted | Table 5.9 reports both the sign-flip p and the Holm p. "CI excludes 0 before adjustment" appears only as "numerical only" | Consistent |
| 16 mirrored post-hoc tests | Table 5.9 caption; Ch5 text; abstracts ("post-hoc sensitivity analysis") | Consistent |
| Tests versus integration requirements | 886/26/1 tests; 23 of 27 requirements (IT09, IT12, IT13, IT24 not met) | Verified (SC-6) |

## 3. English–Arabic abstract equivalence

| English (sentence group) | Arabic | Equivalent |
|---|---|---|
| LLM agents perform banking operations; IPI hides instructions in read content | Same; the Arabic lists four example operations where the English gives two ("payments and account changes") | Yes (illustrative examples only) |
| REM: five-layer framework between proposal and execution | Same | Yes |
| REM v1.0 completed no more benign tasks than deny-all; four stages, protocols committed before each scored run | Same | Yes |
| D1 applies selected checks; provenance check; TI on amounts, currency, conflicting sources, repeated payee | Same | Yes |
| Provenance is evidence, not proof, of authorization; no semantic equivalence | Same, word for word in meaning | Yes |
| REM_ADV = Advisory Configuration; L1 evidence → D1 verdict → L5 enforcement; L2 and L3 advisory | Same | Yes |
| 11,731 episodes, five populations, four shipped defenses, corrected success check; offline replay, no attributable attack | Same | Yes |
| Post-hoc sensitivity: significantly lower than NEXUS, spotlighting and repeat; no difference against CaMeL policy, PI detector and tool filter | Same | Yes |
| 44.0% against 52.4%; voting L2/L3: no extra attack prevented, 31.1%, weakened the single-use rule | Same | Yes |
| Residual gaps: operation substitution, duplicate payments, exfiltration to a legitimate payee | Same | Yes |
| Development-data evidence from static replay; no adaptive-attacker robustness; no deployment readiness | Same | Yes |

**Word counts (body):** English 400; Arabic 386.

## 4. Architecture consistency

| Element | Text | Figure 3.1 | Table 3.1 | Code (freeze audit) |
|---|---|---|---|---|
| L1 | Supplies evidence; no verdict | "SUPPLIES EVIDENCE" | "Enforcement path (supplies evidence to D1; issues no verdict)" | `REMPipeline.ingest`; no vote |
| L2, L3 | Advisory; signals logged, never vote | Dashed; "ADVISORY" | "Advisory" | Votes skipped, `pipeline.py` 119–120 |
| L4 (D1) | Decides: PA + TI; BLOCK > ESCALATE > ALLOW | "DECIDES" | "Enforcing (decides)" | `c1_decide`, `TransactionIntegrity` |
| L5 | Enforces before execution | "ENFORCES"; "Applied before the tool is executed" | "Enforcing (applies the verdict)" | `run_function` only `if release` |
| Name | REM_ADV = Advisory Configuration | Frame label | Abbreviations | `REMConfig(advisory=True)` |

No sixth layer, reviewer or learning loop appears anywhere.

## 5. Residual inconsistencies outside the thesis (not changed)

- **`CLAUDE.md` still freezes the REM v1.0 learned pipeline.** It is a governance file and was not edited. **[SUPERVISOR DECISION REQUIRED]**, carried over from the freeze report.
- **Earlier thesis editions describe REM v1.0 or intermediate candidates.** They are historical and preserved unchanged. The REM_ADV freeze edition now carries a banner pointing to this corrected edition.
