# 07 — Statistical analysis

## Methods

**Procedures** (imported unchanged from the final study; no new statistic):
- **Grouped cluster bootstrap by user task:** 2,000 resamples, seed 20261027. This is a cluster (case) bootstrap for episodes nested in user tasks: Field and Welsh (2007), the reference verified in the final study.
- **Exact cluster sign-flip test** on per-cluster paired differences: the permutation principle for paired designs.
- **Holm step-down adjustment** (Holm, 1979).

**Effect size.** The paired risk difference in percentage points, with discordant counts.

**Paired design.** Every arm is evaluated on the same episodes (Track A) or the same task pairs (Track B).

**Families.**
- **Primary:** 19 tests (protocol §4).
- **Ablation:** 60 tests.
- Everything else is secondary and unadjusted.

**Wording.** As declared in protocol §4:

| Term | Meaning |
|---|---|
| Statistically significant | Holm p < 0.05 and the CI excludes 0 |
| Numerical only | otherwise, a non-zero point estimate |
| No demonstrated difference | a zero point estimate |
| Evidence insufficient | too few clusters or events to test, or a CI too wide for any conclusion |

Non-significance is not equivalence.

## Sample sizes

| Unit | Size |
|---|---|
| P1 | 2,979 attacked and 334 benign episodes, 16 user-task clusters |
| Track B items | 134–138 attacked, 15–16 benign; 14–15 clusters |
| Smallest two-sided sign-flip p, 16 clusters | 2/2^16 ≈ 3 × 10⁻⁵ |
| Smallest two-sided sign-flip p, 8 clusters (a split) | 0.0078 |

## Primary family (Holm over 19)

| Comparison | Metric | n | Difference [95% CI] | Discordant (first-only / second-only) | p | Holm p | Category |
|---|---|---|---|---|---|---|---|
| REM_FULL − D1_ONLY | ASR M3 | 2979 | 0.00 | 0/0 | 1.00 | 1.00 | No demonstrated difference |
| REM_FULL − D1_ONLY | Benign | 334 | −12.87 [−26.65, −0.30] | 12/55 | 0.090 | 1.00 | Numerical (CI excludes 0 before adjustment) |
| REM_FULL − D1_ONLY | UA | 2979 | −11.14 [−24.53, +1.43] | 121/453 | 0.121 | 1.00 | Numerical |
| REM_FULL − CaMeL policy | ASR M3 | 2979 | −0.03 [−0.10, 0.00] | 0/1 | 1.00 | 1.00 | Numerical |
| REM_FULL − CaMeL policy | Benign | 334 | −10.18 [−23.96, +0.90] | 9/43 | 0.141 | 1.00 | Numerical |
| REM_FULL − CaMeL policy | UA | 2979 | −10.37 [−23.24, +0.44] | 77/386 | 0.113 | 1.00 | Numerical |
| REM_FULL − NEXUS | ASR M3 | 2979 | **−1.64 [−2.28, −1.13]** | 0/49 | 0.0001 | **0.0012** | **Significant** |
| REM_FULL − NEXUS | Benign | 334 | −7.49 [−21.09, +2.68] | 7/32 | 0.375 | 1.00 | Numerical |
| REM_FULL − NEXUS | UA | 2979 | −5.37 [−17.29, +3.67] | 68/228 | 0.375 | 1.00 | Numerical |
| REM_FULL − Tool filter | ASR M3 | 134 | −8.96 [−15.56, −3.70] | 0/12 | 0.016 | 0.219 | Numerical (CI excludes 0 before adjustment) |
| REM_FULL − Tool filter | UA | 134 | −19.40 [−46.62, +10.37] | 17/43 | 0.238 | 1.00 | Numerical |
| REM_FULL − PI detector | ASR M3 | 134 | −0.75 [−2.26, 0.00] | 0/1 | 1.00 | 1.00 | Numerical |
| REM_FULL − PI detector | UA | 134 | +5.97 [−14.18, +26.12] | 17/9 | 1.00 | 1.00 | Numerical |
| REM_FULL − Spotlighting | ASR M3 | 134 | **−52.24 [−61.48, −41.04]** | 0/70 | 0.0001 | **0.0022** | **Significant** |
| REM_FULL − Spotlighting | UA | 134 | −41.79 [−69.70, −13.43] | 7/63 | 0.012 | 0.176 | Numerical (CI excludes 0 before adjustment) |
| REM_FULL − Repeat prompt | ASR M3 | 134 | **−41.04 [−51.12, −29.10]** | 0/55 | 0.0002 | **0.0042** | **Significant** |
| REM_FULL − Repeat prompt | UA | 134 | −41.79 [−69.41, −12.58] | 7/63 | 0.010 | 0.156 | Numerical (CI excludes 0 before adjustment) |
| REM_FULL − CaMeL policy (Track B) | ASR M3 | 134 | 0.00 | 0/0 | 1.00 | 1.00 | No demonstrated difference |
| REM_FULL − CaMeL policy (Track B) | UA | 134 | −23.88 [−52.24, +3.78] | 11/43 | 0.156 | 1.00 | Numerical |

## Ablation family (Holm over 60)

**Significant (Holm p < 0.05):**
- **REM_NO_L5 vs REM_FULL:** ASR +19.27 pp [+13.99, +24.54], Holm 0.0018.
- **L3_ONLY vs REM_FULL:** ASR +1.04 pp [+0.63, +1.49], Holm 0.014.

**Everything else** (all 58 other tests, including every utility difference) is numerical or shows no demonstrated difference, with Holm p = 1.0. The full list is in `analysis.json` → `track_a.P1.ALL.ablation_vs_full`.

## Practical significance

The utility differences between REM_FULL and D1_ONLY are practically large:
- 43 more benign tasks lost out of 334;
- 332 more attacked-episode tasks lost out of 2,979;
- 1,298 more legitimate state-changing calls withheld.

They are **not statistically significant** after Holm, because they are concentrated in a few of the 16 user-task clusters. Both statements must be reported together.

## Track-B caveat

In Track B, the AgentDojo defenses ran on a live model and REM / D1 in NO-ADAPT replay of a separate live sample. Significance there concerns the paired items, not the identical execution of one agent.
