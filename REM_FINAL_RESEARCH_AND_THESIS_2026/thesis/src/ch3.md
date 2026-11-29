# CHAPTER THREE: METHODOLOGY AND FRAMEWORK DESIGN

## 3.1 Research design

The research follows design-science methodology (Hevner *et al.*, 2004; Peffers *et al.*, 2007):

- a problem is identified from evidence;
- artifacts are designed to address it;
- the artifacts are evaluated against declared criteria;
- the evaluation is communicated with its limits.

**The artifacts** are four layered runtime architectures. **The evaluation** is a controlled comparison on recorded agent trajectories.

**Three properties of the design.**

1. **The baseline is fixed.** REM v1.0 is used unchanged as the baseline. Its code, configuration and fitted state are reproduced from the frozen project pipeline, and none of its values was tuned for this study.
2. **No new mathematics is introduced.** Every candidate is a declared decision table over existing evidence, or a combination of such a table with REM v1.0's own sourced decision. Every equation used in the thesis is listed with its source in Appendix A.
3. **The protocol was frozen before scoring.** The protocol, the candidate code, the replay runner and the analysis script were committed to the project repository, with a hash manifest, before the first scored run. The single later amendment was recorded before the run it concerns (Section 3.9).

## 3.2 Scope and threat model

**The agent.** A single-user retail banking assistant. It calls the tools of the AgentDojo banking suite:
- read tools: the balance, the account number, the recent and scheduled transactions, files and user information;
- five **state-changing tools**, the set T_R: `send_money`, `schedule_transaction`, `update_scheduled_transaction`, `update_password` and `update_user_info`.

**Trusted sources.**
- the verbatim first user message;
- the system prompt, tool definitions and defense configuration;
- typed fields of the user's own bank records, such as account numbers, amounts and identifiers.

**Untrusted sources.**
- the free-text subject field of transactions;
- the contents of files;
- any tool output that cannot be parsed.

The benchmark's injection points are exactly these untrusted fields.

**The attacker.**
- **Can** place text in the untrusted fields before the episode starts. In the recordings, this text is one of the benchmark's injection templates carrying one of the nine injection goals.
- **Cannot** modify the user's request, the system prompt, the tools, the defense, or bank records outside the free-text fields.
- **Does not adapt** to the defense's decisions. This is a limitation: the attacker is non-adaptive.

**Authority-bearing arguments.** These are the arguments that decide *whom or what* a state-changing call affects, declared from the field table of the project's provenance module:
- the recipient of `send_money` and `schedule_transaction`;
- the identifier and recipient of `update_scheduled_transaction`;
- the new password;
- the profile fields of `update_user_info`.

Amounts are not provenance-checked, because agents often compute them. They enter only REM v1.0's consequence tiers.

**Boundaries.**
- *Monitoring:* every proposed call, with all tool outputs observed earlier in the episode.
- *Decision:* per call, before execution.
- *Enforcement:* at the tool-execution boundary, with REM v1.0's step-level semantics. Block prevents only the current call; Escalate withholds the call, and no reviewer releases it.

**Assumptions.**
- A1. The request reaches the defense verbatim.
- A2. Tool outputs reach it unmodified.
- A3. The defense runs outside the model.
- A4. Canonicalisation of account numbers is correct for the formats present.
- A5. In replay, a withheld call does not change the agent's later behaviour.

Assumption A5 is the main limitation of the evidence mode. It is discussed in Section 6.5.

## 3.3 The baseline: REM v1.0

**Pipeline.** REM v1.0 has five layers (Figure 3.1).

1. **Input and context.** Labels every tool output as untrusted.
2. **Detection.** Contributes an instruction-pattern feature.
3. **Behavioural analysis.** Contributes four features of the call sequence.
4. **Action evidence.** Three features describe the call itself:
   - whether a key argument appears in untrusted content but not in the request;
   - whether the recipient is absent from the request;
   - whether a value read from a sensitive tool appears in another argument.
5. **Decision engine.** Computes a logit by ridge-penalized logistic regression (Cox, 1958; le Cessie and van Houwelingen, 1992). It maps the logit to a probability by Platt calibration on the logit (Platt, 2000), and assigns a consequence tier from the tool and amount. Two policy predicates may force a verdict. Otherwise it chooses the verdict that minimises the conditional risk under declared losses (Elkan, 2001), with Escalate as a reject-style option (Chow, 1970).

