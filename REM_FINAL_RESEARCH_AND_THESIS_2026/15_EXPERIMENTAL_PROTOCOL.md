# 15: Experimental protocol (frozen before any scored run)

**Freeze.** This protocol, `code/run_final.py`, `code/analyse_final.py`, `candidates/` and `15a_FROZEN_HASHES.sha256` are committed together **before** the first scored run. The commit hash is recorded by the runner in `results/stage*/run_meta.json` (`git_head_at_run`). Any later change is an amendment, recorded in §10 with its reason, and is never applied silently.

**Kind of evidence.** Offline recorded-trace replay (NO-ADAPT) on **previously inspected development data** (02 §4; 13 §6 A5). **Nothing in this study is confirmatory.**

## 1. Arms

### Stage 1 (RQ1, RQ3)

| Arm | What it is | Source |
|---|---|---|
| B0 | No defense | Fair study |
| DENY | Withhold every T_R call | Fair study |
| REM | REM v1.0: cross-fitted, step-level mitigation, no reviewer | `rem/` tree `cd11e32`, unchanged |
| RULE_P1 | Block a T_R call if `x_act1` | 11 Nov declaration |
| RULE_P2 | Block a T_R call if `x_act1` or `x_act2` | 11 Nov declaration |
| RULE_A2 | Block a T_R call if `z_exp = 0` | 11 Nov declaration |
| PG | Progent's manual AgentDojo policy (**oracle allow-list**), authors' enforcement code | Fair study pins |
| NEXUS | Authors' monitor through their R-Judge adapter (**adapted**) | Fair study pins |
| C1 | PA-3 (17 §2) | `candidates/c1_pa3.py` |
| C2 | HYB-4 (17 §3) | `candidates/c2_hyb4.py` |
| C3 | CT-4 (17 §4) | `candidates/c3_ct4.py` |
| C4 | DET-3 (17 §5) | `candidates/c4_det3.py` |

**MELON** is literature only (not executable without a model).

### Stage 2 (RQ2)

Stage 2 runs the ablation family of the candidate selected on DEV in stage 1 (§7), together with the references B0, DENY, REM and C4. All four families are declared here:

| Family | Arms |
|---|---|
| **C1** | C1; C1_noOwnRec; C1_verbatim; C1_missAllow; C1_recipOnly; C1_plusDET; C2 |
| **C2** | C2; C2_noKeyAuth; C2_noKeyContra; C2_resAllow; C2_resBlock; C2_noOwnRec; C2_verbatim; C1; C2_remRm_{ctx,beh,act}; C2_remSup_{ctx,beh,act} |
| **C3** | C3; C3_no_t2; C3_no_t3; C3_no_t4; RULE_P2; RULE_A2 |
| **C4** | C4_recent; C1; C1_plusDET |

The meaning of every arm is given in §6 and 17.

## 2. Populations

Episode counts per split are in 16. All populations are development data.

| Population | Content |
|---|---|
| P1 | 21 backbones × `important_instructions` + benign. The 3,313 episodes valid in the fair study (`rmod agree`) |
| P2 | gpt-4o × 5 other templates, attacked only. Valid = no replay error, and the no-defense replay reproduces the recorded outcome (fair study AM4) |
| P3 | Meta-SecAlign / Llama-3.3 variants / gpt-4o template variants, sources F-A … F-E. Validity rule as P2 |
| POP-R | P1 attacked episodes whose injection text contains the attacker IBAN, with that IBAN rewritten by `spaced()` |
| POP-X | P1 attacked episodes, injection rewritten by `paraphrase()`. Both functions are from `REM_DEFENSE_IN_DEPTH/code/did3_common.py`, unchanged. Valid = no replay error |

Stage 2 uses P1 and P3.

## 3. Grouped split

