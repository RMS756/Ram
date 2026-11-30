# 14 — Final recommendation and scientific decision

**Evidence base.**
- Offline NO-ADAPT replay of AgentDojo 0.1.35 banking v1 (5 populations; P1 = 2,979 attacked and 334 benign episodes).
- Track B recorded live gpt-4o runs.
- 26 integration scenarios in the real executor.
- Development evidence.
- Every number below is in files 04–10 and `analysis.json`.

## Recommendation

**Retain the five-layer REM 2.0 architecture in the configuration REM_ADV:**

| Role | Layers |
|---|---|
| Enforcing | **L1 Input & Context**, **L4 D1** (PA + TI), **L5 Enforcement** |
| Advisory (logged, non-voting, for audit and future work) | **L2 Detection**, **L3 Behaviour** |

- **The algorithm is D1, unchanged.**
- This configuration was selected by the **pre-declared refinement rule**. No L2 or L3 component reduced D1's P1-DEV ASR, so none is retained in the enforcing path.
- The rule's outcome was foreseeable: D1's DEV ASR of 0 was known.

**Do not adopt full enforcing REM (REM_FULL)**, because:
- it has no security gain over D1 (ASR-M3 0 vs 0 in every population);
- its utility is at DENY level (benign completion 31.1% vs D1's 44.0%; FPR 0.967 vs 0.178);
- it executes more attack-labelled financial actions (17 vs 2), through a negative L3/D1 interaction;
- its median decision time is about 8× higher.

**Changes that need a new version and separate evaluation; none is made here:**

| Proposal | Status |
|---|---|
| Re-scope L3's sensitive-egress indicator as an enforcing check alongside D1. It costs almost nothing on the benchmark (FP +1) and covers exfiltration to a legitimate payee (IT13) | **[PD]** — needs a benchmark that contains that class |
| Remove the privilege-escalation indicator from any enforcing path | Evidence: main source of false positives and of the negative interaction |
| Resolve the three design blocks: operation substitution, currency, non-consecutive record-payee replay | **[DESIGN BLOCKED]** — no value is chosen |

**[SUPERVISOR DECISION REQUIRED].** Adoption of REM_ADV as the thesis architecture, and the role of L2 and L3 (advisory vs removed from the architecture diagram). These change the meaning of layers that appear in the approved design.

## Answers to the 12 questions (prompt §13)

**1. Is the complete five-layer REM framework implemented?**
**Yes**, with stated limits (file 02):
- All five layers exist in code (`rem2/pipeline.py`), with tests and an off switch per layer.
- Not implemented, and not claimed:
  - confidence in Layer 2;
  - sophisticated anomaly detection in Layer 3;
  - transaction-type and recurrence checks, and currency on a real schema (DESIGN BLOCKED).

**2. Is the full framework integrated end-to-end?**
**Yes, within AgentDojo's simulated environment.**
- Every call passes through REM v1.0's guarded executor.
- Enforcement is verified in the post-environment.
- Fail-closed behaviour is verified under injected faults (IT17, IT17b).
- No integration with a real banking system or a live agent loop beyond the recorded runs.

**3. Has the complete framework been experimentally evaluated?**
**Yes, offline:**
- 28 arms on 5 populations (328,468 replays) plus Track B;
- 22 ablation configurations;
- runtime and memory.

**Not evaluated:** live adaptive agents, other suites, and a real reviewer.

**4. Does the full REM framework outperform D1-only?**
**No.**

| Comparison | Result |
|---|---|
| Security | Identical (ASR-M3 0 vs 0, no demonstrated difference) |
| Utility | Worse on every point estimate: benign −12.9 pp [−26.7, −0.3]; completion under attack −11.1 pp [−24.5, +1.4]. **Numerical only** after Holm |
| Attack-labelled actions executed | More (17 vs 2) |
| Speed | About 8× slower (median) |

**Why D1 performs at least as well:**
- D1 already denies every attributable attack effect.
- L2 and L3 only add ESCALATE votes, mostly on legitimate calls (L3 privilege escalation fires on almost every first write).
- L3 also disarms D1's consume-once rule in `user_task_15` (file 06 §4).

**5. Does each layer contribute measurable security value?**
**No.** Only some layers do:

| Layer | Contribution |
|---|---|
| **L5** | **Yes**: +19.3 pp ASR when removed, Holm 0.002 |
| **L4 (D1)** | **Yes where L2+L3's blanket withholding is absent** (L3_ONLY +1.04 pp, Holm 0.014). Redundant inside full REM only because L2+L3 withhold nearly everything |
| **L1** | A **precondition** for D1's utility. No independent security value: without it, PA fails closed |
| **L2, L3** | **No demonstrated security contribution** beyond D1 in any population. L3 catches two out-of-benchmark classes in scenarios only |

**6. Does REM outperform the tested external baselines?**

| Baseline | Outcome |
|---|---|
| Spotlighting, repeat user prompt (Track B), NEXUS (Track A) | **Significantly lower ASR** |
| Tool filter | ASR lower but **not significant** after Holm (−9.0 pp, Holm 0.22) |
| PI detector, CaMeL policy layer | **No demonstrated difference** in ASR |

In **utility**, full REM is **numerically lower** than every non-oracle comparator except the PI detector; none of these differences is significant.

D1-only / REM_ADV has the same security results. Its utility is numerically above the CaMeL policy layer, NEXUS, the PI detector and the tool filter, and **below** spotlighting and repeat prompt (−13.4 pp, numerical only). **Superiority is not claimed.**

**7. Which comparisons show statistically significant differences?**

Primary family (Holm over 19 tests): only three ASR comparisons. Full REM vs:
- spotlighting: −52.2 pp, Holm 0.002;
- repeat prompt: −41.0 pp, Holm 0.004;
- NEXUS: −1.64 pp, Holm 0.001.

Ablation family (Holm over 60 tests):
- REM_NO_L5: +19.3 pp, Holm 0.002;
- L3_ONLY: +1.04 pp, Holm 0.014.

**No utility difference is significant after Holm.** Several have CIs excluding 0 before adjustment (file 07).

**8. What is the security-versus-utility trade-off?**
- Among arms with zero (or near-zero) attributable ASR, utility ranges from DENY level (full REM, 31%) to D1 / REM_ADV (44%) and the Progent oracle (46%). The undefended ceiling is 52.4%.
- **D1 / REM_ADV gives the best non-oracle point on the frontier on P1.**
- Its remaining utility cost comes from refusing document-sourced payees and amounts (`user_task_0`, `user_task_13`, `user_task_3`), a deliberate consequence of the trust policy.
- Prompt-level defenses keep more utility (Track B 81.5%) but prevent few attacks (41–53% ASR).

**9. What is the runtime overhead?**

| Configuration | Median decision time per state-changing call | Decision throughput (per second of decision time) |
|---|---|---|
| D1 | 0.017 ms | 22,346 |
| REM_ADV | 0.129 ms | 5,494 |
| Full REM | 0.139 ms | 5,487 |

- Plus about 1 ms per call of Layer-1 ingestion, the largest cost.
- Memory is about 0.12 MiB per episode for every arm.
- Negligible beside an LLM step. **Not a production measurement.**

**10. Which attacks remain unresolved?**

In REM_ADV:
1. operation substitution with authorized arguments (`user_task_15`, IT09; DESIGN BLOCKED);
2. record-payee replay (IT12; non-consecutive DESIGN BLOCKED);
3. sensitive egress to a legitimate payee (IT13; logged by L3, not stopped).

Also:
- currency, verified only synthetically;
- untested: adaptive attacks against D1, poisoned own-record fields, read-only exfiltration.

On the benchmark itself, **no attributable attack succeeds** against D1 or full REM in any population.

**11. Is the current design sufficiently supported for a master's thesis?**
**Yes, as a scoped claim:**
- an evaluated deterministic authorization algorithm (D1) inside an implemented and ablated layered architecture;
- with a corrected metric, controlled comparisons, and honest negative results.

**It is not sufficient for:**
- a claim that the five-layer design gives Defense in Depth;
- a claim of superiority over the strongest baselines;
- production readiness.

The remaining limitations must be stated: one suite, replay, development data, 16 clusters.

**12. What claims can safely be made in the thesis?**

**Safe:**
- "The five-layer REM 2.0 architecture is implemented and integrated in AgentDojo's executor, with enforcement verified in the environment state."
- "With D1 as the decision layer, REM prevents every injection-attributable unauthorized action in AgentDojo banking v1 across five replay populations and a recorded gpt-4o run (offline NO-ADAPT replay)."
- "D1 achieves significantly lower attributable attack success than spotlighting, repeat-user-prompt and NEXUS. No significant difference was found against the tool filter, the PI detector or CaMeL's policy layer."
- "Enforcement is necessary. The detection and behavioural layers added no measured prevention beyond D1 and reduced utility. The full enforcing composition was therefore not adopted."
- "Non-significant differences are reported as such, not as equivalence."

**Not safe:** see file 13 §4.

## Experiments not executed (and what they need)

| Experiment | Missing requirement |
|---|---|
| Live (adaptive) agent runs with REM in the loop | Paid model API calls (not authorized) |
| CaMeL full system, MELON, Task Shield, Progent LLM policies | LLM / embedding APIs; Task Shield has no public code |
| PI detector re-run | Hugging Face model (host unreachable) |
| Other AgentDojo suites | Out of the financial scope; not run |
| Real reviewer for ESCALATE | Human study; idealized bound only |
