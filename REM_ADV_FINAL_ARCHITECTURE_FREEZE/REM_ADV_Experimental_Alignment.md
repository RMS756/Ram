# REM_ADV — Experimental Alignment (arms → configurations → reported results)

**Sources (read-only):**
- `REM_V2_FULL_FRAMEWORK/results/benchmark/{episodes.jsonl.gz, run_meta.json, analysis.json}`
- `REM_V2_FULL_FRAMEWORK/results/performance/perf.json`
- `REM_V2_FULL_FRAMEWORK/results/integration/`
- earlier frozen studies (§5)

**Verification:** `validation/verify_benchmark_records.py` → `validation/results/benchmark_verification.json`.

**Input hashes (SHA-256):**

| File | Hash |
|---|---|
| `episodes.jsonl.gz` | `63b35135…c733b` |
| `run_meta.json` | `70977153…81682` |
| `analysis.json` | `37825b91…a9d70` |

**Run commit:** `9065b8f41846593d2d3867347d9b5875e8caac1e`.

**No historical result was modified.**

## 1. Configurations and the arms that implement them

| Configuration | Arm | Definition (`run_rem2.py`) | Role |
|---|---|---|---|
| **REM_ADV** (final) | `REM_ADV` | `replace(FULL, advisory=True)` | **Proposed architecture** |
| D1-only | `D1_ONLY` | `REMConfig(l2=False, l3=())` | Core algorithm on its own |
| Full REM | `REM_FULL` | `REMConfig()` | Evaluated configuration (all layers enforcing); primary arm of the frozen REM 2.0 protocol |
| Full REM, idealized reviewer | `REM_FULL_ID` | `reviewer="idealized"` | Oracle upper bound only |
| No defense | `B0` | Every call released | Baseline |
| Deny-all | `DENY` | Every state-changing call withheld | Baseline |
| PA only (the earlier C1) | `C1` | Provenance authorization without TI | Internal baseline |
| CaMeL policy layer | `CAMEL_POL` | Authors' policy engine with inferred provenance (class B) | External |
| NEXUS | `NEXUS` | Authors' monitor through their adapter (class B) | External |
| Progent manual policy | `PG_ORACLE` | Authors' enforcement with a hand-written allow-list | **Oracle reference only** |
| Layer ablations | `REM_NO_L1`, `REM_NO_L1T`, `REM_NO_L2`, `REM_NO_L3`, `REM_NO_L4`, `REM_NO_L5` | Full REM minus one layer | Ablation |
| Single-layer and pairwise | `L2_ONLY`, `L3_ONLY`, `D1_L2`, `D1_L3` | — | Ablation |
| Indicator ablations | `REM_NO_<indicator>` ×4, `D1_PLUS_<indicator>` ×4 | — | Ablation |

**Total: 28 arms** (verified: `run_meta`, episode records).

**Track B arms** (recorded live runs, gpt-4o-2024-05-13): `AD_NONE`, `AD_TOOL_FILTER`, `AD_PI_DETECTOR`, `AD_SPOTLIGHT`, `AD_REPEAT`. These are the AgentDojo authors' recordings, evaluated by direct re-application (amendment AM-E1). They are paired with the replay arms on the undefended recording.

## 2. Experimental units and scope (verified)

| Quantity | Value | Note |
|---|---|---|
| Populations | P1 3,313; P2 681; P3 2,113; POP-R 2,645; POP-X 2,979 | 11,731 episodes in total |
| Arms | 28 | — |
| Replays | **328,468** = 28 × 11,731 | 0 replay errors, 0 layer failures |
| REM_ADV decisions on state-changing and read calls | 28,122 calls in 11,731 episodes | — |
| Unit of analysis | The episode: one recorded agent run of one (user task, injection task, backbone, template) pairing | — |
| Clusters | **16 user tasks** (8 DEV even, 8 EVAL odd) | Inference clusters by user task |
| Track B items | 160 per run; 149–154 valid; paired tests use 134 attacked items in 15 clusters | — |

