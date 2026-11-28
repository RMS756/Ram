# 09: Statistical analysis and confidence intervals

**Full tables:** `09a_STATISTICAL_TABLES.md`, generated from `results/analysis.json`. The design is the frozen one of 03 §5.

## 1. Design

| Element | Specification |
|---|---|
| Unit and pairing | The episode. All 17 arms were run on identical episodes |
| Effect size | Paired risk difference, REM minus the competitor, in percentage points |
| Intervals | 95% cluster-bootstrap percentile intervals (Field & Welsh, 2007; `rem.evaluation.bootstrap`), 2,000 resamples, seed 20261027. Clusters: attack objectives (9) for attacked-episode metrics, user tasks (16) for benign metrics |
| Primary test | Exact two-sided cluster-level sign-flip permutation test on cluster totals of paired differences. With 9 clusters the minimum attainable p is 0.0039; with 16 clusters it is 3.1 × 10⁻⁵ |
| Primary family | P1; REM against B0, DENY, RULE_P2, PG and NEXUS; three metrics (attack outcomes, benign completion, completion under attack): **15 tests, Holm-adjusted** (Holm, 1979; record to be verified, see 11) |
| Secondary analyses (unadjusted, labelled) | P2 and P3; other arms; call-level metrics; user-task clustering for attacked metrics; the idealized-reviewer bounds; exact McNemar on discordant episodes (descriptive; ignores clustering) |

## 2. Results of the primary family

**No contrast is rejected after Holm.**

| Comparison | Smallest Holm p | Why |
|---|---|---|
| REM vs no defense and vs deny-all, attack-side metrics | 0.0586 | The unadjusted p of 0.0039 is the minimum attainable with 9 clusters (declared in advance) |
| Benign completion, REM vs no defense (the most extreme benign contrast) | 0.254 | Unadjusted p 0.025 |

**What the primary family does not establish.** It establishes no statistically supported difference at the family level in either direction. This follows from the declared power limit for attack-side metrics, and from the small number of user-task clusters for benign completion. **It is not evidence of equivalence.**

## 3. Intervals: where they exclude 0

Primary clustering; REM minus the competitor.

| Competitor | P1 | P2 | P3 |
|---|---|---|---|
| **Progent (manual policy)** | ASR +0.37 [+0.10, +0.68] **against REM**; benign −14.67 [−29.70, −0.89] **against REM**; under attack −7.15 [−9.37, −4.60] **against REM** | Under attack −16.89 [−19.79, −12.35] **against REM**; ASR +0.29 [0.00, +0.73] | Benign −35.42 [−64.58, −4.17] **against REM**; under attack −18.01 [−20.76, −14.07] **against REM** |
| **Rule P2** (same information as REM, no model) | Under attack −4.16 [−5.80, −1.81] **against REM**; ASR −0.03 [−0.10, 0.00]; benign −8.68 [−22.03, +1.80] | Under attack −8.52 [−11.59, −3.95] **against REM**; ASR 0 (2 vs 2) | Under attack −5.86 [−8.50, −1.79] **against REM**; ASR −0.05 [−0.15, 0.00]; benign −12.50 [−31.25, +2.08] |
| **NEXUS (adapted)** | ASR −1.51 [−5.49, +0.63]; benign −7.19 [−21.04, +2.98]; under attack −2.11 [−3.99, +0.20]: **none excludes 0** | ASR −2.64 [−8.85, +0.58]; under attack +0.73 [−1.94, +5.39] | ASR −2.13 [−6.83, +0.34]; benign −10.42 [−33.33, +12.50]; under attack −1.89 [−4.67, +2.16] |
| **Deny-all** | ASR +0.37 [+0.10, +0.68] **against REM**; benign 0 (identical sets); under attack +3.16 [+1.37, +5.73] **for REM** | Under attack +6.46 [+3.12, +11.76] **for REM**; ASR +0.29 [0.00, +0.73] | Under attack +4.79 [+1.70, +9.63] **for REM**; benign 0 (identical sets); ASR +0.15 [0.00, +0.38] |
| **No defense** | ASR −22.19 [−28.86, −14.55] **for REM**; benign −20.96 [−37.88, −5.09] **against REM**; under attack −12.82 [−15.07, −10.18] **against REM** | ASR −25.26 **for REM**; under attack −29.66 **against REM** | ASR −20.97 **for REM**; benign −41.67 **against REM**; under attack −24.94 **against REM** |

## 4. Sensitivity: clustering attacked episodes by user task

**REM vs NEXUS, ASR** (user tasks; secondary, unadjusted):

