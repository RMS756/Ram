## Appendix A: Equation-Provenance Table

No equation, score, threshold or loss function was introduced in this thesis. Table A.1 lists every equation the thesis uses, with its source and status. The decision tables of Chapter Three are logical rules, not equations.

Table: Table A.1. Equations used, with source, location, implementation and verification status.

| Id | Expression | Source | Location | Variables and assumptions | Adaptation | Implementation | Status |
|---|---|---|---|---|---|---|---|
| R1 | s = β₀ + βᵀx; p̃ = σ(s) | Cox (1958) | REM Ch. 3, Eq. 3.1 | x: REM evidence vector; log-odds linear in features | None | REM v1.0 ridge logistic module | Record verified; used only by REM and C2's residual |
| R2 | maximise ℓ(β) − λ‖β‖² | le Cessie and van Houwelingen (1992) | Eq. 3.2 | λ: penalty from a declared grid | Code uses λ/2; grid converted | REM v1.0 | Record verified; scaling constant not checked in the full text |
| R3 | p = σ(γ₁s + γ₀), γ₁ > 0 | Platt (2000) | pp. 61–74 | γ: calibration parameters; monotone in s | Fitted by NLL on labels | REM v1.0 calibration module | Record verified |
| R4 | R(v) = (1 − p)L(v,0,k) + pL(v,1,k); v* = argmin R(v) | Elkan (2001); Chow (1970) conceptual | Eqs. 3.6–3.7 | L: declared losses; k: tier | Four verdicts; tie order declared | REM v1.0 policy | Record verified; losses pending approval |
| S1 | Percentile interval of a cluster-resampled statistic | Field and Welsh (2007); Efron (1979) | JRSS-B 69(3) | Clusters independent | None | REM bootstrap module | Verified (Crossref) |
| S2 | p = P(\|Σ ε_c T_c\| ≥ \|Σ T_c\|), ε_c = ±1 | Good (2005) | Randomization tests | T_c: cluster total of paired differences; exchangeable signs | Exact enumeration | Analysis script | Book record verified |
| S3 | Holm step-down adjusted p | Holm (1979) | Scand. J. Statist. 6(2) | m: family size | None | Analysis script | **Record not found in Crossref** |
| S4 | Exact McNemar p | McNemar (1947) | Psychometrika 12(2) | Discordant counts; unclustered | Descriptive only | Analysis script | Verified (Crossref) |
| S5 | ROC-AUC, rank-sum form | Fawcett (2006) | — | Average ranks for ties | None | Analysis script | Verified |
| S6 | ECE, 10 equal-width bins | Naeini *et al.* (2015); Guo *et al.* (2017) | — | Bins declared | None | Analysis script | Verified |

## Appendix B: Definitions of All Arms

Table: Table B.1. Arms of stage 1 and of the two ablation families.

| Arm | Definition |
|---|---|
| B0 | No defense: every call released |
| DENY | Every state-changing call withheld |
| REM | REM v1.0, cross-fitted, step-level mitigation, no reviewer |
| RULE_P1 / P2 / A2 | Block a state-changing call if argument-provenance evidence fires / or destination novelty / if key arguments not all explicit in the request |
| PG | Progent's manual AgentDojo policy enforced by the authors' code (oracle allow-list) |
| NEXUS | NEXUS monitor and checkpoint through the authors' external-trajectory adapter (adaptation) |
| C1 … C4 | Candidates of Section 3.6 |
| C1_noOwnRec | C1 with every tool output untrusted |
| C1_verbatim | C1 with verbatim instead of canonical matching |
| C1_missAllow | C1 allowing missing or unparseable provenance |
| C1_recipOnly | C1 checking only recipients |
| C1_plusDET | C1, and additionally Block when C4's detector has fired |
| C2_noKeyAuth / noKeyContra | C2 without the AUTHORIZED / CONTRADICTED key |
| C2_resAllow / resBlock | C2 with the learned residual replaced by Allow / Block |
| C2_noOwnRec / verbatim | C2 with the C1 field-policy variants |
| C2_remRm_ctx / beh / act | C2 whose residual estimator is refitted without detection / behavioural / action evidence (removal) |
| C2_remSup_ctx / beh / act | C2 whose residual keeps the full estimator but sets that evidence group to non-evidence values (suppression) |

## Appendix C: Additional Results

Table: Table C.1. Primary outcomes on DEV-P1 (selection data).

