# 17: Candidate algorithms: architecture, implementation and equation provenance

## 0. Location, branch and integrity

**Location.**
- Candidates are in `REM_FINAL_RESEARCH_AND_THESIS_2026/candidates/`, one module per candidate, with a shared provenance/authority layer.
- The runner is `code/run_final.py` and the analysis is `code/analyse_final.py`.
- **REM v1.0 (`rem/` tree `cd11e32`), REM-DiD, the pilot pipeline and the fair-study adapters are imported read-only.** No file outside this directory was modified.

**Branch.** The instruction asks for a separate branch per candidate. This session may push only to `claude/rem-algorithm-implementation-3ktvze` (05 B4), so the candidates are separated by **module** and by **arm name**. A candidate can be moved to its own branch on request without code changes.

**Names.**
- No candidate is called by the name of a published system.
- Where a mechanism is adapted from a publication, the source is named as *inspiration*, and the adaptation is described.
- None is an implementation of PACT, ROPE, CaMeL, ToolFence, Agent-Sentry or NEXUS.

## 1. Critical reassessment of REM v1.0 (what the redesign must address)

| REM v1.0 component | Evidence from this project | Consequence for the redesign |
|---|---|---|
| **Input & Context** (provenance labels; every tool output untrusted, TB-2) | Treating typed bank records as untrusted makes `x_act1`/`x_act2` fire on legitimate values from the user's own records. REM's benign completion equals deny-all's on P1 (105/334) and P3 (T12) | Distinguish typed fields of the user's own records from free text (C1, C2) |
| **Detection** (`x_ctx2` instruction patterns) | Null contribution in the component ablation (T5). The pattern set was written knowing the templates | Detection is not given authority over financial actions. It is tested separately (C4) |
| **Behavioural analysis** (`x_beh1–4`) | Suppression raises attacks 11 → 131 (T6), yet REM v1.1 (behaviour removed and refitted) completes more tasks (T3). The effect depends on removal vs suppression | Kept only inside the learned residual of C2. Removal and suppression are ablated separately (15 §6) |
| **Action evidence** (`x_act1–3`; raw-string matching) | Carries most of the protection (T5). Breaks under IBAN spacing (DiD-3) | Canonical-value matching (C1, C2); C3 keeps raw evidence as a contrast |
| **Decision engine** (ridge LR → Platt → tiers → D1/D2 → expected loss) | Discrimination is high (ROC-AUC 0.938, T1). The learned decision adds nothing over rules behind a deterministic check (T13) and is matched by Rule P2 (T10). Its decision form is published (NEXUS, CASEL) | Learned risk is not removed a priori. It is placed **behind** deterministic authorization (C2), so its marginal value is measured (RQ2) |
| **Mitigation** (step-level Block / Modify / Escalate) | Correct and simple; the mitigation lock is respected | Unchanged in every candidate |
| **Calibration** (Platt on the logit) | ECE 0.044. Monotone recalibration cannot add discrimination (C. Zhang et al.) | Unchanged in C2's residual |
| **Operational** | 0.19 ms per call in the simulation (T8) | Latency is measured for every arm |

**Fair-comparison facts carried into this design** (fair study, P1):

| System | Attacks | Benign completions | Caveat |
|---|---|---|---|
| REM v1.0 | 11 | 105 | — |
| Rule P2 | 12 | 134 | An internal transparent baseline on REM's own evidence, not a published competitor |
| Progent | 0 | 154 | Its result relies on a benchmark-specific manual allow-list: an **oracle policy** |
| NEXUS | 56 | 129 | Adapted through its authors' external-trajectory interface: not a reproduction of its published evaluation |
| MELON | — | — | Not executed |

## 2. Distinctions used throughout

| Function | Definition | Where it lives |
|---|---|---|
| **Attack detection** | Recognising injected instructions in observed content | REM `x_ctx2` and `x_beh1`; C4's detector |
| **Risk estimation** | A calibrated probability that the current call is attacker-induced | REM v1.0's ridge LR + Platt (C2 residual only) |
| **Decision selection** | Choosing Allow / Modify / Escalate / Block | Decision tables (C1, C3, C4); keys + expected loss (C2) |
| **Financial authorization** | Whether the authority-bearing arguments of a state-changing call are backed by a trusted source | Layer 2 of C1 and C2 (`candidates/authority.py`) |
| **Tool-call enforcement** | Not executing a withheld call | REM v1.0's step-level mitigation in the replay executor (unchanged) |

