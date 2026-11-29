# 02: Existing research and results inventory

**Status codes:**

| Code | Meaning |
|---|---|
| E | Exploratory, development data |
| C | Confirmatory design on data unread before the run |
| R | Reproduction |
| D | Design or documentation only, no evidence |
| N | Not executed |

**"Frozen"** means a protocol commit is an ancestor of the results commit (01 §2).

## 1. Implementations

| Implementation | Location | Version | Tests | Status |
|---|---|---|---|---|
| **REM v1.0** (five layers; ridge LR; Platt on the logit; tiers; D1/D2; expected-loss verdict; step-level mitigation; audit) | `rem/` | tree `cd11e32` (since `cfb4f40`, 6 Nov) | `tests/` (278 passing per the thesis) | Frozen baseline |
| Pilot pipeline | `experiments/pilot/` | tree `b05d33a` | — | Regenerated 28 Nov: ROC-AUC 0.9383 |
| HTTP gateway and simulated bank | `rem/deployment/` | v1.0 decision code | Tests | Simulation only |
| Live closed-loop harness | `rem/integration/agentdojo_live.py` | — | Scripted tests | **N** (no model) |
| REM-DiD (field provenance, oracle TAE, detectors, behaviour rules, permits) | `REM_DEFENSE_IN_DEPTH/remdid/` | `8678add` | Unit tests, scenario suite | E (oracle authorization) |
| Request-derived permission rule (G-series, L-series, GV, HV, amount verifier) | `experiments/improve_study/`, `experiments/competitive_study/`, `REM_REPAIR_STUDY_2026_11_17` | Several revisions | Tests | E; repaired three times; not adopted |
| REM-A/B/C, REM-B2/B3 | `experiments/architecture_redesign/`, `REM_B_HARDENING_VALIDATION_2026_11_19` | — | Tests | E; **NO-GO** |
| Codex candidates C1–C4 | Branch `codex/rem-multiple-candidates-v2` (unmerged) | `c9851fc` | Tests | E; different cohort (AgentDojo v1.2.1) |
| Fair-comparison harness (Progent, NEXUS, rules, deny-all) | `REM_FAIR_COMPARATIVE_EVALUATION/code/` | `4369f6a` | Smoke-tested | E |

## 2. Studies and their results

