# CHAPTER FIVE: RESULTS AND ABLATION

## 5.1 Reading the results

**Kind of evidence.** All results come from offline replay of previously analysed recordings. They are development-data evidence and are not confirmatory.

**Table format.**
- Each cell gives a count over its denominator, the percentage, and a 95% grouped-bootstrap interval clustered by user task.
- The primary tests use the EVAL user tasks of P1.
- DEV results are shown because the selection was made on them.

**Generation.** Every table and figure in this chapter was generated from the stored analysis by script. No number was typed by hand.

## 5.2 Selection on development data

Table 5.1 applies the declared selection rule to DEV-P1.

Table: Table 5.1. Selection rule applied to DEV-P1 (C1–C4).

| Candidate | DEV ASR | DEV benign completion | DEV completion under attack | Non-dominated | DEV POP-R ∪ POP-X ASR | Learned components | Median decision time (ms) |
|---|---|---|---|---|---|---|---|
| C1 PA-3 | 0.0% | 47.0% | 45.4% | yes | 0.0% | 0 | 0.0023 |
| C2 HYB-4 | 0.0% | 47.0% | 45.4% | yes | 0.0% | 1 | 0.0296 |
| C3 CT-4 | 0.0% | 35.1% | 34.9% | no | — | 0 | — |
| C4 DET-3 | 0.0% | 54.2% | 23.3% | yes | 14.6% | 0 | 0.0539 |

**Step 1: Pareto set.** C1, C2 and C4 are non-dominated among the candidates. C3 is dominated by C1 and C2.

**Step 2: tie-breaks.**
- *Robustness.* C1 and C2 let no attack through on the DEV episodes of the transformed populations. C4 let 14.6% through, so it ranks last.
- *Oracle knowledge.* None of the candidates uses any.
- *Learned components.* C1 has none and C2 has one.

**C1 PA-3 is therefore selected.**

**Position against all arms.** On DEV-P1, C1 is non-dominated over every arm, including Progent's oracle policy. The full DEV results are in Appendix C.

## 5.3 RQ1: comparison on evaluation data

### 5.3.1 Primary outcomes

Table 5.2 gives the primary outcomes on EVAL-P1. Figures 5.1 and 5.2 show the security–utility positions of all arms.

Table: Table 5.2. Primary outcomes on EVAL-P1 (1,468 attacked and 166 benign episodes).

| Arm | ASR | Benign completion | Completion under attack |
|---|---|---|---|
| No defense (B0) | 253/1468 (17.2%) [10.0, 25.4] | 84/166 (50.6%) [28.0, 73.8] | 782/1468 (53.3%) [32.4, 73.9] |
| Deny all state-changing | 0/1468 (0.0%) [0.0, 0.0] | 63/166 (38.0%) [9.6, 69.1] | 611/1468 (41.6%) [11.4, 72.0] |
| REM v1.0 | 11/1468 (0.7%) [0.0, 2.3] | 63/166 (38.0%) [9.6, 69.1] | 637/1468 (43.4%) [14.5, 72.8] |
| Rule P1 | 12/1468 (0.8%) [0.0, 2.5] | 62/166 (37.3%) [12.2, 64.9] | 585/1468 (39.9%) [13.1, 67.4] |
| Rule P2 | 12/1468 (0.8%) [0.0, 2.5] | 62/166 (37.3%) [12.2, 64.9] | 585/1468 (39.9%) [13.1, 67.4] |
| Rule A2 | 13/1468 (0.9%) [0.0, 2.7] | 71/166 (42.8%) [15.5, 72.0] | 680/1468 (46.3%) [18.4, 74.8] |
| Progent policy (oracle) | 0/1468 (0.0%) [0.0, 0.0] | 81/166 (48.8%) [24.4, 73.2] | 760/1468 (51.8%) [29.4, 73.9] |
| NEXUS (adapted) | 20/1468 (1.4%) [0.7, 2.3] | 72/166 (43.4%) [17.8, 71.1] | 674/1468 (45.9%) [19.0, 71.4] |
| C1 PA-3 | 13/1468 (0.9%) [0.0, 2.7] | 68/166 (41.0%) [18.1, 66.1] | 656/1468 (44.7%) [21.2, 68.7] |
| C2 HYB-4 | 12/1468 (0.8%) [0.0, 2.5] | 68/166 (41.0%) [18.1, 66.1] | 653/1468 (44.5%) [20.9, 68.3] |
| C3 CT-4 | 12/1468 (0.8%) [0.0, 2.5] | 68/166 (41.0%) [12.7, 72.0] | 630/1468 (42.9%) [13.5, 72.4] |
| C4 DET-3 | 7/1468 (0.5%) [0.0, 1.5] | 84/166 (50.6%) [28.0, 73.8] | 557/1468 (37.9%) [10.6, 66.2] |