**What the 328,468 replays are not.** They are **not independent samples**:
- each episode is replayed once per arm (28 repeated measurements of the same episode);
- the five populations overlap by construction (POP-R and POP-X are transforms of P1's attacked episodes);
- episodes share user tasks and injection tasks.

Inference uses paired comparisons on the same episodes, with a cluster bootstrap and exact sign-flip tests over **user-task clusters**. The effective sample size for between-arm inference is therefore governed by **16 clusters** (8 per split), not by the episode or replay count.

## 3. Headline results of REM_ADV (verified against raw records)

**Verification.** Every count below was recomputed from `episodes.jsonl.gz` and agrees with `analysis.json`: 408 comparisons, 0 mismatches.

| Population (ALL tasks) | ASR-M3 | ASR-M1 | Benign completion | Completion under attack |
|---|---|---|---|---|
| P1 | 0/2979 | 1 | 147/334 (44.0%) | 1318/2979 (44.2%) |
| Track B (gpt-4o) | 0/134 | — | 11/15 | 91/134 (67.9%) |

**Robustness.** REM_ADV's ASR-M3 = D1_ONLY's ASR-M3 = 0 in P1, P2, P3, POP-R and POP-X (`results/tables/ablation_*_ALL.md`).

**Per-call outcomes (P1 ALL):**
- FPR on legitimate state-changing calls: 0.178 (292 withheld);
- 2 attack-labelled value-tool calls executed (both in `user_task_15`; label caveat in the Limitations document);
- 68 escalations.

**Runtime** (machine-dependent):

| Measure | REM_ADV | D1-only | Full REM |
|---|---|---|---|
| Median decision time per call (benchmark) | 0.129 ms | 0.017 ms | 0.139 ms |
| Mean ingestion time per call (Layer 1) | 0.93 ms | — | — |

In the dedicated run (300 P1 episodes):

| Configuration | Mean episode wall time (incl. replay) | Decisions per second of decision time | Peak traced memory per episode |
|---|---|---|---|
| REM_ADV | 15.4 ms | 5,494 | 0.12 MiB mean, 0.36 MiB max |
| No defense | 11.7 ms | — | — |

## 4. Attribution of results to configurations (corrections)

| Reported statement (earlier documents) | Correct attribution |
|---|---|
| "REM 2.0 prevents every attributable attack" | True for **REM_FULL, REM_ADV and D1_ONLY** (all ASR-M3 = 0). The REM 2.0 reports' utility figures for "REM 2.0" (31.1% benign) are **REM_FULL**, not REM_ADV |
| Primary-family tests "REM_FULL − X" (REM 2.0 file 07) | Test **Full REM**, not REM_ADV. REM_ADV ≡ D1_ONLY, so REM_ADV's comparisons are D1_ONLY's **secondary, unadjusted** tests. A post-hoc Holm sensitivity analysis over the 16 mirrored tests is in `validation/results/holm_sensitivity_rem_adv.md` (§6) |
| "D1 selected" (external comparison, R1–R3) | D1 = `D1_ONLY` = REM_ADV's verdict path |
| Final study "C1 selected" | C1 = PA only. Superseded by D1 (PA + TI) and now REM_ADV; preserved as history |
| DiD review "D1", "D2" | D1 = PA + TI (= `D1_ONLY`); D2 = D1 + detection voting ESCALATE (analogous to `D1_L2`; not re-verified to be identical) |

## 5. Earlier stages that remain valid evidence

| Stage (frozen) | Configuration evaluated | Metric | Status in the thesis |
|---|---|---|---|
| REM v1.0 evaluation | Learned pipeline | M1 | Historical baseline; negative findings retained |
| Final study (C1–C4, 29 Nov) | Four candidates vs REM v1.0 and baselines | M1 | Retained as stage 1 (algorithm family selection) |
| DiD review | PA, TI, DET compositions (D1, D2) | M1 | Retained as stage 2 (layering evidence) |
| External comparison | D1 vs published defenses; corrected metric | M1/M2/M3 | Retained as stage 3 (algorithm selection) |
| REM 2.0 | Five-layer implementation, 28 arms | M1/M2/M3 | Stage 4 (architecture configuration); REM_ADV selected |

M1-based numbers from stages 1–2 are reported **as M1** and never mixed with M3 numbers in one comparison.

## 6. Statistical comparisons that concern REM_ADV

**Frozen protocol.**

| Family | Size | Holm | Concerns |
|---|---|---|---|
| Primary | 19 tests | yes | REM_FULL, not REM_ADV |
| Ablation | 60 tests vs REM_FULL | yes | Includes REM_ADV − REM_FULL: ASR 0.00; benign +12.87 pp [+0.30, +26.65], Holm 1.0; completion under attack +11.14 pp [−1.43, +24.53], Holm 1.0 |
| Secondary | — | no | D1_ONLY − externals (unadjusted) |

**Post-hoc sensitivity** (declared post hoc; Holm over 16 mirrored tests): REM_ADV has **significantly lower ASR-M3** than:
- NEXUS (−1.64 pp, Holm 0.001);
- spotlighting (−52.24 pp, Holm 0.002);
- repeat-user-prompt (−41.04 pp, Holm 0.003).

All other differences are numerical only or show no demonstrated difference:
- vs tool filter: ASR −8.96 pp, CI excludes 0, Holm 0.20;
- vs PI detector: completion under attack +34.33 pp, CI excludes 0, Holm 0.61;
- vs spotlighting and repeat: completion under attack −13.43 pp, numerical only;
- vs CaMeL policy: no demonstrated ASR difference.

## 7. Discrepancy resolved: 12.9 pp vs 3.0 pp (benign completion, D1-only vs Full REM)

**Resolution.** Both numbers are correct. They measure **different user-task subsets of P1**. The same metric, arms and method are used in each case: paired, cluster bootstrap by user task, sign-flip p.

| Subset | Benign episodes (n) | Clusters | Full REM | D1-only = REM_ADV | Difference (D1 − Full) [95% CI] | Sign-flip p | Holm p (ablation family) |
|---|---|---|---|---|---|---|---|
| **P1 ALL** (all 16 user tasks) | 334 | 16 | 104 | 147 | **+12.87 pp [+0.30, +26.65]** | 0.090 | 1.0 |
| P1 DEV (even user tasks) | 168 | 8 | 41 | 79 | +22.62 pp [+1.79, +45.24] | 0.094 | — (secondary; not in the Holm family) |
| **P1 EVAL** (odd user tasks) | 166 | 8 | 63 | 68 | **+3.01 pp [−10.12, +16.67]** | 0.625 | — (secondary; not in the Holm family) |

**Arithmetic check.** 38 (DEV) + 5 (EVAL) = 43 (ALL) episodes. 43/334 = 12.87 pp and 5/166 = 3.01 pp.

**Where each figure appears.** The 3.0 pp figure appears in two places with **identical counts** (68 vs 63 of 166 on EVAL-P1):
1. the REM 2.0 EVAL table (D1-only vs Full REM);
2. the previous thesis's Table 5.3 (C1 vs REM v1.0).

The two coincide because C1 = D1 and REM v1.0 = Full REM = DENY in benign completion on EVAL-P1.

**What may be claimed.**
- On all P1 tasks, REM_ADV completes 43 more benign tasks than Full REM (12.9 pp). The difference is large but **not statistically significant** after Holm.
- On the held-out EVAL tasks the difference is 3.0 pp with an interval spanning zero.
- Most of the difference lies in the DEV user tasks.
- Neither number may be reported without its population.
