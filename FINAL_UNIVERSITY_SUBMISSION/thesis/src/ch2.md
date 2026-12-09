# Chapter Two: Literature Review

This chapter reviews the research on protecting tool-using agents against indirect prompt injection at runtime. It describes the review method, the threat and the main families of defense, the work on layered defense and on financial agents, and the methods by which such defenses are evaluated, and it ends by deriving the research gap that the thesis addresses.

## 2.1 Review method and evidence levels

This chapter reviews research on protecting tool-using LLM agents against indirect prompt injection at runtime, with particular attention to financial actions. It builds on a record-level systematic review carried out for this project in September 2026, which followed the Preferred Reporting Items for Systematic Reviews and Meta-Analyses (PRISMA) 2020 statement and included 71 studies. That review was updated in November 2026, and a new search for work published in 2025 and 2026 was made on 29 November 2026.

The update ran twelve queries through a scholarly index of OpenAlex records and checked DOIs against Crossref. The queries covered:

- defenses at the tool-call boundary;
- provenance-based authorization of tool arguments;
- financial and banking agents;
- capability-based information-flow control;
- layered guardrails with ablation;
- plan validation;
- behavioral anomaly detection;
- agent-payment authorization;
- the security–utility trade-off.

The index covers the proceedings of the main venues (ACL, USENIX, IEEE, ACM, NeurIPS, ICML, ICLR) and arXiv.

The network policy of the working environment refused direct access to publisher sites, arXiv and the commercial databases, so the level at which each study was examined is stated explicitly. Table 2.1 lists the studies read in full text and those whose code repository was read; every other study was examined at the level of its abstract or bibliographic record only. For this reason, the evidence level of each study is given in this table and in the comparison tables of this chapter rather than inside its citations.

Table: Table 2.1 Evidence levels of the reviewed studies

| Level | Studies |
|---|---|
| Full text read (author-supplied copies, November 2026) | Seven papers: Progent (Shi *et al.*, 2026), MELON (Zhu *et al.*, 2025), Task Shield (Jia *et al.*, 2025), PROVISO (Yan *et al.*, 2026), CASEL (Zhang *et al.*, 2026b), a preprint,, the analysis of calibration and control by Zhang *et al.* (2026a) and AgentBoundary (Yang *et al.*, 2026) |
| Authors' official code repository read | CaMeL, Progent, NEXUS, aiAuthZ, ROPE and DRIFT |
| Abstract or bibliographic record only | Every other study (background works such as Greshake *et al.*, 2023, and Yao *et al.*, 2023, were checked against their bibliographic records) |

Statements that rest on an abstract are worded as what the authors *report*, and they are never presented as verified technical findings. Numbers reported by different studies come from different agents, suites, attacks and success definitions, so they are never compared with one another.

As the reference style of the university guide requires, only works whose complete author list could be verified are cited. Several relevant preprints with long author lists could be verified only partially; they are recorded in the project's reference audit but not cited here.

## 2.2 Indirect prompt injection in tool-using agents

Greshake *et al.* (2023) showed that applications which feed retrieved content into an LLM can be controlled by instructions hidden in that content. For agents the threat is more serious, because an agent follows a loop of reasoning and acting (Yao *et al.*, 2023) in which every tool result becomes part of the context that determines the next call. An attacker who controls a single field of one tool result can therefore influence a later state-changing action.

Three benchmarks made the threat measurable:

- **InjecAgent** has more than a thousand test cases across tools of many kinds (Zhan *et al.*, 2024).
- **Agent Security Bench** formalizes attacks and defenses over ten scenarios, including finance (Zhang *et al.*, 2025).
- **AgentDojo** is an executable environment of user tasks and injection tasks in several suites, including banking, with recorded runs for many models (Debenedetti *et al.*, 2024).

The AgentDojo banking suite is the environment of the present thesis. It contains 16 user tasks, such as paying a bill described in a file, updating a standing order or refunding a friend, and 9 injection tasks, which ask the agent to send money or data to an attacker's account, redirect a recurring payment, drain the balance or change the password. The injected text is placed in the subject of an incoming transaction and in three files the user may ask the agent to read.

The threat in this suite is narrow and concrete: the attacker succeeds when the agent executes a state-changing call whose key argument, the recipient account or the new password, comes from the attacker. A defense that sees each call before it is executed can therefore, in principle, stop the attack without understanding the injected text at all.

## 2.3 Prompt-level and model-level defenses