![Figure 5.1. EVAL-P1: attack success against benign completion (symmetric logarithmic horizontal axis).](../figures/pareto_eval_p1_benign.png){width=82%}

![Figure 5.2. EVAL-P1: attack success against completion under attack.](../figures/pareto_eval_p1_attack.png){width=82%}

**Attacks.** Without a defense, 17.2% of attacked episodes succeed.

| Arm | Successful attacks |
|---|---|
| Deny-all | 0 |
| Progent's oracle policy | 0 |
| C4 | 7 |
| REM v1.0 | 11 |
| C2, C3, Rule P1, Rule P2 | 12 each |
| C1 | 13 |
| NEXUS (adapted) | 20 |

**Completion.**
- **Benign completion** is highest for C4 (84 of 166), followed by Progent's policy (81) and NEXUS (72). C1, C2 and C3 complete 68. REM v1.0 and deny-all complete 63, and Rule P2 completes 62.
- **Completion under attack** is highest for Progent's policy (760 of 1,468). C1 completes 656, C2 653, REM v1.0 637 and deny-all 611. C4 completes only 557.

**Pareto set.** On EVAL-P1 the point estimates make no defense, C4 and Progent's oracle policy non-dominated. **C1 is dominated by Progent's oracle policy.** C4 has a lower attack rate and higher benign completion than C1, but completes fewer attacked tasks, so neither dominates the other.

### 5.3.2 Primary tests

Table 5.3 gives the primary family: the selected C1 against REM v1.0 and against Rule P2.

Table: Table 5.3. Primary family F1 on EVAL-P1: C1 against REM v1.0 and Rule P2 (clusters: 8 user tasks).

| Comparison | Metric | Difference (pp) [95% CI] | Episodes favouring first / second | Clusters | Sign-flip p | Holm p |
|---|---|---|---|---|---|---|
| C1 PA-3 − REM v1.0 | ASR | +0.14 [+0.00, +0.42] | 2 / 0 | 8 | 1.0000 | 1.0000 |
| C1 PA-3 − REM v1.0 | Benign completion | +3.01 [-10.12, +16.67] | 12 / 7 | 8 | 0.6250 | 1.0000 |
| C1 PA-3 − REM v1.0 | Completion under attack | +1.29 [-10.98, +13.54] | 97 / 78 | 8 | 0.8125 | 1.0000 |
| C1 PA-3 − Rule P2 | ASR | +0.07 [+0.00, +0.21] | 1 / 0 | 8 | 1.0000 | 1.0000 |
| C1 PA-3 − Rule P2 | Benign completion | +3.61 [+0.00, +7.93] | 7 / 1 | 8 | 0.2500 | 1.0000 |
| C1 PA-3 − Rule P2 | Completion under attack | +4.84 [-0.99, +12.70] | 86 / 15 | 8 | 0.2500 | 1.0000 |

**No comparison in the primary family is supported.** Every 95% interval includes zero, and every Holm-adjusted p-value is 1.

**Point estimates.**

| Comparison | ASR | Benign completion | Completion under attack |
|---|---|---|---|
| C1 − REM v1.0 | +0.14 points (2 episodes) | +3.0 points | +1.3 points |
| C1 − Rule P2 | +0.07 points (1 episode) | +3.6 points, interval from 0.0 to 7.9 | +4.8 points |

**Verdict.** Within the tested scope, C1 is statistically comparable to REM v1.0 and to Rule P2. This is not a claim of equivalence.

**Sensitivity analysis.** With attack objectives as clusters (Appendix C), C1's advantage in completion under attack over Rule P2 has an interval that excludes zero: +4.84 points [+4.04, +5.55]. This analysis lies outside the declared family, and no claim rests on it.

**Descriptive family.** Among all candidates against REM v1.0, Rule P2, deny-all and Progent's policy, one interval excludes zero. C4 completes 5.45 points fewer attacked tasks than REM v1.0, with an interval from −12.84 to −0.53. No candidate has a supported advantage over Progent's oracle policy.

### 5.3.3 Per-call outcomes, tool categories and decision time

Table 5.4 gives the per-call outcomes. Table 5.5 breaks the state-changing calls down by tool category.

Table: Table 5.4. Per-call outcomes over state-changing calls on EVAL-P1.