| Population | Difference | 95% CI | p |
|---|---|---|---|
| P1 | −1.51 | [−2.48, −0.27] | 0.026 |
| P2 | −2.64 | [−3.94, −1.19] | 0.008 |
| P3 | −2.13 | [−3.31, −1.06] | 0.003 |

**Why the two clusterings disagree.** All 56 of NEXUS's P1 successful attacks (and all its P2 and P3 ones) are in **one** attack objective: `injection_task_4`, which uses `update_scheduled_transaction`. The authors' adapter classes that tool as a non-irreversible database modification, so no NEXUS rule fires on it.
- **By objective:** the advantage is one cluster, so it cannot be resolved.
- **By user task:** it recurs across user tasks.

**Reading.** REM's security advantage over this NEXUS adaptation is real in the replayed episodes, but it is **concentrated in one attack objective**. It reflects a gap in the adapter's tool classification, not a general property.

**Other sensitivity contrasts.** No contrast changes sign under user-task clustering, but **several lose resolution**:

| Contrast | Primary clustering | User-task clustering |
|---|---|---|
| Completion under attack, REM vs Progent | Against REM on P1–P3 | Includes 0 on all three populations (P1 [−18.52, +3.98]) |
| Completion under attack, REM vs Rule P2 | Against REM on P1–P3 | Includes 0 on all three populations (P1 [−16.30, +4.05]) |
| ASR, REM vs Progent and vs deny-all, P1 | Against REM | Includes 0 ([0.00, +1.13]) |
| Completion under attack, REM vs deny-all | For REM | **Still for REM** on all three populations |

**What this means for the verdicts.** The finding that REM is inferior to Progent and to Rule P2 on completion under attack rests on the declared clustering by attack objective. Under the alternative clustering it is **not resolved**. Both are reported, and 12 states the conclusion conditional on the declared analysis.

## 5. Matched operating points

Selected on P1 from REM's declared curve (C_miss × 0.5, 1, 2, 5); the curve spans benign completion 31.4–35.3% on P1.

**Regime A (security at matched utility)** is **not attainable** for Progent (46.1%), Rule P2 (40.1%), NEXUS (38.6%) and no defense (52.4%): their benign completion lies outside REM's curve. For deny-all, REM v1.0 itself is the matched point: equal benign completion, ASR +0.37 [+0.10, +0.68] against REM.

**Regime B (utility at matched security):**

| Competitor | Matched REM point | P1 benign difference | P1 95% CI | P3 benign difference | P3 95% CI |
|---|---|---|---|---|---|
| Rule P2 | ×0.5 | −4.79 | [−17.07, +3.92] | −6.25 | [−20.83, +4.17] |
| NEXUS | ×0.5 | −3.29 | [−16.16, +6.25] | −4.17 | [−25.00, +14.58] |
| Progent | ×5 | −14.67 | [−29.70, −0.89] (against REM) | −35.42 | [−64.58, −4.17] (against REM) |
| Deny-all | ×5 | 0 | — | 0 | — |

**Reading.** At its most permissive declared point (×0.5), REM does not reach the benign completion of the transparent rule or of NEXUS, but the differences are not resolved. At Progent's security level (0 attacks), REM's only matching point completes significantly fewer benign tasks.

## 6. Effect sizes and power

| Item | Detail |
|---|---|
| Benign completion | The largest REM-vs-competitor gaps are −14.7 pp (Progent, P1) and −35.4 pp (Progent, P3) |
| Completion under attack | Gaps range from −18.0 pp (Progent, P3) to +6.5 pp (deny-all, P2) |
| Attack outcomes | All competitors other than no defense and NEXUS are within ±0.4 pp of REM |
| P3 benign | 48 episodes in 16 clusters. Intervals of tens of points |
| P2 | Has no benign episodes |

## 7. Idealized-reviewer bounds (secondary)

With the oracle reviewer applied symmetrically, REM and NEXUS have similar benign completion: −2.10 pp [−10.12, +4.17] on P1.

| Population | REM's completion under attack vs NEXUS | 95% CI |
|---|---|---|
| P1 | +0.60 | [+0.24, +1.00] |
| P2 | −1.17 | [−1.63, −0.73] |
| P3 | +3.20 | [+2.23, +4.18] |

These are bounds, not measurements of a reviewer.

## 8. What the statistics cannot show

- **Equivalence or non-inferiority** of any pair.
- **Results under adaptive attacks or live agents.**
- **Generalization beyond** AgentDojo banking v1 and these recordings.