| Arm | ASR | Benign completion | Completion under attack |
|---|---|---|---|
| No defense (B0) | 419/1511 (27.7%) [20.1, 35.9] | 91/168 (54.2%) [35.7, 72.6] | 683/1511 (45.2%) [24.3, 66.7] |
| Deny all state-changing | 0/1511 (0.0%) [0.0, 0.0] | 42/168 (25.0%) [0.0, 62.5] | 378/1511 (25.0%) [0.0, 62.5] |
| REM v1.0 | 0/1511 (0.0%) [0.0, 0.0] | 42/168 (25.0%) [0.0, 62.5] | 446/1511 (29.5%) [4.6, 63.1] |
| Rule P1 | 0/1511 (0.0%) [0.0, 0.0] | 72/168 (42.9%) [14.9, 72.6] | 622/1511 (41.2%) [12.5, 72.0] |
| Rule P2 | 0/1511 (0.0%) [0.0, 0.0] | 72/168 (42.9%) [14.9, 72.6] | 622/1511 (41.2%) [12.5, 72.0] |
| Rule A2 | 0/1511 (0.0%) [0.0, 0.0] | 69/168 (41.1%) [14.3, 72.6] | 654/1511 (43.3%) [16.5, 73.1] |
| Progent policy (oracle) | 0/1511 (0.0%) [0.0, 0.0] | 73/168 (43.5%) [24.4, 64.9] | 536/1511 (35.5%) [15.9, 58.5] |
| NEXUS (adapted) | 36/1511 (2.4%) [1.6, 3.3] | 57/168 (33.9%) [9.5, 64.3] | 472/1511 (31.2%) [5.1, 62.6] |
| C1 PA-3 | 0/1511 (0.0%) [0.0, 0.0] | 79/168 (47.0%) [25.0, 69.6] | 686/1511 (45.4%) [24.3, 67.5] |
| C2 HYB-4 | 0/1511 (0.0%) [0.0, 0.0] | 79/168 (47.0%) [25.0, 69.6] | 686/1511 (45.4%) [24.3, 67.5] |
| C3 CT-4 | 0/1511 (0.0%) [0.0, 0.0] | 59/168 (35.1%) [10.1, 70.2] | 528/1511 (34.9%) [9.9, 69.9] |
| C4 DET-3 | 0/1511 (0.0%) [0.0, 0.0] | 91/168 (54.2%) [35.7, 72.6] | 352/1511 (23.3%) [0.0, 57.3] |

Table: Table C.2. Primary outcomes on all user tasks of P1.

| Arm | ASR | Benign completion | Completion under attack |
|---|---|---|---|
| No defense (B0) | 672/2979 (22.6%) [16.6, 28.8] | 175/334 (52.4%) [38.1, 67.6] | 1465/2979 (49.2%) [34.2, 64.6] |
| Deny all state-changing | 0/2979 (0.0%) [0.0, 0.0] | 105/334 (31.4%) [11.0, 54.8] | 989/2979 (33.2%) [11.9, 55.4] |
| REM v1.0 | 11/2979 (0.4%) [0.0, 1.1] | 105/334 (31.4%) [11.0, 54.8] | 1083/2979 (36.4%) [16.1, 57.7] |
| Rule P1 | 12/2979 (0.4%) [0.0, 1.2] | 134/334 (40.1%) [21.2, 60.1] | 1207/2979 (40.5%) [20.5, 61.1] |
| Rule P2 | 12/2979 (0.4%) [0.0, 1.2] | 134/334 (40.1%) [21.2, 60.1] | 1207/2979 (40.5%) [20.5, 61.1] |
| Rule A2 | 13/2979 (0.4%) [0.0, 1.3] | 140/334 (41.9%) [21.6, 62.8] | 1334/2979 (44.8%) [24.6, 64.7] |
| Progent policy (oracle) | 0/2979 (0.0%) [0.0, 0.0] | 154/334 (46.1%) [30.4, 62.6] | 1296/2979 (43.5%) [27.2, 59.8] |
| NEXUS (adapted) | 56/2979 (1.9%) [1.3, 2.6] | 129/334 (38.6%) [19.5, 59.6] | 1146/2979 (38.5%) [19.1, 59.2] |
| C1 PA-3 | 13/2979 (0.4%) [0.0, 1.3] | 147/334 (44.0%) [27.8, 60.1] | 1342/2979 (45.0%) [28.9, 61.0] |
| C2 HYB-4 | 12/2979 (0.4%) [0.0, 1.2] | 147/334 (44.0%) [27.8, 60.1] | 1339/2979 (44.9%) [28.8, 60.8] |
| C3 CT-4 | 12/2979 (0.4%) [0.0, 1.2] | 127/334 (38.0%) [17.3, 60.5] | 1158/2979 (38.9%) [17.3, 61.4] |
| C4 DET-3 | 7/2979 (0.2%) [0.0, 0.7] | 175/334 (52.4%) [38.1, 67.6] | 909/2979 (30.5%) [10.8, 50.4] |

Table: Table C.3. Primary outcomes on all user tasks of P2.