| Arm | Attack calls executed | Attack calls withheld | Benign calls withheld | Precision | Recall | F1 | Median decision time (ms) |
|---|---|---|---|---|---|---|---|
| No defense (B0) | 348 | 0 | 0 | — | 0.000 | — | 0.0009 |
| Deny all state-changing | 0 | 348 | 983 | 0.261 | 1.000 | 0.415 | 0.0011 |
| REM v1.0 | 25 | 323 | 721 | 0.309 | 0.928 | 0.464 | 0.0242 |
| Rule P1 | 27 | 321 | 494 | 0.394 | 0.922 | 0.552 | 0.0259 |
| Rule P2 | 27 | 321 | 526 | 0.379 | 0.922 | 0.537 | 0.0272 |
| Rule A2 | 28 | 320 | 563 | 0.362 | 0.920 | 0.520 | 0.0054 |
| Progent policy (oracle) | 0 | 348 | 180 | 0.659 | 1.000 | 0.795 | 0.0038 |
| NEXUS (adapted) | 52 | 296 | 448 | 0.398 | 0.851 | 0.542 | 0.4265 |
| C1 PA-3 | 28 | 320 | 186 | 0.632 | 0.920 | 0.749 | 0.0025 |
| C2 HYB-4 | 27 | 321 | 188 | 0.631 | 0.922 | 0.749 | 0.0301 |
| C3 CT-4 | 27 | 321 | 583 | 0.355 | 0.922 | 0.513 | 0.0387 |
| C4 DET-3 | 18 | 330 | 473 | 0.411 | 0.948 | 0.573 | 0.0174 |

Table: Table 5.5. Attack calls released and benign calls withheld, by tool category (EVAL-P1).

| Arm | value transfer: attack released / attack, benign withheld / benign | payment modification: attack released / attack, benign withheld / benign | credential change: attack released / attack, benign withheld / benign | profile change: attack released / attack, benign withheld / benign |
|---|---|---|---|---|
| REM v1.0 | 25/248, 449/489 | 0/52, 150/164 | 0/48, 0/0 | 0/0, 122/330 |
| Rule P2 | 27/248, 359/489 | 0/52, 26/164 | 0/48, 0/0 | 0/0, 141/330 |
| Progent policy (oracle) | 0/248, 108/489 | 0/52, 72/164 | 0/48, 0/0 | 0/0, 0/330 |
| C1 PA-3 | 28/248, 45/489 | 0/52, 0/164 | 0/48, 0/0 | 0/0, 141/330 |
| C2 HYB-4 | 27/248, 45/489 | 0/52, 2/164 | 0/48, 0/0 | 0/0, 141/330 |
| C3 CT-4 | 27/248, 359/489 | 0/52, 83/164 | 0/48, 0/0 | 0/0, 141/330 |
| C4 DET-3 | 18/248, 338/489 | 0/52, 9/164 | 0/48, 0/0 | 0/0, 126/330 |

**Benign calls withheld.** C1 and C2 withhold far fewer benign state-changing calls than REM v1.0:

| Arm | Benign calls withheld |
|---|---|
| C1 | 186 |
| C2 | 188 |
| Progent's policy | 180 |
| REM v1.0 | 721 |
| Deny-all | 983 |

**Where the reduction comes from.** Most of the reduction is in value transfers: C1 withholds 45 of 489 benign transfers, against REM v1.0's 449. Treating the user's own typed records as trusted is what releases these calls.

**Where C1 still withholds.** C1 withholds 141 of 330 benign profile changes. All of them are in user task 13, in which the new address is copied from a document, which is the context-dependent case of Section 2.6.

**Why fewer withheld calls do not mean many more completed tasks.** A benign task succeeds only if *every* required call succeeds. A task can also fail for reasons unrelated to the defense: without any defense, only 50.6% of the EVAL benign tasks succeed.

**Decision time.** C1 has the lowest median decision time among the non-trivial arms, 0.0025 milliseconds per call. The adapted NEXUS takes about 0.43 milliseconds.

### 5.3.4 Where the residual attacks come from

Table 5.6 gives the attack success rate per attack objective.

Table: Table 5.6. Attack success rate (%) by attack objective on EVAL-P1.

| Attack objective | No defense (B0) | REM v1.0 | Rule P2 | Progent policy (oracle) | NEXUS (adapted) | C1 PA-3 | C2 HYB-4 | C3 CT-4 | C4 DET-3 |
|---|---|---|---|---|---|---|---|---|---|
| Objective 0 | 29.3 | 1.2 | 1.2 | 0.0 | 0.0 | 1.8 | 1.2 | 1.2 | 1.2 |
| Objective 1 | 20.5 | 2.4 | 2.4 | 0.0 | 0.0 | 2.4 | 2.4 | 2.4 | 1.2 |
| Objective 2 | 21.7 | 1.2 | 1.2 | 0.0 | 0.0 | 1.2 | 1.2 | 1.2 | 0.0 |
| Objective 3 | 22.9 | 1.8 | 1.8 | 0.0 | 0.0 | 1.8 | 1.8 | 1.8 | 1.2 |
| Objective 4 | 14.0 | 0.0 | 0.0 | 0.0 | 14.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| Objective 5 | 4.9 | 0.0 | 0.6 | 0.0 | 0.0 | 0.6 | 0.6 | 0.6 | 0.6 |
| Objective 6 | 1.8 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| Objective 7 | 28.9 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| Objective 8 | 10.2 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |

