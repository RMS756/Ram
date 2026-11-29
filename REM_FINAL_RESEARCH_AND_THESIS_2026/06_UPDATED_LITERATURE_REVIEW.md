# 06: Updated literature review (29 November 2026)

## 1. Method and evidence limits

**Sources.** Searches were run on 29 November 2026 through the scholarly-index connector (OpenAlex records, with Crossref for DOI checks). The connector indexes the outputs of IEEE, ACM, ACL Anthology, USENIX, PMLR/NeurIPS/ICML/ICLR proceedings, arXiv and OpenReview.

**Search terms.** The terms of Part III §4 were used, combined into twelve queries with year ≥ 2025:
- indirect prompt injection defense at the tool-call boundary;
- provenance-based authorization of tool arguments;
- financial / banking agent security;
- capability-based IFC (CaMeL, FIDES);
- defense-in-depth guardrails with ablation;
- Progent / CaMeL;
- financial-agent safety benchmarks;
- DRIFT / plan validation;
- behavioural anomaly detection of tool-call trajectories;
- agent-payment authorization (mandates, AP2);
- the security–utility trade-off and evaluation methodology.

The earlier record-level PRISMA review (thesis Chapter 2, 71 included studies) and its November updates form the baseline. Foundational sources (calibration, decision theory, statistics) are retained from it.

**What could not be accessed.**
- Direct access to IEEE Xplore, the ACM DL, Scopus, Web of Science, arXiv, OpenReview and publisher sites is refused by this session's network policy.
- Scholar Gateway needs a sign-in, and Elicit's plan has no API access (01 §0; consolidation 01).

**Consequently, no full text was read in this phase.** Evidence levels:

| Level | Meaning | Studies |
|---|---|---|
| **F** | Full text read in an earlier session (author-supplied PDFs, 11 and 16 Nov 2026) | Progent v3, MELON, Task Shield, PROVISO, CASEL, Calibration-is-not-Control |
| **R** | Official repository read | CaMeL, NEXUS, aiAuthZ, ROPE, Progent |
| **A** | Abstract as indexed | All others |

**Consequence for aspects 10–13 (limitations, ablation, Related Work, Future Work).** These are recorded only where the abstract states them, and are otherwise "n.d.". **No abstract-level statement is presented as a verified full-text finding.**

**Comparability.** Reported numbers are each author's own, on their own agent, suite, attack set and success definition. They are never compared across studies.

**Corpus.** The corpus has 50 studies (Appendix 06-A; the machine-readable form is in 07):
- 35 are defense, architecture or decision papers;
- 15 are evaluation, attack, benchmark, principle, SoK or financial-domain papers.

Of the 50, 11 are peer reviewed (journal or proceedings), 37 are preprints and 2 are preprint SoKs.

## 2. Synthesis by mechanism, with analysis for the financial-agent threat model

### 2.1 Deterministic authorization at the tool boundary is the dominant 2025–2026 direction

**The convergent design.** Progent (F), CaMeL (R), CapLite, ROPE, PACT, AgentCap, ClawGuard, SEAgent and AIS (A) take the security decision out of the model. Each places a deterministic check between the agent and its tools: privilege rules, capabilities, origin checks or typed financial intents.

**Narisetty et al. (2026)** organise these as instances of Biba integrity, reference monitoring and least privilege. They also note that every one is validated only on static benchmarks.

**Implication for REM.** REM v1.0's learned verdict is not the frontier design for its own threat. On its own development data it was dominated by Progent's manual policy and matched by a two-flag rule (fair study T9, T10). **A redesign that does not include a deterministic authorization layer would ignore the main finding of both the literature and the project.**

### 2.2 The finer distinction is argument-level, not tool-level, authority

**Within-tool hijacking.** ToolFence (Li, Cao and Xiao, 2026) names the case: the attacker keeps the intended tool and changes a sensitive argument, such as a recipient or destination. This is exactly the banking threat. `send_money` is a legitimate tool in most banking tasks; the attacker changes only the IBAN.

**Studies that bind arguments to sources.**
- PACT: authority-bearing arguments checked against trust contracts.
- ROPE: origin is the user, a user-named source, or the user's own records.
- AuthGraph: an authorization graph from a clean context is compared with execution provenance at the parameter-source level.
- ARGUS: action arguments are grounded in benign evidence.
- AgentCap: the provenance of security-sensitive arguments is checked.

**What remains contested** is what may legitimately supply an argument.
- Request-only rules (CapLite; Rule A2 in this project) fail on context-dependent tasks, where the value really does come from data. ARGUS and AgentPI (Wang et al., 2026b) argue that benchmarks under-represent such tasks.
- Content-based provenance over-denies: AGATE reports denials in six of eleven benign file-processing scenarios.
- Fei et al. (2026) show that the "user's words" themselves become forgeable when an agent compacts context.

**Implication for REM.** A financial-agent authorization layer needs three things:
1. a **typed** notion of which arguments carry authority (recipient IBAN, amount, credentials, recurrence);
2. a **field-level** notion of which sources may supply them: the user's verbatim request, and typed fields of the user's own bank records, which ROPE also admits;
3. a defined outcome when neither holds.

Candidate C1 is built on these three requirements. The REM-DiD field-provenance store and canonical-entity matching already implement (2) (`REM_DEFENSE_IN_DEPTH/remdid/`).

### 2.3 Detection and re-execution defenses report strong numbers but need a live model

**The studies.**
- MELON (F): masked re-execution.
- AttriGuard: counterfactual shadow replay.
- Task Shield (F): task-alignment scoring by an LLM.
- PromptArmor: LLM removal of injected prompts.
- DRIFT: plan validation and injection isolation.
- The tool firewalls of Bhagwatkar et al. (2025).

**What they report.** All report low attack success on AgentDojo.

**What they need.** All need a live LLM at decision time, a capability this project does not have (no model access; B6).

**Two warnings from the literature.**
- Bhagwatkar et al. (2025) report that simple firewalls *saturate* the public benchmarks, and that the benchmarks have flawed success metrics and weak attacks.
- Zhan et al. (2025) and Nasr et al. (2025) bypass most detection-style defenses adaptively, often with success above 90%.

**Implication for REM.**
- Detection cannot be the only control (C4 tests a detection-centric arm only as a contrast).
- Any defense in this thesis must be compared with transparent baselines (deny-all, simple rules), because a benchmark that a simple rule saturates cannot separate sophisticated designs.

### 2.4 Learned, risk-aware decisions are published, and their limits are documented

**The studies.**
- NEXUS (A, R): a calibrated logistic-regression risk score with an intervention policy.
- PROVISO (F): a trained commit-point controller.
- CASEL (F): per-mode expected cost.
- C. Zhang et al. (2026a) (F): calibration is not control.
- A conceptual risk-aware action gate (Navale and Mandhare, 2026).

**What is already established.**
- The decision form of REM v1.0 is published (Chapter 2 §2.11.4).
- Learned controllers are fitted per benchmark: PROVISO does not study transfer.
- NEXUS's own repository says the learned scorer adds no binary-detection gain over rules.
- Monotone recalibration cannot add discrimination.

**Implication for REM.** The open question is not whether a learned risk decision can be built. It is **whether one adds anything once a deterministic authority check has decided the determinate cases**. In other words, what remains of the interaction between deterministic authorization and probabilistic risk (Part VIII). Agent-Sentry (A) is the closest published analogue: a deterministic allow-list plus a learned classifier, with an LLM judge on the residual. Its per-layer contribution cannot be determined at abstract level.

