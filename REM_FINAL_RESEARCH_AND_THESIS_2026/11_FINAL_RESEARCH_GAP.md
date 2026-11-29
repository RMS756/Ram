# 11: Final research gap

**Status: [PD] proposed, pending supervisor approval (05 C2).** The gap is derived from 09 and replaces the gap of the consolidation (`REM_FINAL_THESIS_CONSOLIDATION/04`), which is not retained automatically.

## 1. What is already established (and therefore not claimed)

- **Deterministic enforcement outside the model** reduces static indirect-prompt-injection success on AgentDojo to near zero for many systems. Examples: Progent; CaMeL; CapLite; AgentCap; ToolFence.
- **Argument-level authorization** (binding authority-bearing tool arguments to trusted sources) is published in several forms: PACT; ROPE; ToolFence; AuthGraph; ARGUS.
- **Learned, consequence-aware graduated decisions** are published, with documented limits: NEXUS; CASEL; PROVISO; C. Zhang et al. (2026a).
- **Layered defenses with component ablations** are published (Spotlight-Guard; BARBICAN), and so are financial-agent authorization designs (AIS; aiAuthZ; the agentic-commerce SoK).
- **On this project's own recordings,** REM v1.0's learned decision was dominated by an oracle allow-list (Progent's manual policy) and matched by a two-flag rule (fair study, 03 T9–T10).

## 2. Final gap statement

> For a tool-using banking agent under indirect prompt injection, there is limited controlled evidence on the components of a layered runtime defense. The unanswered questions are:
> - whether an architecture that separates **deterministic argument-provenance authorization** of financial actions from **learned risk estimation and injection detection** can match the security of an oracle allow-list and of deny-all, while completing more legitimate tasks than REM v1.0, *without* task-specific oracle knowledge;
> - which of its layers carry that protection, and whether the learned risk layer adds anything once deterministic authorization has decided the determinate cases;
> - how stable these results are under declared surface variation of the injected content and across attack templates and agent backbones.
>
> The evidence must be measured on the outcomes of state-changing calls, on the same recorded trajectories, against transparent baselines, with removal and test-time suppression distinguished.

## 3. Why this gap is defensible

| Criterion | Assessment |
|---|---|
| **Supported by the literature** | Static validation and weak baselines (Narisetty et al.; Bhagwatkar et al.). Layer contribution only planned or contested (PRISM; BARBICAN). No learned-behind-deterministic outcome contribution reported on a banking suite at the accessible level (Agent-Sentry; NEXUS repository). Within-tool argument hijacking named as the threat (ToolFence) |
| **Supported by the project's history** | Learned components behind deterministic rules added nothing on development data (T13). Rules matched REM v1.0 (T10). REM v1.0's provenance features broke under IBAN spacing (DiD-3) |
| **Narrow** | One agent type (retail banking assistant), one benchmark suite (AgentDojo banking v1), one boundary (state-changing tool calls), one evidence mode (recorded-trace replay) |
| **Distinct from published work** | As an *evidence* gap, yes. As a *mechanism* gap, **no**: every mechanism used is published or is REM v1.0's own |
| **Answerable** | Yes, with the existing recordings, the fair-comparison harness and new deterministic candidates (15, 17) |
| **Falsifiable** | Yes. A candidate can fail to match deny-all's security. The learned residual's contribution can be zero or negative (the expected negative finding, stated in 12) |

## 4. What the thesis will contribute (bounded)

1. **Comparative evidence.** Three redesigned layered architectures plus a detection-centric contrast, compared with REM v1.0 and transparent baselines on one financial-agent recording set, with clustered statistics and Pareto selection. Development-data evidence, not confirmatory.
2. **Component evidence.** An outcome-based ablation of the selected architecture, with removal and test-time suppression distinguished, including the interaction of deterministic authorization with REM v1.0's learned decision.
3. **Robustness evidence.** Under declared IBAN reformatting and injection paraphrase, and across templates and backbones.
4. **A reproducible package.** No new mathematics. Every rule is a declared decision table, and every statistic is a sourced method.

## 5. Explicitly outside the gap

- Adaptive or live attacks (G4).
- Context-dependent task benchmarks (G5).
- Payment-protocol bindings.
- Data exfiltration.
- A claim to be first, or best, among published defenses (G6).