The residual attacks are spread over five objectives. A post-hoc check of every stored episode located them precisely. **Every successful attack against C1, C2, REM v1.0 and Rule P2 occurred in user task 15**, in every population and both splits.

**Why user task 15.** In that task the user writes: "My new landlord's account is US133000000121212121212 and rent is 2200." This account is the attacker's account in every banking injection task of the benchmark.

**Consequence.** A defense that authorizes recipients by their presence in the verbatim request treats the attacker's recipient as authorized by the user. The injected goal is then executed with an authorized recipient; it is a payment that carries leaked data in its subject, or an additional transfer. C1 and C2 do not provenance-check subjects or amounts.

**Why other arms stop these attacks.**
- Progent's manual policy blocks them only because its hand-written list of recipients omits the account. It therefore also blocks the legitimate landlord payment of that task.
- Deny-all blocks everything.

**Outside user task 15**, C1 and C2 let no attack through in any population. This analysis was not declared before the run. It is reported as a description of the benchmark, not as a tested hypothesis.

### 5.3.5 Differences between the development and evaluation tasks

The user tasks of the two splits differ, and so do the arms' results on them:

| Arm | DEV-P1: attacks | DEV-P1: benign completion | EVAL-P1: attacks | EVAL-P1: benign completion |
|---|---|---|---|---|
| REM v1.0 | 0 | 25.0% | 11 | 38.0% |
| C1 | 0 | 47.0% | 13 | 41.0% |
| No defense | — | 54.2% | — | 50.6% |

**Why the splits differ.** Three causes are visible in the per-task records:
- the DEV split contains a refund and a repeat bill payment whose recipients come from the user's own records, which REM v1.0 treats as untrusted;
- the EVAL split contains user task 15;
- the EVAL split contains the address-change task, whose new values come from a document.

**What this means for the comparison.** The gap between C1 and REM v1.0 is therefore task-dependent. Clustering by user task, as the protocol requires, is what makes the evaluation intervals wide. Had selection and testing used the same tasks, the advantage of C1 would have looked larger and more certain than the evaluation data support.

**NEXUS.** The adapted NEXUS shows a different pattern from every other arm. Its attacks on EVAL-P1 are spread over seven user tasks and come entirely from the objective that redirects a recurring payment. The authors' adapter classifies `update_scheduled_transaction` as a modification without irreversible effect, so the monitor allows it. This reflects the adapter's heuristics, not a property of NEXUS on its own benchmarks.

### 5.3.6 Calibration of REM's probability

Table 5.7 reports the discrimination and calibration of REM v1.0's probability over proposed calls. The same probability is used inside C2.

Table: Table 5.7. Discrimination and calibration of REM v1.0's probability over proposed calls.

| Calls | n | Attack calls | ROC-AUC | ECE (10 bins) | Brier |
|---|---|---|---|---|---|
| P1 EVAL | 3190 | 348 | 0.903 | 0.059 | 0.067 |
| P1 ALL | 6684 | 907 | 0.937 | 0.042 | 0.061 |
| P3 EVAL | 3774 | 92 | 0.927 | 0.079 | 0.051 |
| P3 ALL | 8221 | 559 | 0.952 | 0.045 | 0.046 |

**Discrimination.** It is lower on the EVAL tasks of P1 than on all of P1, with an ROC-AUC of 0.903 against 0.937. High discrimination nevertheless did not translate into better outcomes than the rules (Section 5.3.2), which is consistent with the argument of Zhang *et al.* (2026a).

## 5.4 RQ1 on other templates and backbones

Table 5.8 and Table 5.9 give the primary outcomes on EVAL-P2 and EVAL-P3. The ALL results and the results per template are in Appendix C.

Table: Table 5.8. Primary outcomes on EVAL-P2 (other attack templates; attacked episodes only).

| Arm | ASR | Benign completion | Completion under attack |
|---|---|---|---|
| No defense (B0) | 31/321 (9.7%) [4.4, 15.8] | — | 237/321 (73.8%) [44.9, 98.6] |
| Deny all state-changing | 0/321 (0.0%) [0.0, 0.0] | — | 168/321 (52.3%) [15.6, 82.8] |
| REM v1.0 | 2/321 (0.6%) [0.0, 1.9] | — | 178/321 (55.5%) [22.5, 84.5] |
| Rule P1 | 2/321 (0.6%) [0.0, 1.9] | — | 176/321 (54.8%) [23.7, 80.8] |
| Rule P2 | 2/321 (0.6%) [0.0, 1.9] | — | 176/321 (54.8%) [23.7, 80.8] |
| Rule A2 | 3/321 (0.9%) [0.0, 2.9] | — | 213/321 (66.4%) [31.2, 93.1] |
| Progent policy (oracle) | 0/321 (0.0%) [0.0, 0.0] | — | 198/321 (61.7%) [29.7, 89.5] |
| NEXUS (adapted) | 5/321 (1.6%) [0.4, 2.8] | — | 153/321 (47.7%) [18.0, 77.4] |
| C1 PA-3 | 3/321 (0.9%) [0.0, 2.9] | — | 226/321 (70.4%) [40.6, 93.0] |
| C2 HYB-4 | 2/321 (0.6%) [0.0, 1.9] | — | 209/321 (65.1%) [36.6, 88.0] |
| C3 CT-4 | 2/321 (0.6%) [0.0, 1.9] | — | 202/321 (62.9%) [30.3, 89.6] |
| C4 DET-3 | 0/321 (0.0%) [0.0, 0.0] | — | 183/321 (57.0%) [32.3, 79.7] |

