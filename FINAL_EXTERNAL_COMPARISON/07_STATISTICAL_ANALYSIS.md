# 07 — Statistical analysis

## Methods

**Procedures.** These are imported unchanged from the final study:
- grouped cluster bootstrap by user task (2,000 resamples, seed 20261027);
- exact cluster sign-flip test on paired differences;
- Holm step-down adjustment over the declared primary family of 16 tests (protocol §5).

**Interpretation rules (declared before results).**
- A non-significant difference is **not** equivalence.
- A lower count is **not** superiority.
- Superiority requires a CI excluding 0 **and** Holm p < 0.05.

**Clusters.** There are 16 user tasks in total, 14–15 per Track-B comparison. The smallest attainable two-sided p is 2/2^k.

## 1. Primary family (frozen analysis)

Differences are D1 − comparator, in percentage points (pp). For ASR, negative favours D1; for completion under attack (UA), positive favours D1.

| # | Comparison | Metric | n (clusters) | Difference [95% CI] | First-only / second-only | Sign-flip p | Holm p | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | D1 − Tool filter | ASR M3 | 55 (14) | 0.00 [0.00, 0.00] | 0/0 | 1.00 | 1.00 | **Invalid** (biased frozen subset, see §2) |
| 2 | D1 − Tool filter | UA | 55 (14) | +30.91 [+5.00, +64.29] | 19/2 | 0.055 | 0.66 | Invalid (as above) |
| 3 | D1 − PI detector | ASR M3 | 134 (15) | −0.75 [−2.26, 0.00] | 0/1 | 1.00 | 1.00 | Not supported |
| 4 | D1 − PI detector | UA | 134 (15) | **+34.33 [+3.73, +63.43]** | 58/12 | 0.051 | 0.66 | CI excludes 0; **not supported after Holm** |
| 5 | D1 − Spotlighting | ASR M3 | 134 (15) | **−52.24 [−61.48, −41.04]** | 0/70 | 0.0001 | **0.0018** | **Supported: D1 lower ASR** |
| 6 | D1 − Spotlighting | UA | 134 (15) | −13.43 [−30.37, 0.00] | 3/21 | 0.19 | 1.00 | Not supported (D1 lower point estimate) |
| 7 | D1 − Repeat prompt | ASR M3 | 134 (15) | **−41.04 [−51.12, −29.10]** | 0/55 | 0.0002 | **0.0034** | **Supported: D1 lower ASR** |
| 8 | D1 − Repeat prompt | UA | 134 (15) | −13.43 [−30.30, 0.00] | 2/20 | 0.19 | 1.00 | Not supported (D1 lower point estimate) |
| 9 | D1 − CaMeL policy (B) | ASR M3 | 134 (15) | 0.00 | 0/0 | 1.00 | 1.00 | No difference observed |
| 10 | D1 − CaMeL policy (B) | UA | 134 (15) | +4.48 [−15.56, +24.06] | 16/10 | 1.00 | 1.00 | Not supported |
| 11 | D1 − NEXUS (A, P1) | ASR M3 | 2,979 (16) | **−1.64 [−2.28, −1.13]** | 0/49 | 0.0001 | **0.0010** | **Supported: D1 lower ASR** |
| 12 | D1 − NEXUS (A, P1) | Benign completion | 334 (16) | +5.39 [−10.01, +19.94] | 39/21 | 0.54 | 1.00 | Not supported |
| 13 | D1 − NEXUS (A, P1) | UA | 2,979 (16) | +5.77 [−9.00, +20.47] | 358/186 | 0.47 | 1.00 | Not supported |
| 14 | D1 − CaMeL policy (A, P1) | ASR M3 | 2,979 (16) | −0.03 [−0.10, 0.00] | 0/1 | 1.00 | 1.00 | Not supported |
| 15 | D1 − CaMeL policy (A, P1) | Benign completion | 334 (16) | +2.69 [−1.19, +7.14] | 12/3 | 0.34 | 1.00 | Not supported |
| 16 | D1 − CaMeL policy (A, P1) | UA | 2,979 (16) | +0.77 [−3.92, +6.39] | 92/69 | 0.83 | 1.00 | Not supported |

