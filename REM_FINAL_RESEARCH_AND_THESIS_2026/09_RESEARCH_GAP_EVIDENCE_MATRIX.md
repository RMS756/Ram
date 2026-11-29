# 09: Research gap evidence matrix

**How to read this matrix.**
- Each row is a candidate gap direction from Part III §5. It is tested against the 50-study corpus (06, 07).
- A row is **retained** only if the corpus supports it and the project can investigate it experimentally.
- Claims about prior work are bounded by evidence level: most are A, so the absence of a mechanism or an analysis in an abstract is **not** proof that the paper lacks it.

## 1. What is solved, partly solved, unresolved, or not establishable here

| Topic | State in the literature | Evidence (level) |
|---|---|---|
| Deterministic enforcement at the tool boundary reduces static IPI success on AgentDojo | **Solved at the static-benchmark level.** Many systems report near-zero ASR | Progent (F); CaMeL (R); CapLite, AgentCap, ToolFence, ClawGuard, SPA (A) |
| Argument-level (within-tool) authorization | **Mechanism published**, in several forms | ToolFence, PACT, ROPE, AuthGraph, ARGUS, AgentCap (A); CaMeL banking policy (R) |
| Learned, consequence-aware graduated decision | **Mechanism published**; limits documented | NEXUS (A, R); CASEL, PROVISO, C. Zhang et al. (F) |
| Layered defenses with component ablation | **Partly solved.** Reported for non-financial or LLM-judge designs. Ablation methods themselves are contested (deletion vs substitution) | Spotlight-Guard, BARBICAN, UAV DiD (A); Agent-Sentry per-layer n.d. |
| Interaction between deterministic authorization and a learned risk decision on the same trajectories | **Unresolved in the accessible evidence.** Agent-Sentry and NEXUS combine the two; at A/R level neither reports the learned part's marginal outcome contribution *behind* the deterministic part on a financial suite | Agent-Sentry (A); NEXUS repository (R: no binary-detection gain over rules); project T13 (exploratory: a learned decision behind a request rule adds nothing) |
| Separation of injection *detection* from financial-action *authorization* | **Partly solved.** The out-of-band literature argues for authorization over detection, but evidence on banking actions measured on one recording set is scarce | Narisetty et al. (A); Bhagwatkar et al. (A); project T5 (detection evidence null in REM v1.0) |
| Robustness of provenance matching to surface variation of authority-bearing values (IBAN formatting, paraphrase) | **Unresolved at abstract level** for banking. Fei et al. show attribution failures of a different kind (compaction) | Fei et al. (A); project DiD-3 (POP-R broke REM v1.0's provenance features) |
| Utility cost of provenance authorization vs deny-all and an oracle allow-list on banking tasks | **Partly solved.** Utility under attack is reported per system, but rarely against deny-all, and the oracle nature of manual policies is rarely stated | CapLite, ToolFence (A); project T9, T12 |
| Robustness to adaptive attackers | **Unresolved, and not establishable here** (no live agents) | Nasr et al.; Zhan et al.; AutoDojo; Narisetty et al. (A) |
| Context-dependent financial tasks | **Unresolved**; new benchmarks proposed | AgentPI, ARGUS (A). Only partly examinable here (own-record branch; per-task results) |
| Payment-protocol bindings (mandates, replay) | Active, protocol-level | AP2 papers (A). **Out of scope** |

## 2. Gap table (retained rows feed 11)

| Id | Proposed gap | Prior studies | Their limitation relevant here | Unresolved issue | Planned method | Retained? |
|---|---|---|---|---|---|---|
| G1 | Comparative evidence, on one financial-agent recording set, for architectures that separate argument-provenance **authorization** from learned **risk estimation**, against transparent baselines | Progent, CapLite, ToolFence, AgentCap (A/F); NEXUS (A, R); REM v1.0 fair study (T9–T12) | Each system is evaluated on its own agents and suites. Baselines rarely include deny-all and simple rules. Manual policies are oracle knowledge | Whether a provenance-authorization architecture without oracle knowledge reaches the security of the oracle policy and deny-all, with higher benign completion, on banking recordings | Candidates C1–C4 + REM v1.0 + B0, deny-all, Rules P1/P2/A2, Progent (oracle), NEXUS (adapted) on P1–P3 with a grouped DEV/EVAL split; clustered bootstrap; Pareto selection (15) | **Yes → RQ1** |
| G2 | Measured contribution and **interaction** of layers in the selected architecture, measured on outcomes, with removal and suppression distinguished | BARBICAN, Spotlight-Guard, UAV DiD (A); project T4–T6 | Non-financial settings; ablation method contested; contribution often measured on detection rates instead of outcomes | Whether each layer, and in particular the learned risk layer behind deterministic authorization, changes executed attacker actions or benign completion | Ablation arms (Part VIII): layer removed (refit) vs suppressed; detection-only; enforcement-only; provenance, behavioural and action ablations; paired cluster tests (19) | **Yes → RQ2** |
| G3 | Robustness of the candidates to declared surface variation and to unseen attack templates and backbones | Fei et al. (A); AutoDojo (A); project DiD-3 | Not reported for banking authority values at the accessible level | Whether canonical-entity provenance keeps its security and utility when the attacker IBAN is reformatted or the injection paraphrased, and across P2 templates and P3 backbones | POP-R, POP-X transforms; P2 and P3 populations; per-objective and per-template breakdown (15, 18) | **Yes → RQ3** |
| G4 | Adaptive-attacker robustness | Nasr et al.; Zhan et al.; Narisetty et al. (A) | Requires live, defense-aware attacks | — | **Infeasible** (no model access) | **No.** Limitation and future work |
| G5 | Context-dependent financial tasks benchmark | AgentPI, ARGUS (A) | Requires a new benchmark | — | Out of scope | **No.** Discussed as a limitation |
| G6 | "First layered framework for financial agents" | Mao et al. SoK; AIS; aiAuthZ; Spotlight-Guard | Layered and financial-specific designs exist | — | — | **No. Not defensible** |

## 3. Claims the gap must NOT make (from §1)

- **Not "no prior work on layered / provenance / financial-authorization defenses".** All three exist.
- **Not "first argument-level authorization".** ToolFence, PACT, ROPE, AuthGraph and AgentCap describe it.
- **Not "robust to adaptive attacks".** That is untested.
- **Not "outperforms the state of the art".** No study here is run under the other systems' conditions. Within this thesis's recordings, comparisons are reported per declared metric only.