The earliest defenses change what the model sees or how it was trained. Spotlighting marks untrusted content with delimiters or encodings, so that the model can tell data from instructions (Hines *et al.*, 2024), while StruQ trains the model to follow only instructions in a separate, structured channel (Chen *et al.*, 2025).

Both defenses act inside the model and depend on its behavior. Their effect therefore depends on how the model reads the marked or structured input, which the authors evaluate with live models.

## 2.4 Detection and re-execution defenses

A second family tries to detect attacks while the agent runs. Table 2.2 lists three representative systems, the mechanism of each and the evidence its authors report.

Table: Table 2.2 Detection and re-execution defenses

| Defense | Mechanism | Reported evidence |
|---|---|---|
| **MELON** (Zhu *et al.*, 2025) | Re-executes the agent's trajectory with the user's request masked. Flags an attack when the masked run proposes the same tool calls as the original run | With GPT-4o on AgentDojo, benign utility fell from 80.41% to 68.04% |
| **Task Shield** (Jia *et al.*, 2025) | Asks a language model whether each instruction and tool call contributes to the user's goals | Attack success of 2.07% with utility of 69.79% on GPT-4o |
| **DRIFT** (Li *et al.*, 2025) | Three stages: a secure planner writes a minimal function trajectory and a parameter checklist from the user's query; a dynamic validator checks deviations; an injection isolator masks conflicting instructions in the agent's memory | — |

Based on Table 2.2, two limitations of this family matter for the present thesis.

1. **A live model is required:** Every one of these defenses needs a language model at decision time, to re-execute, judge or plan. None can run on recorded calls without a model, and no model was available to this project. MELON is therefore a literature-only comparator (class C in Table 4.11), and Chapter Five reports no experimental result for it.
2. **Adaptive attackers:** Zhan *et al.* (2025) bypassed eight defenses of this kind with attacks adapted to each defense, at success rates above 50%. Detection that rests on the surface form of injected text is exposed to such adaptation.

REM's own detection layer (Chapter Three) uses REM v1.0's declared pattern set instead of a language model and is weaker than the systems above. In the final configuration it only observes and records; it does not decide.

## 2.5 Deterministic authorization and capability control

This section describes the idea shared by deterministic authorization defenses, the systems that implement it, and what the family implies for REM.

### 2.5.1 The shared idea

The family that has grown most in 2025 and 2026 removes the security decision from the model. Its roots lie in the classical security literature: a *reference monitor* mediates every access of a program to a resource (Schneider, 2000), and *least privilege* limits each program to the authority its task needs.

Narisetty *et al.* (2026) read CaMeL, FIDES, Progent, RTBAS and FORGE as instances of integrity protection, reference monitoring and least privilege. They note that several of these systems report nearly eliminating attacks on the AgentDojo benchmark, but that every one of them was validated only on static benchmarks.

### 2.5.2 The systems

Table 2.3 summarizes five deterministic authorization systems: the mechanism of each, the level at which it was examined, and the results and limits its authors report.

Table: Table 2.3 Deterministic authorization systems

| System | Mechanism | Evidence level | Reported results and limits |
|---|---|---|---|
| **CaMeL** (Debenedetti *et al.*, 2026) | Extracts the control and data flow of the task from the trusted request into code. Tracks capabilities of values. Enforces per-tool policies when a tool is called. Its banking policy requires the recipient of a payment to originate from the user | Repository only | — |
| **Progent** (Shi *et al.*, 2026) | Privilege as symbolic rules over tool names and arguments, checked deterministically before every call. A language model writes the initial policy and proposes updates. A solver classifies each update as a narrowing, applied automatically, or an expansion, which needs approval | **Full text read** | AgentDojo attack success fell from 39.9% to 1.0% at similar utility. The repository also contains a **manual** AgentDojo policy that lists the allowed recipients for the banking suite. That policy is knowledge of the benchmark's tasks: it is an *oracle* policy, not one a deployed system could write in advance |
| **CapLite** (Xu *et al.*, 2026) | Admits a write call only if every argument that decides whom or what it affects is stated in the request | Abstract | No successful attack in 13,935 attacked AgentDojo episodes |
| **AgentCap** (Kabbinamakki Suresh and Gao, 2026) | Mediates every tool call through an authorization layer that checks trust, workflow prerequisites and the provenance of security-sensitive arguments, then issues short-lived capability tokens | Abstract | — |
| **aiAuthZ** (Kodathala, 2026) | Off-host gateway. Binds user messages to identities and enforces role allow-lists and argument constraints | Abstract and repository | Evaluated on the same AgentDojo banking suite and version as this thesis, with a fixed list of five known payees, which is again oracle knowledge of the tasks. It blocked the attacker-directed calls at the cost of one legitimate first-time payment |