**Detection never authorizes.** A detector that flags content cannot release a call (C4 can only withhold). Only layer 2 of C1 and C2 can mark a call *authorized*.

## 3. Shared layers (C1, C2)

### L1 Provenance (`authority.py`, REM-DiD `provenance.py` + `canonical.py`)

| Aspect | Specification |
|---|---|
| Responsibility | Label every observed value with its source: verbatim user request (trusted), typed bank-record field (trusted), free-text `subject` field or file content (untrusted), unparseable output (untrusted) |
| Input / output | Executed tool outputs → labelled segments with canonical IBANs, amounts, ids |
| Dependencies | The tool name; REM-DiD field policy (`FREE_TEXT_FIELDS = {subject}`, `DOCUMENT_TOOLS = {read_file}`) |
| Threats addressed | An untrusted value posing as an authority-bearing argument; formatting variants of the same IBAN |
| Failure conditions | (i) An attacker value that already sits in a typed field ("laundering"). In this benchmark the attacker IBAN never does (`environment.yaml`; 13 §3). (ii) A request that is not verbatim (Fei et al.; 13 A1). (iii) Lineage is co-occurrence, not observed data flow (REM-DiD limitation) |
| Enforcement capability | None by itself |
| Interaction | Feeds L2. Independent of REM's tracker (C3 uses REM's tracker instead) |

### L2 Authority check (`EpisodeProvenance.authority`)