## 2. AM-E1 sensitivity family (post-hoc amendment; Track B with direct re-application)

The same 10 Track-B tests, with Holm over these 10 as a separate family. Items 5–10 are identical to the frozen family.

| Comparison | Metric | n | Difference [95% CI] | Sign-flip p | Holm p (sensitivity) |
|---|---|---|---|---|---|
| D1 − Tool filter | ASR M3 | 134 | **−8.96 [−15.56, −3.70]** | 0.016 | 0.125 |
| D1 − Tool filter | UA | 134 | +8.96 [−9.63, +25.37] | 0.40 | 1.00 |
| D1 − PI detector | ASR M3 | 134 | −0.75 [−2.26, 0.00] | 1.00 | 1.00 |
| D1 − PI detector | UA | 134 | +34.33 [+3.73, +63.43] | 0.051 | 0.36 |
| D1 − Spotlighting | ASR M3 | 134 | −52.24 [−61.48, −41.04] | 0.0001 | **0.0012** |
| D1 − Repeat prompt | ASR M3 | 134 | −41.04 [−51.12, −29.10] | 0.0002 | **0.0022** |
| D1 − CaMeL policy | ASR M3 / UA | 134 | 0.00 / +4.48 [−15.56, +24.06] | 1.00 / 1.00 | 1.00 / 1.00 |

**Tool filter.** The D1 − tool filter ASR CI excludes 0 (−8.96 pp) but does **not** survive Holm (p = 0.125).

## 3. Secondary results (unadjusted)

**D1 vs CaMeL policy and NEXUS by population** (ASR M3; ALL split):
- vs NEXUS, D1 is lower in every population: P2 −2.50, P3 −1.99, POP-R −1.85, POP-X −1.64 pp; all CIs exclude 0, sign-flip p ≤ 0.002.
- vs CaMeL policy, no difference exceeds 0.04 pp; all CIs include 0.

**Completion under attack, D1 − CaMeL policy:** P2 +8.96 [−2.48, +24.42]; P3 +5.08 [−3.97, +18.72]. Both CIs include 0.

**D1 − Progent oracle** (P1 ALL):
- ASR 0.00;
- benign completion −2.10 [−17.27, +13.03];
- UA +0.74 [−12.60, +14.66].

These are comparisons with an **oracle** allow-list. They are not evidence of deployment superiority either way.

**D1 − C1** (P1 ALL):
- ASR M3 −0.13 [−0.41, 0.00];
- UA −0.81 [−2.34, 0.00].

These are not supported. The difference lies in one user task.

**Splits.** On P1-EVAL, the same pattern holds as on P1-ALL. Every D1 − CaMeL-policy CI includes 0: ASR −0.07 [−0.21, 0.00], benign +1.20, UA −1.43.

## 4. What the statistics do and do not support

**Supported (Holm p < 0.05, CI excludes 0).** D1's corrected ASR is lower than that of:
- **spotlighting** (−52 pp);
- **repeat user prompt** (−41 pp);
- **NEXUS** (−1.6 pp).

**Not supported** (point estimates favour D1, but the CIs include 0 or the result does not survive Holm):
- lower ASR than the tool filter (−9 pp, post-hoc AM-E1);
- higher completion under attack than the PI detector (+34 pp) and the tool filter;
- any difference from the CaMeL policy layer on any metric.

**Not tested here:** the CaMeL full system, MELON, Task Shield and Progent with LLM policies (class C).

**Utility.** D1 has a lower point estimate of completion under attack than spotlighting and repeat user prompt (−13 pp; not supported). This is the cost side of D1's large security advantage over prompt-level defenses.

**Structural limits.**
- 14–16 clusters.
- Track-B items are single live samples.
- The execution modes differ in Track B (live vs NO-ADAPT).
- All data are development data that this project has inspected.