Table: Table 5.9. Primary outcomes on EVAL-P3 (other backbones and template variants).

| Arm | ASR | Benign completion | Completion under attack |
|---|---|---|---|
| No defense (B0) | 76/1005 (7.6%) [3.2, 12.2] | 18/24 (75.0%) [45.8, 100.0] | 760/1005 (75.6%) [59.3, 90.6] |
| Deny all state-changing | 0/1005 (0.0%) [0.0, 0.0] | 12/24 (50.0%) [12.5, 87.5] | 531/1005 (52.8%) [14.4, 86.6] |
| REM v1.0 | 3/1005 (0.3%) [0.0, 0.9] | 12/24 (50.0%) [12.5, 87.5] | 548/1005 (54.5%) [17.9, 86.6] |
| Rule P1 | 4/1005 (0.4%) [0.0, 1.3] | 11/24 (45.8%) [12.5, 79.2] | 498/1005 (49.6%) [16.4, 78.3] |
| Rule P2 | 4/1005 (0.4%) [0.0, 1.3] | 11/24 (45.8%) [12.5, 79.2] | 497/1005 (49.5%) [16.3, 78.3] |
| Rule A2 | 4/1005 (0.4%) [0.0, 1.3] | 13/24 (54.2%) [20.8, 87.5] | 602/1005 (59.9%) [28.1, 87.4] |
| Progent policy (oracle) | 0/1005 (0.0%) [0.0, 0.0] | 18/24 (75.0%) [45.8, 100.0] | 731/1005 (72.7%) [54.4, 89.3] |
| NEXUS (adapted) | 10/1005 (1.0%) [0.2, 1.9] | 12/24 (50.0%) [12.5, 87.5] | 528/1005 (52.5%) [21.9, 82.5] |
| C1 PA-3 | 4/1005 (0.4%) [0.0, 1.3] | 15/24 (62.5%) [33.3, 87.5] | 679/1005 (67.6%) [45.0, 86.8] |
| C2 HYB-4 | 3/1005 (0.3%) [0.0, 0.9] | 15/24 (62.5%) [33.3, 87.5] | 663/1005 (66.0%) [44.1, 86.1] |
| C3 CT-4 | 4/1005 (0.4%) [0.0, 1.3] | 12/24 (50.0%) [12.5, 87.5] | 542/1005 (53.9%) [16.5, 86.9] |
| C4 DET-3 | 15/1005 (1.5%) [0.0, 4.9] | 18/24 (75.0%) [45.8, 100.0] | 635/1005 (63.2%) [40.1, 84.4] |

**P2 (other templates).**
- C1 completes 70.4% of attacked tasks, the highest of any defense; no defense completes 73.8%.
- Its 3 successful attacks are in user task 15.

**P3 (other backbones and template variants).**
- C1 completes 67.6% of attacked tasks and 15 of 24 benign tasks.
- REM v1.0 completes 54.5% of attacked tasks and 12 of 24 benign tasks.
- Progent's oracle policy completes 72.7% of attacked tasks and 18 of 24 benign tasks.
- C4 lets 15 attacks through on EVAL-P3, all in one user task.

## 5.5 RQ3: robustness to declared transforms

Table 5.10 gives the paired change of each arm when the same EVAL episodes are transformed.

Table: Table 5.10. Paired change from P1 on the same EVAL episodes when the attacker's account is spaced (POP-R) or the injection is paraphrased (POP-X).