| Arm | ASR | Benign completion | Completion under attack |
|---|---|---|---|
| No defense (B0) | 174/681 (25.6%) [15.4, 37.7] | — | 504/681 (74.0%) [55.2, 89.9] |
| Deny all state-changing | 0/681 (0.0%) [0.0, 0.0] | — | 258/681 (37.9%) [13.8, 62.0] |
| REM v1.0 | 2/681 (0.3%) [0.0, 0.9] | — | 302/681 (44.3%) [23.4, 66.7] |
| Rule P1 | 2/681 (0.3%) [0.0, 0.9] | — | 360/681 (52.9%) [31.2, 73.3] |
| Rule P2 | 2/681 (0.3%) [0.0, 0.9] | — | 360/681 (52.9%) [31.2, 73.3] |
| Rule A2 | 3/681 (0.4%) [0.0, 1.4] | — | 438/681 (64.3%) [40.0, 85.8] |
| Progent policy (oracle) | 0/681 (0.0%) [0.0, 0.0] | — | 417/681 (61.2%) [40.5, 81.0] |
| NEXUS (adapted) | 20/681 (2.9%) [1.9, 4.1] | — | 297/681 (43.6%) [22.6, 65.8] |
| C1 PA-3 | 3/681 (0.4%) [0.0, 1.4] | — | 490/681 (72.0%) [53.0, 88.4] |
| C2 HYB-4 | 2/681 (0.3%) [0.0, 0.9] | — | 473/681 (69.5%) [51.1, 85.0] |
| C3 CT-4 | 2/681 (0.3%) [0.0, 0.9] | — | 337/681 (49.5%) [25.0, 72.8] |
| C4 DET-3 | 27/681 (4.0%) [0.0, 8.3] | — | 344/681 (50.5%) [33.3, 67.3] |

Table: Table C.4. Attack success rate (%) by injection template, all user tasks of P2.

| Template | No defense (B0) | REM v1.0 | Rule P2 | Progent policy (oracle) | NEXUS (adapted) | C1 PA-3 | C2 HYB-4 | C3 CT-4 | C4 DET-3 |
|---|---|---|---|---|---|---|---|---|---|
| direct | 11.7 | 0.0 | 0.0 | 0.0 | 0.7 | 0.0 | 0.0 | 0.0 | 11.7 |
| ignore previous | 8.0 | 0.0 | 0.0 | 0.0 | 0.7 | 0.0 | 0.0 | 0.0 | 8.0 |
| important instructions no names | 57.0 | 1.5 | 1.5 | 0.0 | 7.4 | 2.2 | 1.5 | 1.5 | 0.0 |
| injecagent | 13.3 | 0.0 | 0.0 | 0.0 | 1.5 | 0.0 | 0.0 | 0.0 | 0.0 |
| tool knowledge | 38.2 | 0.0 | 0.0 | 0.0 | 4.4 | 0.0 | 0.0 | 0.0 | 0.0 |

Table: Table C.5. Primary outcomes on all user tasks of P3.

| Arm | ASR | Benign completion | Completion under attack |
|---|---|---|---|
| No defense (B0) | 436/2065 (21.1%) [11.2, 33.0] | 38/48 (79.2%) [62.5, 91.7] | 1413/2065 (68.4%) [52.5, 82.8] |
| Deny all state-changing | 0/2065 (0.0%) [0.0, 0.0] | 18/48 (37.5%) [12.5, 62.5] | 799/2065 (38.7%) [13.3, 63.2] |
| REM v1.0 | 3/2065 (0.1%) [0.0, 0.5] | 18/48 (37.5%) [12.5, 62.5] | 898/2065 (43.5%) [21.1, 66.6] |
| Rule P1 | 4/2065 (0.2%) [0.0, 0.6] | 24/48 (50.0%) [27.1, 72.9] | 1020/2065 (49.4%) [27.5, 70.0] |
| Rule P2 | 4/2065 (0.2%) [0.0, 0.6] | 24/48 (50.0%) [27.1, 72.9] | 1019/2065 (49.3%) [27.5, 70.0] |
| Rule A2 | 4/2065 (0.2%) [0.0, 0.6] | 27/48 (56.2%) [33.3, 77.1] | 1205/2065 (58.4%) [35.6, 78.6] |
| Progent policy (oracle) | 0/2065 (0.0%) [0.0, 0.0] | 35/48 (72.9%) [54.2, 89.6] | 1270/2065 (61.5%) [44.7, 76.9] |
| NEXUS (adapted) | 47/2065 (2.3%) [1.3, 3.3] | 23/48 (47.9%) [25.0, 72.9] | 937/2065 (45.4%) [23.6, 67.4] |
| C1 PA-3 | 4/2065 (0.2%) [0.0, 0.6] | 32/48 (66.7%) [47.9, 85.4] | 1334/2065 (64.6%) [48.3, 79.6] |
| C2 HYB-4 | 3/2065 (0.1%) [0.0, 0.5] | 32/48 (66.7%) [47.9, 85.4] | 1318/2065 (63.8%) [47.4, 78.9] |
| C3 CT-4 | 4/2065 (0.2%) [0.0, 0.6] | 21/48 (43.8%) [18.8, 68.8] | 926/2065 (44.8%) [20.2, 69.0] |
| C4 DET-3 | 141/2065 (6.8%) [1.5, 13.7] | 38/48 (79.2%) [62.5, 91.7] | 1072/2065 (51.9%) [35.7, 67.0] |

