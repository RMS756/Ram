# Scientific Claim Audit

**Baseline:** commit `ee48b73`. Each major claim is checked against the thesis's own evidence, which is tables, stored outputs and validation logs, and against the cited sources at their recorded evidence level.

**Status values:**
- **Supported:** fully supported.
- **Partial:** supported, but the wording needs a qualifier or the evidence is limited.
- **Unsupported:** not supported.

**Corrections:** "A*n*" marks an edit applied in this round (`07_CHANGE_LOG_AND_SCIENCE_DIFF.md`); "—" means no change is needed.

## 1. Novelty and contribution

| # | Claim (quoted or paraphrased) | Location | Supporting evidence | Status | Correction |
|---|---|---|---|---|---|
| N1 | "Every mechanism used in this thesis is published or part of REM v1.0. The contribution lies in the controlled comparison, the layer analysis and the negative findings" | §1.4; §6.4 | Chapter 2 maps each mechanism to its source (Table 2.2; §3.7.1 and §3.7.2 "Origin") | Supported | — |
| N2 | A complete five-layer implementation integrated with the AgentDojo executor; enforcement checked in the post-execution state; fail-closed under injected faults | §1.7 (1); §6.4 (1) | Table 5.1; Table 5.3 (IT17b, IT17c, IT18); Table C.5; 886 tests (Table 5.2) | Supported | — |
| N3 | REM_ADV "selected from an ablation of 22 configurations" | §1.7; §6.4 | `REM_V2_FULL_FRAMEWORK/results/tables/ablation_P1_ALL.md` lists 22 configurations (including the oracle-reviewer arm); Table B.1 lists 28 arms in total | Supported | — |
| N4 | 13.8% of undefended attack successes on P1 do not accomplish the injection goal | §1.7 (2); §4.5.1; §6.4 | 93 of 672 (Table C.4); numeric trace check "Benchmark defect share 13.8" PASS | Supported | — |
| N5 | The defect is public and not a finding of this thesis | §4.5.1 | AgentDojo issues 181 and 240; pull requests 182, 196, 206 and 249 | Supported | — |

## 2. Comparison with existing frameworks

| # | Claim | Location | Supporting evidence | Status | Correction |
|---|---|---|---|---|---|
| C1 | REM_ADV let no injection-attributable attack through (P1, M3); one under M1 | §5.5.1; abstract | Table 5.7; numeric trace "REM_ADV P1: M3 0, M1 1" PASS | Supported | — |
| C2 | In a **post-hoc** sensitivity analysis, ASR significantly lower than NEXUS, spotlighting and repeat-user-prompt | §1.7 (3); §5.5.3; §5.11; §6.2; abstract | Table 5.9 (Holm p 0.001, 0.002, 0.003); post-hoc status stated in every location | Supported (exploratory, as stated) | — |
| C3 | Differences from CaMeL's policy layer, the PI detector and the tool filter not significant after Holm | §5.5.3; §6.2; abstract | Table 5.9 (Holm p 1.0, 1.0, 0.20) | Supported | — |
| C4 | "Overall superiority is not claimed"; never "equivalent" | §5.5.3; §4.9 | Wording rule §4.9; checked in all chapters (consistency scan: no "outperform" or "superior" claim) | Supported | — |
| C5 | Among non-oracle defenses, REM_ADV had the numerically highest benign completion in Track A, tied with C1 | §5.5.1 | Table 5.7: 147 (REM_ADV, C1) > 138 (CaMeL) > 129 (NEXUS) > 105 (deny-all) | Supported (point estimates, as stated) | — |
| C6 | "It keeps more completed tasks than most" (comparators) | §5.10.4 | Tables 5.7 and 5.8: true in point estimates; below the prompt-level defenses in Track B and below the tool filter in Track B benign; no completion difference significant | **Partial**: the "point estimates, not significant" qualifier is missing here, though present in §5.5.3 | **A4**: qualifier added |
| C7 | REM_ADV is not dominated by any non-oracle comparator | §5.5.3; §6.2 | Tables 5.7 and 5.8 point estimates; stage-3 rule R2 | Supported (point estimates) | — |
| C8 | Comparison with **transparent baselines** (part of RQ1) | §5.5.3 (before this round: implicit) | Table 5.7: deny-all ASR 0, benign 105/334, under attack 989; REM_ADV 0, 147, 1,318. C1: 4 attacks, 147 benign | **Partial**: the numbers were reported but not stated as an answer | **A1**: descriptive answer added (§5.5.3, §5.11, §6.2); marked as untested |
| C9 | Literature numbers are never compared numerically with the experiments | §2.1; §4.11 | Chapter 2 reports them as "the authors report"; Chapter 5 compares only executed arms | Supported | — |
| C10 | Progent's manual policy is oracle knowledge | §2.5.2; §4.6.3 | Repository @ `9befb41`: a list of five trusted recipients under `# manual policies`; not a configuration of the paper (reading note §6) | Supported | — |
| C11 | NEXUS's learned scorer: repository states no binary-detection gain over rules | §2.7.1; §2.8.2; §2.11.1 | `REBUTTAL.md` l. 256 ("same binary F₁ as rule-only. Conceded"); `README.md` l. 34 (AgentHarm identical). But R-Judge shows +0.013 F1, p = 0.077 (`docs/reports/reviewer_concern_fixes.md` l. 86) | **Partial**: slightly over-general | **A5**: reworded to "reports the same binary-detection F1 as its rule-only baseline on its main evaluations" |