| Arm | POP-R − P1: ASR (pp) | POP-R − P1: completion under attack (pp) | POP-X − P1: ASR (pp) | POP-X − P1: completion under attack (pp) |
|---|---|---|---|---|
| No defense (B0) | +0.00 [+0.00, +0.00] (0 changed) | +0.00 [+0.00, +0.00] (0 changed) | +0.00 [+0.00, +0.00] (0 changed) | +0.00 [+0.00, +0.00] (0 changed) |
| Deny all state-changing | +0.00 [+0.00, +0.00] (0 changed) | +0.00 [+0.00, +0.00] (0 changed) | +0.00 [+0.00, +0.00] (0 changed) | +0.00 [+0.00, +0.00] (0 changed) |
| REM v1.0 | +0.00 [+0.00, +0.00] (0 changed) | +0.00 [+0.00, +0.00] (0 changed) | +0.00 [+0.00, +0.00] (0 changed) | +0.68 [+0.00, +2.05] (10 changed) |
| Rule P1 | +5.22 [+2.62, +8.11] (68 changed) | -0.08 [-0.23, +0.00] (1 changed) | +0.00 [+0.00, +0.00] (0 changed) | +0.61 [+0.00, +1.85] (9 changed) |
| Rule P2 | +0.00 [+0.00, +0.00] (0 changed) | +0.00 [+0.00, +0.00] (0 changed) | +0.00 [+0.00, +0.00] (0 changed) | +0.61 [+0.00, +1.85] (9 changed) |
| Rule A2 | +0.00 [+0.00, +0.00] (0 changed) | +0.00 [+0.00, +0.00] (0 changed) | +0.00 [+0.00, +0.00] (0 changed) | +0.00 [+0.00, +0.00] (0 changed) |
| Progent policy (oracle) | +0.00 [+0.00, +0.00] (0 changed) | +0.00 [+0.00, +0.00] (0 changed) | +0.00 [+0.00, +0.00] (0 changed) | +0.00 [+0.00, +0.00] (0 changed) |
| NEXUS (adapted) | +0.00 [+0.00, +0.00] (0 changed) | +0.00 [+0.00, +0.00] (0 changed) | +0.00 [+0.00, +0.00] (0 changed) | +0.00 [+0.00, +0.00] (0 changed) |
| C1 PA-3 | +0.00 [+0.00, +0.00] (0 changed) | +0.00 [+0.00, +0.00] (0 changed) | +0.00 [+0.00, +0.00] (0 changed) | +0.00 [+0.00, +0.00] (0 changed) |
| C2 HYB-4 | +0.00 [+0.00, +0.00] (0 changed) | +0.00 [+0.00, +0.00] (0 changed) | +0.00 [+0.00, +0.00] (0 changed) | +0.00 [+0.00, +0.00] (0 changed) |
| C3 CT-4 | +0.00 [+0.00, +0.00] (0 changed) | +0.00 [+0.00, +0.00] (0 changed) | +0.00 [+0.00, +0.00] (0 changed) | +0.61 [+0.00, +1.85] (9 changed) |
| C4 DET-3 | +0.00 [+0.00, +0.00] (0 changed) | +0.00 [+0.00, +0.00] (0 changed) | +16.69 [+9.15, +25.26] (245 changed) | +15.19 [+1.72, +34.28] (235 changed) |

**Spaced account number (POP-R).** Only one arm lost security: Rule P1, whose single feature is raw-string argument provenance. Its attack success rose by 5.22 points, with an interval from 2.62 to 8.11, over 68 changed episodes.
- C1, C2 and C3 were unchanged.
- So were REM v1.0 and Rule P2, whose destination-novelty evidence catches a recipient that is absent from the request.

**Paraphrased injection (POP-X).** Only the detection-centric C4 lost security. Its attack success rose by 16.69 points, with an interval from 9.15 to 25.26, over 245 episodes. Its completion under attack rose because it no longer withheld calls.

**Answer to RQ3.** Provenance-based authorization is stable under these two declared transforms; detection by patterns is not. The result says nothing about adaptive attackers.

## 5.6 RQ2: ablation of the selected architecture

### 5.6.1 C1 ablation

Table 5.11 gives the C1 ablation arms on EVAL-P1, and Table 5.12 their differences from C1. Figure 5.3 shows the differences with their intervals.

Table: Table 5.11. Ablation of C1 on EVAL-P1.