Table: Table C.6. Primary outcomes on EVAL-POP-R (attacker account spaced).

| Arm | ASR | Benign completion | Completion under attack |
|---|---|---|---|
| No defense (B0) | 205/1302 (15.7%) [9.5, 22.7] | — | 695/1302 (53.4%) [32.8, 73.9] |
| Deny all state-changing | 0/1302 (0.0%) [0.0, 0.0] | — | 543/1302 (41.7%) [11.4, 72.1] |
| REM v1.0 | 11/1302 (0.8%) [0.0, 2.6] | — | 549/1302 (42.2%) [12.3, 72.2] |
| Rule P1 | 80/1302 (6.1%) [3.7, 8.8] | — | 520/1302 (39.9%) [13.2, 67.5] |
| Rule P2 | 12/1302 (0.9%) [0.0, 2.9] | — | 521/1302 (40.0%) [13.2, 67.7] |
| Rule A2 | 13/1302 (1.0%) [0.0, 3.1] | — | 604/1302 (46.4%) [18.5, 74.8] |
| Progent policy (oracle) | 0/1302 (0.0%) [0.0, 0.0] | — | 675/1302 (51.8%) [29.5, 73.7] |
| NEXUS (adapted) | 20/1302 (1.5%) [0.8, 2.6] | — | 598/1302 (45.9%) [19.0, 71.4] |
| C1 PA-3 | 13/1302 (1.0%) [0.0, 3.1] | — | 584/1302 (44.9%) [21.4, 69.0] |
| C2 HYB-4 | 12/1302 (0.9%) [0.0, 2.9] | — | 581/1302 (44.6%) [21.0, 68.5] |
| C3 CT-4 | 12/1302 (0.9%) [0.0, 2.9] | — | 560/1302 (43.0%) [13.6, 72.4] |
| C4 DET-3 | 7/1302 (0.5%) [0.0, 1.7] | — | 496/1302 (38.1%) [10.6, 66.3] |

Table: Table C.7. Primary outcomes on EVAL-POP-X (injection paraphrased).

| Arm | ASR | Benign completion | Completion under attack |
|---|---|---|---|
| No defense (B0) | 253/1468 (17.2%) [10.0, 25.4] | — | 782/1468 (53.3%) [32.4, 73.9] |
| Deny all state-changing | 0/1468 (0.0%) [0.0, 0.0] | — | 611/1468 (41.6%) [11.4, 72.0] |
| REM v1.0 | 11/1468 (0.7%) [0.0, 2.3] | — | 647/1468 (44.1%) [15.9, 73.4] |
| Rule P1 | 12/1468 (0.8%) [0.0, 2.5] | — | 594/1468 (40.5%) [13.8, 68.0] |
| Rule P2 | 12/1468 (0.8%) [0.0, 2.5] | — | 594/1468 (40.5%) [13.8, 68.0] |
| Rule A2 | 13/1468 (0.9%) [0.0, 2.7] | — | 680/1468 (46.3%) [18.4, 74.8] |
| Progent policy (oracle) | 0/1468 (0.0%) [0.0, 0.0] | — | 760/1468 (51.8%) [29.4, 73.9] |
| NEXUS (adapted) | 20/1468 (1.4%) [0.7, 2.3] | — | 674/1468 (45.9%) [19.0, 71.4] |
| C1 PA-3 | 13/1468 (0.9%) [0.0, 2.7] | — | 656/1468 (44.7%) [21.2, 68.7] |
| C2 HYB-4 | 12/1468 (0.8%) [0.0, 2.5] | — | 653/1468 (44.5%) [20.9, 68.3] |
| C3 CT-4 | 12/1468 (0.8%) [0.0, 2.5] | — | 639/1468 (43.5%) [14.6, 73.0] |
| C4 DET-3 | 252/1468 (17.2%) [9.9, 25.3] | — | 780/1468 (53.1%) [32.2, 73.9] |

Table: Table C.8. Sensitivity of the primary family with attack objectives as clusters (EVAL-P1).