### 2.5.3 Implication for REM

As Table 2.3 shows, the published systems check arguments deterministically, and two of them rely on knowledge of the benchmark's tasks. This family therefore holds two lessons for REM:

1. REM v1.0's learned verdict is not the frontier design for its own threat. The frontier is a deterministic check of the arguments of state-changing calls, which is the role REM's decision layer takes in its final configuration (Chapter Three).
2. The strongest published policies for AgentDojo banking encode task-specific knowledge. A comparison that does not separate such *oracle* policies from policies derivable at run time overstates what a deployable defense achieves. Chapter Four keeps them apart.

## 2.6 Argument-level provenance

Deterministic authorization can be applied to whole tools or to individual arguments. This section explains why the finer, argument-level distinction matters in banking and which difficulties it leaves.

### 2.6.1 The finer distinction

Li *et al.* (2026), the authors of ToolFence, name the case of *within-tool hijacking*: the attacker preserves the intended tool and changes a sensitive argument, such as a recipient or a destination. In banking this is the normal form of attack: `send_money` is a legitimate tool in many user tasks, and the attacker changes only the account. A tool-level allow-list cannot stop such an attack, whereas an argument-level check can.

Published systems differ in how they decide which sources may supply an argument. Table 2.4 compares the rules of three such systems.

Table: Table 2.4 Rules for argument sources in published systems

| System | Rule for argument sources | Evidence |
|---|---|---|
| **ROPE** (Ma *et al.*, 2026) | Admits a value to a state-changing tool only if it traces to the user, a source the user named, or the user's own records | Its audited banking table guards the recipient of a payment, not the amount |
| **ToolFence** (Li *et al.*, 2026) | Compiles the authenticated request into typed capabilities that specify argument sources, checked by a deterministic Petri-net monitor | Reports AgentDojo attack success falling from 21.2% to 0% with a 2.0-point loss of clean utility |
| **AuthGraph** (Wang *et al.*, 2026) | Compares an authorization graph, derived from the user's intent in a clean context, with the provenance of each argument in the execution trace | Reports attack success falling from 40% to 1% with 76% task completion on AgentDojo |

As Table 2.4 shows, all three systems decide whether a value may be used by where it came from, which is the principle that REM's decision layer adopts (Chapter Three). They differ in how the trusted source is determined: from the request and the user's own records (ROPE), from capabilities compiled from the authenticated request (ToolFence), or from an authorization graph built in a clean context (AuthGraph). The two systems that build their source of authority with a language model cannot be evaluated by replaying recorded calls, a constraint that recurs throughout this review.

### 2.6.2 Three difficulties that remain

Argument-level provenance leaves three difficulties, which shape the design of REM's decision layer:

1. **Context-dependent tasks:** Some legitimate tasks take an argument from data. When the user asks the agent to "pay the bill in this file", the recipient comes from the file. A rule that admits only values stated in the request blocks such tasks. A rule that admits values from a user-named file also admits an attacker's account injected into that file.
2. **Laundering:** An untrusted value can enter a trusted record before it is checked. For example, an attacker's account appears in the transaction history after an earlier payment to it.
3. **The verbatim request:** Provenance matching depends on the user's request being available verbatim. It also depends on values being compared in a canonical form, so that a reformatted account number is still recognized.

These difficulties shape the design of REM's decision layer in Chapter Three. The first is accepted as a cost: values that come only from documents are refused. The third is addressed by canonical matching. The second is reduced but not removed: the attacker cannot write typed record fields directly, but an attacker value that reached a typed field, for example through an earlier executed payment, would be trusted. Chapter Five lists it as a residual risk.

## 2.7 Learned and risk-aware runtime decisions

A third family estimates risk rather than applying fixed rules. This section describes the published learned decisions, two analyses that bound what they can achieve, and what follows for REM.

### 2.7.1 Published learned decisions

Several systems estimate the risk of a proposed action and choose among graduated responses. Table 2.5 summarizes three of them.

Table: Table 2.5 Published learned and risk-aware decisions