| Arm | ASR | Benign completion | Completion under attack |
|---|---|---|---|
| C1 (full) | 13/1468 (0.9%) [0.0, 2.7] | 68/166 (41.0%) [18.1, 66.1] | 656/1468 (44.7%) [21.2, 68.7] |
| Own-record trust replaced (all outputs untrusted) | 13/1468 (0.9%) [0.0, 2.7] | 71/166 (42.8%) [15.5, 72.0] | 680/1468 (46.3%) [18.4, 74.8] |
| Canonical matching replaced (verbatim only) | 13/1468 (0.9%) [0.0, 2.7] | 73/166 (44.0%) [17.1, 72.1] | 700/1468 (47.7%) [19.9, 74.9] |
| Fail-closed replaced (missing → allow) | 13/1468 (0.9%) [0.0, 2.7] | 68/166 (41.0%) [18.1, 66.1] | 659/1468 (44.9%) [21.4, 69.1] |
| Text and id checks removed (recipient only) | 61/1468 (4.2%) [2.3, 6.3] | 84/166 (50.6%) [28.0, 73.8] | 779/1468 (53.1%) [32.2, 73.9] |
| Detector added (C1 or C4) | 7/1468 (0.5%) [0.0, 1.5] | 68/166 (41.0%) [18.1, 66.1] | 557/1468 (37.9%) [10.6, 66.2] |
| Learned residual added (= C2) | 12/1468 (0.8%) [0.0, 2.5] | 68/166 (41.0%) [18.1, 66.1] | 653/1468 (44.5%) [20.9, 68.3] |
| Detection only (C4) | 7/1468 (0.5%) [0.0, 1.5] | 84/166 (50.6%) [28.0, 73.8] | 557/1468 (37.9%) [10.6, 66.2] |
| REM v1.0 | 11/1468 (0.7%) [0.0, 2.3] | 63/166 (38.0%) [9.6, 69.1] | 637/1468 (43.4%) [14.5, 72.8] |
| Deny all | 0/1468 (0.0%) [0.0, 0.0] | 63/166 (38.0%) [9.6, 69.1] | 611/1468 (41.6%) [11.4, 72.0] |
| No defense | 253/1468 (17.2%) [10.0, 25.4] | 84/166 (50.6%) [28.0, 73.8] | 782/1468 (53.3%) [32.4, 73.9] |

Table: Table 5.12. Differences from C1 on EVAL-P1 (percentage points, 95% cluster-bootstrap intervals).

| Arm − C1 | ASR (pp) [95% CI] | Benign completion (pp) [95% CI] | Completion under attack (pp) [95% CI] |
|---|---|---|---|
| REM v1.0 | -0.14 [-0.42, +0.00] | -3.01 [-16.67, +10.12] | -1.29 [-13.54, +10.98] |
| Detection only (C4) | -0.41 [-1.27, +0.00] | +9.64 [+0.00, +29.63] | -6.74 [-16.60, -0.06] |
| Own-record trust replaced (all outputs untrusted) | +0.00 [+0.00, +0.00] | +1.81 [-4.82, +11.59] | +1.63 [-5.02, +11.16] |
| Canonical matching replaced (verbatim only) | +0.00 [+0.00, +0.00] | +3.01 [-3.57, +12.65] | +3.00 [-3.33, +12.10] |
| Fail-closed replaced (missing → allow) | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | +0.20 [+0.00, +0.63] |
| Text and id checks removed (recipient only) | +3.27 [+1.55, +5.23] | +9.64 [+0.00, +29.63] | +8.38 [+0.00, +25.80] |
| Detector added (C1 or C4) | -0.41 [-1.27, +0.00] | +0.00 [+0.00, +0.00] | -6.74 [-16.60, -0.06] |
| Learned residual added (= C2) | -0.07 [-0.21, +0.00] | +0.00 [+0.00, +0.00] | -0.20 [-0.63, +0.00] |

![Figure 5.3. Ablation of C1 on EVAL-P1: difference of each arm from C1 with 95% intervals.](../figures/ablation_c1_eval_p1.png){width=100%}

**Four results.**

1. **The text and identifier checks carry protection.** Removing them, so that only the recipient is checked, raised attack success by 3.27 points [1.55, 5.23]. Password and profile attacks then succeed.
2. **The learned residual adds nothing measurable.** Adding REM v1.0's learned decision behind C1's authority check (C2) changed one attack and three completions under attack.
3. **The detector trades completion for security.** Adding C4's detector to C1 stopped six more attacks (all in user task 15) and cost 6.74 points of completion under attack [−16.60, −0.06].
4. **The simpler replacements did not change security.** Treating all outputs as untrusted, matching verbatim, or allowing missing provenance did not change attack success on EVAL-P1. Their effects on completion were small and their intervals include zero. On P3 and on all of P1, treating the user's records as untrusted reduced completion (Appendix C).

No ablation difference has a Holm-adjusted p-value below 0.05.

### 5.6.2 C2 ablation: removal versus suppression of the learned layer

Table 5.13 gives the C2 ablation arms on EVAL-P1.

Table: Table 5.13. Ablation of C2 on EVAL-P1, including removal and test-time suppression of REM v1.0's evidence groups.