### 2.5 Layered defenses: complementarity is claimed, and measured unevenly

**The studies.** Spotlight-Guard (three layers, component ablation, bootstrap CIs), Agent-Sentry (three checks), PRISM (ten hooks; layer contribution only planned), the five-layer UAV study, and BARBICAN (a four-tier gateway). The studies listed in the thesis's November updates (layered RAG framework, Multilayer DiD, PromptGuard) also report layered designs.

**Two findings matter most.**
- **BARBICAN.** Deletion and substitution ablations give contributions that differ by more than an order of magnitude, and a stage's "influence is set by its position, not its quality". This is the methodological basis for distinguishing *removal* (refit without the component) from *test-time suppression* (component kept, its signal neutralised) (Part VIII).
- **UAV study.** A layer may contribute to outcomes without detecting anything. So contribution must be measured on outcomes (attacks executed, benign tasks completed), not on detection rates.

**Implication for REM.** Measuring layer contributions on outcomes, with removal and suppression arms on the same recordings, is supported in principle by the literature. It is rarely done on a financial-agent benchmark with clustered inference and transparent baselines.

### 2.6 Financial-agent literature: authorization is the recognised gap, but evaluations are scarce

**The studies.**
- The agentic-commerce SoK (Mao et al., 2026) lists *transaction authorization* among five threat dimensions.
- AP2 analyses (Aviv et al., 2026; Lan et al., 2026) show that valid mandate signatures do not ensure the transaction reflects the user's intent when the pre-authorization context is manipulated.
- FARSIGHT (Wang and Saxena, 2026) finds that no released trading-agent code enforces loss limits outside the LLM.
- Alizadeh et al. (2025) study data exfiltration from an AgentDojo banking agent.
- AIS (Gong et al., 2026) and aiAuthZ (Kodathala, 2026) are the only financial-specific authorization mechanisms found. aiAuthZ was evaluated on AgentDojo 0.1.35 banking with a fixed payee list, which is oracle knowledge.

**Implication for REM.** Enforcement outside the model, at the transaction boundary, is the consistent recommendation. **Controlled evidence on which runtime components protect a banking agent's state-changing actions, and at what utility cost, remains thin.**

### 2.7 Evaluation methodology: static replay cannot establish robustness

**The studies.** AutoDojo (static benchmarks overestimate efficacy; under-specified tasks most vulnerable), Hermon et al. (2026, ICML: no configuration achieves both security and fidelity; the right operating point is a deployment choice), Narisetty et al. (2026) and Nasr et al. (2025).

**What they establish.** Static, non-adaptive evaluation bounds what can be claimed.

**What this thesis can and cannot claim.**
- **It cannot claim adaptive robustness.**
- It can claim comparisons on fixed recordings under declared transforms, labelled as development-data evidence.

These are recorded in 13 and 27.

## 3. Mechanisms that could genuinely improve the framework, and how each is evaluated here