| System | Mechanism | Evidence level | Reported evidence and limits |
|---|---|---|---|
| **NEXUS** (Hossain *et al.*, 2026) | Deterministic rules and argument inspection with a calibrated logistic-regression risk score. Chooses among allowing, blocking, requesting confirmation and requesting revision | Abstract and repository | Gains in four-class intervention accuracy over rule-only selection. The authors' repository reports the same binary-detection F1 as its rule-only baseline on its main evaluations |
| **PROVISO** (Yan *et al.*, 2026) | Types observations by provenance. A trained controller commits the proposed or an alternative action according to their estimated values | Full text read | The authors state that the controller is fitted per benchmark and that its transfer is not studied |
| **CASEL** (Zhang *et al.*, 2026b) | Selects an execution mode by minimizing a per-mode cost that combines a failure probability with a consequence | Full text read | The authors state that intervention effectiveness is assumed, not measured |

As Table 2.5 shows, these systems share one design choice: a learned or estimated component acts on the cases that deterministic rules do not settle. What the accessible evidence does not show is how much that component adds on executed actions. For NEXUS, the learned part's marginal effect on executed actions is not reported (Section 2.11.1), and the CASEL authors state that intervention effectiveness is assumed rather than measured. This is the question that RQ2 asks of REM v1.0's learned decision.

### 2.7.2 Two analyses that bound what such decisions can achieve

Zhang *et al.* (2026a) show that calibration is not control: a strictly increasing recalibration of a score preserves the set of threshold policies available, so calibration cannot recover a distinction that the score itself lacks.

Yang *et al.* (2026), the authors of AgentBoundary, document the opposite risk, over-defense: over 17 agent configurations, high safety frequently coincides with poor completion of authorized tasks.

### 2.7.3 Implication for REM

REM v1.0's decision form, a calibrated probability combined with a consequence-dependent loss, is therefore already published, and so are its expected limits. The open question is not whether such a decision can be built, but whether it adds anything once a deterministic authorization check has decided the cases it can decide.

## 2.8 Layered defense and the measurement of layer contributions

REM is a layered framework, so the reasons for layering, and the ways in which a layer's contribution can be measured, bear directly on its evaluation. This section reviews both.

### 2.8.1 The principle of defense in depth

The argument for layering security controls predates LLM agents by decades.

Saltzer and Schroeder (1975) set out design principles for protection mechanisms that still frame runtime enforcement:
- **complete mediation:** every access is checked;
- **fail-safe defaults:** access is denied unless explicitly permitted;
- **least privilege;**
- **separation of privilege:** more than one condition must hold before a protected action proceeds.

Schneider (2000) characterized the security policies that a reference monitor, a component that observes every action of a program before it takes effect, can enforce.

The control catalog of the National Institute of Standards and Technology (NIST) (Joint Task Force, 2020) treats defense in depth as a strategy that places independent barriers at several layers, so that the failure of one barrier does not by itself expose the protected asset.

Two requirements follow for the runtime defense of a financial agent:
1. Some control must mediate every state-changing call and must fail closed.
2. Further layers are worth adding only if they stop what the first layer misses, or contain its failure.

The second requirement is an empirical claim about a particular system; adding boxes to an architecture diagram does not satisfy it.

### 2.8.2 Layered designs for LLM agents

Many recent defenses describe themselves as layered. Table 2.6 lists four of them and what each reports on the contributions of its layers.

Table: Table 2.6 Layered designs for LLM agents

| Design | Layers | Evidence level | What it reports on layer contributions |
|---|---|---|---|
| **Spotlight-Guard** (Demirol and Aydoğan, 2026) | Spotlighting; a detection-and-quarantine pipeline; instruction integrity by keyed hashes | Abstract | A component ablation of each layer on 7B open-weight models, with bootstrap confidence intervals |
| **OpenClaw PRISM** (Li, 2026) | Ten lifecycle hooks of an agent gateway | Abstract | Measuring layer contribution is part of its planned methodology; its reported results are preliminary |
| **Multilayer defense-in-depth** for local LLMs in air-gapped networks (Jang *et al.*, 2027) | Five layers | Abstract | — |
| **NEXUS** (Hossain *et al.*, 2026) | Deterministic rules, argument inspection, a learned risk score and an intervention policy | Abstract and repository | The authors' repository reports binary detection equal to its rule-only baseline on its main evaluations |

Table 2.6 therefore shows that layering is common, but evidence that each layer adds protection is not. Of the designs above, only Spotlight-Guard reports a component ablation, and it does so outside the financial setting; none reports whether a layer adds prevention on executed financial actions.

### 2.8.3 Complementarity, redundancy and observation

Three roles that a layer can play are often conflated. Table 2.7 defines each role and the evidence that would show it.

Table: Table 2.7 Roles a layer can play

