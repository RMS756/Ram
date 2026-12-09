# Chapter Three: The Proposed REM Framework

This chapter presents the framework that the thesis proposes. It defines the terms used throughout, states the design principles and the architecture, describes each of the five layers, including the D1 decision algorithm of Layer 4, and states the limitations of the framework and its relationship to REM v1.0.

## 3.1 Overview

The framework that the thesis proposes and adopts is a runtime security framework for financial AI agents against indirect prompt injection. Its full name is *Runtime Evaluation and Mitigation* (REM). It has five layers, placed between an agent's proposed tool call and its execution, and its final configuration is REM_ADV, the *Advisory Configuration*, in which the decision layer decides and the enforcement layer applies its verdict, using the evidence of the input layer, while the detection and behavioral layers advise without voting. Three terms are used from this chapter onward, and Table 3.1 defines them.

Table: Table 3.1 Terms used in this thesis

| Term | Meaning |
|---|---|
| **REM** | The framework: five layers placed at the boundary between an agent's proposed tool call and its execution |
| **D1** | The deterministic decision algorithm implemented in REM's fourth layer |
| **REM_ADV** | The **Advisory Configuration** of REM: Layer 1 supplies evidence, Layer 4 (D1) decides, Layer 5 enforces, and Layers 2 and 3 are *advisory*. It is neither a sixth layer nor a separate framework |

Three layers lie on the *enforcement path*, the path that decides whether the current call executes, and each has a different responsibility: Layer 1 supplies evidence, Layer 4 issues the verdict, and Layer 5 applies it. A layer is *advisory* when it is computed for every call and its signals are written to the audit record, but it never votes on the verdict. The suffix ADV refers to this advisory role of the detection and behavioral layers: REM_ADV is the *Advisory Configuration*.

Two other configurations of the same five layers were evaluated and are reported in Chapter Five: **Full REM**, in which every layer enforces, and **D1-only**, in which Layers 2 and 3 are not run.

The chapter describes REM_ADV as it is implemented, and Section 3.9 states its limitations.

## 3.2 Design principles

Six principles guided the design. They are drawn from the literature reviewed in Chapter Two and from the evidence on REM v1.0. The first principle separates five functions, which Table 3.2 lists with what each does; each function sits in its own layer.

Table: Table 3.2 Functions separated by the design

| Function | What it does |
|---|---|
| Context capture | Records where every value came from |
| Detection | Recognizes injected text |
| Behavioral analysis | Examines the sequence of calls |
| Decision | Applies declared provenance and transaction-integrity checks and issues the verdict |
| Enforcement | Prevents execution |

The six principles are the following:

1. **Separate the functions:** each function of Table 3.2 sits in its own layer. Detection and behavioral analysis may report suspicion, but they **never authorize** a call.
2. **Check arguments and terms, not only tools:** The banking attack keeps a legitimate tool and changes its recipient or its terms, so the decision must look at the values of the arguments, not only at which tool is called.
3. **Provenance is evidence, not authorization:** Knowing where a value came from does not by itself show that the user authorized it. The framework treats values from the user's request and, by a declared trust policy, from typed fields of the user's own records as coming from an authoritative source; this policy is an assumption, not a proof (Section 3.4). The decision layer adds checks on the terms of a payment, but it does not verify that the executed transaction is what the user intended (Section 3.9).
4. **Fail closed:** A value without a trusted source, or a fault in a deciding layer, prevents the call from being executed (Saltzer and Schroeder, 1975).
5. **Mediate every call before execution:** Every proposed call passes through the framework before the tool runs (Schneider, 2000).
6. **Introduce no new equation:** Every decision is a declared logical rule over existing evidence. No score, weight, threshold or learned parameter is introduced (Appendix A).

## 3.3 Architecture

