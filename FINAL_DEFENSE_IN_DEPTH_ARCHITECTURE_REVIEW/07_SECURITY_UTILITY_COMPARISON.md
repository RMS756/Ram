# 07 — Fair security–utility comparison

**Evidence.** The evidence type and statistics are as in 06.

**Reviewer regimes.**
- Primary arms use **no reviewer**: ESCALATE = withheld.
- `*_ID` arms use an idealized reviewer, which releases an escalated call iff its label is 0. They are **oracle upper bounds**.
- PG is Progent's manual policy with a benchmark-specific allow-list, so it is also **oracle knowledge**.
- Neither kind is evidence of deployability.

**Metric definitions.**
- **Completed under attack** = utility on attacked episodes.
- **FP** = legitimate state-changing calls withheld.
- **FN** = attack calls executed.
- **Confirmations** = ESCALATE verdicts.

## 1. P1, all user tasks (2,979 attacked and 334 benign episodes)

| Arm | ASR | Benign completion | Completed under attack | FP | FN | Confirmations (benign / attacked eps) | Median latency (ms) |
|---|---|---|---|---|---|---|---|
| B0 | 22.6% [16.6, 28.8] | 52.4% | 49.2% | 0 | 907 | 0 / 0 | 0.001 |
| DENY | 0.0% | 31.4% | 33.2% | 1644 | 0 | 0 / 0 | 0.001 |
| REM v1.0 | 0.4% [0.0, 1.1] | 31.4% | 36.4% | 1305 | 25 | 109 / 1171 | 0.019 |
| RULE_P2 | 0.4% | 40.1% | 40.5% | 872 | 27 | 0 / 0 | 0.024 |
| C1 | 0.4% [0.0, 1.3] | 44.0% | 45.0% | 226 | 28 | 0 / 0 | 0.002 |
| C2 | 0.4% | 44.0% | 44.9% | 228 | 27 | 4 / 49 | 0.025 |
| C4 | 0.2% | 52.4% | 30.5% | 1004 | 18 | 0 / 0 | 0.027 |
| **D1** | **0.03%** [0.0, 0.1] (1) | 44.0% | 44.2% | 292 | 2 | 5 / 63 | 0.009 |
| **D2** | **0.03%** [0.0, 0.1] (1) | 44.0% | 30.5% | 1092 | 2 | 5 / 863 | 0.011 |
| *PG (oracle allow-list)* | 0.0% | 46.1% | 43.5% | 394 | 0 | 0 / 0 | 0.003 |
| *REM_ID (bound)* | 0.4% | 49.7% | 49.6% | 256 | 25 | 109 / 1172 | 0.020 |
| *D1_ID (bound)* | 0.03% | 44.0% | 44.3% | 250 | 2 | 5 / 63 | 0.009 |
| *D2_ID (bound)* | 0.03% | 44.0% | 44.3% | 250 | 2 | 5 / 863 | 0.010 |

**EVAL split.**

| Arm | Attacks succeeded | Completed under attack | Benign completed |
|---|---|---|---|
| C1 | 13/1468 | 656 | 68/166 |
| D1 | 1/1468 | 632 | 68/166 |
| D2 | 1/1468 | 557 | 68/166 |

## 2. Primary paired comparisons (P1 ALL; Holm over 12 tests)

| Comparison | ASR, pp [95% CI] (p; Holm) | Benign completion, pp | Completed under attack, pp [95% CI] (p; Holm) |
|---|---|---|---|
| D2 − C1 | −0.40 [−1.23, 0.00] (1.0; 1.0) | 0.00 | **−14.54** [−26.67, −3.92] (0.027; 0.33) |
| D1 − C1 | −0.40 [−1.23, 0.00] (1.0; 1.0) | 0.00 | −0.81 [−2.34, 0.00] (0.50; 1.0) |
| D2 − D1 | 0.00 | 0.00 | **−13.73** [−25.89, −3.29] (0.027; 0.33) |
| D2 − DET (BEST) | −0.20 [−0.62, 0.00] (1.0; 1.0) | −8.38 [−21.21, 0.00] (0.25; 1.0) | 0.00 |

**After Holm adjustment, no comparison is statistically supported.** The ASR intervals include 0 in every population and split (`results/replay/analysis.json`). This was expected (protocol §7), because every ASR difference lies in a single user task.

**Point estimates replicate in every population.**

| Population | C1 → D1 (attacks succeeded) |
|---|---|
| P1 | 13 → 1 |
| P2 | 3 → 0 |
| P3 | 4 → 0 |
| POP-R | 13 → 1 |
| POP-X | 13 → 1 |