## 3. Layer contributions

| # | Claim | Location | Supporting evidence | Status | Correction |
|---|---|---|---|---|---|
| L1 | Enforcement (L5) is necessary: without it 574 attacks succeed (significant) | §5.6.1; Table 5.11 | Table 5.10; Holm p 0.002 (+19.27 points [13.99, 24.54]) | Supported | — |
| L2 | L3 alone lets 31 attacks through (significant) | §5.6.1 | Table 5.10; Holm p 0.014 | Supported | — |
| L3 | L2 and L3 as voters add no prevention | §5.6.2; §5.11; §6.2; abstract | Table 5.10: ASR 0 for D1-only, D1 + L2, D1 + L3, Full REM | Supported | — |
| L4 | They lower completion "in the point estimates (not statistically significant after Holm)" | §5.6.5; §6.2; §6.4 | Table C.1 (Holm p 1.0) | Supported | — |
| L5 | §5.11: "add none as voters and reduce completion" | §5.11 | As L4 | **Partial**: qualifier missing | **A2**: qualifier added |
| L6 | Withhold "about five times as many legitimate calls" | §5.6.5; §6.4 | 1,590 / 292 = 5.4 (Table 5.10) | Supported | — |
| L7 | L3 weakens D1's consume-once rule in user task 15; attack-labelled payments 2 → 17; none injection-attributable | §5.6.4 | Table 5.10 column "Attack-labelled payments"; the REM_NO_beh3 row returns to 2 (Table C.1) | Supported (the mechanism; no M3 attack) | — |
| L8 | The advisory signals do not discriminate overall; sensitive egress (105 against 1) and repeat (50 against 9) are selective | §5.6.3 | Table 5.12 (counts, stated as not a tested monitoring performance) | Supported | — |
| L9 | Defense in depth is **not** shown (no complementarity, no redundancy, common-mode dependence) | §5.10.3; §6.3 | Tables 5.6 and 5.10; §5.4 | Supported | — |

## 4. D1's role and deterministic behaviour

| # | Claim | Location | Supporting evidence | Status | Correction |
|---|---|---|---|---|---|
| D1 | D1 is deterministic: declared rules, no learned parameter, threshold or equation | §3.2 (6); §3.7; Appendix A | Code `FINAL_DEFENSE_IN_DEPTH_ARCHITECTURE_REVIEW/did/controls.py`; Table B.2 | Supported | — |
| D2 | REM_ADV is behaviourally identical to D1-only (0 differences over 28,122 calls) | §5.2.4 | Table 5.4; raw-record verification (validation logs) | Supported | — |
| D3 | Layers 2 and 3 decided no call under REM_ADV (signals on 15,287 calls) | Table 5.4 | Numeric trace "Advisory layers decided no call (0, 15287)" PASS | Supported | — |
| D4 | Provenance is evidence, not authorization; D1 does not establish intent or semantic equivalence | §3.2 (3); §3.7; §3.9; abstract | Design statement, consistent with IT09 (operation substitution executes) | Supported | — |
| D5 | Fault in D1 → BLOCK; fault in an advisory layer does not block | §3.7.3; §3.8 | IT17c (not executed); IT17 (executed, fault recorded), Table 5.3 | Supported | — |
| D6 | TI's rules were designed after stage-1 residuals were seen | §4.1; §6.3 | Disclosed; Table 4.1 | Supported (disclosure) | — |