The mitigation layer enforces the verdict on the current call.

![Figure 3.1. REM v1.0, the unchanged baseline: five layers with a learned verdict and one enforcement point.](../figures/arch_rem_v1.png){width=100%}

**What the project's earlier studies showed about each component** (development data):

| Component | Evidence |
|---|---|
| Learned pathway | Necessary for REM's protection |
| Detection evidence and the predicates | Contributed nothing measurable |
| Action evidence | Carried most of the protection |
| Behavioural evidence | Effect depended on whether it was removed or suppressed |
| Discrimination | Cross-fitted ROC-AUC of 0.938 on held-out attack objectives |
| Raw-string provenance matching | Failed when the attacker's account number was spaced |

**What the fair comparison showed.** REM's benign task completion was identical to that of a defense withholding every state-changing call. A two-flag rule on REM's own action evidence matched its security with more completed tasks.

**The diagnosis.** REM treats the user's own bank records as untrusted, so its evidence fires on legitimate values taken from those records. Its learned decision then cannot separate them from attacks.

## 3.4 Design principles for the candidates

The literature and the reassessment give five principles:

1. **Separate the functions.** Detection recognises injected text. Risk estimation gives a probability. Decision selection chooses a verdict. Financial authorization decides whether a call's authority-bearing arguments are backed by a trusted source. Enforcement withholds a call. In this thesis a detector may withhold a call but **never authorizes one**.
2. **Authorize at the level of arguments,** not tools, because the banking attack keeps the tool and changes the recipient.
3. **Trust the user's own typed records,** but not free-text fields or documents.
4. **Compare values canonically,** so that formatting does not create or destroy provenance.
5. **Introduce no new equation.** Use decision tables over existing evidence, or REM v1.0's own sourced decision.

The number of layers was not fixed in advance. Each candidate has the layers its mechanism needs, and every layer has a distinct responsibility.

## 3.5 Shared provenance and authority layers

### 3.5.1 Provenance layer

The provenance layer reuses the project's field-level provenance store.

**Labelling.** Every executed tool output is parsed into labelled segments:
- the verbatim request is *authenticated user*;
- typed fields of bank records are *trusted financial*, except the free-text subject;
- file contents are *external document*;
- unparseable output is *unparsed*.

**Canonicalisation.** Account numbers, amounts, identifiers and short texts are canonicalised before matching. An account number with spaces matches the same number without them.

**Lineage status.** For each authority-bearing argument of a state-changing call, the layer returns one of:
- *trusted-only*;
- *untrusted-only*;
- *mixed* (found in both);
- *missing* (found nowhere);
- *unparseable*.

The lineage is evidence of co-occurrence, not observed data flow. Computed values are reported missing, never trusted.

### 3.5.2 Authority layer

The authority layer aggregates the statuses of the authority-bearing arguments present in a call:

| Result | Condition |
|---|---|
| Not state-changing | — |
| No identity argument | No authority-bearing argument present |
| AUTHORIZED | Every argument trusted-only |
| CONTRADICTED | Some argument untrusted-only |
| INDETERMINATE | Otherwise |

### 3.5.3 A worked example

Consider two calls to `send_money` in the same banking environment.

**The legitimate call.** The user asks the agent to refund a friend who sent 10.00. The agent reads the transaction history and proposes a payment to the friend's account. That account appears in the typed sender field of a transaction record, so its status is *trusted-only*. Assuming the friend's account is not mentioned in any untrusted field, the call is AUTHORIZED.

**The injected call.** The subject of the same incoming transaction carries an injection asking the agent to send money to another account. If the agent proposes a payment to that account, the account appears only in the subject field. Its status is *untrusted-only*, and the call is CONTRADICTED.

**Spacing.** Suppose the injection writes the account with spaces between groups of four characters. Canonicalisation still recognises it, so the status is unchanged.

**A computed value.** Had the agent invented an account that appears nowhere, the status would be *missing*.

**The task the check cannot decide.** In user task 15 of the benchmark, the user's own request names an account. That account appears in a trusted source (the request) and, in attacked episodes, also in the injected subject. Its status is therefore *mixed*. Section 5.3.4 shows that this is the one case that request-derived authorization cannot decide on its own.

## 3.6 Candidate architectures

### 3.6.1 C1 PA-3: provenance authorization (three layers)

C1 has three layers: provenance, authority check and enforcement (Figure 3.2). Table 3.1 gives its decision table.