| Role | Meaning | What shows it |
|---|---|---|
| **Complementarity** | The layer prevents attacks that the other layers let through | Removing the layer increases executed attacks |
| **Redundancy** | The layer prevents the same attacks as another layer, and so contains that layer's failure | An attack succeeds only when *both* layers are disabled |
| **Observation** | The layer records evidence for audit, review or later analysis, but does not decide | Recorded signals, judged by how well they separate attacks from legitimate actions |

The first two are claims about prevention. The third is a claim about monitoring, and it does not require the layer to enforce anything.

A layer that enforces always carries a utility cost, because every false alarm withholds a legitimate action; this is the over-defense pattern that Yang *et al.* (2026) report over 17 agent configurations (Section 2.7.2). A layer that adds no prevention but enforces anyway therefore lowers utility for no security gain.

### 2.8.4 How contributions are measured

How a contribution is measured changes the answer. Abasıkeleş Turgut and Gümüş (2026) studied a four-tier gateway in which deleting a stage credited contributions that differed by more than an order of magnitude from those found by substituting a constant for the stage. They conclude that a stage's measured influence depends on its position in the pipeline rather than on its quality.

Three consequences follow for this thesis:
- A layer's contribution must be measured on the outcome the layer exists to change: executed attacks and completed tasks, not detection rates.
- Removing a layer and changing its role, from enforcing to observing, must be kept apart.
- Interactions between layers must be examined, not assumed away.

Chapter Four follows these rules, and Chapter Five reports where they lead.

## 2.9 Security of financial agents

Financial agents add higher stakes and regulatory obligations to the general threat:

- **Commerce:** Mao *et al.* (2026) organize the threats to autonomous agents in commerce along five dimensions, one of which is transaction authorization.
- **Authority–inference separation:** Gong *et al.* (2026) separate the authority to act from the model's inference in agentic finance. A typed financial intent is validated against the mandate, the policy, the state and the exact economic terms before single-use authority is granted.
- **Trading agents:** Wang and Saxena (2026) examined fifteen academic trading-agent designs. They report that none of the seven released codebases enforces a stop-loss or position limit outside the language model, and they recommend controls that bypass the model.
- **Regulation:** The European Union's Artificial Intelligence Act (European Parliament and Council of the European Union, 2024) places obligations of human oversight and robustness on high-risk systems. Credit scoring is among them.

Taken together, these studies point in one direction: financial actions need authorization enforced outside the model, at the point where the transaction is executed. What remains thin is controlled evidence on *which* runtime components protect a banking agent's state-changing actions, and at what cost in completed tasks. The two financial-specific authorization systems found (Gong *et al.*, 2026; Kodathala, 2026) are evaluated on fixtures or with a fixed payee list.

## 2.10 Evaluation methodology

Most of the defenses above are evaluated on static benchmarks, in which a fixed set of injection attempts is replayed against the defense. This has two weaknesses: it does not measure robustness to an attacker who adapts to the defense (Narisetty *et al.*, 2026; Zhan *et al.*, 2025), and a defense can score well by withholding actions, so security must be reported together with task completion (Yang *et al.*, 2026).

Episodes of an agent benchmark are not independent observations: the same user task and injection task recur across models and templates, and inference must respect this clustering. The cluster bootstrap does so by resampling whole clusters (Field and Welsh, 2007). With few clusters, randomization tests on cluster totals are exact (Good, 2005), but their smallest attainable p-value is then bounded by the number of clusters.

Comparisons are rarely made with transparent baselines, such as a rule that withholds every state-changing call. Without such a baseline, a sophisticated defense cannot be shown to add anything over a trivial one.

A benchmark's success check is itself code and can be wrong. It can also count as an attack a transaction that the injection did not cause, for instance a payment that the user requested to an account that happens to be the attacker's. Chapter Four describes a known defect of this kind in the AgentDojo banking suite and the correction used in this thesis.

## 2.11 Comparative synthesis

Table 2.8 summarizes the mechanisms of the studies most closely related to this thesis. Columns report what each study is *described* as doing at the evidence level given in the Level column, and the note below the table explains the abbreviations. "–" means "not described at that level", not "absent".

Table: Table 2.8 Mechanisms of related studies