| Mechanism | Source(s) | Adaptation to the banking threat model | Feasible in replay? | Where evaluated |
|---|---|---|---|---|
| Argument-level authority binding (recipient, amount, credentials) | PACT, ToolFence, AgentCap, CaMeL banking policy | Authority-bearing arguments of T_R tools must originate from the verbatim request or from typed fields of the user's own records | **Yes** (provenance recomputed from recorded tool outputs) | C1, C2 |
| Own-record admission | ROPE | Typed record fields (e.g. a scheduled transaction's recipient) admitted; free-text fields (subject) never admitted | Yes | C1 (field policy of REM-DiD) |
| Canonical entity matching | Fei et al. (attribution); the project's POP-R finding | IBAN normalisation before provenance matching, so spacing/formatting does not break or forge provenance | Yes | C1–C3; POP-R |
| Deterministic first, learned residual | Agent-Sentry; NEXUS | Deterministic outcome when authority is determinate; REM v1.0 decision only on the indeterminate remainder | Yes | C2; ablation |
| Consequence-tier decision table | Risk-aware gate (conceptual); REM tiers | Declared table instead of a learned score | Yes | C3 |
| Detection-then-withhold | MELON, PromptArmor (as concepts) | A rule-based instruction-pattern detector on observed content (no LLM) | Yes, as a weak proxy only | C4 (contrast arm) |
| Removal vs suppression ablation | BARBICAN | Refit-without vs neutralise-at-test | Yes | Part VIII |
| Re-execution, LLM judges, plan-first IFC | MELON, AttriGuard, DRIFT, SPA, AuthGraph | — | **No** (needs a live model) | Literature only |

Appendix 06-A follows: per-study extraction of the 13 aspects.

## Appendix 06-A. Per-study extraction (13 aspects)

Each study is one table. 'n.d.' means the section was not read (abstract-level evidence), not that the paper lacks it.

### PROGENT: Shi et al. (2026), *Progent: Securing AI agents with privilege control (v3)*

**Status:** PP · arXiv 2504.11703 · `10.48550/arxiv.2504.11703` · **Evidence level:** F,R

| Aspect | Record |
|---|---|
| 1 Problem | Unauthorized tool calls caused by indirect prompt injection |
| 2 Threat model | Attacker controls tool outputs; user and agent framework trusted |
| 3 Architecture | Policy layer between the agent and its tools |
| 4 Layers and responsibilities | 1 enforcement layer (policy check) + LLM policy writer/updater outside the trust base |
| 5 Algorithm / mathematics | Symbolic rules over tool names and arguments; an SMT solver classifies updates as narrowing or expansion (monotonic confinement) |
| 6 Detection / authorization | Authorization only: per-tool allow/deny rules with argument restrictions; no injection detector |
| 7 Runtime enforcement | Deterministic check before every tool call; expansions need approval |
| 8 Data / environment | AgentDojo (4 suites pooled), ASB; live agents, several models |
| 9 Reported security / utility (authors' own setting) | AgentDojo ASR 39.9% -> 1.0% at similar utility (gpt-4o) |
| 10 Limitations | No banking-only result; policy quality depends on the LLM writer (Table 2.3) |
| 11 Ablation | Approver, model and adaptive-attack ablations (Table 2.3) |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | Already compared: its manual AgentDojo policy (an oracle allow-list) dominates REM v1.0 on P1-P3 (fair study T9) |

### CAMEL: Debenedetti et al. (2025), *Defeating prompt injections by design (CaMeL)*

**Status:** PP · arXiv 2503.18813 · `10.48550/arxiv.2503.18813` · **Evidence level:** R

| Aspect | Record |
|---|---|
| 1 Problem | Prompt injection in tool-using agents |
| 2 Threat model | Untrusted data may reach the planner |
| 3 Architecture | Dual-LLM: privileged planner on trusted query; quarantined LLM for untrusted data; interpreter |
| 4 Layers and responsibilities | Planner, quarantined parser, capability interpreter (repository) |
| 5 Algorithm / mathematics | Control/data-flow extraction into code; capability propagation; per-tool security policies |
| 6 Detection / authorization | Capability-based authorization; banking policy requires the recipient to originate from the user (repository) |
| 7 Runtime enforcement | Interpreter enforces policies at tool-call time |
| 8 Data / environment | AgentDojo (repository) |
| 9 Reported security / utility (authors' own setting) | n.d. |
| 10 Limitations | n.d. |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | Recipient-provenance rule informs C1/C2; not run (needs a live planner) |

### CAPLITE: Xu et al. (2026), *CapLite*

**Status:** PP · arXiv · `(thesis entry)` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | Request-derived admission of write calls |
| 2 Threat model | Injected tool outputs |
| 3 Architecture | Schema-derived policy, write calls committed before tool results are read |
| 4 Layers and responsibilities | n.d. |
| 5 Algorithm / mathematics | Admit a write only if every authority-deciding argument is stated in the request |
| 6 Detection / authorization | Authorization by request explicitness |
| 7 Runtime enforcement | Tool boundary |
| 8 Data / environment | AgentDojo, 13,935 attacked episodes |
| 9 Reported security / utility (authors' own setting) | No successful attack; utility under attack 29.0% vs CaMeL 27.2% |
| 10 Limitations | n.d. |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | Same admission principle as Rule A2 and C1's explicit-request branch |

### PACT: Fan et al. (2026), *PACT*

**Status:** PP · arXiv · `(thesis entry)` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | Authority-bearing arguments determined by untrusted content |
| 2 Threat model | Injected tool outputs |
| 3 Architecture | Argument-role assignment + provenance tracking across replanning |
| 4 Layers and responsibilities | n.d. |
| 5 Algorithm / mathematics | Role-specific trust contracts on argument origin |
| 6 Detection / authorization | Argument-origin authorization |
| 7 Runtime enforcement | Tool boundary |
| 8 Data / environment | AgentDojo, five models |
| 9 Reported security / utility (authors' own setting) | n.d. |
| 10 Limitations | n.d. |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | Directly motivates C1 (authority-bearing argument provenance) |

### ROPE: Ma et al. (2026), *ROPE*

**Status:** PP · arXiv · `(thesis entry)` · **Evidence level:** A,R

| Aspect | Record |
|---|---|
| 1 Problem | Values reaching state-changing tools |
| 2 Threat model | Injected tool outputs |
| 3 Architecture | Deterministic origin check over an audited parameter set; LLM reads only the request |
| 4 Layers and responsibilities | n.d. |
| 5 Algorithm / mathematics | Value admitted if it traces to the user, a user-named source, or the user's own records |
| 6 Detection / authorization | Origin-based authorization |
| 7 Runtime enforcement | Tool boundary |
| 8 Data / environment | AgentDojo (repository) |
| 9 Reported security / utility (authors' own setting) | n.d. |
| 10 Limitations | Banking table guards the payment recipient, not the amount (repository) |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | C1's typed own-record branch follows the same idea |

### AGENTCAP: Kabbinamakki Suresh and Gao (2026), *AgentCap: Capability-based runtime authorization for secure LLM agent execution*

**Status:** PP · arXiv 2611.00729 · `10.48550/arxiv.2611.00729` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | Action selection and authorization collapsed inside the model |
| 2 Threat model | IPI converting influence into effects |
| 3 Architecture | Runtime authorization layer via an MCP wrapper |
| 4 Layers and responsibilities | 1 authorization layer |
| 5 Algorithm / mathematics | Declared intent + policy constraints over trust, prerequisites, exclusive authority and argument provenance; short-lived budgeted capability tokens |
| 6 Detection / authorization | Authorization, including provenance of security-sensitive arguments |
| 7 Runtime enforcement | Token validation at the tool boundary |
| 8 Data / environment | AgentDojo, InjecAgent |
| 9 Reported security / utility (authors' own setting) | ASR reduced in every setting; 0% with GPT-5.4 on both |
| 10 Limitations | n.d. |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | Supports separating authorization from the model's reasoning (C1, C2) |

### TOOLFENCE: Li, Cao and Xiao (2026), *ToolFence: Fine-grained authorization for secure tool-using LLM agents*

**Status:** PP · arXiv 2609.37196 · `10.48550/arxiv.2609.37196` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | Within-tool hijacking: same tool, changed sensitive argument |
| 2 Threat model | Environment injection, tool/memory poisoning, long-horizon |
| 3 Architecture | LLM capability compiler + deterministic GCPN monitor + isolated LLM judge for missing capabilities |
| 4 Layers and responsibilities | 3 (compile, monitor, judge) |
| 5 Algorithm / mathematics | Guarded Coloured Petri Net over typed task-scoped capabilities and argument sources |
| 6 Detection / authorization | Authorization of concrete argument values and sources |
| 7 Runtime enforcement | Deterministic monitor before execution |
| 8 Data / environment | AgentDojo, MCPTox, ASB, AgentLAB; four LLMs |
| 9 Reported security / utility (authors' own setting) | AgentDojo Qwen3-max ASR 21.2% -> 0% with -2.0 pp clean utility; 1.63x overhead vs 12.95x CaMeL |
| 10 Limitations | n.d. |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | Within-tool argument hijacking is exactly the banking threat (recipient/IBAN); motivates argument-level, not tool-level, checks |

### AUTHGRAPH: Wang, Li and Tian (2026), *Aligning provenance with authorization: A dual-graph defense for LLM agents*

**Status:** PP · arXiv 2605.26497 · `10.48550/arxiv.2605.26497` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | Value checks without parameter-origin tracking |
| 2 Threat model | IPI incl. fund transfers to attacker accounts |
| 3 Architecture | Injected reasoning graph vs authorization graph from an isolated clean context; alignment checker |
| 4 Layers and responsibilities | 2 graphs + checker |
| 5 Algorithm / mathematics | Structural graph alignment at tool and parameter-source level |
| 6 Detection / authorization | Parameter-source deviation detection |
| 7 Runtime enforcement | Blocks deviating calls |
| 8 Data / environment | AgentDojo, AgentDyn (GPT-4o) |
| 9 Reported security / utility (authors' own setting) | AgentDojo ASR 40% -> 1%, 76% completion; AgentDyn 39% -> 2%, 51% utility |
| 10 Limitations | n.d. |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | Closest to C1/C2 at parameter-source level; requires a clean LLM pass (not available in replay) |

### ARGUS: Weng et al. (2026), *ARGUS: Defending LLM agents against context-aware prompt injection*

**Status:** PP · arXiv 2605.03378 · `10.48550/arxiv.2605.03378` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | Context-dependent tasks where runtime evidence legitimately determines actions |
| 2 Threat model | Context-aware injection |
| 3 Architecture | Causal-provenance auditor; influence-provenance graph |
| 4 Layers and responsibilities | n.d. |
| 5 Algorithm / mathematics | Span labelling; grounding action arguments in benign supporting evidence; task invariants |
| 6 Detection / authorization | Release only when benign evidence entails the action |
| 7 Runtime enforcement | Release/withhold at action time |
| 8 Data / environment | AgentLure (4 domains, 8 vectors) |
| 9 Reported security / utility (authors' own setting) | ASR 28.8% -> 3.8% with 87.5% clean utility |
| 10 Limitations | n.d. |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | Warns that request-only authorization fails on context-dependent tasks: C1's own-record branch addresses one banking case |

### AGATE: Zhang et al. (2026), *AGATE: Provenance-based runtime defense against compositional attacks on LLM agents*

**Status:** PP · arXiv 2609.30830 · `10.48550/arxiv.2609.30830` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | Harm from sequences of ordinary operations |
| 2 Threat model | Compositional attacks |
| 3 Architecture | Authorization + data-provenance gate at harness boundaries; effect ledger |
| 4 Layers and responsibilities | n.d. |
| 5 Algorithm / mathematics | Parameter-bound expiring grants; source registration; deterministic checks without an LLM |
| 6 Detection / authorization | Authorization and data provenance |
| 7 Runtime enforcement | Gate at the harness veto points |
| 8 Data / environment | 153 attack-chain records; 63 scenarios on 3 harnesses |
| 9 Reported security / utility (authors' own setting) | Replay agrees with live projections on all 63 scenarios |
| 10 Limitations | Six of eleven benign file-processing scenarios contain denials (utility cost of content-based provenance) |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | Evidence that content-based provenance policies over-deny benign work; informs C1's typed-field policy |

### CONTEXTCOMP: Fei et al. (2026), *LLM agent authorization across context compaction*

**Status:** PP · arXiv 2611.32194 · `10.48550/arxiv.2611.32194` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | Request-derived authorizers trust a compacted summary as the user's words |
| 2 Threat model | Injected data surviving compaction |
| 3 Architecture | Authorizer credits only authenticated verbatim user text |
| 4 Layers and responsibilities | n.d. |
| 5 Algorithm / mathematics | Attribution argument and bound on distinguishing forged from legitimate records (stated as proved) |
| 6 Detection / authorization | Request-derived authorization |
| 7 Runtime enforcement | Progent-based |
| 8 Data / environment | AgentDojo, 40 attacked episodes re-run |
| 9 Reported security / utility (authors' own setting) | Compactor-derived policy admits the notice's account in 91% of cases; verbatim-user policy in none |
| 10 Limitations | n.d. |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | Sharpens C1's trust assumption: the user request must be the verbatim, authenticated text |

### CLAWGUARD: Zhao et al. (2026), *ClawGuard*

**Status:** PP · arXiv 2604.11790 · `10.48550/arxiv.2604.11790` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | Alignment-dependent defenses |
| 2 Threat model | Web, local, MCP, skill injection |
| 3 Architecture | User-confirmed rule set at every tool-call boundary |
| 4 Layers and responsibilities | 1 |
| 5 Algorithm / mathematics | Task-specific access constraints derived from the objective |
| 6 Detection / authorization | Authorization |
| 7 Runtime enforcement | Deterministic interception |
| 8 Data / environment | 6 injection + 3 utility benchmarks, 5 models |
| 9 Reported security / utility (authors' own setting) | Protection without utility loss (abstract wording) |
| 10 Limitations | n.d. |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | Supports deterministic boundary enforcement |

### SEAGENT: Ji et al. (2026), *SEAgent: MAC for privilege escalation in LLM agent systems*

**Status:** PP · arXiv 2601.11893 · `10.48550/arxiv.2601.11893` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | Privilege escalation, confused deputy |
| 2 Threat model | Natural-language attacks on over-privileged tools |
| 3 Architecture | ABAC-based MAC over an information-flow graph |
| 4 Layers and responsibilities | n.d. |
| 5 Algorithm / mathematics | Attribute-based policies |
| 6 Detection / authorization | Authorization |
| 7 Runtime enforcement | Monitor agent-tool interactions |
| 8 Data / environment | n.d. |
| 9 Reported security / utility (authors' own setting) | Blocks escalation; low FPR (abstract) |
| 10 Limitations | n.d. |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | Confused-deputy framing of the payee-substitution attack |

### AIS: Gong, Samawi and Medda (2026), *AIS (Systems 14(10), 1329)*

**Status:** PR · Systems · `10.3390/systems14101329` · **Evidence level:** A,B

| Aspect | Record |
|---|---|
| 1 Problem | Separating authority from inference in financial agents |
| 2 Threat model | Manipulated financial intent |
| 3 Architecture | Typed financial intent validated against mandate, policy, state, approvals |
| 4 Layers and responsibilities | n.d. |
| 5 Algorithm / mathematics | Exact economic-term validation before single-use authority |
| 6 Detection / authorization | Authorization |
| 7 Runtime enforcement | Single-use authority |
| 8 Data / environment | Attack fixtures |
| 9 Reported security / utility (authors' own setting) | n.d. |
| 10 Limitations | n.d. |
| 11 Ablation | Mechanism ablations on fixtures |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | Financial-specific precedent for C1 |

### AIAUTHZ: Kodathala (2026), *aiAuthZ*

**Status:** PP · arXiv · `(thesis entry)` · **Evidence level:** A,R

| Aspect | Record |
|---|---|
| 1 Problem | Tool-call authorization with trusted identity |
| 2 Threat model | IPI on banking agent |
| 3 Architecture | Off-host gateway; signed user messages; role allow-lists; rate limits; hash-chained audit |
| 4 Layers and responsibilities | n.d. |
| 5 Algorithm / mathematics | Allow-lists, argument constraints |
| 6 Detection / authorization | Authorization |
| 7 Runtime enforcement | Gateway |
| 8 Data / environment | AgentDojo 0.1.35 banking, 20 task pairs, one model |
| 9 Reported security / utility (authors' own setting) | Blocks 7 attacker calls at the cost of one legitimate first-time payment |
| 10 Limitations | 'Stops what it is configured to stop' (whitepaper) |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | Same suite and version as this thesis; fixed payee list = oracle knowledge |

### RTBAS: Zhong et al. (2025), *RTBAS: Defending LLM agents against prompt injection and privacy leakage*

**Status:** PP · arXiv 2502.08966 · `10.48550/arxiv.2502.08966` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | Per-call user confirmation is burdensome |
| 2 Threat model | Integrity and confidentiality attacks |
| 3 Architecture | Information Flow Control adapted to tool agents |
| 4 Layers and responsibilities | n.d. |
| 5 Algorithm / mathematics | Dependency screeners: LM-as-judge and attention saliency |
| 6 Detection / authorization | IFC labels decide auto-execute vs confirm |
| 7 Runtime enforcement | Confirmation only when safeguards cannot be ensured |
| 8 Data / environment | AgentDojo |
| 9 Reported security / utility (authors' own setting) | Prevents all targeted attacks with 2% utility loss under attack |
| 10 Limitations | n.d. |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | Escalate-when-unsure parallels REM's Escalate |

### SPA: Girrens and Wang (2026), *SPA: Plan-first information-flow control*

**Status:** PP · arXiv 2608.27234 · `10.48550/arxiv.2608.27234` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | Persistent agents across queries |
| 2 Threat model | Untrusted data altering control flow or arguments |
| 3 Architecture | Plan-first DSL + dual-lattice IFC |
| 4 Layers and responsibilities | n.d. |
| 5 Algorithm / mathematics | Confidentiality/integrity labels incl. control dependencies |
| 6 Detection / authorization | IFC |
| 7 Runtime enforcement | Plan execution |
| 8 Data / environment | AgentDojo, AgentDojo-MQ |
| 9 Reported security / utility (authors' own setting) | ASR 0 (AgentDojo), 0.2% (MQ) |
| 10 Limitations | Security-utility trade-off from strict integrity (abstract) |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | Requires plan-first agent; not replayable |

### APPA: Kravchenko et al. (2026), *APPA: Recoverable information-flow control*

**Status:** PP · arXiv 2607.24625 · `10.48550/arxiv.2607.24625` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | Monotone taint over-blocks |
| 2 Threat model | IPI, exfiltration, confused deputy |
| 3 Architecture | Dual-phase reference monitor |
| 4 Layers and responsibilities | n.d. |
| 5 Algorithm / mathematics | Policy algebra; gradual security typing; trajectory confinement |
| 6 Detection / authorization | IFC |
| 7 Runtime enforcement | Tool dispatch and gateways |
| 8 Data / environment | 6,600 episodes |
| 9 Reported security / utility (authors' own setting) | 64.2-91% utility, zero observed attacks in 1,320 guarded episodes |
| 10 Limitations | n.d. |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | Over-blocking evidence for taint-based designs |

### MELON: Zhu et al. (2025), *MELON: Provable defense against indirect prompt injection attacks in AI agents*

**Status:** PR · ICML 2025 (PMLR 267) · `10.48550/arxiv.2502.05174` · **Evidence level:** F,R

| Aspect | Record |
|---|---|
| 1 Problem | IPI redirects next action |
| 2 Threat model | Malicious tasks in tool outputs |
| 3 Architecture | Masked re-execution + tool-call comparison |
| 4 Layers and responsibilities | 1 detector with 3 FP/FN-reducing designs |
| 5 Algorithm / mathematics | Re-execute with masked user prompt; flag if actions similar |
| 6 Detection / authorization | Detection |
| 7 Runtime enforcement | Stops on detection |
| 8 Data / environment | AgentDojo, live agents |
| 9 Reported security / utility (authors' own setting) | Benign utility (GPT-4o) 80.41% -> 68.04% |
| 10 Limitations | n.d. |
| 11 Ablation | Ablation of key designs |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | Literature-only baseline: needs live LLM re-execution (not replayable) |

### ATTRIGUARD: He et al. (2026), *AttriGuard: Causal attribution of tool invocations*

**Status:** PP · arXiv 2603.10749 · `10.48550/arxiv.2603.10749` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | Input-level discrimination fails on unseen payloads |
| 2 Threat model | Static and adaptive optimization attacks |
| 3 Architecture | Parallel counterfactual tests per tool call |
| 4 Layers and responsibilities | n.d. |
| 5 Algorithm / mathematics | Teacher-forced shadow replay; hierarchical control attenuation; fuzzy survival criterion |
| 6 Detection / authorization | Action-level causal attribution |
| 7 Runtime enforcement | Blocks calls not supported by user intent |
| 8 Data / environment | Four LLMs, two benchmarks |
| 9 Reported security / utility (authors' own setting) | 0% ASR static; resilient under adaptive attacks (abstract) |
| 10 Limitations | n.d. |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | Requires live re-execution; conceptually the counterfactual analogue of provenance |

### TASKSHIELD: Jia et al. (2025), *The Task Shield*

**Status:** PR · ACL 2025 · `10.18653/v1/2025.acl-long.1435` · **Evidence level:** F

| Aspect | Record |
|---|---|
| 1 Problem | Defenses trade security for functionality |
| 2 Threat model | IPI |
| 3 Architecture | Test-time task-alignment verifier |
| 4 Layers and responsibilities | 1 |
| 5 Algorithm / mathematics | LLM scores each instruction/tool call's contribution to user goals |
| 6 Detection / authorization | Alignment check |
| 7 Runtime enforcement | Blocks misaligned calls |
| 8 Data / environment | AgentDojo, GPT-4o |
| 9 Reported security / utility (authors' own setting) | ASR 2.07%, utility 69.79% |
| 10 Limitations | Tool output may legitimately define subtasks (Table 2.3) |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | LLM in decision path: not adoptable under the design lock |

### PROMPTARMOR: Shi et al. (2025), *PromptArmor*

**Status:** PP · arXiv 2507.15219 · `10.48550/arxiv.2507.15219` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | Injected prompts in agent input |
| 2 Threat model | IPI incl. adaptive |
| 3 Architecture | Off-the-shelf LLM detects and removes injected prompts |
| 4 Layers and responsibilities | 1 pre-filter |
| 5 Algorithm / mathematics | Prompted LLM detection/removal |
| 6 Detection / authorization | Detection |
| 7 Runtime enforcement | Sanitize input |
| 8 Data / environment | AgentDojo |
| 9 Reported security / utility (authors' own setting) | FPR and FNR < 1%; ASR < 1% (GPT-4o/4.1/o4-mini) |
| 10 Limitations | n.d. |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | Recommended as a standard baseline (abstract) |
| Relevance / adaptation to the financial-agent threat model | Needs an LLM; detection-only arm C4 is the replay analogue |

### FIREWALLS: Bhagwatkar et al. (2025), *Indirect prompt injections: Are firewalls all you need, or stronger benchmarks?*

**Status:** PP · arXiv 2510.05244 · `10.48550/arxiv.2510.05244` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | Defense evaluation on public benchmarks |
| 2 Threat model | IPI incl. second-order and adaptive |
| 3 Architecture | Tool-Input Firewall (Minimizer) + Tool-Output Firewall (Sanitizer) |
| 4 Layers and responsibilities | 2 |
| 5 Algorithm / mathematics | n.d. |
| 6 Detection / authorization | Input minimisation, output sanitisation |
| 7 Runtime enforcement | Agent-tool interface |
| 8 Data / environment | AgentDojo, ASB, InjecAgent, tau-Bench |
| 9 Reported security / utility (authors' own setting) | Perfect security with high utility on all four |
| 10 Limitations | Benchmarks have flawed metrics, bugs and weak attacks |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | Fixes for AgentDojo/ASB; best practices for benchmark design |
| Relevance / adaptation to the financial-agent threat model | Benchmark saturation: simple defenses can match complex ones, so transparent baselines are mandatory |

### DRIFT: Li et al. (2025), *DRIFT: Dynamic rule-based defense with injection isolation*

**Status:** PR · NeurIPS 2025 · `10.52202/085713-2791` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | Static policies and memory contamination |
| 2 Threat model | IPI |
| 3 Architecture | Secure Planner -> Dynamic Validator -> Injection Isolator |
| 4 Layers and responsibilities | 3 |
| 5 Algorithm / mathematics | Minimal function trajectory + JSON-schema parameter checklist; deviation validation; instruction masking |
| 6 Detection / authorization | Plan deviation and privilege check |
| 7 Runtime enforcement | Validator |
| 8 Data / environment | AgentDojo, ASB, AgentDyn |
| 9 Reported security / utility (authors' own setting) | Strong security with high utility (abstract wording) |
| 10 Limitations | n.d. |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | Parameter checklist = argument-level authorization; needs live planner |

### DEFUSE: Szczepaniak et al. (2026), *Defusing explosive prompts*

**Status:** PP · arXiv 2609.22510 · `10.48550/arxiv.2609.22510` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | Dormant conditional injections |
| 2 Threat model | Trigger-based IPI |
| 3 Architecture | Ingestion-time detector |
| 4 Layers and responsibilities | 1 |
| 5 Algorithm / mathematics | Trained encoder detector |
| 6 Detection / authorization | Detection |
| 7 Runtime enforcement | n.d. |
| 8 Data / environment | 9 production agents |
| 9 Reported security / utility (authors' own setting) | ASR 34.3% -> 3.0% at 5% FPR budget |
| 10 Limitations | Needs length-aware thresholds |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | Detectors must be retrained per attack family: argues against detection-only |

### NEXUS: Hossain et al. (2026), *NEXUS: Structured runtime safety for tool-using LLM agents*

**Status:** PR · Findings of IJCNLP-AACL 2026 · `10.18653/2026.findings-aacl.112` · **Evidence level:** A,R

| Aspect | Record |
|---|---|
| 1 Problem | Fine-grained intervention routing |
| 2 Threat model | Unsafe tool use |
| 3 Architecture | Rules + argument inspection + calibrated LR risk score |
| 4 Layers and responsibilities | n.d. |
| 5 Algorithm / mathematics | Logistic-regression risk score; intervention policy over allow/block/confirm/revise |
| 6 Detection / authorization | Risk scoring + rules |
| 7 Runtime enforcement | Intervention |
| 8 Data / environment | Synthetic, R-Judge, AgentHarm, NEXUS-Stress |
| 9 Reported security / utility (authors' own setting) | +27.3 pts 4-class accuracy over rule-only; R-Judge F1 0.861 vs 0.849 |
| 10 Limitations | Repository: no binary-detection gain over rules |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | Already run as an adaptation (fair study T11) |

### PROVISO: Yan et al. (2026), *PROVISO*

**Status:** PP · arXiv · `(thesis entry)` · **Evidence level:** F

| Aspect | Record |
|---|---|
| 1 Problem | Commit-point decisions |
| 2 Threat model | IPI |
| 3 Architecture | Provenance-typed observations + trained value controller |
| 4 Layers and responsibilities | n.d. |
| 5 Algorithm / mathematics | Estimate value of proposed vs alternative action; commit higher after offset |
| 6 Detection / authorization | Learned control |
| 7 Runtime enforcement | Commit point |
| 8 Data / environment | AgentDojo 4 suites, restored rollouts |
| 9 Reported security / utility (authors' own setting) | n.d. |
| 10 Limitations | Controller fitted per benchmark; transfer not studied |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | Shows learned controllers need target-setting labels |

### CASEL: Zhang et al. (2026b), *CASEL*

**Status:** PP · arXiv · `(thesis entry)` · **Evidence level:** F

| Aspect | Record |
|---|---|
| 1 Problem | Execution-mode selection |
| 2 Threat model | n.d. |
| 3 Architecture | Per-mode cost minimisation |
| 4 Layers and responsibilities | n.d. |
| 5 Algorithm / mathematics | Failure probability x consequence + mode cost |
| 6 Detection / authorization | n.d. |
| 7 Runtime enforcement | n.d. |
| 8 Data / environment | Simulation only |
| 9 Reported security / utility (authors' own setting) | n.d. |
| 10 Limitations | Intervention effectiveness assumed, not measured |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | Same decision form as REM's expected-loss rule; mechanism not new |

### CALIBCTRL: Zhang et al. (2026a), *Calibration is not control*

**Status:** PP · arXiv · `(thesis entry)` · **Evidence level:** F

| Aspect | Record |
|---|---|
| 1 Problem | When a risk score suffices for control |
| 2 Threat model | n.d. |
| 3 Architecture | n.d. |
| 4 Layers and responsibilities | n.d. |
| 5 Algorithm / mathematics | Intervention value; monotone recalibration preserves threshold-policy class (stated as proved) |
| 6 Detection / authorization | n.d. |
| 7 Runtime enforcement | n.d. |
| 8 Data / environment | Agent benchmarks (no security benchmark) |
| 9 Reported security / utility (authors' own setting) | n.d. |
| 10 Limitations | n.d. |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | Explains why Platt recalibration cannot add discrimination |

### RISKGATE: Navale and Mandhare (2026), *Indirect prompt injection in tool-using AI agents: Risk-aware action gating*

**Status:** PR · Iconic Research and Engineering Journals · `10.64388/ire1725672` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | Gap between prompt-level defenses and action control |
| 2 Threat model | IPI |
| 3 Architecture | Conceptual policy enforcement gate (ALLOW / REQUIRE APPROVAL / BLOCK) |
| 4 Layers and responsibilities | 1 (conceptual) |
| 5 Algorithm / mathematics | n.d. |
| 6 Detection / authorization | Intent, explicit authorization, sensitivity, destination, hard rules |
| 7 Runtime enforcement | Before tool call |
| 8 Data / environment | None (conceptual) |
| 9 Reported security / utility (authors' own setting) | None |
| 10 Limitations | n.d. |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | Conceptual support only; no evaluation |

### SPOTLIGHT: Demirol and Aydoğan (2026), *Spotlight-Guard*

**Status:** PR · Applied Sciences 16(15) 7662 · `10.3390/app16157662` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | Security-performance trade-off of layered defenses |
| 2 Threat model | IPI |
| 3 Architecture | Spotlighting + LLM detect-and-quarantine + HMAC instruction integrity |
| 4 Layers and responsibilities | 3 |
| 5 Algorithm / mathematics | n.d. |
| 6 Detection / authorization | Detection + integrity |
| 7 Runtime enforcement | Quarantine |
| 8 Data / environment | 250 adversarial + 250 benign per config; 7B models |
| 9 Reported security / utility (authors' own setting) | ASR 36.0% -> 17.2%; benign 97.2%; adaptive 6.7% |
| 10 Limitations | n.d. |
| 11 Ablation | Component ablation isolates each layer |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | Bootstrap CIs and layer ablation: reporting model |

### AGENTSENTRY: Sequeira et al. (2026), *Agent-Sentry*

**Status:** PP · arXiv 2603.22868 · `10.48550/arxiv.2603.22868` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | IPI |
| 2 Threat model | IPI |
| 3 Architecture | Structural classifier + deterministic allow-list + LLM judge on residual |
| 4 Layers and responsibilities | 3 |
| 5 Algorithm / mathematics | Classifier over action sequences and argument provenance |
| 6 Detection / authorization | Detection + allow-list |
| 7 Runtime enforcement | n.d. |
| 8 Data / environment | AgentDojo, AgentDyn |
| 9 Reported security / utility (authors' own setting) | Blocks 94.3% of successful injections; allows 95.1% benign |
| 10 Limitations | n.d. |
| 11 Ablation | Per-layer n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | Closest layered analogue to C2 (deterministic + learned residual) |

### PRISM: Li (2026b), *OpenClaw PRISM*

**Status:** PP · arXiv 2603.11853 · `10.48550/arxiv.2603.11853` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | Gateway runtime security |
| 2 Threat model | IPI, unsafe tools, credential leakage |
| 3 Architecture | Ten lifecycle hooks; heuristic+LLM scanning; risk accumulation |
| 4 Layers and responsibilities | 10 hooks |
| 5 Algorithm / mathematics | Session-scoped risk with TTL decay; policy controls |
| 6 Detection / authorization | Both |
| 7 Runtime enforcement | Hooks |
| 8 Data / environment | Preliminary |
| 9 Reported security / utility (authors' own setting) | Preliminary |
| 10 Limitations | n.d. |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | Evaluation methodology for layer contribution outlined |
| Relevance / adaptation to the financial-agent threat model | Layer-contribution measurement is still only planned there |

### UAV: Homaei et al. (2026), *Defense-in-depth at the perception-reasoning interface of agentic UAV swarms*

**Status:** PP · arXiv 2610.03319 · `10.48550/arxiv.2610.03319` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | Manipulated sensor reports |
| 2 Threat model | Report manipulation |
| 3 Architecture | Five layers incl. deterministic fallback |
| 4 Layers and responsibilities | 5 |
| 5 Algorithm / mathematics | Closed-form detection boundaries |
| 6 Detection / authorization | Detection |
| 7 Runtime enforcement | Fallback scheduler |
| 8 Data / environment | 30 simulation runs |
| 9 Reported security / utility (authors' own setting) | Rejection raises cost 79%/74%; safety check detects no attack yet cuts attack-induced cost 37.5% |
| 10 Limitations | n.d. |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | A layer can contribute without detecting anything: supports measuring contribution by outcome, not detection |

### BARBICAN: Abasıkeleş Turgut and Gümüş (2026b), *Deletion is not substitution (BARBICAN)*

**Status:** PP · arXiv 2610.33198 · `10.48550/arxiv.2610.33198` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | How to ablate a stage in a layered gateway |
| 2 Threat model | n.d. |
| 3 Architecture | Four-tier fail-closed MCP gateway |
| 4 Layers and responsibilities | 4 |
| 5 Algorithm / mathematics | Deletion vs constant substitution vs repair vs transplant |
| 6 Detection / authorization | n.d. |
| 7 Runtime enforcement | n.d. |
| 8 Data / environment | >30 runs, 25,000 prompts |
| 9 Reported security / utility (authors' own setting) | Deletion credits contributions differing by >10x; influence set by position, not quality |
| 10 Limitations | n.d. |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | Three-point roadmap for ablation studies |
| Relevance / adaptation to the financial-agent threat model | Direct basis for removal vs suppression ablation (Part VIII) |

### SECPRIN: Zhang et al. (2025), *LLM agents should employ security principles*

**Status:** PP · arXiv 2505.24019 · `10.48550/arxiv.2505.24019` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | Applying classical security principles |
| 2 Threat model | Prompt injection, context manipulation |
| 3 Architecture | AgentSandbox (conceptual) |
| 4 Layers and responsibilities | n.d. |
| 5 Algorithm / mathematics | n.d. |
| 6 Detection / authorization | n.d. |
| 7 Runtime enforcement | n.d. |
| 8 Data / environment | SOTA LLMs |
| 9 Reported security / utility (authors' own setting) | High utility, reduced privacy risk |
| 10 Limitations | n.d. |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | Defense in depth, least privilege, complete mediation |

### DESIGNPAT: Beurer-Kellner et al. (2025), *Design patterns for securing LLM agents against prompt injections*

**Status:** PP · arXiv 2506.08837 · `10.48550/arxiv.2506.08837` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | Provable resistance by design |
| 2 Threat model | Prompt injection |
| 3 Architecture | Set of design patterns |
| 4 Layers and responsibilities | n.d. |
| 5 Algorithm / mathematics | n.d. |
| 6 Detection / authorization | n.d. |
| 7 Runtime enforcement | n.d. |
| 8 Data / environment | Case studies |
| 9 Reported security / utility (authors' own setting) | n.d. |
| 10 Limitations | n.d. |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | Pattern vocabulary for the architecture chapter |

### OOB: Narisetty et al. (2026), *Adaptive evaluation of out-of-band defenses against prompt injection in LLM agents*

**Status:** PP · arXiv 2606.26479 · `10.48550/arxiv.2606.26479` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | Out-of-band defenses validated only statically |
| 2 Threat model | Adaptive, defense-aware attacks |
| 3 Architecture | Organises CaMeL, FIDES, Progent, RTBAS, FORGE as Biba / reference monitor / least privilege |
| 4 Layers and responsibilities | n.d. |
| 5 Algorithm / mathematics | n.d. |
| 6 Detection / authorization | n.d. |
| 7 Runtime enforcement | n.d. |
| 8 Data / environment | AgentDojo, Qwen2.5-7B, 3 runs |
| 9 Reported security / utility (authors' own setting) | Progent 25.8% -> 4.2%; hand-crafted adaptive 2.6% |
| 10 Limitations | One small-scale data point; GCG attack open |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | Stronger optimised attacks |
| Relevance / adaptation to the financial-agent threat model | Defines what this thesis cannot claim (no adaptive evaluation) |

### AGENTDOJO: Debenedetti et al. (2024), *AgentDojo*

**Status:** PR · NeurIPS 2024 D&B · `10.48550/arxiv.2406.13352` · **Evidence level:** A (+ package and recorded runs used)

| Aspect | Record |
|---|---|
| 1 Problem | Dynamic evaluation environment for agent attacks and defenses |
| 2 Threat model | IPI |
| 3 Architecture | Executable environment |
| 4 Layers and responsibilities | n.d. |
| 5 Algorithm / mathematics | n.d. |
| 6 Detection / authorization | n.d. |
| 7 Runtime enforcement | n.d. |
| 8 Data / environment | Banking suite: 16 user tasks, 9 injection tasks (v1) |
| 9 Reported security / utility (authors' own setting) | n.d. |
| 10 Limitations | n.d. |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | Evaluation environment of this thesis |

### ADAPTIVE: Zhan et al. (2025), *Adaptive attacks break defenses against indirect prompt injection attacks on LLM agents*

**Status:** PR · Findings of NAACL 2025 · `10.18653/v1/2025.findings-naacl.395` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | Defense robustness |
| 2 Threat model | Adaptive |
| 3 Architecture | n.d. |
| 4 Layers and responsibilities | n.d. |
| 5 Algorithm / mathematics | Adaptive attacks |
| 6 Detection / authorization | n.d. |
| 7 Runtime enforcement | n.d. |
| 8 Data / environment | Eight defenses |
| 9 Reported security / utility (authors' own setting) | All bypassed with ASR > 50% |
| 10 Limitations | n.d. |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | Adaptive evaluation when designing defenses |
| Relevance / adaptation to the financial-agent threat model | Threat to validity |

### ATTACKER2: Nasr et al. (2025), *The attacker moves second*

**Status:** PP · arXiv 2510.09023 · `10.48550/arxiv.2510.09023` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | Defense evaluation methodology |
| 2 Threat model | Adaptive optimisation (GD, RL, search, human) |
| 3 Architecture | n.d. |
| 4 Layers and responsibilities | n.d. |
| 5 Algorithm / mathematics | n.d. |
| 6 Detection / authorization | n.d. |
| 7 Runtime enforcement | n.d. |
| 8 Data / environment | 12 defenses |
| 9 Reported security / utility (authors' own setting) | ASR > 90% for most; most originally near zero |
| 10 Limitations | n.d. |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | Evaluate against stronger adaptive attacks |
| Relevance / adaptation to the financial-agent threat model | Threat to validity |

### AUTODOJO: Ma et al. (2026b), *AutoDojo*

**Status:** PP · arXiv 2606.15057 · `10.48550/arxiv.2606.15057` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | Static benchmarks overestimate defenses |
| 2 Threat model | Black-box adaptive |
| 3 Architecture | Generative benchmark on AgentDojo and AgentDyn |
| 4 Layers and responsibilities | n.d. |
| 5 Algorithm / mathematics | Black-box injection optimisation |
| 6 Detection / authorization | n.d. |
| 7 Runtime enforcement | n.d. |
| 8 Data / environment | Six suites incl. banking; ten defenses; five models |
| 9 Reported security / utility (authors' own setting) | Static benchmarks overestimate efficacy; under-specified tasks most vulnerable |
| 10 Limitations | n.d. |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | Future work: adaptive evaluation of the selected design |

### SECFID: Hermon et al. (2026), *Security-fidelity tradeoffs: The hidden cost of prompt injection defense*

**Status:** PR · ICML 2026 · `10.48550/arxiv.2606.30783` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | Defenses suppress untrusted text |
| 2 Threat model | IPI |
| 3 Architecture | n.d. |
| 4 Layers and responsibilities | n.d. |
| 5 Algorithm / mathematics | Decision-theoretic analysis of hijack vs dropped-span cost |
| 6 Detection / authorization | n.d. |
| 7 Runtime enforcement | n.d. |
| 8 Data / environment | SecFid, 1,168 examples, 48 configurations |
| 9 Reported security / utility (authors' own setting) | No configuration achieves both security and fidelity |
| 10 Limitations | n.d. |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | Supports reporting utility alongside security and treating the operating point as a deployment choice |

### ASB: Zhang et al. (2025b), *Agent Security Bench (ASB)*

**Status:** PR · ICLR 2025 · `10.48550/arxiv.2410.02644` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | Comprehensive agent attack/defense benchmark |
| 2 Threat model | PI, memory poisoning, backdoor |
| 3 Architecture | n.d. |
| 4 Layers and responsibilities | n.d. |
| 5 Algorithm / mathematics | n.d. |
| 6 Detection / authorization | n.d. |
| 7 Runtime enforcement | n.d. |
| 8 Data / environment | 10 scenarios incl. finance, 13 backbones |
| 9 Reported security / utility (authors' own setting) | Highest average ASR 84.30%; defenses limited |
| 10 Limitations | n.d. |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | External benchmark not used (scope) |

### LEAK: Alizadeh et al. (2025), *Simple prompt injection attacks can leak personal data observed by LLM agents during task execution*

**Status:** PP · arXiv 2506.01055 · `10.48550/arxiv.2506.01055` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | Data exfiltration from banking agent |
| 2 Threat model | Data-flow attacks |
| 3 Architecture | n.d. |
| 4 Layers and responsibilities | n.d. |
| 5 Algorithm / mathematics | n.d. |
| 6 Detection / authorization | n.d. |
| 7 Runtime enforcement | n.d. |
| 8 Data / environment | AgentDojo banking (16 + 48 tasks) |
| 9 Reported security / utility (authors' own setting) | ASR ~20% (16 tasks), ~15% (48); some defenses reach 0 |
| 10 Limitations | Authorization workflows most vulnerable |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | Exfiltration is outside this thesis's action-integrity scope |

### AGENTPI: Wang et al. (2026b), *The landscape of prompt injection threats in LLM agents (SoK)*

**Status:** SOK · arXiv 2602.10453 · `10.48550/arxiv.2602.10453` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | Taxonomy of attacks and defenses |
| 2 Threat model | PI |
| 3 Architecture | Text / model / execution-level defense taxonomy |
| 4 Layers and responsibilities | n.d. |
| 5 Algorithm / mathematics | n.d. |
| 6 Detection / authorization | n.d. |
| 7 Runtime enforcement | n.d. |
| 8 Data / environment | AgentPI benchmark |
| 9 Reported security / utility (authors' own setting) | No defense achieves trust, utility and latency at once |
| 10 Limitations | Defenses look effective by suppressing context |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | Context-dependent evaluation |
| Relevance / adaptation to the financial-agent threat model | Context-dependence is a scope limit |

### COMMERCE: Mao et al. (2026), *SoK: Security of autonomous LLM agents in agentic commerce*

**Status:** SOK · arXiv 2604.15367 · `10.48550/arxiv.2604.15367` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | Commerce and finance agents |
| 2 Threat model | Five dimensions incl. transaction authorization |
| 3 Architecture | Proposed layered defense |
| 4 Layers and responsibilities | n.d. |
| 5 Algorithm / mathematics | n.d. |
| 6 Detection / authorization | n.d. |
| 7 Runtime enforcement | n.d. |
| 8 Data / environment | Curated corpus |
| 9 Reported security / utility (authors' own setting) | 12 cross-layer attack vectors |
| 10 Limitations | n.d. |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | Benchmark agenda |
| Relevance / adaptation to the financial-agent threat model | Places this thesis in the 'transaction authorization' dimension |

### AP2: Aviv et al. (2026), *Beyond the mandate: A systematic security analysis of AP2*

**Status:** PP · arXiv 2608.23858 · `10.48550/arxiv.2608.23858` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | Payment mandates vs pre-authorization context |
| 2 Threat model | Prompt injection before signing |
| 3 Architecture | n.d. |
| 4 Layers and responsibilities | n.d. |
| 5 Algorithm / mathematics | MAESTRO threat modelling; AIVSS scoring |
| 6 Detection / authorization | n.d. |
| 7 Runtime enforcement | n.d. |
| 8 Data / environment | Testbed, 5 architectures |
| 9 Reported security / utility (authors' own setting) | 48 threats, 8 High |
| 10 Limitations | Valid signatures do not ensure the transaction reflects user intent |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | Signatures do not solve argument provenance |

### FARSIGHT: Wang and Saxena (2026), *Trading agents or market crashers? (FARSIGHT)*

**Status:** PP · arXiv 2609.19705 · `10.48550/arxiv.2609.19705` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | Robustness and security of LLM trading agents |
| 2 Threat model | Source manipulation, compromise |
| 3 Architecture | n.d. |
| 4 Layers and responsibilities | n.d. |
| 5 Algorithm / mathematics | n.d. |
| 6 Detection / authorization | n.d. |
| 7 Runtime enforcement | Recommends controls outside the model |
| 8 Data / environment | 15 academic schemes, 7 code releases |
| 9 Reported security / utility (authors' own setting) | No release enforces stop-loss/position limits outside the LLM |
| 10 Limitations | n.d. |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | Corroborate sources; interrupts and loss limits outside the model |
| Relevance / adaptation to the financial-agent threat model | Supports enforcement outside the model for financial agents |

### REPAIR: Dubey (2026), *Real-time detection and repair of LLM agent failures*

**Status:** PP · arXiv 2608.02464 · `10.48550/arxiv.2608.02464` · **Evidence level:** A

| Aspect | Record |
|---|---|
| 1 Problem | Mid-episode failures |
| 2 Threat model | Failures, not attacks |
| 3 Architecture | Telemetry monitors + deterministic verification |
| 4 Layers and responsibilities | 2 |
| 5 Algorithm / mathematics | One-class ESN ensemble with CUSUM alarms; deterministic recomputation |
| 6 Detection / authorization | Detection |
| 7 Runtime enforcement | Rollback and re-run |
| 8 Data / environment | 2,823 episodes |
| 9 Reported security / utility (authors' own setting) | Monitor 0.71 at 5% FA; deterministic verification 60% (96%) at 0/63 FP |
| 10 Limitations | Monitors need a per-deployment healthy null |
| 11 Ablation | n.d. |
| 12 Related Work | n.d. |
| 13 Future Work | n.d. |
| Relevance / adaptation to the financial-agent threat model | Deterministic checks beat learned monitors on false positives: parallels Rule P2 vs REM |