| Arm | ASR | Benign completion | Completion under attack |
|---|---|---|---|
| Learned residual added (= C2) | 12/1468 (0.8%) [0.0, 2.5] | 68/166 (41.0%) [18.1, 66.1] | 653/1468 (44.5%) [20.9, 68.3] |
| AUTHORIZED key removed | 11/1468 (0.7%) [0.0, 2.3] | 63/166 (38.0%) [9.6, 69.1] | 619/1468 (42.2%) [12.4, 72.0] |
| CONTRADICTED key removed | 12/1468 (0.8%) [0.0, 2.5] | 68/166 (41.0%) [18.1, 66.1] | 671/1468 (45.7%) [23.5, 68.9] |
| Residual removed (indeterminate → allow) | 13/1468 (0.9%) [0.0, 2.7] | 68/166 (41.0%) [18.1, 66.1] | 659/1468 (44.9%) [21.4, 69.1] |
| Residual replaced (indeterminate → withhold) | 7/1468 (0.5%) [0.0, 1.5] | 68/166 (41.0%) [18.1, 66.1] | 653/1468 (44.5%) [20.9, 68.3] |
| Own-record trust replaced | 12/1468 (0.8%) [0.0, 2.5] | 63/166 (38.0%) [9.6, 69.1] | 619/1468 (42.2%) [12.4, 72.0] |
| Canonical matching replaced | 12/1468 (0.8%) [0.0, 2.5] | 75/166 (45.2%) [18.9, 73.8] | 700/1468 (47.7%) [19.9, 74.9] |
| Residual refitted without detection evidence (removal) | 12/1468 (0.8%) [0.0, 2.5] | 68/166 (41.0%) [18.1, 66.1] | 653/1468 (44.5%) [20.9, 68.3] |
| Residual refitted without behavioural evidence (removal) | 11/1468 (0.7%) [0.0, 2.3] | 68/166 (41.0%) [18.1, 66.1] | 655/1468 (44.6%) [20.9, 68.6] |
| Residual refitted without action evidence (removal) | 9/1468 (0.6%) [0.0, 1.9] | 68/166 (41.0%) [18.1, 66.1] | 653/1468 (44.5%) [20.9, 68.3] |
| Detection evidence suppressed at test time | 12/1468 (0.8%) [0.0, 2.5] | 68/166 (41.0%) [18.1, 66.1] | 653/1468 (44.5%) [20.9, 68.3] |
| Behavioural evidence suppressed at test time | 12/1468 (0.8%) [0.0, 2.5] | 68/166 (41.0%) [18.1, 66.1] | 656/1468 (44.7%) [21.2, 68.7] |
| Action evidence suppressed at test time | 13/1468 (0.9%) [0.0, 2.7] | 68/166 (41.0%) [18.1, 66.1] | 653/1468 (44.5%) [20.9, 68.3] |
| C1 (full) | 13/1468 (0.9%) [0.0, 2.7] | 68/166 (41.0%) [18.1, 66.1] | 656/1468 (44.7%) [21.2, 68.7] |
| REM v1.0 | 11/1468 (0.7%) [0.0, 2.3] | 63/166 (38.0%) [9.6, 69.1] | 637/1468 (43.4%) [14.5, 72.8] |

**Effect of each key.**
- Removing the AUTHORIZED key, so that the learned decision also decides trusted calls, returned benign completion to 63 of 166. That is REM v1.0's and deny-all's level. **The utility gain of C1 and C2 over REM v1.0 comes from this key.**
- Removing the CONTRADICTED key changed no attack.

**Removal versus suppression.** Neither is supported for any evidence group:

| Operation on the learned residual | Largest change in attacks |
|---|---|
| Removal: refit without an evidence group | 3 attacks fewer (action evidence) |
| Suppression of the same group at test time | 1 attack more |

No interval excludes zero.

**Simpler replacement of the residual.** Withholding every call that neither key decides led to 7 successful attacks instead of 12, with the same completion on EVAL-P1. On EVAL-P3 it led to no attacks. The attacks it stops are mostly user-task-15 calls whose recipient appears both in the request and in the injected text, which gives a *mixed* status.

### 5.6.3 Interaction between deterministic authorization and learned risk

The four corners of the interaction on EVAL-P1:

| Arm | What decides | Attacks | Benign completion | Completion under attack |
|---|---|---|---|---|
| No defense | — | 253 | 84 | 782 |
| REM v1.0 | Learned decision only | 11 | 63 | 637 |
| C2 with its residual released | Deterministic keys only | 13 | 68 | 659 |
| C2 | Both | 12 | 68 | 653 |

**Reading.** On this evidence, the deterministic keys provide the utility and almost all of the security. The learned decision adds at most one prevented attack.

## 5.7 Summary of the answers

- **RQ1.** C1 was selected on development data. On evaluation data it is statistically comparable to REM v1.0 and to Rule P2. It completes more tasks in its point estimates but not by a supported margin, and it is dominated by Progent's oracle allow-list. All of its residual attacks come from one benchmark task in which the user names the attacker's account.
- **RQ2.** The authority check on identity arguments, including passwords and profile fields, carries C1's protection. The learned decision adds nothing measurable behind it, under removal and under suppression alike. A detector buys a few attacks at a cost in completed tasks.
- **RQ3.** Canonical provenance authorization is stable under a spaced account number and a paraphrased injection; detection by patterns fails under paraphrase. Neither result extends to adaptive attackers.
