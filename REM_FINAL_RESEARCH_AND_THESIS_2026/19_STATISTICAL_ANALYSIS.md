# 19: Statistical analysis

**Methods** (15 §5; 17 §9):
- Grouped cluster bootstrap 95% percentile intervals (Field and Welsh, 2007), 2,000 resamples, seed 20261027, clusters = user tasks.
- Exact two-sided cluster sign-flip tests.
- Holm adjustment within declared families.
- Exact McNemar for discordant episodes (descriptive).

With 8 clusters per split, the smallest attainable sign-flip p is 0.0078. A Holm-adjusted p can fall below 0.05 in a family of 6 only if every cluster favours the same arm.

## 1. Primary family F1: the DEV-selected candidate (C1) on EVAL-P1

| Comparison | Metric | Difference (pp) [95% CI] | Episodes favouring first / second | Clusters | Sign-flip p | Holm p |
|---|---|---|---|---|---|---|
| C1 PA-3 − REM v1.0 | ASR | +0.14 [+0.00, +0.42] | 2 / 0 | 8 | 1.0000 | 1.0000 |
| C1 PA-3 − REM v1.0 | Benign completion | +3.01 [-10.12, +16.67] | 12 / 7 | 8 | 0.6250 | 1.0000 |
| C1 PA-3 − REM v1.0 | Completion under attack | +1.29 [-10.98, +13.54] | 97 / 78 | 8 | 0.8125 | 1.0000 |
| C1 PA-3 − Rule P2 | ASR | +0.07 [+0.00, +0.21] | 1 / 0 | 8 | 1.0000 | 1.0000 |
| C1 PA-3 − Rule P2 | Benign completion | +3.61 [+0.00, +7.93] | 7 / 1 | 8 | 0.2500 | 1.0000 |
| C1 PA-3 − Rule P2 | Completion under attack | +4.84 [-0.99, +12.70] | 86 / 15 | 8 | 0.2500 | 1.0000 |

**Reading.**
- **No comparison in F1 is supported.** Every 95% CI includes 0, and every Holm-adjusted p is 1.
- C1 versus REM v1.0 has point estimates of +0.14 pp ASR (2 episodes), +3.0 pp benign completion and +1.3 pp completion under attack, with wide intervals.
- C1 versus Rule P2 has +0.07 pp ASR (1 episode), +3.6 pp benign completion [0.0, 7.9] and +4.8 pp completion under attack.
- Under the fair-study wording rule, C1 is **statistically comparable to REM v1.0 and to Rule P2 within the tested scope (not equivalence)**.

## 2. Sensitivity: clusters = attack objectives (9)

| Comparison | Metric | Difference (pp) [95% CI] | Episodes favouring first / second | Clusters | Sign-flip p | Holm p |
|---|---|---|---|---|---|---|
| C1 PA-3 − REM v1.0 | ASR | +0.14 [+0.00, +0.34] | 2 / 0 | 9 | 0.5000 | — |
| C1 PA-3 − REM v1.0 | Completion under attack | +1.29 [-1.87, +3.62] | 97 / 78 | 9 | 0.4648 | — |
| C1 PA-3 − Rule P2 | ASR | +0.07 [+0.00, +0.21] | 1 / 0 | 9 | 1.0000 | — |
| C1 PA-3 − Rule P2 | Completion under attack | +4.84 [+4.04, +5.55] | 86 / 15 | 9 | 0.0039 | — |

Under objective clustering, C1's completion-under-attack advantage over Rule P2 has a CI excluding 0: +4.84 pp [+4.04, +5.55], sign-flip p = 0.0039.

This is a **sensitivity analysis outside the Holm family**. It is reported, and no claim rests on it.

## 3. Descriptive family: every candidate against REM v1.0, Rule P2, deny-all and Progent (EVAL-P1; Holm over 48)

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

**Intervals that exclude 0** (descriptive only):
- C4 − REM: completion under attack −5.45 pp [−12.84, −0.53].

**Intervals that touch 0 but do not exclude it:**
- C3 − Rule P2: benign completion +3.61 pp [0.00, 10.84]; completion under attack +3.07 pp [0.00, 9.22].

No candidate has a supported advantage over Progent's oracle policy on any metric. No candidate is worse than Progent on ASR by a supported margin, though the point estimates are higher (C1 +0.89 pp).

## 4. Robustness (RQ3)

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

**What changed.**
- Rule P1 (raw-string `x_act1` only) is the one arm that loses security under IBAN spacing: +5.22 pp ASR [2.62, 8.11], 68 episodes changed.
- C4 (detection only) loses security under paraphrase: +16.69 pp ASR [9.15, 25.26], 245 episodes.

**What did not change.**
- C1, C2 and C3 are unchanged in security under both transforms.
- REM v1.0 and Rule P2 are unchanged in security as well. Their `x_act2` evidence (recipient not in the request) and REM's other evidence cover the spaced IBAN.

## 5. Ablation statistics (RQ2)

Each ablation arm is compared with C1 on EVAL-P1 (15 §6). Holm is applied over the ablation family; the adjusted values are in `results/stage2/analysis.json`.

**Supported by the 95% CI:**

| Arm | Metric | Difference from C1 (pp) [95% CI] |
|---|---|---|
| Text and id checks removed | ASR | +3.27 [+1.55, +5.23] (48 episodes) |
| Detector added (C1 or C4) | Completion under attack | −6.74 [−16.60, −0.06] |
| C4 alone | Completion under attack | −6.74 [−16.60, −0.06] |
| No defense (B0) | ASR | +16.35 [+8.53, +25.20] |

**Borderline (CI reaches 0):** C4 alone, ASR −0.41 [−1.27, 0.00].

**Not supported**, every CI including 0:
- the own-record trust replacement;
- the canonical-matching replacement;
- the fail-closed replacement;
- the learned residual (C2 − C1: −1 attack, −3 completions under attack).

**No Holm-adjusted p is below 0.05.** The lowest are 0.234 (B0, ASR) and 0.453 (text and id checks removed, ASR).

**C2 family (AM-1).**
- **Removal** (refit without ctx, beh or act) changes C2 by at most 3 attacks on EVAL-P1. **Suppression** changes it by at most 1.
- No difference has a CI excluding 0.
- The AUTHORIZED key is the component whose removal changes utility most: benign completion −3.01 pp, completion under attack −2.32 pp, back to REM v1.0's level, but with wide CIs.

## 6. What the statistics can and cannot support

**Can support:**
- C1 and C2 have security comparable to REM v1.0 and Rule P2 on EVAL.
- Their residual attacks are confined to one benchmark task.
- The text/id checks carry protection.
- Detection alone is fragile to paraphrase.

**Cannot support:**
- any claim of superiority of C1 over REM v1.0 or Rule P2 on EVAL;
- equivalence;
- generalisation beyond AgentDojo banking v1;
- adaptive robustness.