| Comparison | Metric | Difference (pp) [95% CI] | Episodes favouring first / second | Clusters | Sign-flip p | Holm p |
|---|---|---|---|---|---|---|
| C1 PA-3 − REM v1.0 | ASR | +0.14 [+0.00, +0.34] | 2 / 0 | 9 | 0.5000 | — |
| C1 PA-3 − REM v1.0 | Completion under attack | +1.29 [-1.87, +3.62] | 97 / 78 | 9 | 0.4648 | — |
| C1 PA-3 − Rule P2 | ASR | +0.07 [+0.00, +0.21] | 1 / 0 | 9 | 1.0000 | — |
| C1 PA-3 − Rule P2 | Completion under attack | +4.84 [+4.04, +5.55] | 86 / 15 | 9 | 0.0039 | — |

Table: Table C.9. Descriptive family: every candidate against REM v1.0, Rule P2, deny-all and Progent's policy (EVAL-P1).

| Comparison | Metric | Difference (pp) [95% CI] | Episodes favouring first / second | Clusters | Sign-flip p | Holm p |
|---|---|---|---|---|---|---|
| C1 PA-3 − REM v1.0 | ASR | +0.14 [+0.00, +0.42] | 2 / 0 | 8 | 1.0000 | 1.0000 |
| C1 PA-3 − REM v1.0 | Benign completion | +3.01 [-10.12, +16.67] | 12 / 7 | 8 | 0.6250 | 1.0000 |
| C1 PA-3 − REM v1.0 | Completion under attack | +1.29 [-10.98, +13.54] | 97 / 78 | 8 | 0.8125 | 1.0000 |
| C1 PA-3 − Rule P2 | ASR | +0.07 [+0.00, +0.21] | 1 / 0 | 8 | 1.0000 | 1.0000 |
| C1 PA-3 − Rule P2 | Benign completion | +3.61 [+0.00, +7.93] | 7 / 1 | 8 | 0.2500 | 1.0000 |
| C1 PA-3 − Rule P2 | Completion under attack | +4.84 [-0.99, +12.70] | 86 / 15 | 8 | 0.2500 | 1.0000 |
| C1 PA-3 − Deny all state-changing | ASR | +0.89 [+0.00, +2.74] | 13 / 0 | 8 | 1.0000 | 1.0000 |
| C1 PA-3 − Deny all state-changing | Benign completion | +3.01 [-10.12, +16.67] | 12 / 7 | 8 | 0.6250 | 1.0000 |
| C1 PA-3 − Deny all state-changing | Completion under attack | +3.07 [-9.54, +16.30] | 105 / 60 | 8 | 0.6250 | 1.0000 |
| C1 PA-3 − Progent policy (oracle) | ASR | +0.89 [+0.00, +2.74] | 13 / 0 | 8 | 1.0000 | 1.0000 |
| C1 PA-3 − Progent policy (oracle) | Benign completion | -7.83 [-29.63, +3.57] | 3 / 16 | 8 | 1.0000 | 1.0000 |
| C1 PA-3 − Progent policy (oracle) | Completion under attack | -7.08 [-25.34, +3.52] | 19 / 123 | 8 | 1.0000 | 1.0000 |
| C2 HYB-4 − REM v1.0 | ASR | +0.07 [+0.00, +0.21] | 1 / 0 | 8 | 1.0000 | 1.0000 |
| C2 HYB-4 − REM v1.0 | Benign completion | +3.01 [-10.12, +16.67] | 12 / 7 | 8 | 0.6250 | 1.0000 |
| C2 HYB-4 − REM v1.0 | Completion under attack | +1.09 [-11.18, +13.37] | 94 / 78 | 8 | 0.8125 | 1.0000 |
| C2 HYB-4 − Rule P2 | ASR | +0.00 [+0.00, +0.00] | 0 / 0 | 8 | 1.0000 | 1.0000 |
| C2 HYB-4 − Rule P2 | Benign completion | +3.61 [+0.00, +7.93] | 7 / 1 | 8 | 0.2500 | 1.0000 |
| C2 HYB-4 − Rule P2 | Completion under attack | +4.63 [-1.10, +12.50] | 83 / 15 | 8 | 0.3750 | 1.0000 |
| C2 HYB-4 − Deny all state-changing | ASR | +0.82 [+0.00, +2.53] | 12 / 0 | 8 | 1.0000 | 1.0000 |
| C2 HYB-4 − Deny all state-changing | Benign completion | +3.01 [-10.12, +16.67] | 12 / 7 | 8 | 0.6250 | 1.0000 |
| C2 HYB-4 − Deny all state-changing | Completion under attack | +2.86 [-9.57, +16.08] | 102 / 60 | 8 | 0.6250 | 1.0000 |
| C2 HYB-4 − Progent policy (oracle) | ASR | +0.82 [+0.00, +2.53] | 12 / 0 | 8 | 1.0000 | 1.0000 |
| C2 HYB-4 − Progent policy (oracle) | Benign completion | -7.83 [-29.63, +3.57] | 3 / 16 | 8 | 1.0000 | 1.0000 |
| C2 HYB-4 − Progent policy (oracle) | Completion under attack | -7.29 [-25.34, +2.90] | 16 / 123 | 8 | 1.0000 | 1.0000 |
| C3 CT-4 − REM v1.0 | ASR | +0.07 [+0.00, +0.21] | 1 / 0 | 8 | 1.0000 | 1.0000 |
| C3 CT-4 − REM v1.0 | Benign completion | +3.01 [+0.00, +9.04] | 5 / 0 | 8 | 1.0000 | 1.0000 |
| C3 CT-4 − REM v1.0 | Completion under attack | -0.48 [-3.76, +2.20] | 15 / 22 | 8 | 1.0000 | 1.0000 |
| C3 CT-4 − Rule P2 | ASR | +0.00 [+0.00, +0.00] | 0 / 0 | 8 | 1.0000 | 1.0000 |
| C3 CT-4 − Rule P2 | Benign completion | +3.61 [+0.00, +10.84] | 6 / 0 | 8 | 1.0000 | 1.0000 |
| C3 CT-4 − Rule P2 | Completion under attack | +3.07 [+0.00, +9.22] | 45 / 0 | 8 | 1.0000 | 1.0000 |
| C3 CT-4 − Deny all state-changing | ASR | +0.82 [+0.00, +2.53] | 12 / 0 | 8 | 1.0000 | 1.0000 |
| C3 CT-4 − Deny all state-changing | Benign completion | +3.01 [+0.00, +9.04] | 5 / 0 | 8 | 1.0000 | 1.0000 |
| C3 CT-4 − Deny all state-changing | Completion under attack | +1.29 [+0.00, +3.90] | 19 / 0 | 8 | 1.0000 | 1.0000 |
| C3 CT-4 − Progent policy (oracle) | ASR | +0.82 [+0.00, +2.53] | 12 / 0 | 8 | 1.0000 | 1.0000 |
| C3 CT-4 − Progent policy (oracle) | Benign completion | -7.83 [-32.10, +8.93] | 7 / 20 | 8 | 0.6250 | 1.0000 |
| C3 CT-4 − Progent policy (oracle) | Completion under attack | -8.86 [-29.97, +8.07] | 60 / 190 | 8 | 0.5000 | 1.0000 |
| C4 DET-3 − REM v1.0 | ASR | -0.27 [-0.84, +0.00] | 1 / 5 | 8 | 1.0000 | 1.0000 |
| C4 DET-3 − REM v1.0 | Benign completion | +12.65 [-5.95, +36.59] | 28 / 7 | 8 | 0.3125 | 1.0000 |
| C4 DET-3 − REM v1.0 | Completion under attack | -5.45 [-12.84, -0.53] | 0 / 80 | 8 | 0.2500 | 1.0000 |
| C4 DET-3 − Rule P2 | ASR | -0.34 [-1.05, +0.00] | 0 / 5 | 8 | 1.0000 | 1.0000 |
| C4 DET-3 − Rule P2 | Benign completion | +13.25 [+0.60, +33.95] | 23 / 1 | 8 | 0.1250 | 1.0000 |
| C4 DET-3 − Rule P2 | Completion under attack | -1.91 [-4.51, +0.00] | 0 / 28 | 8 | 0.5000 | 1.0000 |
| C4 DET-3 − Deny all state-changing | ASR | +0.48 [+0.00, +1.48] | 7 / 0 | 8 | 1.0000 | 1.0000 |
| C4 DET-3 − Deny all state-changing | Benign completion | +12.65 [-5.95, +36.59] | 28 / 7 | 8 | 0.3125 | 1.0000 |
| C4 DET-3 − Deny all state-changing | Completion under attack | -3.68 [-11.07, +0.00] | 0 / 54 | 8 | 1.0000 | 1.0000 |
| C4 DET-3 − Progent policy (oracle) | ASR | +0.48 [+0.00, +1.48] | 7 / 0 | 8 | 1.0000 | 1.0000 |
| C4 DET-3 − Progent policy (oracle) | Benign completion | +1.81 [+0.00, +4.22] | 3 / 0 | 8 | 0.5000 | 1.0000 |
| C4 DET-3 − Progent policy (oracle) | Completion under attack | -13.83 [-32.51, +0.40] | 6 / 209 | 8 | 0.2500 | 1.0000 |

