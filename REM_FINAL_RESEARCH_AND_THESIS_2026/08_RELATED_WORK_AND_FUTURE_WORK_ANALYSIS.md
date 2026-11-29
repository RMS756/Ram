# 08: Related Work and Future Work analysis

**Evidence limit.** Related Work and Future Work sections are full-text sections.
- They were read only for the six F-level papers (earlier session; thesis Table 2.3).
- For every other study, only what its **abstract** states about prior work or future directions is recorded below.
- An empty cell means "not determinable", not "absent".

## 1. Future-work directions stated in the accessible text

| Direction | Stated by (level) | Relevance to a financial agent | Feasible in this thesis? |
|---|---|---|---|
| Evaluate against adaptive, defense-aware attackers | Zhan et al. 2025 (A); Nasr et al. 2025 (A); Narisetty et al. 2026 (A, "stronger optimized white-box GCG attack remains open"); AutoDojo (A) | High: the payee IBAN is a single, attacker-chosen value | **No.** It needs live agents (B6). Recorded as future work and as a threat to validity (27) |
| Stronger benchmarks: fix success metrics and bugs; add second-order attacks | Bhagwatkar et al. 2025 (A) | High: the AgentDojo banking suite is the environment | Partly: declared surface transforms (POP-R, POP-X) only. Not adaptive |
| Context-dependent tasks, where runtime data legitimately decides the action | AgentPI SoK (A); ARGUS (A) | High: e.g. "pay the bill in this file" | Partly: the own-record branch of C1 and the per-user-task breakdown expose it. A new benchmark is out of scope |
| Report fidelity/utility with security; the operating point is a deployment choice | Hermon et al. 2026 (A) | High: blocking a legitimate payment has a cost | **Yes:** benign completion and completion under attack are co-primary; Pareto selection is used |
| Measure layer contribution; ablation methodology | PRISM (A: methodology outlined, results preliminary); BARBICAN (A: three-point roadmap) | High for a layered design | **Yes:** Part VIII (removal vs suppression) |
| Transfer of fitted controllers across tasks | PROVISO (F: "we do not study transfer") | Medium | **Yes, partially:** grouped DEV/EVAL split by user task |
| Measure intervention effectiveness instead of assuming it | CASEL (F) | Medium | Yes, at step level in replay: an executed vs withheld call is observed directly |
| Enforce controls outside the model; corroborate sources | FARSIGHT (A) | High | Yes: every candidate enforces outside the model |
| Authenticate user text verbatim across context transformations | Fei et al. 2026 (A) | High | Assumed, not tested: AgentDojo replay has no compaction (13 §Assumptions) |
| Agent-payment protocol bindings (mandates, consume-once) | Lan et al. 2026 (A); Aviv et al. 2026 (A) | High in deployment | **No.** Protocol layer out of scope |
| Use PromptArmor as a standard baseline | Shi et al. 2025 (A) | Medium | **No:** it needs an LLM. A rule-based detection arm (C4) is the replay proxy, and this is stated as a weaker substitute |

## 2. How the Related Work of the closest studies positions them

- **Progent (F).** Positions itself against prompt-level and detection defenses, and against static policies. Its manual AgentDojo policy is oracle knowledge of each task's allowed calls; this is the caveat carried into every comparison here.
- **MELON (F).** Positions itself against training-based defenses and detectors that harm utility.
- **Task Shield (F).** Positions itself against defenses that prevent harmful actions instead of enforcing task alignment.
- **Narisetty et al. (2026) (A).** The abstract itself is a Related-Work synthesis. It groups CaMeL, FIDES, Progent, RTBAS and FORGE as out-of-band defenses, and states that all are validated only statically.
- **NEXUS (A, R).** The repository contrasts learned scoring with rule-only intervention.
- **For the A-level studies**, Related Work positioning beyond the abstract is **n.d.**

## 3. What the Related/Future Work evidence implies for this thesis

1. The literature asks for **comparisons with simple, transparent baselines**, made explicit by Bhagwatkar et al. (2025) and, implicitly, by NEXUS's rule-only comparison. Every candidate here is reported with B0, deny-all and Rules P1/P2/A2 on the same recordings.
2. The literature asks for **component-contribution measurement with a sound ablation method** (BARBICAN, Spotlight-Guard, PRISM). That is Part VIII.
3. The literature's strongest demand, **adaptive evaluation**, cannot be met. The thesis says so in its RQs (12), scope (13) and limitations (27), and does not phrase any RQ that would require it.