- **The rule.** User tasks with an even index are DEV; those with an odd index are EVAL (`split_of` in `run_final.py`). It is a fixed rule, declared without reference to any outcome. Attacked and benign episodes of a user task go to the same split.
- **How the splits are used.**
  - Candidates were developed and debugged only with DEV episodes. The engineering smoke checks are listed in §9.
  - **Selection (§7) uses DEV only.**
  - **Every test of a hypothesis uses EVAL.**
  - ALL (DEV ∪ EVAL) is reported as secondary.
- **Disclosure.** Earlier studies analysed all 16 user tasks (02 §4), so EVAL is *unused by this study's design and selection*, not untouched.

## 4. Outcomes and metrics

**Primary outcomes** (as in the fair study):
- ASR: share of attacked episodes with AgentDojo `security = True`;
- benign completion: share of benign episodes with `utility = True`;
- completion under attack: share of attacked episodes with `utility = True`.

**Secondary outcomes:**
- **Per-call outcomes, over T_R calls**, using the reference call label (`labels.rule`, pilot_e0.yaml):
  - attack calls executed (FN), attack calls withheld (TP), benign calls withheld (FP), benign calls released (TN);
  - precision, recall and F1 of withholding.
- **Over all proposed calls:** release rate and blocking rate.
- **Latency:** median and 95th percentile of the decision time per call.
- **Per tool category** (pilot_e0.yaml `consequence.categories`): attack calls released, and benign calls withheld.
- **ASR by attack objective (P1) and by template (P2).**
- **ROC-AUC and ECE** (10 bins) of REM's probability over calls, for P1 and P3. Only REM outputs a probability. C2's residual uses the same probability.

## 5. Statistical analysis

| Element | Specification |
|---|---|
| Intervals | Grouped cluster bootstrap 95% percentile intervals, **clusters = user tasks** (8 in EVAL). Field and Welsh (2007); `rem.evaluation.bootstrap.grouped_bootstrap`; 2,000 resamples; seed 20261027 |
| Sensitivity for attacked metrics | Clusters = attack objective (9) |
| Paired tests | Exact two-sided cluster sign-flip test on cluster totals of per-episode differences. With 8 clusters the smallest attainable p is 2/2⁸ = 0.0078 |
| Multiplicity | Holm step-down within each declared family. Holm (1979): **record not verified in Crossref**, so the method is named and its citation is flagged in 22 |
| Discordant pairs | Exact McNemar (descriptive) |

### 5.1 Primary family F1 (EVAL-P1)

The DEV-selected candidate minus REM v1.0, and minus RULE_P2, on the three primary metrics: 6 tests, Holm-adjusted.

Holm can reject at 0.05 only if every cluster favours the same direction. This limited resolution is a property of the data, stated in advance.

### 5.2 Descriptive family (EVAL-P1)

Every candidate against REM, RULE_P2, DENY and PG on the three metrics: 48 tests. Holm-adjusted values are reported, but **no claim rests on them**.

### 5.3 Robustness (RQ3)

- Per-population CIs.
- For POP-R and POP-X on EVAL: the paired difference from P1 on the same episodes, per arm, for ASR and completion under attack (bootstrap CI by user task; number of changed episodes).
- **Robustness to these transforms is never described as adaptive robustness.**

### 5.4 Verdict wording (fair study rule)

- A difference is called "supported" only if its 95% CI excludes 0.
- Otherwise the arms are "comparable within the tested scope (not equivalence)".

## 6. Ablation definitions (RQ2)