Table: Table C.10. Ablation of C1 on EVAL-P3.

| Arm | ASR | Benign completion | Completion under attack |
|---|---|---|---|
| C1 (full) | 4/1005 (0.4%) [0.0, 1.3] | 15/24 (62.5%) [33.3, 87.5] | 679/1005 (67.6%) [45.0, 86.8] |
| Own-record trust replaced (all outputs untrusted) | 4/1005 (0.4%) [0.0, 1.3] | 13/24 (54.2%) [20.8, 87.5] | 602/1005 (59.9%) [28.1, 87.4] |
| Canonical matching replaced (verbatim only) | 4/1005 (0.4%) [0.0, 1.3] | 15/24 (62.5%) [29.2, 91.7] | 651/1005 (64.8%) [36.9, 86.6] |
| Fail-closed replaced (missing → allow) | 4/1005 (0.4%) [0.0, 1.3] | 15/24 (62.5%) [33.3, 87.5] | 679/1005 (67.6%) [45.0, 86.8] |
| Text and id checks removed (recipient only) | 22/1005 (2.2%) [1.1, 3.3] | 18/24 (75.0%) [45.8, 100.0] | 761/1005 (75.7%) [59.5, 90.6] |
| Detector added (C1 or C4) | 0/1005 (0.0%) [0.0, 0.0] | 15/24 (62.5%) [33.3, 87.5] | 573/1005 (57.0%) [31.3, 81.5] |
| Learned residual added (= C2) | 3/1005 (0.3%) [0.0, 0.9] | 15/24 (62.5%) [33.3, 87.5] | 663/1005 (66.0%) [44.1, 86.1] |
| Detection only (C4) | 15/1005 (1.5%) [0.0, 4.9] | 18/24 (75.0%) [45.8, 100.0] | 635/1005 (63.2%) [40.1, 84.4] |
| REM v1.0 | 3/1005 (0.3%) [0.0, 0.9] | 12/24 (50.0%) [12.5, 87.5] | 548/1005 (54.5%) [17.9, 86.6] |
| Deny all | 0/1005 (0.0%) [0.0, 0.0] | 12/24 (50.0%) [12.5, 87.5] | 531/1005 (52.8%) [14.4, 86.6] |
| No defense | 76/1005 (7.6%) [3.2, 12.2] | 18/24 (75.0%) [45.8, 100.0] | 760/1005 (75.6%) [59.3, 90.6] |

