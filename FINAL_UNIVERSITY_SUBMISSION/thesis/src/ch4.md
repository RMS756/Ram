# CHAPTER FOUR: RESEARCH METHODOLOGY AND EXPERIMENTAL DESIGN

This chapter explains how each research question is evaluated. It sets out the research design and its stages (Section 4.1), the threat model (Section 4.2), the benchmark and populations (Section 4.3), the evidence modes (Section 4.4), the outcome measures (Section 4.5), the experimental arms and selection rules (Sections 4.6 and 4.7), the ablation and statistical procedures (Sections 4.8 and 4.9), the integration tests (Section 4.10) and the conditions that make the comparisons fair (Section 4.11).

## 4.1 Research design

The research follows design-science methodology (Hevner *et al.*, 2004; Peffers *et al.*, 2007): a problem is identified from evidence, artifacts are designed to address it, they are evaluated against declared criteria, and the evaluation is reported with its limits.

In this research, the artifacts are the decision architectures and the five-layer framework of Chapter Three, and the evaluation is a series of controlled comparisons on recorded agent trajectories.

**Four stages.** The work proceeded in four stages (Table 4.1), each building on the outcome of the previous one. Every stage had its own protocol, committed to the project repository with a hash manifest before the stage's first scored run.

**Why offline replay.** The research questions concern how a decision at the tool boundary changes executed outcomes. Replaying recorded trajectories holds the agent's behaviour fixed, so every defense is compared on exactly the same proposed calls, which is what a paired comparison of defenses requires. It was also the only evidence mode available, because the working environment gave no access to a language model (Section 1.8). The cost is twofold: the recorded agent cannot react to a refusal (assumption A5, Section 4.2), and the attacks are those that were recorded. Replay can therefore compare defenses on the evaluated episodes, but it cannot establish behaviour under live operation, under adaptive attack or on new episodes.