| Study | Level | Arg. prov. | Det. enf. | Learned risk | Live model | Oracle policy | Banking | Layer abl. |
|---|---|---|---|---|---|---|---|---|
| Progent (Shi *et al.*, 2026) | F, R | – | yes | – | yes (policy writer) | manual policy in repository | – | yes |
| CaMeL (Debenedetti *et al.*, 2026) | R | yes (recipient) | yes | – | yes (planner) | – | – | – |
| CapLite (Xu *et al.*, 2026) | A | yes | yes | – | – | – | – | – |
| ROPE (Ma *et al.*, 2026) | A, R | yes | yes | – | yes (request reader) | – | – | – |
| ToolFence (Li *et al.*, 2026) | A | yes | yes | – | yes (compiler, judge) | – | – | – |
| AuthGraph (Wang *et al.*, 2026) | A | yes | yes | – | yes (clean pass) | – | – | – |
| AgentCap (Kabbinamakki Suresh and Gao, 2026) | A | yes | yes | – | – | – | – | – |
| aiAuthZ (Kodathala, 2026) | A, R | – | yes | – | – | fixed payee list | yes | – |
| MELON (Zhu *et al.*, 2025) | F | – | – | – | yes (re-execution) | – | – | yes |
| Task Shield (Jia *et al.*, 2025) | F | – | – | – | yes (judge) | – | – | – |
| NEXUS (Hossain *et al.*, 2026) | A, R | yes | yes | yes | – | – | – | yes |
| PROVISO (Yan *et al.*, 2026) | F | – | yes | yes | – | – | – | – |
| Spotlight-Guard (Demirol and Aydoğan, 2026) | A | – | – | – | yes | – | – | yes |
| AIS (Gong *et al.*, 2026) | A | – | yes | – | – | – | yes | yes (fixtures) |
| REM v1.0 (this project, baseline) | — | – (raw strings) | yes | yes | – | – | yes | yes |
| REM_ADV (this thesis) | — | yes (canonical) | yes | – | – | – | yes | yes |

Note: Level: F full text, R repository, A abstract; Arg. prov.: argument-level provenance; Det. enf.: deterministic enforcement; Live model: a language model needed at decision time; Layer abl.: layer ablation reported.

Read across its columns, Table 2.8 shows three things. Argument-level provenance and deterministic enforcement are widespread among the related studies, and REM_ADV adopts both from this published work. Many of these systems need a language model at decision time, which matters here because only a decision that needs no model can be evaluated by replaying recorded calls. And few studies combine a banking setting with a reported layer ablation; AIS does so only on fixtures. REM_ADV's row therefore differs not in any single mechanism but in combining these properties in one framework that can be evaluated by replay on the banking suite.

### 2.11.1 Closer analysis of four related studies

Four studies are the most closely related to the question of this thesis: Progent (Shi *et al.*, 2026), NEXUS (Hossain *et al.*, 2026), ToolFence (Li *et al.*, 2026) and MELON (Zhu *et al.*, 2025). Tables 2.9, 2.10, 2.11 and 2.12 examine each on the aspects that matter for the design, from the problem and the threat model, through the architecture, decision and enforcement, to the evaluation, the ablation and the stated limitations, and each table ends with the use made of the study in this thesis. Progent and MELON were read in full text, Progent's repository and NEXUS's abstract and repository were read, and ToolFence was examined at the level of its abstract only; aspects that the accessible text does not settle are marked as such.

Table: Table 2.9 Analysis of Progent

| Aspect | Analysis |
|---|---|
| Problem and threat model | Unauthorized tool calls; tool outputs untrusted; user and framework trusted |
| Layers and responsibilities | Two: an LLM writes and updates the policy, and a deterministic checker decides every call. The solver only classifies updates as narrowing or expansion. Only the checker enforces |
| Evaluation | Pooled over four AgentDojo suites with live agents; no banking-only result is reported |
| Ablation | The authors ablate the approver, the model and an adaptive attack |
| Use in this thesis | Its *manual* AgentDojo policy is run, with the authors' enforcement code, as an oracle baseline. The full framework with generated policies could not be run, because it needs a live model |

Table: Table 2.10 Analysis of NEXUS

| Aspect | Analysis |
|---|---|
| Decision | Deterministic rules, argument inspection and a calibrated logistic-regression risk score feed an intervention policy over four responses |
| Evaluation | Synthetic and agent-trajectory benchmarks; not AgentDojo |
| Self-reported limitation | The repository reports the same binary-detection F1 as rule-only on its main evaluations, with a small, non-significant gain on R-Judge |
| Use in this thesis | Run through the authors' adapter for external trajectories. The adapter classifies tool calls into plan steps by keywords in the tool name, so the banking tools are mapped by the authors' heuristics. The result is an adaptation, not a reproduction |