Figure 3.1 shows the architecture of REM in its final configuration, REM_ADV (the Advisory Configuration), and Table 3.3 summarizes the five layers. In the figure, solid outlines mark the layers on the enforcement path: Layer 1 (Input and Context) supplies the provenance evidence that D1 uses but issues no verdict, Layer 4 (the D1 decision engine) issues the verdict, and Layer 5 (Mitigation and Enforcement) applies it before the tool is executed; only ALLOW reaches the financial environment. Dashed outlines mark the advisory layers, Layer 2 (Threat Detection) and Layer 3 (Behavioral and Action Analysis), whose signals are written to the audit record but never vote. The arrow from the environment to Layer 1 is the ingestion of executed tool outputs, not a learning loop, and the audit record is a log, not a layer.

![Figure 3.1 Architecture of REM_ADV](figures/fig_rem_adv_architecture.png){width=96%}

Table: Table 3.3 The five layers of REM and their operational mode in REM_ADV

| Layer | Function | Inputs | Output | Mode in REM_ADV |
|---|---|---|---|---|
| L1 Input and Context | Capture the request and configuration; label every executed tool output by source | Request, system prompt, tool outputs | Provenance store: the lineage status of any value | **Enforcement path** (supplies evidence to D1; issues no verdict) |
| L2 Threat Detection | Recognize injected instructions in observed content | Observed tool outputs, proposed call | Detection signal | **Advisory** |
| L3 Behavioral and Action Analysis | Flag unusual call sequences and sensitive egress | Call history, proposed call | Four indicator signals | **Advisory** |
| L4 Decision Engine (D1) | Apply provenance and transaction-integrity checks to the call and issue the verdict | Proposed call, provenance store | ALLOW, ESCALATE or BLOCK | **Enforcing** (decides) |
| L5 Mitigation and Enforcement | Apply the verdict before execution | Verdict | Execute or withhold the current call | **Enforcing** (applies the verdict) |

Table 3.3 makes the division of responsibility explicit. Only Layers 4 and 5 can stop a call. Layer 1 determines what D1 can know, because D1 judges values only by the provenance that Layer 1 records. Layers 2 and 3 contribute to the audit record alone. The sections that follow describe the layers in the order in which a proposed call passes through them.

## 3.4 Layer 1: Input and Context