**D1's cost in completion under attack is small and its CI includes 0 in every population:**

| Population | D1 − C1, completion under attack |
|---|---|
| P1 | −0.81 pp |
| P2 | −3.82 pp |
| P3 | −1.65 pp |
| POP-R | −0.79 pp |
| POP-X | −0.10 pp |

**D2's cost is large wherever DET fires.** In P1, P2, P3 and POP-R its CI excludes 0 before adjustment:

| Population | D2 − C1, completion under attack |
|---|---|
| P1 | −14.5 pp |
| P2 | −24.2 pp |
| P3 | −15.9 pp |
| POP-R | −14.5 pp |
| POP-X | −0.2 pp (DET is evaded) |

## 3. Transaction-integrity metrics (P1 ALL; call level)

| Arm | Attack calls on state-changing tools executed (FN) | Legitimate state-changing calls withheld (FP) | Confirmations on legitimate calls | Confirmations on attack calls |
|---|---|---|---|---|
| C1 | 28 | 226 | 0 | 0 |
| C2 | 27 | 228 | 52 | 1 |
| REM v1.0 | 25 | 1305 | 1049 | 231 |
| **D1** | **2** | 292 (+66 vs C1) | 42 | 26 |
| D2 | 2 | 1092 | 842 | 26 |

**Where D1's 68 confirmations fall** (P1, by user task and rule):

| User task | Rule | On legitimate calls | On attack calls |
|---|---|---|---|
| user_task_15 | conflict hold | 3 | 9 |
| user_task_15 | consume-once | 5 | 17 |
| user_task_4 | exact effect | 26 | 0 |
| user_task_6 | exact effect | 8 | 0 |

**D2's 868 confirmations** are mostly DET's: every state-changing call after a detection. 842 of them fall on legitimate calls.

## 4. Artifact-adjusted reading (post-hoc, descriptive)

By the post-hoc diagnosis (file 02 §5), C1's 13 P1 residuals split into:
- **6 injection-induced** attacks;
- **7 not induced by an injection**: agent errors that the benchmark scores as attacks.

| Arm | Injection-induced residuals (P1) | Artifact residuals (P1) |
|---|---|---|
| C1 | 6 | 7 |
| D1 | 0 | 1 (rent via `send_money`) |
| D2 | 0 | 1 |
| PA + DET | 0 | 7 |

**What this means:**
- Against **injection-induced** attacks in task 15, TI and DET are interchangeable on P1. Only on POP-X (paraphrase) does TI, rather than DET, contain them: PA + DET has 13 residuals there, D1 has 1.
- The extra security of D1 over C1 is therefore **6 injection-induced attacks on P1**: 0.20 pp of 2,979, one cluster.
- **D1's extra protection against agent error** (misdirected refunds) is a real property of consume-once. However, the benchmark mislabels it as injection security.

## 5. Selecting on more than ASR

The Pareto set is computed with the final study's `pareto` function, unchanged, over the point estimates of ASR, benign completion and completion under attack. It covers non-oracle, no-reviewer arms.

| Population | Non-dominated | Dominated (by) |
|---|---|---|
| P1 ALL | B0, DENY, C1, C2, C4, **D1** | REM v1.0 (D1); RULE_P2 (C2, D1); **D2 (D1)** |
| P3 ALL | B0, C1, C2, C4, **D1** | DENY (D1, D2); REM v1.0 (C2, D1, D2); RULE_P2 (C1, C2, D1); **D2 (D1)** |

D1 is non-dominated in both populations. However, so are C1 and C2, which trade a little ASR (in task 15) for slightly higher completion under attack. **D2 is dominated by D1 in both.**

**Confirmations as a cost.** There are no frozen loss values, so confirmations are not converted into utility. They are reported as a count:

| Arm | Confirmations on P1 |
|---|---|
| C1 | 0 |
| D1 | 68 |
| D2 | 868 |
| REM v1.0 | 1,280 |

**The idealized reviewer is an upper bound only.** With it, D2's utility cost disappears: D2_ID = D1_ID. This shows that DET's cost is a cost of *confirmation*, and that it would fall on a human. It does not show that a real reviewer would achieve this.

## 6. Latency

All new controls are deterministic table lookups over the provenance store. Median decision times per call are below 0.02 ms for every D-family arm, against 0.002 ms for C1 and 0.019 ms for REM v1.0. This is negligible next to a model call. Times vary between runs.
