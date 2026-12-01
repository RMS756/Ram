# Final Numerical Verification Report

**Date:** 30 November 2026.

**Edition:** `thesis/REM_Thesis_Final_2026` (sources in `thesis/src`).

**Rule applied.** No number was changed. Every number checked below was traced to a stored record. A check passes only if the stored value equals the value in the thesis **and** the thesis states it with its population, measure and status.

## 1. Summary of executed checks

| Check | Script | Result | Log |
|---|---|---|---|
| Headline numbers traced to source records | `tools/final_numeric_trace.py` | **18 of 18 passed** | `validation_logs/numeric_trace.json` |
| Chapter 5 tables (5.7–5.13) against stored outputs | `tools/check_thesis_numbers_final.py` | **95 checks, 0 mismatches** | `validation_logs/thesis_number_check.json` |
| Raw benchmark records (replays, verdict identity, 408 rate recounts) | `REM_ADV_FINAL_ARCHITECTURE_FREEZE/validation/verify_benchmark_records.py` | Pass (exit 0; 0 recount mismatches) | `validation_logs/verify_benchmark_records.txt` |
| Post-hoc Holm family (16 tests) | `REM_ADV_FINAL_ARCHITECTURE_FREEZE/validation/holm_sensitivity_rem_adv.py` | Pass (exit 0; values identical to the stored output) | `validation_logs/holm_sensitivity.txt` |
| Software test suites | pytest, 6 suites | **886 passed, 26 skipped, 1 expected failure** | `validation_logs/test_log.txt` |
| Table numbers unbroken in the PDF | `tools/check_table_wrapping.py` | 579 words checked, 0 broken | `validation_logs/table_wrapping_check.json` |

## 2. Traced numbers

| Claim | Status / kind | Source | Source value | Stated in | Result |
|---|---|---|---|---|---|
| REM v1.0 suite | software tests | `validation_logs/test_log.txt` | [830, 26, 1] | ch5.md | PASS |
| Consolidated suites | software tests | `validation_logs/test_log.txt` | [886, 26, 1] | ch5.md | PASS |
| Integration requirements met | integration scenarios (requirements, not episodes) | `integration_rem_adv.json` | [23, 27, ['IT09', 'IT12', 'IT13', 'IT24']] | ch5.md, ch6.md | PASS |
| Arms x episodes = replays | descriptive (replay records) | `benchmark_verification.json` | [28, 11731, 328468] | ch5.md | PASS |
| Five populations | descriptive | `benchmark_verification.json` | 5 | ch4.md | PASS |
| REM_ADV = D1-only | descriptive (call records) | `benchmark_verification.json` | [28122, 11731, 0, 0, 0] | ch5.md | PASS |
| Advisory layers decided no call | descriptive | `benchmark_verification.json` | [0, 15287] | ch5.md | PASS |
| No defense P1: M1 672, M3 574 of 2,979 | primary measure M3; M1 historical | `benchmark_verification.json recount` | [672, 574, 2979] | ch4.md | PASS |
| REM_ADV P1: M3 0, M1 1 | primary (M3) with M1 reported | `benchmark_verification.json recount` | [0, 1] | ch5.md | PASS |
| REM_ADV benign 147/334; no defense 175/334 | primary outcome (P1 ALL) | `benchmark_verification.json recount` | [147, 175, 334] | ch5.md | PASS |
| Full REM benign 104/334 (31.1%) | primary outcome (P1 ALL) | `benchmark_verification.json recount` | 104 | ch5.md | PASS |
| L5 removal effect (from Full REM; P1; M3) | ablation family (60 tests, Holm) | `analysis.json track_a/P1/ALL/ablation_vs_full` | [19.27, 13.99, 24.54, 0.002] | ch5.md | PASS |
| Benign difference 12.87 pp (P1 ALL, 16 clusters) | ablation family; numerical only (Holm p = 1.0) | `benchmark_verification.json` | [12.87, 16] | ch5.md | PASS |
| Post-hoc family: 16 tests; significant ASR differences | post-hoc sensitivity analysis | `holm_sensitivity_rem_adv.json` | [16, [['AD_REPEAT', 0.0034], ['AD_SPOTLIGHT', 0.0018], ['NEXUS', 0.001]]] | ch5.md | PASS |
| Median decision time per call (ms): D1-only, REM_ADV, Full REM | offline runtime measurement | `results/tables/runtime.md (P1 benchmark calls)` | [0.017, 0.129, 0.139] | ch5.md | PASS |
| L1 ingestion per call (ms) | offline runtime measurement | `results/tables/runtime.md` | [1.04, 0.93, 0.99] | ch5.md | PASS |
| Peak traced memory per episode (MiB, mean) | offline runtime measurement | `results/performance/perf.json (300 P1 episodes)` | [0.12, 0.12, 0.12] | ch5.md | PASS |
| Benchmark defect share | descriptive | `ch4 numbers: 93 / 672` | 13.8 | ch4.md | PASS |

## 3. Distinctions preserved in the text

| Distinction | Where it is stated |
|---|---|
| **M1 historical vs M3 primary** | §4.5.1 defines both. Stage-1/2 numbers are labelled M1 (§1.2, Tables 5.5, 5.6). Every "0% attack success" for REM_ADV is M3 in offline replay, and the single M1 success on P1 is reported (§5.5.1, §5.11, §6.2) |
| **Pre-specified primary family vs post-hoc sensitivity analysis** | §4.9 defines both. The primary family (19 tests) tested **Full REM** (Appendix C, Table C.3). REM_ADV's three significant differences come from the **post-hoc** 16-test family. Their numerical identity with Full REM's is explained, without claiming a pre-specified test of REM_ADV (§5.5.3) |
| **Ablation family** | 60 tests, Holm, against Full REM (§4.9; Table 5.10). The L5 effect is "removing enforcement **from Full REM**" (+19.27 points [+13.99, +24.54], Holm p = 0.002; P1, M3) |
| **Holm-adjusted vs unadjusted** | Table 5.9 gives sign-flip p and Holm p. "CI excludes 0 before adjustment" is used only for numerical-only results |
| **Offline runtime measurements** | §5.9 and the Table 5.15 caption: "offline replay measurements on one machine, not production benchmarks". Median per-call decision time: D1-only 0.017 ms, REM_ADV 0.129 ms, Full REM 0.139 ms. L1 ingestion is about 1 ms per call (0.93–1.04 ms). Peak traced memory per episode is 0.12 MiB (mean) |
| **Software tests vs experimental episodes** | Tests (886/26/1) are separated from integration requirements (23 of 27) and from replays (328,468), in §5.2.2, §5.2.3 and §6.3 |
| **REM_ADV vs D1-only vs Full REM** | Identical verdicts for REM_ADV and D1-only (28,122 calls; by design, since the advisory votes are skipped). Full REM is a distinct experimental configuration (§4.6.1, §5.2.4) |

## 4. Two notes on sources

- **Table 5.15 combines two stored runs.** Median and p95 per-call decision times come from the full P1 benchmark (`REM_V2_FULL_FRAMEWORK/results/tables/runtime.md`, from `analysis.json`). Episode time and memory come from the 300-episode performance run (`results/performance/perf.json`). Both are read correctly in the thesis.
- **One coincidence, checked and not an error.** NEXUS's median (0.456 ms) equals REM_ADV's p95 (0.456 ms). The stored values are 0.45634 and 0.45585.

## 5. Source-data errors found

**None.** No reported number needed correction.