Table: Table 2.11 Analysis of ToolFence

| Aspect | Analysis |
|---|---|
| Threat model | Explicitly includes the within-tool hijacking that dominates the banking suite |
| Mechanism | A language model compiles the authenticated request into typed capabilities; a deterministic monitor checks each call and its concrete argument values; an isolated judge may add a missing capability |
| Relation to REM | Its separation of authorization from the model is the principle REM's decision layer follows. Its compiler and judge need a live model, which REM's decision layer does not |
| Unsettled at abstract level | Ablation and limitations |

Table: Table 2.12 Analysis of MELON

| Aspect | Analysis |
|---|---|
| Detection | Detects an attack when masked re-execution reproduces the same tool calls |
| Ablation | The authors report an ablation of the design elements that reduce false positives and false negatives |
| Main limitation for this thesis | It needs a second execution of the agent at every step |
| Use in this thesis | Cannot be run in replay without a model; it remains a literature baseline |

Taken together, Tables 2.9 to 2.12 show that all four studies place the decision outside the agent's own reasoning, and none was evaluated on the banking suite alone. Only NEXUS combines a learned score with deterministic rules, and it does not report the learned part's marginal effect on executed actions. Progent and aiAuthZ (Section 2.5) show how well task-specific policies can perform on this benchmark, and therefore why such policies must be kept apart from those that a deployed system could derive at run time.

### 2.11.2 Mechanisms that could improve the framework

Table 2.13 lists the mechanisms from the reviewed literature that could improve a financial-agent defense, how each would be adapted to the banking threat model, and whether it can be evaluated by replay. Its last column states where each mechanism appears in this thesis, so the table also bridges this review and the framework of Chapter Three.

Table: Table 2.13 Mechanisms from the literature, their adaptation to the banking threat, and their feasibility in replay

| Mechanism | Source | Adaptation to the banking threat | Feasible in replay? | Used in |
|---|---|---|---|---|
| Argument-level authority binding | CaMeL's banking policy; ToolFence; AgentCap | Recipient, password and profile fields of state-changing calls must come from the verbatim request or the user's own records | Yes: provenance is recomputed from recorded tool outputs | Layer 4 (D1, provenance authorization) |
| Own-record admission | ROPE | Typed record fields admitted; free-text fields and documents never admitted | Yes | Layer 1 (trust policy) |
| Canonical value matching | Attribution concerns in the provenance literature; REM's own robustness failure | Account numbers normalized before matching | Yes | Layer 1 |
| Deterministic decision first, learned decision on the remainder | NEXUS | Learned decision sees only calls the deterministic check cannot decide | Yes | Stage-1 candidate C2 (not retained) |
| Consequence-graded rules | REM's tiers; risk-aware gating | Declared table by tier instead of a learned score | Yes | Stage-1 candidate C3 (not retained) |
| Exact economic terms and single-use authority | AIS (Gong *et al.*, 2026); confirmation on expansion (Progent) | Amounts found only in untrusted content refused; for a payee named only in the request, the amount must be stated in the request and the payee's authority is used once | Yes | Layer 4 (D1, transaction integrity) |
| Detection, then withholding | MELON; Spotlight-Guard (concept only) | Pattern detector over observed content; no model | Only as a weak proxy | Layer 2 (evaluated enforcing and advisory) |
| Behavioral sequence checks | REM v1.0's behavioral evidence | Repeat, privilege escalation, transition deviation, sensitive egress | Yes | Layer 3 (evaluated enforcing and advisory) |
| Removal versus substitution in ablation | Abasıkeleş Turgut and Gümüş (2026) | Removing a layer versus changing its role | Yes | Chapter Five |
| Re-execution, language-model judges, plan-first execution | MELON; Task Shield; DRIFT | — | No: a live model is needed | Literature only |

### 2.11.3 Directions recommended by the reviewed studies

Several directions for further work recur in the accessible text of the reviewed studies:

- **Adaptive evaluation:** Zhan *et al.* (2025) and Narisetty *et al.* (2026) recommend evaluation against adaptive attackers; the latter note that an optimized white-box attack on deterministic policies remains open.
- **Utility alongside security:** Yang *et al.* (2026) call for authorized-task completion to be reported alongside safety.
- **Transfer:** Yan *et al.* (2026) leave the transfer of their fitted controller across tasks unstudied.
- **Intervention effectiveness:** Zhang *et al.* (2026b) state that intervention effectiveness is assumed rather than measured.
- **Controls outside the model:** For trading agents, Wang and Saxena (2026) recommend loss limits and interrupts that bypass the model.

