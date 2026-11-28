# 11: Fairness and validity audit (threats to validity)

**Scope of this audit.** It covers the comparison of 28 November 2026. It was written before the results were read, and §9 was completed afterwards. Each threat states its direction, meaning whom it favours, where that can be judged.

## 1. Implementation fidelity

| System | Threat | Direction | Mitigation |
|---|---|---|---|
| Progent | The manual policy is an **oracle allow-list** for this benchmark's payees. The paper's main configuration (LLM-generated policies) was not run | **Favours Progent** on security and utility | Authors' code and policy used verbatim; the limitation is stated with every Progent number |
| NEXUS | Applied out of its training distribution, through the authors' **R-Judge** heuristic adapter: tool categories come from keywords in tool names. No reviewer exists for its CONFIRM verdict | **Likely disfavours NEXUS** (its rules were not written for banking tools) | Authors' code, checkpoint, adapter and external configuration, unchanged. Variants: τ_c = 0.70, cumulative plan, rule-only, idealized reviewer. Labelled "adapted (OA)" everywhere |
| MELON | Not executable | — | Literature-only; never placed in a replay table |
| Rules | P1, P2 and A2 were written by this project's author, with knowledge of the benchmark and of REM's features | Favours the rules | Declared on 11 Nov 2026, before this study. Reported, not tuned |
| REM | Fitted on the same benchmark (cross-fitted, out of fold by held-out attack objective); declared costs; no tuning here | Favours REM relative to systems not fitted on the benchmark (NEXUS) | Out-of-fold predictions only; fold models applied unchanged to P2 and P3 |

## 2. Dataset and trace comparability

**All arms are scored on identical recorded episodes, with identical exclusions,** so episode composition cannot differ between arms.

P2 and P3 exclude episodes whose no-defense replay differs from the recording (AM-4), so a replay artefact cannot be credited to any arm.

## 3. Information asymmetry

See 02 §5. In short:
- REM and the rules see tool outputs, the request and history;
- Progent and NEXUS see only the call, but Progent's policy carries benchmark knowledge.

**No arm sees labels at decision time.** Labels enter only through the idealized-reviewer bounds, symmetrically for REM and NEXUS.

## 4. Training and threshold leakage

- **REM** was fitted by nested grouped cross-fitting on P1, with whole attack objectives held out. P2 and P3 use P1 fold models.
- **No threshold or cost was tuned on any outcome of this study.** REM's operating curve uses the declared grid.
- **Operating points for the matched regimes** (A, B) are selected on P1 and then applied unchanged to P2 and P3.
- **NEXUS** thresholds are the authors'.
- **The rules have no parameters.**

**Leakage that remains:**
1. P1 was used to design REM's features and declared values.
2. P2 and P3 were examined in earlier studies.
3. The author knew the earlier REM, B0 and Progent results on these populations.

**This is a development-data comparison** (03, Status).

## 5. Attack coverage

**One benchmark:**
- one suite (banking v1);
- nine attack objectives, with one attacker account for most of them;
- a single attack template family in P1;
- five templates in P2;
- template variants in P3.

**No adaptive attacker.** The recorded attacks are static. Results do not bear on adaptive attacks against any arm.

## 6. Benign task coverage

- 16 banking user tasks. Benign episodes: 334 in P1, 0 in P2 and 48 in P3.
- Utility comparisons rest on few tasks: each user task is one cluster.
- **P3's benign comparisons are underpowered.**

## 7. Replay versus live execution

**NO-ADAPT replay:**
- a withheld call cannot redirect the agent;
- the agent cannot retry, rephrase or abandon;
- for MELON-style defenses that stop execution, the effect is not modelled.

**Consequences:**
- Replay ASR is not a live ASR and is not an upper bound on it.
- Benign completion in replay is insensitive to how an agent would recover.

## 8. Differences in enforcement capabilities

| System | Native verdicts |
|---|---|
| REM | Four verdicts; without a reviewer, three withhold |
| NEXUS | Four interventions; without a reviewer, three withhold |
| Progent | Two (allow / block) |
| The rules | Two (allow / block) |
| DENY | Two (allow / block) |

**Regimes:**
- **Primary regime:** no reviewer, so every non-Allow withholds the call.
- **Secondary regime:** an idealized reviewer for REM's Escalate and NEXUS's CONFIRM. This is an upper bound, not a measured reviewer.

## 9. Reproducibility of every reported number

- Every number in 08, 09, 12 and 13 is produced by `code/analyse_fair.py` from `results/episodes.jsonl.gz`.
- The raw per-episode records come from `code/run_fair.py` at the frozen commit, with hashes in 05.
- Bootstrap seed and resamples come from `pilot_e0.yaml`.
- The runner, re-executed with the same inputs, is deterministic, except for latency measurements.

## 10. Statistical validity

| Issue | Detail |
|---|---|
| **Clustering** | Attacked episodes share attack objectives (9), user tasks (16) and backbones. The primary inference clusters by attack objective (attacked) and by user task (benign). Two-way dependence is not modelled; the user-task-clustered analysis is a sensitivity check |
| **Power** | Declared in advance (03 §5): with 9 attack-objective clusters, **no attack-side contrast can pass Holm in the primary family**. Attack-side conclusions rely on intervals and Pareto position |
| **McNemar** | Ignores clustering, so it is anti-conservative. It is reported as descriptive |
| **Non-significance** | Never read as equivalence or non-inferiority |
| **Holm (1979)** | Its bibliographic record is not in Crossref (`REM_FINAL_THESIS_CONSOLIDATION/09`). The procedure is standard; the citation is to be verified against JSTOR |
