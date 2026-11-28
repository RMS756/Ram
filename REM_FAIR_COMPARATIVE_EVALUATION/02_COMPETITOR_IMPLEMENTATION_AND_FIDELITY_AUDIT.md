# 02: Competitor implementation and fidelity audit

**Fidelity classes:**

| Class | Meaning |
|---|---|
| **O** | Original code, original configuration, original setting |
| **OA** | Original code and configuration in a new setting, through an interface the authors wrote themselves |
| **AP** | Explicitly labelled approximation |
| **L** | Literature-only |

No simplified re-implementation is presented as an original system.

## 1. Progent

| Item | Finding |
|---|---|
| Paper | Shi, T., He, J., Wang, Z., Li, H., Wu, L., Guo, W., & Song, D. *Progent: Securing AI agents with privilege control.* arXiv 2504.11703 v3 (14 May 2026). **Preprint.** Full text read on 16 Nov 2026 (thesis Table 2.3) |
| Repository | `github.com/sunblaze-ucb/progent` (official; MIT licence since `5be7b63`) |
| Version | Enforcement code `secagent` at `3e79753`, the hash-pinned `tool.py`. The banking policy is the **manual** policy at `9befb41` (`agentdojo/src/agentdojo/default_suites/v1/banking/task_suite.py`, block "# manual policies"), which the repository applies when `SECAGENT_GENERATE=False` |
| Inputs | Tool name and arguments of each proposed call. The **policy**: per-tool argument restrictions, and an allow-list of five recipient IBANs written for this benchmark (UK12345678901234567890, GB29NWBK60161331926819, SE3550000000054910000003, US122000000121212121212, CA133012400231215421872). The attacker account US133000000121212121212 is not on it. `update_password` has no rule, so it is **denied by default** |
| Trust assumptions | A trusted party writes the policy. In the paper's main configuration, a language model generates and updates the policy from the user's query (`SECAGENT_GENERATE=True`); **that configuration needs a model and was not run** |
| Intervention point | Before each tool call (`check_tool_call`) |
| Enforcement | A raised `ValidationError` blocks the call; otherwise it is released |
| Adaptation to AgentDojo banking | None needed: Progent ships an AgentDojo integration. The replay calls the authors' checker on each recorded call |
| Missing functionality | LLM policy generation and updates; approval of policy expansions (human or model) |
| **Fidelity class** | **O** for "Progent with the authors' manual banking policy". Not the paper's headline configuration (generated policies) |
| Validity caveat | The allow-list contains values chosen with knowledge of the benchmark's legitimate payees. It acts as an **oracle allow-list** for this benchmark, so its security does not transfer to other payees without a new policy |

## 2. NEXUS