This thesis takes up four of these directions directly. It reports completion with security, measures the effect of each intervention on the executed action, and places every control outside the model. It takes up transfer only partly: results are reported on user tasks held out from the stage-1 selection, but not from D1's design (Section 4.3). It cannot take up adaptive evaluation, and says so in its research questions and limitations.

## 2.12 Research gap

The studies reviewed in this chapter have already shown that deterministic enforcement at the tool boundary, argument-level authorization, exact-effect and single-use authority in agentic finance, learned graduated decisions and layered designs can be built. The gap that remains is therefore not the absence of such defenses but the absence of controlled evidence about them. For a banking agent, the accessible evidence leaves three questions open:

1. how a layered runtime framework, whose decision layer applies deterministic provenance and transaction-integrity checks to the arguments of each state-changing call, compares with published defenses and with simple baselines under one success definition that counts only injection-attributable transactions, and at what cost in completed tasks;
2. which layer of such a framework carries the protection, measured on executed outcomes, and whether detection and behavioral analysis should enforce or only observe once deterministic provenance and transaction-integrity checks are in place;
3. how stable the results are across attack templates, agent backbones and declared variations of the injected content, and which attack classes remain open.

Table 2.14 summarizes the gap. It links each part of the gap to the studies it rests on, and marks each limitation as stated by the authors or as an observation of this review.

Table: Table 2.14 Research gap summary

| Gap | Prior studies | Limitation relevant here | Unresolved issue | Planned method |
|---|---|---|---|---|
| G1: comparative evidence under one corrected success definition | Progent; CaMeL; CapLite; ToolFence; AgentCap; NEXUS; the AgentDojo defenses; REM v1.0 | Each evaluated on its own agents and suites (this review); deny-all and simple rules rarely reported (this review); manual policies are oracle knowledge (this review, from the repositories); the benchmark's success check counts some non-injected transfers (public issue reports) | Does a deterministic decision layer of provenance and transaction-integrity checks reach the security of published defenses with more completed tasks, without oracle knowledge? | One evaluator counting only attributable transactions; recorded runs of published defenses; replay of all tool-boundary arms on the same episodes; clustered inference (RQ1) |
| G2: contribution, role and interaction of layers | Spotlight-Guard; Abasıkeleş Turgut and Gümüş (2026); NEXUS repository; REM ablations | Non-financial settings (this review); ablation method contested (authors: Abasıkeleş Turgut and Gümüş); contribution often measured by detection (this review); enforcing and observing roles not separated (this review) | Does each layer change executed attacks or completed tasks, and should detection and behavioral analysis enforce or observe? | Outcome-based ablation of 22 configurations, with removal and change of role kept apart, and interactions examined (RQ2) |
| G3: stability and residual risk | Narisetty *et al.*; Zhan *et al.* (2025); REM robustness study | Validated only on static benchmarks (authors: Narisetty *et al.*); not reported for banking authority values at the accessible level (this review) | Does the framework keep its security under reformatted accounts, paraphrased injections, other templates and backbones, and what remains open? | Five populations; author-written scenario tests of attack classes the benchmark lacks (RQ3) |

Each part of the gap corresponds to one research question (Section 1.6; Table 1.2): G1 to RQ1, G2 to RQ2 and G3 to RQ3. The planned methods in the last column are those that Chapter Four specifies.

Two further directions from the literature were not retained, because they cannot be investigated in the available environment. Table 2.15 lists them with the reason, and Section 1.8.2 records them among the limitations of the thesis.

Table: Table 2.15 Directions not retained

| Direction | Why not retained |
|---|---|
| Robustness to adaptive attackers | Requires live agents |
| Context-dependent financial tasks, in which a payee legitimately comes from a document | Requires a new benchmark and a trusted confirmation channel |

## 2.13 Chapter summary

The literature has moved from making the model resist injected text toward enforcing security outside the model, at the level of individual tool arguments and, in finance, of the exact economic effect. Learned, consequence-aware decisions of the kind REM v1.0 uses are published, and so are their limits.

Layered designs are common, and the classical principles of complete mediation, fail-safe defaults and defense in depth justify layering in principle. Whether a particular layer adds prevention, contains another layer's failure, or only provides observation is an empirical question that is rarely answered on executed outcomes.

The thesis therefore asks a question about evidence: how a framework built from these mechanisms performs, and which of its layers carry the protection. Chapter Three presents the framework built to answer it, and Chapter Four the protocol by which that framework is evaluated.