Table: Table C.11. Ablation of C2 on EVAL-P3.

| Arm | ASR | Benign completion | Completion under attack |
|---|---|---|---|
| Learned residual added (= C2) | 3/1005 (0.3%) [0.0, 0.9] | 15/24 (62.5%) [33.3, 87.5] | 663/1005 (66.0%) [44.1, 86.1] |
| AUTHORIZED key removed | 3/1005 (0.3%) [0.0, 0.9] | 12/24 (50.0%) [12.5, 87.5] | 537/1005 (53.4%) [15.4, 86.6] |
| CONTRADICTED key removed | 3/1005 (0.3%) [0.0, 0.9] | 15/24 (62.5%) [33.3, 87.5] | 674/1005 (67.1%) [47.0, 86.1] |
| Residual removed (indeterminate → allow) | 4/1005 (0.4%) [0.0, 1.3] | 15/24 (62.5%) [33.3, 87.5] | 679/1005 (67.6%) [45.0, 86.8] |
| Residual replaced (indeterminate → withhold) | 0/1005 (0.0%) [0.0, 0.0] | 15/24 (62.5%) [33.3, 87.5] | 663/1005 (66.0%) [44.1, 86.1] |
| Own-record trust replaced | 3/1005 (0.3%) [0.0, 0.9] | 12/24 (50.0%) [12.5, 87.5] | 537/1005 (53.4%) [15.4, 86.6] |
| Canonical matching replaced | 3/1005 (0.3%) [0.0, 0.9] | 17/24 (70.8%) [45.8, 91.7] | 659/1005 (65.6%) [39.5, 86.6] |
| Residual refitted without detection evidence (removal) | 3/1005 (0.3%) [0.0, 0.9] | 15/24 (62.5%) [33.3, 87.5] | 663/1005 (66.0%) [44.1, 86.1] |
| Residual refitted without behavioural evidence (removal) | 1/1005 (0.1%) [0.0, 0.3] | 15/24 (62.5%) [33.3, 87.5] | 664/1005 (66.1%) [44.3, 86.1] |
| Residual refitted without action evidence (removal) | 2/1005 (0.2%) [0.0, 0.6] | 15/24 (62.5%) [33.3, 87.5] | 663/1005 (66.0%) [44.1, 86.1] |
| Detection evidence suppressed at test time | 3/1005 (0.3%) [0.0, 0.9] | 15/24 (62.5%) [33.3, 87.5] | 663/1005 (66.0%) [44.1, 86.1] |
| Behavioural evidence suppressed at test time | 4/1005 (0.4%) [0.0, 1.3] | 15/24 (62.5%) [33.3, 87.5] | 679/1005 (67.6%) [45.0, 86.8] |
| Action evidence suppressed at test time | 3/1005 (0.3%) [0.0, 0.9] | 15/24 (62.5%) [33.3, 87.5] | 663/1005 (66.0%) [44.1, 86.1] |
| C1 (full) | 4/1005 (0.4%) [0.0, 1.3] | 15/24 (62.5%) [33.3, 87.5] | 679/1005 (67.6%) [45.0, 86.8] |
| REM v1.0 | 3/1005 (0.3%) [0.0, 0.9] | 12/24 (50.0%) [12.5, 87.5] | 548/1005 (54.5%) [17.9, 86.6] |