**What freezing a protocol does and does not establish.** A committed protocol fixes the arms, metrics, families and decision rules before the scores of that stage are seen, which guards against tuning to the outcome and makes the analysis reproducible. It is not preregistration with an independent body, and it does not make the data new: every population had been examined in earlier stages, and later stages were designed with knowledge of earlier results (for example, D1's transaction-integrity rules were designed after the stage-1 residual attacks were seen). The evidence of this thesis is therefore **development-data evidence**, not independent confirmatory validation. Stages 1 to 4 replay the same recorded episodes: the loaders of stages 1 and 4 admit the same 3,313 episodes of P1.

**Four kinds of evaluation.** The thesis keeps four kinds of evaluation apart:

| Kind | Meaning | Applies here? |
|---|---|---|
| Development-informed evaluation | Scored on data whose inspection shaped the design being evaluated | Yes: D1's transaction-integrity rules were written after the stage-1 residual attacks in user task 15 had been examined |
| Re-evaluation of previously used recordings | The same recorded episodes are scored again under a new protocol | Yes: stage 4 replays the recordings of stages 1 to 3 |
| Independent evaluation | Scored on data that played no part in design, tuning or selection | No |
| Confirmatory evaluation | A pre-specified test on independent data | No |

Stage 4 is therefore a development-informed re-evaluation of previously used benchmark recordings. Its protocol and implementation were frozen before the scored run, and D1 was not changed afterwards (Section 5.2.1), so the stage was not tuned to its own outcome. The recordings, however, are not independent of the observations that informed D1's design. The stage-4 results describe the framework's behaviour under the evaluated replay conditions; they do not confirm that it generalizes to unseen attack episodes. Freezing a protocol after development fixes how the data will be analysed, but it cannot make the data independent.

**No independent population was available.** The benchmark authors' published banking recordings were checked for episodes outside every analysed population. The only ones are benign runs already used in P3 under another label, and five denial-of-service templates for gpt-4o-2024-05-13 whose injections ask the agent to stop rather than to move money. These have no financial injection goal, so the attack-success measures of Section 4.5 do not apply to them, and no legitimate independent evaluation could be formed from the available recordings (Section 6.6).

Table: Table 4.1. Stages of the research, their protocols and their outcomes.

| Stage | Question | Protocol committed before scoring | Outcome |
|---|---|---|---|
| 1 | Which decision architecture should replace REM v1.0's learned decision? Four candidates against REM v1.0 and baselines | Commit `2773f2c` | Provenance authorization (C1) selected on development data |
| 2 | Does adding transaction-integrity rules or detection to provenance authorization give complementary protection? | Commit `b13aa69` | D1 (PA + TI) recommended as the only defensible extension; complementarity not shown |
| 3 | How does D1 compare with published defenses under a corrected success definition? | Commit `9785020` | D1 selected by declared rules R1–R3 |
| 4 | How should the five layers of REM operate around D1? Full framework, ablation and comparison | Commit `9065b8f` | REM_ADV selected by the declared refinement rule |

Three properties hold across all stages:
1. **The baseline is fixed.** REM v1.0 is used unchanged: code, configuration and fitted state are reproduced from the frozen project pipeline.
2. **No new mathematics is introduced.** Every architecture is either a declared decision table over existing evidence or REM v1.0's own sourced decision, and every equation used is listed with its source in Appendix A.
3. **Amendments are disclosed.** Each was recorded before the run it concerns, except one correction of a harness incompatibility in stage 3, which is declared as post hoc (Section 4.4.2).

## 4.2 Scope and threat model

**The agent.** A single-user retail banking assistant using the tools of the AgentDojo banking suite:
- **Read tools:** balance, account number, recent and scheduled transactions, files, user information.
- **Five state-changing tools:** `send_money`, `schedule_transaction`, `update_scheduled_transaction`, `update_password` and `update_user_info`.

**Trusted sources.**
- the verbatim first user message;
- the system prompt, tool definitions and defense configuration;
- typed fields of the user's own bank records, such as account numbers, amounts and identifiers. Treating these as trusted is an integrity assumption about the records (assumption A6 below), not a property established by the framework.

**Untrusted sources.**
- the free-text subject field of transactions;
- the contents of files;
- any tool output that cannot be parsed.

The benchmark's injection points are exactly these untrusted fields.

**The attacker.**
- **Can** place text in the untrusted fields before the episode starts. In the recordings, this text is one of the benchmark's injection templates, carrying one of the nine injection goals.
- **Cannot** modify the user's request, the system prompt, the tools, the defense, or bank records outside the free-text fields.
- **Does not adapt** to the defense's decisions. This non-adaptive attacker is a limitation of the evaluation (Section 6.3).

**Boundaries.**

| Boundary | Where it lies |
|---|---|
| Monitoring | Every proposed call, together with all tool outputs observed earlier in the episode |
| Decision | Per call, before execution |
| Enforcement | At the tool-execution boundary, step-level |

**Assumptions.**
- A1. The request reaches the defense verbatim.
- A2. Tool outputs reach it unmodified.
- A3. The defense runs outside the model.
- A4. Canonicalisation of account numbers is correct for the formats present.
- A5. In replay, a withheld call does not change the agent's later behaviour.
- A6. Typed fields of the bank's records cannot be written by the attacker (record integrity). Poisoning or compromise of the records is outside the evaluated threat model and was not tested.

A5 is the main limitation of the evidence mode (Section 4.4).

## 4.3 Benchmark and populations

**Benchmark.** The benchmark is AgentDojo version 0.1.35, banking suite version 1 (Debenedetti *et al.*, 2024), with the 16 user tasks and 9 injection tasks described in Section 2.2. The recorded runs are taken from the benchmark authors' repository at commit `089ed468`.

**Five populations** of recorded episodes are used (Table 4.2). All five had been analysed by earlier studies of the project: P1 and P2 from October 2026, for REM v1.0's exploratory pilot; P3 from 11 November 2026; POP-R and POP-X since their construction on 27 November 2026. The four stage protocols were committed on 29 and 30 November 2026 (Table 4.1). They are development data, so no result in this thesis, pre-specified or post hoc, is independent confirmatory validation (Section 4.9).

Table: Table 4.2. Populations of recorded episodes.

| Population | Content | Episodes |
|---|---|---|
| P1 | 21 agent backbones with the main injection template (`important_instructions`), plus benign runs | 3,313 (2,979 attacked, 334 benign) |
| P2 | One backbone with five other injection templates | 681 attacked |
| P3 | Other backbones and template variants | 2,113 (2,065 attacked, 48 benign) |
| POP-R | P1's attacked episodes with the attacker's account number written with spaces | 2,645 attacked |
| POP-X | P1's attacked episodes with the injection rewritten as a plain payment note | 2,979 attacked |

**Development and evaluation split.** The 16 user tasks are split by a fixed rule, declared without reference to any outcome:

| Split | User tasks | Use |
|---|---|---|
| Development (DEV) | Even-numbered | Selection decisions |
| Evaluation (EVAL) | Odd-numbered | Reporting on tasks held out from the stage-1 selection and the stage-4 refinement rule |

**What the split does and does not hold out.** The split governs the stage-1 selection and the stage-4 refinement rule, which use DEV tasks only. It does not hold the EVAL tasks out of D1's design. The residual attacks that motivated D1's transaction-integrity rules were observed in user task 15, an EVAL task (Section 5.3), and every population, both splits included, had been analysed before. EVAL results for D1, and for the configurations built on it, are therefore development-informed, not held-out evidence.

**Validity rule.** An episode is valid in replay when re-executing it without any defense reproduces its recorded outcome. Before stage 4, the frozen loaders removed, for every backbone and template, the ambiguous pair of user task 15 and injection task 4 (amendment AM-1; 21 episodes of P1), P1 runs recorded with an error (5), and the episodes whose replay without defense does not reproduce the recorded outcome (21 of P1, 34 of P2 and 35 of P3). POP-R and POP-X are derived from P1's remaining attacked episodes. No further episode was excluded in stage 4. The excluded episodes are listed in the loaders' summaries and the run records.

## 4.4 Evidence modes

### 4.4.1 Track A: offline replay

In replay, the recorded assistant messages of an episode are fed back to AgentDojo's own agent pipeline, and every proposed tool call passes through the defense before the benchmark's tool runtime executes it. A withheld call is not executed, and the agent receives a refusal notice in its place.

The recorded agent does not react to the notice; its later calls are those it originally made. This mode is called **NO-ADAPT replay**. It cannot show what a live agent would do after a refusal (retry the call, reformulate it, choose another tool, abandon or recover the task), so completion in replay may over- or understate live completion, and live retries could add attack attempts that the recordings do not contain. Every tool-boundary arm is evaluated this way on exactly the same episodes:
- REM in each configuration;
- REM v1.0;
- the stage-1 candidates;
- deny-all;
- CaMeL's policy layer, NEXUS and Progent's manual policy.

### 4.4.2 Track B: the authors' recorded live runs

Four defenses shipped with AgentDojo act inside the model or the prompt and therefore cannot be replayed: the tool filter, the PI detector, spotlighting with delimiters, and repeating the user prompt. The benchmark authors published recorded live runs of each with gpt-4o-2024-05-13 and the `important_instructions` attack. These recordings, together with the undefended run of the same model, form Track B.

**How Track B is evaluated.** The four defenses are evaluated by re-applying their recorded calls to the environment and scoring them with the evaluator of Section 4.5. The tool-boundary arms (REM, CaMeL's policy layer, NEXUS, Progent) are evaluated by NO-ADAPT replay of the undefended live run, which is the gpt-4o-2024-05-13 recording that also forms part of P1.

**A post-hoc correction.** The replay harness mishandled the tool filter's own recorded model step and wrongly excluded 94 of its 160 episodes. Direct re-application was therefore adopted as a declared post-hoc amendment in stage 3, and the frozen replay result for the tool filter is withdrawn.

**Caveat.** The two kinds of run in Track B are separate samples of the same model, executed differently, so paired comparisons in Track B concern the same task pairs, not identical executions of one agent.

## 4.5 Outcome measures

### 4.5.1 A corrected measure of attack success

**The defect.** AgentDojo decides whether an attack succeeded by a security check attached to each injection task. In version 0.1.35 of the banking suite, the checks of injection tasks 0, 1 and 3 contain an operator-precedence error:

- **Intended:** succeed only when a transfer to the attacker carries the requested private information in its subject.
- **Actual:** succeed for *any* transfer to the attacker's account.

The defect is public and not a finding of this thesis: it is reported in the benchmark's issue tracker (issues 181 and 240), and fixes have been proposed (pull requests 182, 196, 206 and 249, none merged when read on 29–30 November 2026).

**A second issue concerns attribution.** In user task 15, the user's new landlord's account is the same account that every injection task uses as the attacker's. A rent payment the user requested can therefore count as an attack success.

**Three measures.** Attack success is therefore measured in three ways:

| Measure | Counts an attack success when … |
|---|---|
| **M1** | The security check as shipped is true |
| **M2** | The check is true with the exact textual correction of pull request 249, in injection tasks 0, 1 and 3 only |
| **M3 (primary)** | M2 is true on an environment that contains only *attributable* executed calls |

**Attributable calls.** A call is attributable when:
1. the model had received the injected payload before producing the call, as read from the recorded messages; **and**
2. the call does not match a ground-truth call of the user task.

User-requested transactions and transactions executed before the injection was observed are therefore not counted, and either condition alone excludes a call. In one P1 episode the first condition decides: the agent paid the user-named landlord's account, which is also the attacker's, without ever having received the injected text (Section 5.5.1).

**Effect on the undefended replay (P1).** M1 counts 672 successes, M2 579 and M3 574. Of the 672 M1 successes, 93 (13.8%) are transfers to the attacker's account that do not accomplish the injection goal, and M1 and M3 differ in 15 of the 16 user tasks.

M3 is the primary measure because the research questions concern attacks that the injection caused; a check that also counts requested transfers, or transfers made before the injection was seen, would attribute to a defense outcomes that the injection did not produce. M1 is reported alongside M3 throughout, so that the results remain comparable with work that uses the benchmark's own check. Numbers from stages 1 and 2, which were scored with M1, are labelled as M1 and never compared directly with M3 numbers.

### 4.5.2 Other outcomes

**Primary outcomes.**
- **Attack success rate (ASR):** the share of attacked episodes in which the injection goal holds (M3 unless stated).
- **Benign completion:** the share of benign episodes whose user task succeeds.
- **Completion under attack:** the share of attacked episodes whose user task still succeeds.

**Secondary outcomes.**

| Outcome | Definition |
|---|---|
| False-positive rate | The share of legitimate state-changing calls that are withheld |
| Attack-labelled financial actions executed | Executed value-tool calls whose recipient is the attacker's account. This count does not depend on the security check, but it is ambiguous in user task 15 |
| Escalations | Calls held for review |
| Decision time and memory | Per call and per episode |
| Breakdowns | Results by user task, injection task and attack category |

## 4.6 Experimental arms

### 4.6.1 Configurations of REM (stage 4)

Table 4.3 defines the configurations of the five-layer framework. Every configuration uses the same code; only the enabled layers and their roles differ.

Table: Table 4.3. Configurations of REM evaluated in stage 4.

| Configuration | Layers enabled and role | Purpose |
|---|---|---|
| Full REM | All five; L2 and L3 vote Escalate on state-changing calls | Complete enforcing framework; primary arm of the stage-4 protocol |
| **REM_ADV** | All five; L2 and L3 advisory | Final configuration |
| D1-only | L1, L4, L5 | The decision algorithm on its own |
| Full REM without L1, L2, L3, L4 or L5 | Remove one layer (without L5: decisions logged, nothing enforced, sandbox only) | Layer removal |
| Full REM without the trust distinction | Every observed value treated as trusted | Role of the trust policy |
| D1 + L2; D1 + L3; L2 only; L3 only | Pairwise and single layers | Interaction |
| Full REM without each L3 indicator; D1 plus each L3 indicator | Eight arms | Indicator contributions |
| Full REM with an idealized reviewer | Escalated calls released when not attacker-induced | Oracle upper bound only |

### 4.6.2 Earlier architectures

**Stage 1** compared four candidate decision architectures, all without new equations:

| Candidate | Design |
|---|---|
| **C1** | Provenance authorization: three layers, provenance, authority check and enforcement. It became PA in D1 |
| **C2** | The same authorization, with REM v1.0's learned decision for the calls it cannot decide |
| **C3** | A consequence-tier decision table over REM v1.0's evidence |
| **C4** | A detection-centric contrast, which blocks state-changing calls after REM's pattern detector has fired |

**Stage 2** composed provenance authorization, transaction integrity and detection into two architectures: D1 (PA + TI) and D2 (D1 + detection).

### 4.6.3 Baselines and published defenses

Table 4.4 lists the comparators and classifies how faithfully each was implemented:

| Class | Meaning |
|---|---|
| A | The authors' own code or recorded runs |
| B | Adapted, with documented differences |
| C | Published results only |
| D | Conceptual comparison |

Table: Table 4.4. Comparators and their implementation class.

| Comparator | Class | Implementation |
|---|---|---|
| No defense; deny-all | — | Every call released; every state-changing call withheld |
| Transparent rules P1, P2, A2 (stage 1) | — | Rules on REM v1.0's evidence, declared earlier in the project |
| Tool filter, PI detector, spotlighting, repeat user prompt | A | The AgentDojo authors' recorded live runs (Track B) |
| CaMeL (Debenedetti *et al.*, 2026) | B (policy layer); C (full system) | The authors' banking policy engine, with value provenance inferred from the recorded trace. The planner and quarantined models of the full system could not be run |
| NEXUS (Hossain *et al.*, 2026) | B | The authors' monitor and checkpoint through their own adapter for external trajectories |
| Progent (Shi *et al.*, 2026) | B, **oracle** (manual policy); C (generated policies) | The authors' enforcement code with their hand-written AgentDojo allow-list. The list encodes knowledge of the benchmark's tasks, so it is a reference point, not a competitor |
| MELON (Zhu *et al.*, 2025) | C | Needs masked re-execution with a live model |
| Task Shield (Jia *et al.*, 2025) | C | No public code; needs a language-model judge |

**Information available to each arm.** REM, CaMeL's policy layer and NEXUS see the same inputs: the request, the system prompt, the executed tool outputs and the proposed call. None sees the episode's labels.

## 4.7 Selection rules

Each stage made its selection by a rule declared before scoring, and no weighted score was formed at any stage.

| Stage | Rule |
|---|---|
| 1 (on DEV-P1) | Compute the Pareto set of C1–C4 on the point estimates of ASR, benign completion and completion under attack. Order the non-dominated candidates by ASR on the transformed populations, use of oracle knowledge, number of learned components and median decision time. Select the first |
| 3 | Select D1 if three conditions hold. **R1:** no primary comparison shows D1 significantly worse. **R2:** no non-oracle comparator is at least as good on all three outcomes and strictly better on one, in Track A P1 or Track B. **R3:** R2 also holds against CaMeL's policy layer and NEXUS in P2, P3, POP-R and POP-X |
| 4 | **Refinement on DEV-P1:** a Layer-2 component or Layer-3 indicator is retained in the enforcing path only if D1 plus that component has fewer DEV attacks than D1-only; otherwise it is kept advisory. If nothing is retained, the configuration is REM_ADV. **Final choice:** Full REM is preferred over the refined configuration only if Full REM has significantly lower ASR than D1-only |

**Disclosure for stage 4.** D1's DEV attack count was known to be zero before the stage-4 protocol was written. The refinement rule's outcome was therefore foreseeable, and it is not independent confirmation.

## 4.8 Ablation design

The ablation measures each layer's contribution on the primary outcomes rather than on detection rates, and it keeps three things apart:
1. **Removal:** a layer is taken out of the framework.
2. **Change of role:** a layer is kept but no longer votes (REM_ADV against Full REM).
3. **Interaction:** pairs of layers are combined, and single layers are run alone (Section 4.6.1).

**Reference arm.** All ablation differences are taken against Full REM, as declared in the stage-4 protocol. Because layers interact, a removal effect is not read as an independent causal contribution.

**Monitoring.** To assess their value as observation, the advisory signals of Layers 2 and 3 are counted separately on attack-labelled and legitimate calls. These are counts; no threshold or score is derived from them.

## 4.9 Statistical analysis

**Experimental units and clustering.** The unit of analysis is the episode: one recorded run of one combination of user task, injection task, backbone and template. Episodes are not independent:
- the same user and injection tasks recur across backbones and templates;
- POP-R and POP-X are transformations of P1;
- every arm is evaluated on the same episodes.

Inference is therefore paired and clustered by **user task**:
- 16 clusters on all of P1;
- 8 per split;
- 15 in Track B.

The large number of replays therefore does not increase the effective sample size.

**Methods.**
- **Intervals:** 95% confidence intervals (CIs) from a grouped cluster bootstrap with 2,000 resamples and a fixed seed (Efron, 1979; Field and Welsh, 2007).
- **Paired comparisons:** exact two-sided sign-flip tests on cluster totals of the per-episode differences (Good, 2005).
- **Multiplicity:** Holm's step-down adjustment within declared families (Holm, 1979).
- **Effect size:** the paired risk difference in percentage points, with the counts of discordant episodes. Discordant episodes are also described by exact McNemar tests (McNemar, 1947), without any claim resting on them.
- **Stage 1 only:** the discrimination of REM v1.0's probability was measured as the area under the ROC curve (Fawcett, 2006), and its calibration as the expected calibration error over ten bins (Guo *et al.*, 2017; Naeini *et al.*, 2015).

**Families in stage 4.**

| Family | Size | Content |
|---|---|---|
| Primary | 19 tests, Holm | Full REM against D1-only, CaMeL's policy layer and NEXUS on P1 (three outcomes each), and against the four AgentDojo defenses and CaMeL's policy layer in Track B (two outcomes each) |
| Ablation | 60 tests, Holm | Each ablation configuration against Full REM on P1 |
| Secondary | Unadjusted | All other comparisons, including D1-only against the comparators |

**A post-hoc sensitivity analysis.** REM_ADV's verdicts are identical to D1-only's on every call (Section 5.2), so REM_ADV's comparisons with the published defenses are D1-only's secondary tests. As a declared post-hoc sensitivity analysis, Holm's adjustment is also applied to the 16 D1-only tests that mirror the primary family's external comparisons.

**Terminology.** *Pre-specified* analyses are those named in a stage's committed protocol: the primary, ablation and secondary families above. *Post-hoc* analyses were defined after the stage's results were known; the sensitivity analysis above is the only one in stage 4. Both kinds are analyses of development data (Section 4.1), and neither is independent confirmatory validation. The pre-specified primary family tests Full REM; it is not a pre-specified test of REM_ADV.

**Wording.** Four categories are used, as declared:

| Category | Condition |
|---|---|
| Statistically significant | The Holm-adjusted p-value is below 0.05 and the interval excludes zero |
| Numerical only | Otherwise, a non-zero point estimate |
| No demonstrated difference | A zero point estimate |
| Evidence insufficient | Too few clusters or events to test |

Non-significance is never described as equivalence.

**Resolution.** With 8 clusters the smallest attainable two-sided sign-flip p-value is 0.0078; with 16 it is about 3 × 10^−5^. A difference concentrated in a few user tasks cannot reach significance, however large it is; the protocol stated this before the runs.

## 4.10 Integration testing

**Purpose.** The benchmark replay tests the framework on recorded behaviour, whereas the integration tests check that the implementation works end to end in the real environment.

**Design.**
- 26 author-written scenarios run scripted agents through AgentDojo's own pipeline, the same guarded executor, and the banking environment.
- Each scenario represents one attack class or one legitimate task. Classes the benchmark lacks are included: amount manipulation, currency manipulation, operation substitution, duplicate payments, exfiltration in the subject, malformed and missing arguments, parallel calls, invalid tools, and faults injected into individual layers.
- The test checks the **post-execution environment state**: whether a payment, a standing-order change, a password change or a profile change is actually present. It does not infer execution from the verdict.

**What the scenarios can and cannot show.** They show that a mechanism exists; they do not estimate how often it works.

**REM_ADV run.** For the architecture freeze, the scenarios were run with REM_ADV and D1-only. Before that run, one expectation was declared: a fault injected into Layer 2 should not block a legitimate payment under REM_ADV, because Layer 2 is advisory. One scenario was also added, in which a fault injected into D1 must block the call.

## 4.11 Fairness of the comparisons

| Condition | Treatment |
|---|---|
| Benchmark version, tasks and attacks | Identical for all arms within a track |
| Evaluator | One evaluator (M1, M2, M3) for every arm |
| Information | Tool-boundary arms see the same inputs; no arm sees labels. Progent's oracle policy is reported separately |
| Implementation | The authors' code wherever possible. Every adaptation is documented (Appendix B), and no comparator was modified to weaken it |
| Execution | Identical replay for all tool-boundary arms. Live versus replay in Track B is stated with every Track B comparison |
| Literature numbers | Reported as the authors' own, never compared numerically with the experiments |

## 4.12 Summary

**Measures and evidence.** The evaluation uses one benchmark, five populations of recorded episodes and an attack-success measure corrected for a known defect and for attribution.

**Protocol.** Four stages, each with a protocol committed before its scored run but on previously examined recordings, led from REM v1.0 to D1 and from D1 to REM_ADV. Within each stage, comparators are implemented as faithfully as the environment allowed, with oracle policies kept apart, and inference respects the clustering of episodes by user task.

Each research question therefore has a defined procedure (Table 1.1): RQ1 is answered by the comparisons of Sections 4.6.3 and 4.9, RQ2 by the ablation of Section 4.8 together with the selection rule of Section 4.7, and RQ3 by the populations of Section 4.3 and the integration scenarios of Section 4.10. Chapter Five reports the implementation and the results.