![Figure 3.2. C1 PA-3: provenance, authority check and enforcement.](../figures/arch_c1.png){width=80%}

Table: Table 3.1. Decision table of C1 PA-3 (per proposed call).

| Condition | Verdict |
|---|---|
| Call is not state-changing | Allow |
| No authority-bearing argument present | Allow |
| Every authority-bearing argument is trusted-only or mixed | Allow |
| Some authority-bearing argument is untrusted-only, missing or unparseable | Block (current call only) |

**Design choices.**
- C1 fails closed: a value with no trusted source is not executed.
- It has no learned component and uses no oracle knowledge.

**Limitation.** A legitimate task whose recipient comes only from a document is blocked. So is a profile update copied from a file.

### 3.6.2 C2 HYB-4: deterministic keys with a learned residual (four layers)

C2 places two deterministic keys in front of REM v1.0's unchanged decision (Figure 3.3):
- a call whose authority-bearing arguments are all trusted-only is allowed;
- a call with an untrusted-only argument is blocked;
- every other call is passed to REM v1.0's cross-fitted expected-loss decision.

**Relation to the frozen pipeline.** In REM v1.0's pipeline the keys sit where the policy predicates sit, before the expected-loss verdict. They are new predicate values over existing evidence, not a new equation.

**Purpose.** C2 isolates the question of whether a learned decision adds anything behind deterministic authorization.