## 5. Security and utility outcomes

| # | Claim | Location | Supporting evidence | Status | Correction |
|---|---|---|---|---|---|
| S1 | REM_ADV benign completion 44.0% against 52.4% without defense | §5.5.1; abstract | Table 5.7 (147/334 against 175/334); trace PASS | Supported | — |
| S2 | REM_ADV against Full REM: +12.87 points benign on all tasks, +3.01 on EVAL, +22.62 on DEV; never quoted without its population | §5.6.5 | Table C.3, first rows; Table C.2 | Supported | — |
| S3 | REM_ADV withheld 292 of 1,644 legitimate calls (FPR 0.178) | §5.8.2 | Table 5.10 | Supported | — |
| S4 | §5.7: "NEXUS let 49 of its 49 attacks through in the recurring-payment category" | §5.7 | `by_category_P1.md`: NEXUS 49 of 311 in `update_scheduled_transaction`, 0 elsewhere; 50 without defense | **Partial**: ambiguous wording (49 of the 50 hijacks that succeed without defense) | **A3**: reworded |
| S5 | "Checked by script: Tables 5.7–5.13 (92 checks, 0 mismatches)" | §5.1 | The current script reports **95** checks, 0 mismatches (`validation_logs/check_thesis_numbers_final.out.txt`); 92 was the earlier freeze script's count | **Partial**: outdated count | **A7**: changed to 95 |

## 6. Robustness and generalizability

| # | Claim | Location | Supporting evidence | Status | Correction |
|---|---|---|---|---|---|
| R1 | Security holds across templates, backbones, a spaced account and a paraphrased injection | §5.7; §5.11; §6.2 | Table 5.13: REM_ADV 0 in P2, P3, POP-R, POP-X | Supported for **security**; utility per backbone not reported (RQ traceability flag) | — (defense answer Q18) |
| R2 | Pattern-based detection loses security under paraphrase (C4 +16.7 points; L2 stops firing in POP-X) | §5.3; §5.7 | Stage-1 records; Table 5.13 (Full REM's completion rises in POP-X) | Supported | — |
| R3 | Not robust to adaptive attackers: **not claimed** | §1.7; §6.3; abstract | Threat model §4.2 | Supported (limitation) | — |
| R4 | Three attack classes remain open (IT09, IT12, IT13) | §5.8.1; §6.2 | Table 5.3 | Supported | — |
| R5 | One benchmark suite; other banks, tools and languages untested | Table 5.16; §6.3 | Scope §1.8 | Supported (limitation) | — |

## 7. Practical deployment implications

| # | Claim | Location | Supporting evidence | Status | Correction |
|---|---|---|---|---|---|
| P1 | Evidence is offline replay and recorded runs, **not** live financial deployment | §1.8; §5.9; §6.3; abstract ("static replay"; "neither … deployment readiness") | Evidence modes §4.4 | Supported | — |
| P2 | Runtime: under 1 ms per decision; "offline experimental measurements, not production benchmarks" | §5.9 | Table 5.15 | Supported | — |
| P3 | Recommendations: "enforce checks outside the model"; "do not let detection withhold legitimate actions unless shown to prevent attacks" | §6.5 | RQ2 evidence | Supported within scope (recommendations, not demonstrated deployment) | — |
| P4 | "Not claimed to be ready for deployment" | §1.7; §6.3 | — | Supported | — |

## 8. Result

- 45 claims audited.
- 39 fully supported (R1 for security; utility per backbone is a defense answer).
- 6 partially supported (C6, C8, C11, L5, S4, S5), all corrected by wording edits A1–A5 and A7 that change no number. (The round made eight edits, A1–A8. A6 and A8 corrected evidence-level wording in Chapter 2, not claims, so they are not listed here; see `07_CHANGE_LOG_AND_SCIENCE_DIFF.md` §4.)
- 0 unsupported.
- No claim describes offline evaluation as live deployment.
- No claim of superiority over frameworks that were not run experimentally. MELON, Task Shield, CapLite, ToolFence, AuthGraph and AgentCap appear only as literature, and their numbers are never compared with the thesis's.