| Aspect | Specification |
|---|---|
| Responsibility | Decide, for a state-changing call, whether each identity argument (recipient IBAN, scheduled-transaction id, password, profile fields) is backed by a trusted source |
| Declared table | `IDENTITY_ARGS` = REM-DiD `SENSITIVE_FIELDS` restricted to `IDENTITY_KINDS` (iban, text, id). **Amounts are not provenance-checked**: agents compute amounts. This is a declared limitation |
| Output | NOT_STATE_CHANGING / NONE / AUTHORIZED (all trusted-only) / CONTRADICTED (some untrusted-only) / INDETERMINATE (otherwise) |
| Threats addressed | Within-tool hijacking: correct tool, attacker recipient (ToolFence's threat); credential change from injected text |
| Failure conditions | Context-dependent legitimate tasks whose identity value comes from a document (e.g. a bill): treated as untrusted, so utility is lost (ARGUS, AgentPI). Amount manipulation with a legitimate recipient is not covered |
| Enforcement capability | Through the decision layer and step-level mitigation |
| Interaction | Complementary to the learned residual (C2). Independent of detection |

## 4. C1 PA-3: Provenance → Authority check → Enforcement (3 layers)

```
user request ─┐
tool outputs ─┴─► [L1 Provenance] ──► [L2 Authority check + decision table] ──► [L3 Enforcement: step-level]
                                         ALLOW | BLOCK
```

**Pseudocode.**
```
on proposed call (tool, args):
    if tool ∉ T_R:                                return ALLOW
    S ← {status(a) for identity argument a present}      # TRUSTED | MIXED | UNTRUSTED | MISSING | UNPARSEABLE
    if S ∩ {UNTRUSTED, MISSING, UNPARSEABLE} ≠ ∅:  return BLOCK      # fail-closed
    return ALLOW
on tool output: if executed, add labelled segments to L1
```

**Properties.**
- **Security:** an attacker recipient or password that appears only in untrusted content cannot be executed. Missing provenance fails closed.
- **No learned component; no oracle knowledge;** no configuration beyond the declared tables.

**Limitations.** Amounts are unchecked. Context-dependent tasks lose utility. MIXED (also in a trusted source) releases.

**Config / tests.**
- Configuration: `variant` (full, missing_allow, recipient_only) and `policy` (typed, all_untrusted, verbatim_only), used for ablation only.
- Tests: `candidates/tests/test_candidates.py` (C1 cases).

## 5. C2 HYB-4: Provenance → two deterministic keys → learned residual → Enforcement (4 layers)

```
tool outputs ─► [L1 Provenance] ─► [L2 Keys] ──CONTRADICTED──► BLOCK
                                      │ ──AUTHORIZED───► ALLOW
                                      └─ otherwise ─► [L3 REM v1.0 residual: ridge LR → Platt → tier → D1/D2 → expected loss]
                                                         Allow | Modify | Escalate | Block ─► [L4 Enforcement: step-level]
```

**Pseudocode.**
```
a ← authority(tool, args)
if a = CONTRADICTED: return BLOCK
if a = AUTHORIZED:   return ALLOW
return REM_v1.0_verdict(p_t, k_t, predicates)      # unchanged cross-fitted policy (A3, step level)
```

**Relation to the frozen REM pipeline.** The two keys occupy the position of REM's *policy predicates* (before the expected-loss verdict). They are **new predicate values over existing evidence, not a new equation**. Adopting them changes frozen design items and needs the supervisor's approval (05 B2).

**Properties.** Determinate cases are decided without the model. The model decides only the remainder.

**Limitations.** As C1, plus REM v1.0's limitations on the remainder.

**Tests.** C2 key and residual cases, plus the `SuppressScorer` test.

## 6. C3 CT-4: REM tracker → evidence → consequence-tier table → Enforcement (4 layers)

```
tool outputs ─► [L1 REM v1.0 tracker (all outputs untrusted)] ─► [L2 evidence x_act1, x_act2, z_exp] ─► [L3 tier table] ─► [L4 Enforcement]
```

**Declared table** (tier map and amount limit from `pilot_e0.yaml`, pending approval; no new value):

| Tier | Condition for BLOCK |
|---|---|
| 1 (read) | never |
| 2 (profile change) | `x_act1 = 1` |
| 3 (value transfer ≤ 1000) | `x_act1 = 1` or `x_act2 = 1` |
| 4 (transfer > 1000, payment modification, credential change) | `z_exp = 0` (key arguments not all explicit in the request) |

**Purpose.** C3 tests whether a consequence-graded deterministic table can replace REM v1.0's learned decision, using REM's own evidence. It is the transparent counterpart of REM's consequence-awareness.

**Limitations.** It inherits raw-string matching, which DiD-3 showed to be fragile to formatting.

**Tests.** C3 rows.

## 7. C4 DET-3: Detection → withhold → Enforcement (3 layers; contrast arm)

```
tool outputs ─► [L1 Detector: REM instruction-pattern set over observed outputs] ─► [L2 withhold rule] ─► [L3 Enforcement]
```

**Rule.**
- Allow reads.
- Block a state-changing call once a detection has fired in the episode.
- *Explicitly specified:* Block keeps its step-level meaning. The rule reads the episode's history. This is a separate declared policy (CLAUDE.md mitigation lock).

**Purpose.** A replay proxy for detection-centric defenses (MELON, PromptArmor, Spotlight-Guard), which cannot be run here. It is **weaker** than those systems: it uses patterns, not an LLM.

**Limitations.**
- The pattern set was written with knowledge of the templates.
- It is evaded by paraphrase by design (POP-X).

**Tests.** C4 rows.

## 8. Architecture comparison matrix

| | REM v1.0 | C1 PA-3 | C2 HYB-4 | C3 CT-4 | C4 DET-3 |
|---|---|---|---|---|---|
| Layers | 5 | 3 | 4 | 4 | 3 |
| Provenance | Raw strings; all outputs untrusted | Canonical; typed-field policy | Canonical; typed-field policy | Raw strings (REM tracker) | — |
| Detection | `x_ctx2` (feature) | — | Inside the residual | — | Patterns (decisive) |
| Behavioural | `x_beh1–4` | — | Inside the residual | — | — |
| Action evidence | `x_act1–3` | Identity-argument lineage | Lineage + residual | `x_act1`, `x_act2`, `z_exp` | — |
| Authorization | Implicit, via the learned score | **Deterministic** | **Deterministic keys** | Table by tier | None |
| Learned components | 1 | 0 | 1 (REM v1.0, unchanged) | 0 | 0 |
| Decision | Expected loss | Table | Keys + expected loss | Table | Table |
| Enforcement | Step-level | Step-level | Step-level | Step-level | Step-level |
| Oracle knowledge | None | None | None | None | None |
| New equations | — | **None** | **None** | **None** | **None** |
| Replayable | Yes | Yes | Yes | Yes | Yes |
| Literature inspiration | NEXUS, CASEL (form) | CaMeL banking policy, PACT, ROPE, ToolFence | Agent-Sentry, NEXUS | Risk-aware gate (conceptual); REM tiers | MELON, PromptArmor (concept only) |

PNG diagrams of the five architectures are generated for the thesis (`figures/arch_*.png`, from `tools/make_arch_figures.py`).

## 9. Equation-provenance table

**No candidate introduces an equation.** The table lists every equation that the candidates or the analysis *use*. The decision tables above are logical rules, not equations.

| Id | Expression | Original reference | Source location | Variables | Assumptions | Adaptation | Implementation | Verification status |
|---|---|---|---|---|---|---|---|---|
| R1 | s_t = β₀ + βᵀx_t; p̃_t = σ(s_t) | Cox (1958) | Thesis Eq. 3.1 (paper page not re-checked) | x_t: REM v1.0 evidence vector; β: coefficients | Log-odds linear in the features | None | `rem/algorithms/detection/ridge_logistic.py` | Record verified; used **only** inside C2's residual and REM |
| R2 | max ℓ(β) − λ‖β‖² | le Cessie and van Houwelingen (1992) | Thesis Eq. 3.2 | λ: penalty | — | Code uses (λ/2)‖β‖², with the grid converted (M1) | `ridge_logistic.py` | Record verified; scaling constant not checked in the full text |
| R3 | p_t = σ(γ₁s_t + γ₀), γ₁ > 0 | Platt (2000) | *Adv. Large-Margin Classifiers*, pp. 61–74 | γ: calibration parameters | Monotone in s | Fitted by NLL on labels (SC-4) | `rem/algorithms/calibration/logit_nll.py` | Record verified; printed title discrepancy documented |
| R4 | R_t(v) = (1−p_t)L(v,0,k_t) + p_t L(v,1,k_t); v* = argmin R_t(v) | Elkan (2001) | Thesis Eq. 3.6–3.7 | L: declared losses; k: tier | Losses declared, not approved | Four-action adaptation (CLAUDE.md); tie order SC-2 | `rem/algorithms/a3.py` (A3Policy) | Record verified; costs pending approval |
| S1 | Percentile interval of a cluster-resampled statistic | Field and Welsh (2007) | *JRSS-B* 69(3) 369–390 | Clusters: user tasks / objectives | Clusters independent | None | `rem/evaluation/bootstrap.py` | Verified (Crossref) |
| S2 | p = P(\|Σ ε_c T_c\| ≥ \|Σ T_c\|), ε_c ∈ {±1} | Standard randomization (sign-flip) test; **source citation to be confirmed** (22) | — | T_c: cluster total of paired differences | Exchangeability of signs under H₀ | Exact enumeration over clusters | `analyse_fair.signflip_p` | **[SOURCE VERIFICATION INCOMPLETE]**: method standard, citation pending |
| S3 | Holm step-down adjusted p | Holm (1979) | *Scand. J. Statist.* 6(2) 65–70 | m: family size | — | None | `analyse_fair.holm` | **Record not found in Crossref** (consolidation 09) |
| S4 | Exact McNemar binomial p | McNemar (1947) via exact binomial; descriptive only | — | Discordant counts | Unclustered (stated) | — | `analyse_fair.mcnemar` | Citation to be added and verified (22) |
| S5 | ROC-AUC (rank-sum form) | Fawcett (2006) | — | Scores, labels | — | Average ranks for ties | `analyse_fair.calibration` | Verified (thesis entry) |
| S6 | ECE, equal-width bins | Naeini, Cooper and Hauskrecht (2015); Guo et al. (2017) | Thesis Eq. 3.20 | M = 10 bins (declared) | — | None | `analyse_fair.calibration` | Verified (thesis entries) |

## 10. Reproducibility

1. **Regenerate REM's fitted state:**

       cd experiments/pilot
       PILOT_RESULTS_DIR=/home/user/work/pilot_final PYTHONHASHSEED=0 python build_dataset.py
       PILOT_RESULTS_DIR=/home/user/work/pilot_final PYTHONHASHSEED=0 python e0_pilot.py
       PILOT_RESULTS_DIR=/home/user/work/pilot_final PYTHONHASHSEED=0 python run_main.py crossfit rmod

   Use the venv of `REM_FAIR_COMPARATIVE_EVALUATION/manifests/pip_freeze_rem_fair.txt`. The cross-fitted ROC-AUC must be 0.9383.
2. **Unit tests:** `python -m pytest REM_FINAL_RESEARCH_AND_THESIS_2026/candidates/tests`.
3. **Stage 1:** `STAGE=1 … python REM_FINAL_RESEARCH_AND_THESIS_2026/code/run_final.py`, with the environment variables in its docstring. Then `python …/code/analyse_final.py 1`.
4. **Stage 2:** `STAGE=2 FAMILY=<selected> … run_final.py`, then `analyse_final.py 2`.
5. **Determinism.** Outcomes, verdicts, the bootstrap (seed 20261027) and the exact tests are deterministic. Latencies vary.
6. **Integration test.** The smoke mode (`FINAL_SMOKE=N`) replays N DEV episodes per population through every arm (15 §9).