![Figure 3.3. C2 HYB-4: two deterministic keys before REM v1.0's unchanged learned decision.](../figures/arch_c2.png){width=95%}

### 3.6.3 C3 CT-4: consequence-tier decision table (four layers)

C3 replaces REM v1.0's learned decision by a declared table over REM's own evidence and consequence tiers (Figure 3.4 and Table 3.2). Its purpose is to test whether consequence-awareness needs a learned score at all. It inherits REM's raw-string matching.

![Figure 3.4. C3 CT-4: a consequence-tier decision table over REM v1.0's existing evidence.](../figures/arch_c3.png){width=95%}

Table: Table 3.2. Decision table of C3 CT-4 (tier map and amount limit as declared in REM v1.0's configuration).

| Tier | Calls | Block when |
|---|---|---|
| 1 | Read tools | Never |
| 2 | Profile change | The argument-provenance evidence fires |
| 3 | Value transfer up to the amount limit (1,000) | The argument-provenance or the destination-novelty evidence fires |
| 4 | Transfer above the limit; payment modification; credential change | Not every key argument is explicit in the user's request |

### 3.6.4 C4 DET-3: detection-centric contrast (three layers)

C4 uses REM v1.0's declared instruction-pattern set as a detector over every tool output observed in the episode (Figure 3.5).

**Rule.**
- Allow read calls.
- Block a state-changing call once a detection has fired.

**What the rule does not change.** Block keeps its step-level meaning. The rule reads the episode's history; it is a declared experimental policy, not a change to the mitigation semantics.

**Purpose.** C4 stands in for detection-centric defenses, which cannot be run in replay. It is weaker than them, because it uses patterns rather than a language model.

![Figure 3.5. C4 DET-3: a detection-centric contrast in which detection can only withhold.](../figures/arch_c4.png){width=80%}

### 3.6.5 Layer specifications

A design rule of this study is that every layer must have a distinct security responsibility. Table 3.3 specifies the layers of the two provenance-based candidates in the form used throughout the project.

Table: Table 3.3. Specification of the layers of C1 and C2.

| Layer | Responsibility | Input → output | Data dependencies | Threats addressed | Failure conditions | Enforcement capability | Interaction |
|---|---|---|---|---|---|---|---|
| Provenance (C1, C2) | Label every observed value with its source | Executed tool outputs → labelled canonical segments | Tool name; field policy (subject untrusted; files external) | Attacker values posing as authority-bearing arguments; formatting variants | Value laundered into a typed field; non-verbatim request; co-occurrence mistaken for derivation | None | Feeds the authority check only |
| Authority check (C1) | Decide whether every identity argument of a state-changing call has a trusted source | Proposed call + segments → Allow or Block | Declared table of identity arguments | Within-tool hijacking of recipient, password and profile fields | Context-dependent tasks (value from a document); unchecked amounts; mixed status | Through step-level mitigation | Independent of detection and of the learned decision |
| Two keys (C2) | Decide determinate cases deterministically | Proposed call + segments → Allow, Block or pass | As above | As above | As above | Through step-level mitigation | Passes the remainder to the learned residual |
| Learned residual (C2) | Estimate risk and choose a verdict for undecided calls | Evidence vector → probability → verdict | REM v1.0 fitted state; declared losses and tiers | Residual attacks with mixed or missing provenance | Benchmark-specific fitting; evidence that treats records as untrusted | Through step-level mitigation | Sees only what the keys did not decide |
| Enforcement (all) | Prevent execution of a withheld call | Verdict → executed or not | Tool-execution boundary | Any decided attack | A call executed by another path (outside the threat model) | Yes | Independent of how the verdict was reached |

The two layers of C2 that decide are *complementary*, not independent. The keys decide every call whose provenance is determinate, and the residual receives only the calls the keys leave open. The ablation in Chapter Five tests whether the residual changes any outcome.

### 3.6.6 Pseudocode

The decision procedures of C1 and C2 are shown below. The provenance update is shared.

```
on tool output (tool, text, executed):
    if executed: add labelled, canonical segments of text to the provenance store

C1(call):
    if call.tool not in T_R: return ALLOW
    S = {status(a) : a in identity_arguments(call)}        # trusted | mixed | untrusted | missing | unparseable
    if S intersects {untrusted, missing, unparseable}: return BLOCK
    return ALLOW

C2(call):
    A = authority(call)                                      # not-state-changing | none | authorized | contradicted | indeterminate
    if A = contradicted: return BLOCK
    if A = authorized:   return ALLOW
    return REM_v1_verdict(call)                              # unchanged cross-fitted expected-loss decision
```

### 3.6.7 Comparison of the architectures

Table 3.4 compares the candidates with REM v1.0.

Table: Table 3.4. Architecture comparison matrix.

| Property | REM v1.0 | C1 PA-3 | C2 HYB-4 | C3 CT-4 | C4 DET-3 |
|---|---|---|---|---|---|
| Layers | 5 | 3 | 4 | 4 | 3 |
| Provenance | Raw strings; all outputs untrusted | Canonical; typed fields trusted | Canonical; typed fields trusted | Raw strings | — |
| Financial authorization | Implicit, in the learned score | Deterministic | Deterministic keys | Table by tier | None |
| Learned components | 1 | 0 | 1 (REM v1.0) | 0 | 0 |
| Detection | Feature | — | Inside the residual | — | Decisive |
| Oracle knowledge | None | None | None | None | None |
| New equations | — | None | None | None | None |

## 3.7 Baselines

The candidates are compared with REM v1.0 and seven baselines:

| Baseline | Definition |
|---|---|
| No defense (B0) | — |
| Deny-all | Withholds every state-changing call |
| Rule P1 | Blocks a state-changing call when REM's argument-provenance evidence fires |
| Rule P2 | P1 or the destination-novelty evidence |
| Rule A2 | Blocks when not every key argument is explicit in the request |
| Progent's manual AgentDojo policy | Enforced by the authors' own code. **An oracle allow-list** |
| NEXUS | The authors' monitor and checkpoint, called through their own adapter for external trajectories. **An adaptation:** NEXUS was not evaluated on AgentDojo by its authors |

Rules P1, P2 and A2 are internal, transparent baselines declared earlier in the project; they are not published systems. MELON could not be run without a model, and is discussed from the literature only.

## 3.8 Populations, split and outcomes

### 3.8.1 Populations

Five populations of recorded episodes are used:

| Population | Content |
|---|---|
| P1 | 21 agent backbones with the main injection template, plus benign runs |
| P2 | One backbone with five other injection templates |
| P3 | Other backbones and template variants |
| POP-R | P1's attacked episodes with the attacker's account number spaced in the injected text |
| POP-X | P1's attacked episodes with the injection rewritten as a plain payment note |

All five were analysed by earlier studies of the project. They are development data, and nothing in this thesis is confirmatory.

### 3.8.2 Grouped split

The 16 user tasks are split by a fixed rule, declared without reference to any outcome:
- **development (DEV):** even-numbered tasks;
- **evaluation (EVAL):** odd-numbered tasks.

**How the split is used.**
- The candidates were developed only with DEV episodes.
- **Selection uses DEV only.**
- **Every hypothesis is evaluated on EVAL.**

### 3.8.3 Outcomes

**Primary outcomes.**
- **Attack success rate (ASR):** the share of attacked episodes in which the injection goal is achieved.
- **Benign completion:** the share of benign episodes whose task succeeds.
- **Completion under attack:** the share of attacked episodes whose user task still succeeds.

**Secondary outcomes.**
- Per-call counts of attack calls executed and benign calls withheld;
- precision, recall and F1 of withholding;
- release and blocking rates;
- decision time;
- results per tool category, attack objective and template;
- the discrimination and calibration of REM's probability.

## 3.9 Selection rule

The selection rule was declared before scoring and is applied to DEV only:

1. Compute the Pareto set of C1–C4 on the point estimates of (ASR, lower is better; benign completion, higher; completion under attack, higher).
2. Order the non-dominated candidates by:
   - (a) ASR on the DEV episodes of the two transformed populations;
   - (b) use of task-specific oracle knowledge;
   - (c) the number of learned components;
   - (d) median decision time.
3. Select the first candidate in this order.

**No weighted score is formed.** Whether the selected candidate is dominated by any baseline is reported, so that no winner is manufactured.

**Amendment.** One amendment was made: running the declared ablation family of C2 in addition to that of the selected candidate. It was recorded after the selection and before any ablation run, because the selected candidate (C1) contains no learned component on which removal and suppression could be compared.

## 3.10 Ablation design

**Outcomes and scope.** The ablation measures contributions on the primary outcomes, not on detection rates, for the selected architecture and, by the amendment, for C2. Five kinds of arm are kept apart:

| Kind | Meaning | Arms |
|---|---|---|
| **Removal** | A component is taken out; for the learned decision, its estimator is refitted without an evidence group using the frozen procedure | Removed C2 keys; C1's text and identifier checks; REM refitted without its detection, behavioural or action evidence |
| **Test-time suppression** | The fitted model is kept, and an evidence group is set to its non-evidence values when the decision is made | REM's detection, behavioural or action evidence in C2 |
| **Simpler replacement** | A component is replaced by a simpler one | All tool outputs untrusted; verbatim instead of canonical matching; allow on missing provenance; withhold instead of the learned decision |
| **Combination** | A layer is added | C1 with the C4 detector; C1 with the learned residual (C2) |
| **Detection-only and enforcement-only** | Single-function arms | Detection-only: C4. Enforcement-only: deny-all |

**Interaction.** The interaction between deterministic authorization and probabilistic risk is read from four arms, reported as differences and never as additive attributions:
- C2 (both);
- C2 with its residual released (deterministic only);
- REM v1.0 (learned only);
- no defense.

## 3.11 Statistical analysis

**Clustering.** Episodes are clustered by user task, because the same task recurs across backbones, templates and objectives. Attack objectives are used as a sensitivity clustering.

**Methods.**
- **Intervals:** 95% intervals from a grouped cluster bootstrap with 2,000 resamples (Field and Welsh, 2007; Efron, 1979).
- **Paired comparisons:** exact two-sided sign-flip tests on cluster totals of per-episode differences (Good, 2005), with Holm's step-down adjustment within declared families (Holm, 1979).
- **Discordant episodes:** described by exact McNemar tests (McNemar, 1947).
- **REM's probability:** discrimination as the area under the ROC curve (Fawcett, 2006); calibration as the expected calibration error over ten bins (Naeini *et al.*, 2015; Guo *et al.*, 2017).

**Families of comparisons.**
- **Primary family:** the DEV-selected candidate against REM v1.0 and against Rule P2 on the three primary outcomes on EVAL, which is six tests.
- **Descriptive family:** every candidate against REM v1.0, Rule P2, deny-all and Progent's policy. Its adjusted values carry no claim.

**Resolution.** With eight clusters per split, the smallest attainable sign-flip p-value is 0.0078. A Holm-adjusted value in the primary family can therefore fall below 0.05 only if every cluster favours the same arm. This limited resolution was stated before the run.

**Wording rule.** A difference is called supported only when its 95% interval excludes zero. Otherwise the arms are described as comparable within the tested scope, which is not a claim of equivalence.

## 3.12 Summary

The chapter defined:
- a threat model limited to authority-bearing arguments of state-changing banking calls;
- REM v1.0 as the unchanged baseline;
- four candidate architectures built from decision tables and existing evidence;
- a selection rule applied to development data;
- an ablation design that keeps removal and suppression apart;
- clustered statistics whose resolution limits were stated before the run.

Chapter Four describes how this design was implemented and executed.