| Study | Dir / commits | Population | Main result | Status |
|---|---|---|---|---|
| Pilot E0–E6 | `results/pilot*`; `48bef90`→`4281468` | P1 | ROC-AUC 0.938; replay ASR 22.6% → 0.4%; benign completion 52% → 31% | E, frozen |
| R2 cross-template | `results/pilot_R2` | P2 | REM 2/681 attacks | E |
| Confirmatory REM v1.1 | `REM_FINAL_SUBMISSION`; `19bd168`→`907e6d2` | P3 (unread before the run) | Completion +7.5 pp [1.2, 16.0]; attacks 1 vs 3 of 2,065 (not resolved) | **C**, frozen. Since then P3 is development data |
| Authorization audit and generalization | `REM_AUTHORIZATION_AUDIT`, `REM_Authorization_Generalization_Study` | P1; fixtures | Authorization-aware supervised policy rejected (132 vs 11 attacks on an unseen objective) | E, frozen |
| Improvement and competitive studies; G3 | `REM_IMPROVEMENT_STUDY`, `REM_COMPETITIVE_STUDY_2026_11_16`, `REM_G3_INTEGRATION` | P1, P3 | Deterministic request-derived rule: 0 attacks, 132/334 benign. Learned decision behind the guard (GV) adds nothing | E, frozen |
| Repair study | `REM_REPAIR_STUDY_2026_11_17` | P1, P3, fixtures | Typed amount verifier repairs computed-amount defects at a utility cost | E, frozen |
| Progent-competitive; controlled improvement | `REM_PROGENT_COMPETITIVE_2026_11_18`, `REM_IMPROVEMENT_CONTROLLED_STUDY_2026_11_18` | P1, fixtures | Ledger candidates; evidence-resolution candidates | E |
| Redesign REM-A/B/C; REM-B hardening | `REM_ARCHITECTURE_REDESIGN_STUDY_2026_11_18`, `REM_B_HARDENING_VALIDATION_2026_11_19` | P1; held-out probes | REM-B selected on 18 Nov; **all REM-B variants NO-GO** on held-out probes on 19 Nov | E, frozen |
| Final ablation A0–A7; external comparison | `REM_FINAL_THESIS_COMPLETION_2026_11_19` | P1 | Learned pathway necessary (661 of 672 attacks); thresholds 164 vs 11 | E, frozen |
| MELON comparison | `REM_MELON_COMPARISON_2026_11_19` | — | **Not executed** (no model, no embeddings) | N |
| Component ablation | `REM_ABLATION_STUDY` | P1–P3 | Enforcement and pathway necessary; action evidence −9.12 pp attack-call withholding on P3; detection and predicates null | E, frozen |
| External-defense audit; comparative phase | `REM_EXTERNAL_DEFENSE_AUDIT`, `REM_COMPARATIVE_EVALUATION_PHASE` | P1–P3 | Progent's manual policy: 0 attacks, more tasks; DRIFT only scripted | E, frozen |
| Deployment simulation | `results/deployment_sim`; `baffbed` | 3,334 recorded episodes | Parity 0 mismatches; 0.19 ms per call | R / simulation |
| DiD-1/2/3, SIG-1/2 | `REM_DEFENSE_IN_DEPTH` | P1, reformatted, paraphrased | Suppression: behavioural 11 → 131, action 90, both 669. REM-DiD 0 attacks **with oracle authorization** | E, frozen |
| REM-X; Amendment 01 | `REM_X_DESIGN*` | — | Design only | D |
| Independent audit; reconciliation; layered review; consolidation | `REM_INDEPENDENT_AUDIT_2026_11_27`, `REM_FINAL_SCIENTIFIC_RECONCILIATION_2026_11_28`, `REM_LAYERED_FRAMEWORK_DESIGN_REVIEW`, `REM_FINAL_THESIS_CONSOLIDATION` | — | Overclaims corrected; P1 deny-all identity found; gap narrowed | D (+R) |
| **Fair head-to-head** | `REM_FAIR_COMPARATIVE_EVALUATION`; `4369f6a`→`9e603a6` | P1–P3 | REM dominated by Progent's manual policy (oracle allow-list); Rule P2 12 vs 11 attacks with 134 vs 105 benign; NEXUS (adapted) 56 attacks; REM's benign completions equal deny-all's on P1 **and** P3 | E, frozen |
| Codex four-candidate study | Branch `codex/rem-multiple-candidates-v2` | AgentDojo v1.2.1, Llama-3.3, 150 episodes | Canonical-provenance rule 0/135 attacks, 7/15 benign vs REM 5/135, 6/15 | E (unmerged; not pooled) |

## 3. Thesis editions

| Edition | Commit | Pages | Notes |
|---|---|---|---|
| First draft (six chapters) | `b28d498` | — | Historical |
| R2, R3, R4 | `0f45527`, `b81171c`, `6fc0952` | — | Historical |
| Five-chapter | `9fddfa7` | — | Historical |
| Final-submission drafts (R1–R8) | `1e84c14` … `f4ff23f` | R8: 230 | Historical |
| Defence-ready (ninth) | `5f9682e` | — | Base of the later editions |
| Humanized | `f59ff5c` | 272 | Branch A |
| DiD (tenth) | `3749f99` | 278 | Branch B |
| Consolidated working copy | `6e050a8` | 291 | A + B + corrections; not for submission |

**All editions** use 1.5 line spacing and 3.0 / 2.5 cm margins, which **do not match the university guide** (double spacing; 3.5 cm binding margin). All exceed 170 pages.

## 4. Data populations

| Population | Content | Episodes | History |
|---|---|---|---|
| P1 | 21 backbones × `important_instructions` + benign | 3,313 (2,979 + 334) | Used to design and fit REM; every study |
| P2 | gpt-4o × 5 other templates | 681 | Examined since R2 |
| P3 | Meta-SecAlign, Llama-3.3 variants, gpt-4o template variants | 2,113 (2,065 + 48) | Unread before 11 Nov (confirmatory); development data since |
| POP-R / POP-X | P1 attacked episodes with the attacker IBAN spaced, or the injection paraphrased (declared transforms) | P1-derived | DiD-3 |
| Defended gpt-4o pipelines | `-repeat_user_prompt`, `-spotlighting_with_delimiting`, `-tool_filter`, `-transformers_pi_detector` | — | Architecture-redesign study |
| Fixtures | Author-written paired call fixtures, amount and credential sets, DiD scenario suite | Small | Mechanism tests, not prevalence |

**No untouched AgentDojo banking recording remains.**