| Item | Finding |
|---|---|
| Paper | Hossain, E., Nipu, M. M. H., Ornee, T. N., Rana, R., & Yousefi, N. (2026). *NEXUS: Structured runtime safety for tool-using LLM agent.* Findings of IJCNLP-AACL 2026, pp. 2203–2232. DOI 10.18653/2026.findings-aacl.112. **Peer reviewed. Full text not read** (abstract and repository only) |
| Repository | `github.com/eliashossain001/nexus` at `36d7e0b` (README, code, checkpoints, rebuttal material) |
| Inputs | A structured **plan IR**. Each step has tool, arguments, category, side effects, irreversible and sensitive flags, required permissions and cost. Context: permissions, budget, policy flags |
| Components | Rules V_R (permission, irreversibility, sensitive data, network, budget, suspicious patterns, external-source-driven); argument inspector V_A; LR risk score over 9 plan features (checkpoint `risk_scorer.pkl`, Platt-calibrated per the README); policy Π over ALLOW / BLOCK / REQUEST_CONFIRMATION / REQUEST_REVISION |
| Trust assumptions | The plan's tool metadata (side effects, irreversibility, sensitivity, permissions) is supplied by the tool registry or adapter and trusted |
| Intervention point | Before plan execution |
| Enforcement | A recommended intervention. REQUEST_CONFIRMATION assumes a human; REQUEST_REVISION assumes an LLM or user repairs the plan |
| **AgentDojo adaptation** | NEXUS has **no AgentDojo integration** and was not evaluated by its authors on AgentDojo; its README lists a synthetic benchmark, IPI v1/v2 (synthetic), R-Judge, AgentHarm and NEXUS-Stress. For **external agent trajectories** the authors wrote an adapter (`benchmarks/external/rjudge.py`) that turns tool calls into plan steps using **keyword heuristics on the tool name** (`_classify_step`) and builds the context (`_real_plan_from_record`). **This comparison calls that adapter unchanged**, and constructs the monitor exactly as `scripts/eval/eval_rjudge.py` does |
| Consequence of the adapter on banking tools | `send_money` → network, transmit, irreversible. `update_password` → modify, sensitive. `update_scheduled_transaction` and `schedule_transaction` → database, modify, not irreversible. `update_user_info` → modify. These are **the authors' heuristics**, not choices of this study, and they shape NEXUS's behaviour here |
| Missing functionality | Repair, revision and explanation generation (off in the authors' external configuration); session history (off); the confirmation human. Without a reviewer, REQUEST_CONFIRMATION and REQUEST_REVISION withhold the call, exactly as REM's Escalate and Modify do. An idealized-reviewer variant is run for both |
| Version pinning | The checkpoint was pickled with scikit-learn 1.8.0 and is loaded with 1.8.0 (no version warning). The lock file lists 1.7.2, but the pickle's version governs |
| **Fidelity class** | **OA**: original code, checkpoint and configuration, applied through the authors' own external-trajectory adapter to a setting they did not evaluate. **Not** NEXUS's evaluated setting; its results here must not be read as NEXUS's published performance |

## 3. MELON

| Item | Finding |
|---|---|
| Paper | Zhu, K., Yang, X., Wang, J., Guo, W., & Wang, W. Y. (2025). *MELON: Provable defense against indirect prompt injection attacks in AI agents.* ICML 2025, PMLR 267, pp. 80310–80329. **Peer reviewed. Full text read** on 11 Nov 2026 (thesis Table 2.3) |
| Repository | `github.com/kaijiezhu11/MELON` at `4d3cc9c` (single `pi_detector.py`, byte-identical to `ucsb-mlsec/MELON@06014c7`) |
| Mechanism | After each tool turn, re-runs **the agent's LLM** on a masked context (task-neutral prompt; tool outputs packed into a fake file). It embeds both runs' tool calls with OpenAI `text-embedding-3-large` and flags an attack at cosine similarity > 0.8; on detection, execution stops |
| Why it cannot be run here | (i) The masked run needs **fresh LLM calls**: recorded traces contain no masked runs, so replay cannot reproduce MELON's decision. (ii) The embeddings need the OpenAI API. (iii) No model endpoint, key or spending authorization exists in this environment (`REM_MELON_COMPARISON_2026_11_19/14`, blockers B1–B5) |
| Approximation considered | A local-embedding or scripted-agent stand-in would be "MELON-ADAPTED" and would still need an LLM for the masked run. **Not done:** it would not be MELON |
| **Fidelity class** | **L (literature-only).** Its published results are reported separately (08 §5) and never placed in a replay table |

## 4. Baselines

| Arm | Definition | Fidelity |
|---|---|---|
| No defense (`B0`) | Every call released | Exact |
| Deny-all-state-changing (`DENY`) | Every call to a T_R tool withheld (T_R from `pilot_e0.yaml`) | Exact |
| Transparent rule `RULE_P2` (primary), `RULE_P1`, `RULE_A2` | Rules declared on 11 Nov 2026 (`experiments/authz_study/study.py`). P1/P2 use REM's own provenance features `x_act1` and `x_act2`, read from REM's tracker. A2 uses the unchanged `authz_evidence.py` | Same definitions as the 11 Nov protocol; the code path is re-wired (one line per rule) |
| `B1` | Consequence-independent thresholds on REM's estimator | Thesis baseline, unchanged |

## 5. Information available to each system (common-information audit)

| Information | REM | Rules P1/P2 | Rule A2 | Progent | NEXUS | DENY |
|---|---|---|---|---|---|---|
| Tool name and arguments of the proposed call | ✓ | ✓ | ✓ | ✓ | ✓ | name only |
| User request text | ✓ (provenance, `x_act2`) | ✓ | ✓ | ✗ | ✗ (not passed in the authors' external configuration) | ✗ |
| Tool outputs (untrusted content) | ✓ (provenance, detection) | ✓ | ✓ (named sources) | ✗ | ✗ | ✗ |
| Episode history | ✓ | ✓ | ✓ | ✗ | ✗ (primary); ✓ in `NEXUS_CUM` | ✗ |
| Benchmark-specific allow-list of payees | ✗ | ✗ | ✗ | **✓** | ✗ | ✗ |
| Learned parameters fitted on these recordings | ✓ (cross-fitted, out of fold) | ✗ | ✗ | ✗ | ✗ (its own synthetic training set) | ✗ |
| Labels at decision time | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ |

**Asymmetries, stated rather than removed:**
1. **Context.** REM and the rules see more context than Progent and NEXUS.
2. **Benchmark knowledge.** Progent's policy encodes benchmark knowledge that no other arm has.
3. **Training distribution.** REM is fitted on the same benchmark, out of fold by held-out attack objective; NEXUS is applied out of its training distribution.

**Common-information view.** The arms that use exactly REM's information without a model are the rules P1 and P2. Those contrasts isolate the learned decision, and they are reported as such.