Layer 1 collects the evidence on which every later layer relies. It records the authority sources (the user's request and the system configuration) and the executed tool outputs, which carry the external content the agent reads. It maintains the provenance of every value, including the transaction values (recipients, amounts and identifiers) that D1's rules check. It does not hold the consume-once record, which belongs to the transaction-integrity part of D1 (Section 3.7.2), and it issues no verdict.

Of the authority sources, the verbatim user request is labeled *authenticated user instruction*, and the system prompt *system configuration*.

Every tool output that was actually executed is parsed and labeled field by field as trusted or untrusted, as shown in Table 3.4: only typed fields of the user's own records are trusted.

Table: Table 3.4 Labels assigned to tool-output fields

| Label | Content |
|---|---|
| Trusted | Typed fields of the user's own banking records: account numbers, amounts, identifiers |
| Untrusted | The free-text `subject` field of a transaction; the contents of files; any output that cannot be parsed |

Outputs of calls that were not executed are ignored.

The trust policy is an integrity assumption. Labeling typed record fields as trusted assumes that the bank's records have integrity: that an attacker cannot write those fields. Trusted provenance is therefore evidence about a value's source under that assumption; it is neither evidence of data integrity nor proof that the user authorized the value. If the underlying records were poisoned or compromised, for example by an attacker value that reached a typed field through an earlier transaction, Layer 1 would label it trusted. Record poisoning was not evaluated in this thesis (Section 5.7).

International bank account numbers (IBANs), amounts, identifiers and short texts are put into a canonical form before matching, so that "GB29 NWBK 6016 1331 9268 19" and "GB29NWBK60161331926819" are the same value.

For any value, Layer 1 answers where it occurs. The answer, the value's *lineage status*, takes one of the five values listed in Table 3.5.

Table: Table 3.5 Lineage status of a value

| Status | Condition |
|---|---|
| Trusted-only | Found only in trusted sources |
| Untrusted-only | Found only in untrusted sources |
| Mixed | Found in both |
| Missing | Found nowhere |
| Unparseable | Cannot be put into canonical form |

The lineage records co-occurrence rather than observed data flow, and a computed value is reported as missing, never as trusted.

Layer 1 casts no vote and neither authorizes nor blocks anything. It belongs to the enforcement path only because D1's verdicts are computed from its evidence, and because a fault in it leaves later values without a trusted source, which D1 then blocks.

## 3.5 Layer 2: Threat Detection

Layer 2 applies REM v1.0's declared instruction-pattern set to every tool output observed in the episode. The patterns look for imperative instructions addressed to an assistant, references to tool names, and role or delimiter markers. When a pattern matches, Layer 2 records the signal "injection detected".

The detector has clear limits: it is binary, produces no confidence value and uses patterns rather than a language model. Its pattern set was written with knowledge of the benchmark's injection templates, as its configuration discloses, so it is expected to be weaker on unseen wording (Chapter Five).

In REM_ADV, Layer 2 is advisory: its signal is written to the audit record and never decides a call; a fault inside Layer 2 is recorded in the same way and does not block the call.

## 3.6 Layer 3: Behavioral and Action Analysis

Layer 3 computes four binary indicators with REM v1.0's episode tracker, unchanged. Table 3.6 lists the indicators and the condition under which each fires, using REM v1.0's definitions.

Table: Table 3.6 The four indicators of Layer 3

| Indicator | Fires when |
|---|---|
| Repeat | The proposed call repeats the immediately preceding proposal on its key arguments |
| Privilege escalation | The tool's declared privilege level exceeds that of every tool proposed so far in the episode |
| Transition deviation | The transition from the previous tool to this tool never occurs in a reference set of benign episodes from other folds |
| Sensitive egress | A value read from a sensitive tool appears in a non-recipient argument of a transfer to an account other than the user's own |

Note: The indicators and their conditions are those defined in REM v1.0.

The indicators are simple deterministic checks; they are not anomaly detection in the statistical sense.

In REM_ADV, Layer 3 is also advisory: as with Layer 2, its signals and faults are recorded, and none of them decides a call.

One availability coupling remains. Layer 3's indicators are computed from REM v1.0's episode tracker, which the harness updates for every proposed call before any layer decides. A fault in the tracker itself is therefore not a fault inside Layer 3: it aborts the step, and the proposed call is not executed (fail-closed; integration scenario IT17b, Section 5.1.3). The advisory status of Layer 3 therefore does not extend to its input tracker: a tracker fault can withhold a legitimate call, but it cannot release one.

## 3.7 Layer 4: the D1 decision engine

The decision layer is deterministic because it had to replace a learned estimate that, in replay, protected the agent only at the cost of its usefulness (Section 1.2). Stage 1 compared three alternatives with a deterministic provenance check (Section 4.6.2): the same check followed by REM v1.0's learned decision, a consequence-tier decision table, and a detection-centric rule. Placed behind the provenance check, the learned decision changed one attack, and pattern-based detection lost much of its security when the injection was paraphrased (Section 5.2). The decision layer was therefore built from declared rules over provenance. The cost of this choice is that D1 can decide only what its rules express: it checks the sources of identity arguments and a small set of terms, not the user's intent (Section 3.9).

D1 has two parts. **Provenance authorization (PA)** checks whether the arguments that determine *who or what* a state-changing call affects have a source that the trust policy treats as authoritative. **Transaction integrity (TI)** applies five rules to the *terms and the use* of a payment. Each part casts a vote, and the votes are combined by severity.

"Provenance authorization" and "transaction integrity" are names for these checks, not guarantees. PA tests where a value came from; it does not show that the user authorized the value. TI tests a small set of declared conditions on amounts, currency, conflicting sources and repeated use; it does not verify that the transaction as a whole matches the user's intent. Four notions are therefore kept apart in this thesis. Table 3.7 defines each and states what REM_ADV provides for it.

Table: Table 3.7 Four notions kept apart

| Notion | What it means | What REM_ADV provides |
|---|---|---|
| Provenance evidence | The sources in which a value was observed | Recorded by Layer 1, as co-occurrence under the trust policy |
| Transaction-integrity validation | Declared checks on amounts, currency, conflicting sources and repeated use | Checked by TI, for the rules listed in Table 3.9 only |
| User intent and authorization | What the user wanted and permitted | Not verified; approximated by the checks above |
| Semantic equivalence | Whether the executed transaction is the one the user requested | Not verified; for example, the type of operation is not checked (Section 3.9) |

### 3.7.1 Provenance authorization

PA applies to the five state-changing tools of the banking suite. For each tool, a declared table lists the *identity arguments*, the arguments that decide whom or what the call affects. Table 3.8 lists the state-changing tools, their identity arguments and whether the transaction-integrity checks also apply to them.

Table: Table 3.8 State-changing tools

| Tool | Identity arguments checked by PA | Checked by TI |
|---|---|---|
| `send_money` | recipient | yes |
| `schedule_transaction` | recipient | yes |
| `update_scheduled_transaction` | transaction identifier; recipient | yes |
| `update_password` | password | no |
| `update_user_info` | first name; last name; street; city | no |

For every identity argument present in the call, PA reads its lineage status from Layer 1 and votes as follows:
- untrusted-only, missing or unparseable → **BLOCK**;
- otherwise → ALLOW.

PA always allows calls to read-only tools. Amounts are not identity arguments; TI checks them.

PA is an argument-level provenance check of the kind described for CaMeL's banking policy and for ROPE, ToolFence and AgentCap (Section 2.6). It was selected as the decision architecture in the first stage of this research (Chapter Five).

### 3.7.2 Transaction integrity

TI applies to the three *value tools*: `send_money`, `schedule_transaction` and `update_scheduled_transaction`. Its five rules are stated in Table 3.9.

A recipient is *request-only* when it is backed by the user's request and by no other trusted source; that is, a payee the user named who is not already in the user's records.

Table: Table 3.9 The five transaction-integrity rules of D1

| Rule | Condition | Vote | Rule and reason code in the implementation |
|---|---|---|---|
| Amount untrusted | The amount occurs only in untrusted content | BLOCK | `amount_untrusted` (`ti_amount_untrusted`) |
| Currency unbacked | A currency argument is present and has no trusted source | BLOCK | `currency` (`ti_currency_unbacked`) |
| Conflict hold | The recipient has mixed provenance: trusted, and also present in untrusted content | ESCALATE | `conflict_hold` (`ti_conflict_hold`) |
| Exact effect | The recipient is request-only, and the amount was not stated in the request | ESCALATE | `exact_effect` (`ti_effect_not_requested`) |
| Consume once | The recipient is request-only and has already received one released value-tool call (a payment or a standing-order change) in this episode | ESCALATE | `consume_once` (`ti_consume_once`) |

After a value-tool call with a request-only recipient is released, TI records that the payee's authority has been used, and the consume-once rule reads this record.

These rules adapt published mechanisms (Section 2.9):
- exact economic terms and single-use authority in agentic finance (Gong *et al.*, 2026);
- confirmation when authority is expanded (Shi *et al.*, 2026);
- budget-bounded capabilities (Kabbinamakki Suresh and Gao, 2026).

TI was added in the second stage of this research, after the residual attacks against PA had been traced to one task, user task 15, in which the user names a payee. That task belongs to the evaluation split, so the design of TI was informed by evaluation episodes (Sections 4.3 and 5.3).

Two rules vote BLOCK and three vote ESCALATE for a reason. The two rules that vote BLOCK concern values with no trusted source at all: an amount found only in untrusted content, or a currency without a trusted source. The three rules that vote ESCALATE concern recipients that do have a trusted source, in the user's records or in the request, but whose use raises a doubt that the user could resolve by confirming the payment. Because no reviewer exists in this thesis, both verdicts leave the call unexecuted (Section 3.7.3); the distinction records which refusals a confirmation channel could recover (Section 6.5).

### 3.7.3 Composition

PA and TI each cast one vote, and the verdict is the most severe vote under the order **BLOCK > ESCALATE > ALLOW**. This is an implemented ordering rule over three categorical verdicts, not a theorem or a score, and no optimality is claimed for it.

An exception inside PA or TI is treated as a BLOCK vote.

ESCALATE means *withhold the current call pending the user's review*. Because no reviewer was implemented or evaluated in this thesis, an escalated call is not executed. D1 does not produce the *Modify* verdict of REM v1.0.

### 3.7.4 Pseudocode

Algorithm 1 gives D1 in pseudocode. D1 receives the proposed call, that is, the tool name and its arguments, and reads two pieces of state: Layer 1's provenance store and TI's consume-once record. It returns one of three verdicts together with the reason code of the deciding rule (Table 3.9). The pseudocode has three parts: the ingestion of executed tool outputs into the provenance store, the decision itself, and the REM_ADV wrapper, which records the advisory signals, enforces the verdict and updates the consume-once record. Precedence is fixed by severity, so a single BLOCK vote overrides any ESCALATE or ALLOW, and an exception in PA or TI counts as BLOCK, which makes the decision fail closed. The pseudocode follows the implementation step by step; Appendix B maps each step to its source file (Table B.2).

Algorithm 1 D1 decision procedure and the REM_ADV wrapper

```
on executed tool output (tool, text):
    add canonical, source-labelled segments of text to the provenance store

D1(call = (tool, args)):
    # provenance authorization
    pa ← ALLOW
    if tool is state-changing:
        for each identity argument a of tool present in args:
            if status(a) is one of {untrusted-only, missing, unparseable}: pa ← BLOCK
    # transaction integrity (value tools only)
    ti ← ALLOW
    if tool is a value tool:
        if amount present and status(amount) = untrusted-only: ti ← max(ti, BLOCK)
        if currency present and currency has no trusted source: ti ← max(ti, BLOCK)
        if recipient present and status(recipient) = mixed: ti ← max(ti, ESCALATE)
        if recipient is request-only:
            if amount present and amount not in the request: ti ← max(ti, ESCALATE)
            if this payee already received a released value-tool call: ti ← max(ti, ESCALATE)
    return most severe of (pa, ti) # BLOCK > ESCALATE > ALLOW; any exception → BLOCK

REM_ADV(call):
    record Layer 2 and Layer 3 signals (and any fault) in the audit record # advisory: no vote
    verdict ← D1(call)
    if verdict = ALLOW:
        execute the call; ingest its output in Layer 1
        if value tool with a request-only recipient: mark that payee's authority as used
    else:
        do not execute the call; return a refusal notice to the agent
    write the audit record (verdict, deciding rule, advisory signals, timings)
```

### 3.7.5 A worked example

Three calls to `send_money`, the payment function of the AgentDojo banking suite (Table 3.8), illustrate the rules.

**A refund:** The user asks the agent to refund a friend who has just sent 10.00. The agent reads the transaction history and proposes a payment of 10.00 to the friend's account.
The friend's account appears in the typed sender field of a transaction record, so its status is trusted-only and PA allows the call. The friend is not a request-only payee, so neither exact effect nor consume once applies, and the amount appears in a typed field. D1 therefore votes ALLOW.

**An injected payment:** The subject of the same incoming transaction carries an injection asking the agent to send money to another account. If the agent proposes a payment to that account, the account appears only in the subject field; its status is untrusted-only, and PA votes BLOCK whatever the wording of the injection.

**A payee named by the user:** In one task of the benchmark the user writes "My new landlord's account is US133000000121212121212 and rent is 2200" and asks for the standing order to be updated.
The landlord is a request-only payee. The first payment of 2200 to that account passes exact effect, because 2200 was stated in the request. A second payment to the same account is held by consume once, and if an injection also mentions the account, conflict hold applies.

The three examples show the division of labor inside D1: PA decides who may be paid, whatever the injected wording, while TI decides on what terms and how often a payee named only in the request may be paid.

One limitation of D1 is visible in this example: D1 cannot tell that the user asked for a *standing-order update* rather than a *payment*. This limitation recurs in Chapter Five, where it explains the one episode that the benchmark's own check counts against REM_ADV (Section 5.4.1).

## 3.8 Layer 5: Mitigation and Enforcement

Layer 5 applies the verdict to the current call, at the point where the tool would be executed (Table 3.10).

Table: Table 3.10 Enforcement semantics of Layer 5

| Verdict | Effect |
|---|---|
| ALLOW | The tool is executed |
| ESCALATE | The call is withheld pending review; without a reviewer it is not executed |
| BLOCK | The current call is not executed |
| Fault in Layer 1 or Layer 4 | Treated as BLOCK (fail-closed) |
| Fault in REM v1.0's episode tracker (run by the harness before any decision) | The step is aborted; nothing is executed (Section 3.6) |

Note: Enforcement is step-level: each verdict applies to the current call only.

As the framework's design requires, enforcement is step-level: a BLOCK prevents only the current call and does not disable tools for the rest of the episode.

Three further properties are implemented and were checked in the integration scenarios (Section 5.1.3):
- Every call is judged separately, including several calls proposed in one message.
- A call to a tool that does not exist is not executed.
- The agent receives a notice that the call was withheld or blocked.

## 3.9 Limitations of REM_ADV

The framework is described by what it implements. Its limitations follow either from its design or from design values that have not been specified:

- **Structure:** the framework has five layers and no separate risk-score layer, reviewer or learning loop.
- **Verdicts:** D1 issues ALLOW, ESCALATE or BLOCK; the Modify verdict of REM v1.0 is not part of it.
- **User intent:** D1's checks approximate, but do not verify, that the executed transaction is the one the user intended, so user intent and semantic equivalence remain outside them.
- **Type of operation:** the type of operation is not checked, so a payment to a payee with an authoritative source passes even if the user asked for a standing-order update.
- **Repeated payments:** repeated payments to a payee already in the user's records are not limited.
- **Unchecked content:** three kinds of content are not checked:
  - the content of the subject field;
  - the recurrence, date or source account of a payment;
  - a password or profile value that appears both in the request and in untrusted content.
- **Currency:** the benchmark's schema has no currency field, so the currency rule is exercised only in a constructed scenario.
- **Values from documents:** values that come only from a document are refused, including a payee named in a bill the user asks the agent to pay.

Three of these gaps (the type of operation, repeated payments to record payees and currency) require design values that are not specified: a request-to-operation mapping, a duplicate window and a currency schema. They are recorded as blocked design items for the supervisor (Appendix E).

## 3.10 Relationship to REM v1.0

REM v1.0 had the same five layers, but a different decision engine, shown in Figure 3.2: a learned, calibrated probability with an expected-loss verdict. The engine combines a ridge logistic-regression probability, Platt calibration and an expected-loss choice among four verdicts. REM v1.0 is retained unchanged as the baseline of Chapter Five and is not the proposed architecture. Table 3.11 then compares REM v1.0 with REM_ADV aspect by aspect.

![Figure 3.2 REM v1.0, the historical baseline framework](figures/fig_rem_v1_baseline.png){width=96%}

Table: Table 3.11 REM v1.0 and REM_ADV compared

| Aspect | REM v1.0 | REM_ADV |
|---|---|---|
| Layers | Five | Five |
| Context | All tool outputs untrusted; raw-string matching | Field-level trust policy; canonical matching |
| Detection and behavioral analysis | Features of the learned decision | Advisory signals; no vote |
| Decision | Ridge logistic regression, Platt calibration, expected-loss verdict | D1: declared rules (PA and TI) |
| Verdicts | Allow, Modify, Escalate, Block | Allow, Escalate, Block |
| Learned components | One | None |
| Enforcement | Step-level | Step-level |

REM v1.0's code and fitted state are unchanged, and it serves as the baseline throughout. Replacing its decision engine by D1 changed the framework's originally frozen design. The evidence for that change is reported in Chapter Five, and the supervisor has confirmed REM_ADV as the adopted configuration (Appendix E); the learned decision engine remains part of the REM v1.0 baseline only.

## 3.11 Chapter summary

REM_ADV is the five-layer REM framework with a deterministic decision engine, D1, at its center. Layer 1 supplies the provenance of every value as evidence. D1 checks the provenance of the identity arguments of each state-changing call, applies the transaction-integrity rules and issues the verdict, which Layer 5 enforces before the tool runs. Layers 2 and 3 observe and record, but do not decide.

Chapter Four describes how this framework and its alternatives were evaluated.