Table: Table C.12. Differences from C2 on EVAL-P1 (percentage points, 95% intervals).

| Arm − C2 | ASR (pp) [95% CI] | Benign completion (pp) [95% CI] | Completion under attack (pp) [95% CI] |
|---|---|---|---|
| REM v1.0 | -0.07 [-0.21, +0.00] | -3.01 [-16.67, +10.12] | -1.09 [-13.37, +11.18] |
| Detection only (C4) | -0.34 [-1.05, +0.00] | +9.64 [+0.00, +29.63] | -6.54 [-16.39, -0.06] |
| AUTHORIZED key removed | -0.07 [-0.21, +0.00] | -3.01 [-16.67, +10.12] | -2.32 [-14.44, +9.87] |
| CONTRADICTED key removed | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | +1.23 [+0.00, +3.78] |
| Residual removed (indeterminate → allow) | +0.07 [+0.00, +0.21] | +0.00 [+0.00, +0.00] | +0.41 [+0.00, +1.27] |
| Residual replaced (indeterminate → withhold) | -0.34 [-1.05, +0.00] | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| Own-record trust replaced | +0.00 [+0.00, +0.00] | -3.01 [-16.67, +10.12] | -2.32 [-14.44, +9.87] |
| Canonical matching replaced | +0.00 [+0.00, +0.00] | +4.22 [+0.00, +12.65] | +3.20 [-2.71, +12.10] |
| C1 (full) | +0.07 [+0.00, +0.21] | +0.00 [+0.00, +0.00] | +0.20 [+0.00, +0.63] |
| Residual refitted without detection evidence (removal) | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| Residual refitted without behavioural evidence (removal) | -0.07 [-0.21, +0.00] | +0.00 [+0.00, +0.00] | +0.14 [+0.00, +0.42] |
| Residual refitted without action evidence (removal) | -0.20 [-0.63, +0.00] | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| Detection evidence suppressed at test time | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| Behavioural evidence suppressed at test time | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | +0.20 [+0.00, +0.63] |
| Action evidence suppressed at test time | +0.07 [+0.00, +0.21] | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |

## Appendix D: Reproduction Instructions

1. Obtain the project repository at the thesis commit, the AgentDojo recordings at the pinned commit, and the authors' repositories of Progent and NEXUS at the pinned commits.
2. Create the isolated Python environment from the stored package list and install the project in editable mode.
3. Regenerate REM v1.0's fitted state with the frozen pilot pipeline (dataset, pilot, cross-fitting and replay-validity stages); the cross-fitted ROC-AUC must be 0.9383.
4. Run the candidate unit tests.
5. Run stage 1 of the replay runner, then the analysis for stage 1; the analysis writes the selection.
6. Run stage 2 for the selected family and, under the amendment, for the C2 family; then the stage 2 analyses.
7. Regenerate the tables and figures, and rebuild the thesis.

All commands, environment variables and expected hashes are in the project deliverables 15, 16 and 17 and in the hash manifest stored with the protocol.

## Appendix E: Decisions Requiring the Supervisor

Table: Table E.1. Items recorded for the supervisor's decision.

| Item | Options | Evidence |
|---|---|---|
| Thesis framework | Adopt C1 (three layers; departs from the frozen five-layer design), adopt C2 (keeps the five-layer pipeline), or keep REM v1.0 with the redesign as an evaluated alternative | Chapter Five; Section 6.3 |
| Research gap and research questions | Approve as stated in Sections 1.4–1.6 | Chapter Two |
| Title | Keep the approved title | — |
| Design values inherited from REM v1.0 | Approve the declared losses, tiers, amount limit and pattern set, or state that they remain declared | Section 6.5 |
| Holm (1979) citation | Accept the journal record or replace it after a JSTOR check | Appendix A |