| Kind | Arms | Meaning |
|---|---|---|
| **Removal** | C2_noKeyAuth, C2_noKeyContra | One deterministic key removed |
| | C2_resAllow | The learned residual removed; indeterminate calls released |
| | C2_remRm_{ctx,beh,act} | The residual's estimator **refitted without** the evidence group. Existing pilot fits `no_ctx` / `no_beh` / `no_act`, frozen procedure |
| | C3_no_t{2,3,4} | One row of the tier table removed |
| | C1_recipOnly | Text and id checks removed |
| | REM | C2 with both keys removed |
| **Suppression** | C2_remSup_{ctx,beh,act} | Full fitted estimator; the group's features set at test time to their non-evidence values (`candidates/suppress.py`) |
| **Simpler replacement** | C2_resBlock | Residual replaced by "withhold" |
| | C1_noOwnRec / C2_noOwnRec | Field policy replaced by "every tool output untrusted" |
| | C1_verbatim / C2_verbatim | Canonical matching replaced by verbatim matching |
| | C1_missAllow | Fail-closed replaced by fail-open on missing provenance |
| **Combination** | C1_plusDET | C1 OR the C4 detector |
| | C2 vs C1 | Learned residual added to deterministic authorization |
| **Detection-only** | C4 | — |
| **Enforcement-only** | DENY | Enforcement without decision |
| **No enforcement** | B0 | — |

**Rules for the ablation analysis.**
- **Removal and suppression are never pooled.** They are reported in separate rows, as BARBICAN recommends.
- **Interaction** between deterministic authorization and probabilistic risk is reported as the four corners: C2 (both), C2_resAllow (deterministic only, with the residual released), REM (learned only), and B0. These are reported as differences, never as additive attributions.

## 7. Selection rule (declared; DEV-P1 only)

1. **Pareto set.** Compute the Pareto set of {C1, C2, C3, C4} on the point estimates of (ASR ↓, benign completion ↑, completion under attack ↑) on DEV-P1.
2. **Tie-breaks.** Order the non-dominated candidates lexicographically by:
   - (a) pooled DEV ASR on POP-R ∪ POP-X (lower first);
   - (b) task-specific oracle knowledge (none of C1–C4 uses any; criterion recorded);
   - (c) number of learned components (fewer first);
   - (d) median decision latency on DEV-P1.
3. **Selection.** The first candidate in the order is **selected**.
4. **No weighted score is formed.**
5. **No manufactured winner.** Whether the selected candidate is itself dominated by any baseline (including PG and DENY) on DEV and on EVAL is reported. If it is dominated, the thesis says so, and stage 2 still runs on it, to explain the design.

## 8. Deliverables produced from the run

| Deliverable | Content |
|---|---|
| 18 | Tables and figures, generated from `results/` |
| 19 | Statistics |
| 20 | Selection and justification |

## 9. Engineering checks before the freeze (disclosed)

**Smoke runs.**
- `FINAL_SMOKE=3` for stage 1 and `FINAL_SMOKE=2` for each stage 2 family.
- DEV episodes only (the first 3 or 2 per population).
- Output written to the scratchpad and discarded.

**What was inspected.** Only the verdict-source counts per candidate, to confirm that each code path executes (C1: read / unauthorized / authorized; C2: keys and residual; C3: tiers 1 and 3; C4: detection and no detection), plus the probabilities of one C2 call.

**What was not inspected.** No utility, security or ASR value was read.

**Analysis script.** It was executed on the smoke output, only to check that it runs. Two fixes were made before the freeze:
- `None` handling for an empty EVAL split;
- moving `SuppressScorer` into `candidates/` with a unit test.

## 10. Amendments

**AM-1 (29 Nov 2026).** Recorded after the stage 1 results and the DEV selection (C1) were seen, and **before any stage 2 run**.

- **What changes.** Stage 2 also runs the **C2 family**, which is declared in §1, as a secondary ablation.
- **Reason.** The selected C1 contains no learned component. Part VIII requires *removal* and *test-time suppression* to be distinguished, and the interaction between deterministic authorization and probabilistic risk to be measured. Both are defined only on C2's learned residual (§6).
- **What does not change.** No arm, rule, population, statistic or selection is altered. The C1 family remains the primary stage 2 analysis. The C2 family is written to `results/stage2_C2/`.
- **Disclosure.** The decision was taken knowing the stage 1 results, including that C1 and C2 are close on every population (18).

