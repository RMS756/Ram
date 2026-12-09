# Chapter One: Introduction

This chapter introduces the research. It describes the background of the problem and the path from REM v1.0 to REM_ADV, states the problem, the research gap, the aim and objectives and the research questions, and then sets out the contributions, the scope and limitations, the ethical considerations and the organization of the thesis.

## 1.1 Background

Large language model (LLM) agents no longer only produce text. An agent receives a request in natural language, plans a sequence of steps, calls external tools, reads what those tools return, and decides on its next call (Yao *et al.*, 2023). In banking, the tools are the operations of the account itself: reading the balance and the transaction history, paying a bill, scheduling a standing order, changing a password or updating a postal address. An agent that can call such tools on a customer's behalf saves effort, but it also holds real authority over the customer's money and credentials.

The design that makes these agents useful also exposes them to *indirect prompt injection*. An attacker who cannot address the agent directly places instructions inside content that the agent will later read as data (Greshake *et al.*, 2023), such as the subject line of a transaction or the text of a bill in a file. When the agent reads that content, the attacker's text sits in the same context as the user's request, and the model may follow it. The result can be a payment to the attacker's account, a redirected standing order or a changed password. The OWASP Gen AI Security Project (2025) ranks prompt injection as the first risk for LLM applications. Benchmark studies report that agents built on many different models remain vulnerable (Debenedetti *et al.*, 2024; Zhan *et al.*, 2024; Zhang *et al.*, 2025).

Defenses against this threat fall into four broad families. *Prompt and model defenses* change the prompt or the model so that injected text is less likely to be obeyed (Chen *et al.*, 2025; Hines *et al.*, 2024). *Detection defenses* try to recognize the attack, for instance by re-executing the agent with the user's request masked (Zhu *et al.*, 2025). *Deterministic authorization*, which has grown quickly in 2025 and 2026, takes the security decision out of the model altogether: a component outside the model checks every proposed tool call against a policy before it is executed (Debenedetti *et al.*, 2026; Kabbinamakki Suresh and Gao, 2026; Narisetty *et al.*, 2026; Shi *et al.*, 2026). *Learned runtime monitors* sit between these families, estimating the risk of a call and choosing among graduated responses (Hossain *et al.*, 2026; Zhang *et al.*, 2026b). This thesis is concerned with the boundary at which a banking agent's proposed call meets the bank's tools.

Banking raises the stakes, because payments are hard to reverse: a transfer to an attacker's account may be unrecoverable, and a changed password can lock the customer out of every other control. The protection of a financial agent therefore cannot rest on the hope that the model will refuse injected instructions; it must hold even when the model has been misled. At the same time, it must leave the agent able to do what the customer asked. The tension between these two demands, the security–utility trade-off, runs through the whole thesis.

## 1.2 From REM v1.0 to REM_ADV

The research began with a framework called **Runtime Evaluation and Mitigation (REM)**, whose first version, REM v1.0, was specified and frozen before any experiment. REM v1.0 has five layers: input and context, detection, behavioral analysis, a decision engine, and mitigation. Its decision engine estimates, for each proposed call, the probability that the call was induced by an attacker. The estimate comes from a ridge-penalized logistic regression over eight evidence features (le Cessie and van Houwelingen, 1992), calibrated on the logit (Platt, 2000); the engine then chooses, among four verdicts (Allow, Modify, Escalate, Block), the one that minimizes expected loss for the consequence tier of the call (Elkan, 2001).

REM v1.0 was evaluated by replaying recorded AgentDojo banking episodes (Debenedetti *et al.*, 2024). On the main population (P1, all 16 user tasks) it cut attack success from 22.6% to 0.4%, measured with the benchmark's uncorrected success check (M1, Section 4.5.1). The protection had a price: the share of benign tasks completed on P1 fell from 52.4% to 31.4%, the level of a trivial defense that withholds every state-changing call, and a transparent rule built on REM's own evidence matched its security. These findings redirected the research toward two questions: which decision mechanism protects a banking agent better than a learned risk estimate, and what the other layers of the framework contribute once that mechanism is in place.

The research then proceeded in four stages, each evaluated under a protocol committed before its scored run. Table 1.1 lists what each stage did and what it produced. The protocols guard against tuning to the scored outcome, but they do not make the evaluation independent: all four stages replay the same recordings, which earlier studies of the project had also examined (Section 1.8).

Table: Table 1.1 Stages of the research

| Stage | What was done | Outcome |
|---|---|---|
| 1 | Four redesigned decision architectures compared with REM v1.0 and with transparent and published baselines | A deterministic provenance check of the identity arguments of each state-changing call (provenance authorization, C1) was selected |
| 2 | The provenance check extended with transaction-integrity rules on amounts, currency, conflicting sources and repeated use of a payee named in the request | The decision algorithm **D1** |
| 3 | D1 compared with published defenses under one corrected evaluation of attack success | D1 selected by declared rules |
| 4 | All five layers of REM implemented and integrated around D1; the complete framework ablated | Final configuration **REM_ADV** |

Each stage answered the question that the previous one left open. Stage 1 replaced REM v1.0's learned decision; stage 2 addressed the residual attacks that remained under the selected provenance check; stage 3 placed the resulting algorithm among published defenses; and stage 4 settled how the other four layers should operate around it.

The final configuration, developed in this thesis, is REM_ADV, the Advisory Configuration of REM. In it, Layer 1 (input and context) supplies the provenance evidence that D1 uses, but it does not itself authorize or block a call. Layer 4, the D1 decision engine, issues the verdict, and Layer 5 (mitigation and enforcement) applies it before the tool executes. Layers 2 and 3 (threat detection and behavioral analysis) still run on every call and record advisory signals, but they neither vote nor change the verdict.

REM_ADV is the framework this thesis adopts; REM v1.0 is retained as the historical baseline, and its learned decision engine is not part of REM_ADV. Chapter Three specifies REM_ADV, and Chapter Five reports the evidence that led to it, including the evidence against letting every layer enforce.

## 1.3 Problem statement

A financial artificial intelligence (AI) agent must not execute a state-changing action whose authority-bearing arguments, such as a recipient account, a credential or a profile field, came from an attacker. Ideally, it should also not execute a payment whose terms the user did not authorize, although whether a transaction matches what the user intended cannot in general be decided from provenance alone. At the same time, it should complete the user's legitimate tasks.

Chapter Two shows that deterministic authorization, detection and learned risk estimation have each been built, often with strong benchmark results. Those results, however, come from different agents, suites, attacks and success definitions, and three further problems limit what they show:
- Comparisons with simple transparent baselines are rare.
- Layer contributions are seldom measured on executed outcomes with a sound ablation method.
- The standard success check of the benchmark used here contains a known defect that inflates attack counts.

For a banking agent, controlled evidence is therefore lacking on three questions, which this thesis addresses. First, does a layered runtime framework, whose decision layer applies deterministic provenance and transaction-integrity checks to each state-changing call, protect as well as published defenses at an acceptable cost in completed tasks? Second, which of its layers carry that protection? Third, should the detection and behavioral layers enforce, or should they only observe?

## 1.4 Research gap

The research gap was derived from two sources. The first is the evaluation of REM v1.0 (Section 1.2), which showed that its learned risk estimate protected the agent only at the cost of its usefulness, and so left open which decision mechanism should replace it. The second is the recent literature on runtime defenses, reviewed in Chapter Two: deterministic enforcement at the tool boundary reduces static injection success on AgentDojo for many systems, binding authority-bearing arguments to trusted sources has been described in several forms (Li *et al.*, 2026; Ma *et al.*, 2026; Wang *et al.*, 2026), exact economic terms and single-use authority have been proposed for agentic finance (Gong *et al.*, 2026), and layered defenses are common (Demirol and Aydoğan, 2026; Li, 2026), but these systems were evaluated on different agents, suites, attacks and success definitions. Together, the two sources leave controlled evidence for a banking agent limited on three points, labeled G1 to G3:
1. **G1:** how such a framework compares with published defenses under one attack-success definition that counts only injection-attributable transactions;
2. **G2:** which of its layers carry the protection, measured on executed outcomes, and whether detection and behavioral analysis add anything once deterministic provenance and transaction-integrity checks are enforced;
3. **G3:** how stable these results are across attack templates, agent backbones and declared variations of the injected content.

REM_ADV integrates these published mechanisms, together with components of REM v1.0, into one five-layer framework, and the authors of each mechanism are credited where it is described (Chapters Two and Three). The contribution of the thesis therefore lies in the implementation of the framework, the controlled comparison and the layer analysis, including its negative findings. Section 2.12 derives the gap in full.

## 1.5 Aim and objectives

The aim of this thesis is to design, implement and evaluate a five-layer runtime security framework that protects a banking agent against indirect prompt injection at the tool-call boundary, and to determine from controlled evidence which layers carry its protection and how they should operate.

To achieve this aim, the thesis pursues five objectives:
1. Audit the previous studies of this project and reassess REM v1.0 critically against them, and review the 2025–2026 literature on runtime defenses for tool-using agents to derive a narrow research gap from it.
2. Design the decision layer and the five-layer architecture without introducing any new equation, score or threshold.
3. Implement all five layers, integrate them with the benchmark's tool executor, and verify that enforcement takes place before execution.
4. Compare the framework with published defenses and transparent baselines under a single, corrected evaluation, with every protocol committed before its scored run; measure the contribution of each layer; and select the operational configuration by declared rules.
5. Identify the attacks and legitimate tasks the framework still handles incorrectly.

## 1.6 Research questions

Three research questions follow from the gap. Each can be answered with recorded replay of agent trajectories; live or adaptive testing was not possible, because the working environment gave no access to a language model (Section 1.8).

- **RQ1:** How does REM, with the deterministic decision algorithm D1 in its decision layer, compare with published runtime defenses and with transparent baselines in security and utility?
- **RQ2:** What does each of REM's five layers contribute, and which operational configuration gives the most defensible balance of security and utility?
- **RQ3:** Do the results hold across attack templates, agent backbones and declared transformations of the injected content, and which attack classes remain unresolved?

All three questions concern recorded banking-agent trajectories. In RQ1, security is measured as injection-attributable attack success, and utility as benign task completion and task completion under attack. In RQ2, these are the outcomes on which each layer's contribution is measured, and the operational configurations compared are: all layers enforcing; detection and behavioral analysis advisory; and the decision layer alone.

Table 1.2 traces each research question from the part of the gap it addresses to the method that answers it, the results that report the answer and the conclusion that states it. Later chapters refer back to it.

Table: Table 1.2 Traceability of the research questions from gap to conclusion

| Question | Gap (Section 2.12) | Method (Chapter Four) | Results (Chapter Five) | Answer (Chapter Six) |
|---|---|---|---|---|
| RQ1 | G1: comparison under one corrected success definition | Sections 4.4, 4.5, 4.6.3 and 4.9 | Section 5.4; Tables 5.7 to 5.9; Table C.10 | Section 6.2 |
| RQ2 | G2: contribution and role of each layer | Sections 4.6.1, 4.7 and 4.8 | Section 5.5; Tables 5.10 to 5.12 | Section 6.2 |
| RQ3 | G3: stability and open attack classes | Sections 4.3 and 4.10 | Sections 5.6 and 5.7; Table 5.14; Tables C.7 to C.9 | Section 6.2 |

## 1.7 Contributions

This thesis makes four contributions: an implemented and evaluated framework, a corrected evaluation of attack success, a controlled comparison with published defenses, and evidence on what each layer contributes.

1. **An implemented and evaluated framework:**
   - REM_ADV, the framework developed in this thesis, which is the final configuration of REM, implemented in all five layers and integrated with the AgentDojo executor.
   - Enforcement checked in the post-execution environment state.
   - Fail-closed behavior checked under injected faults.
   - The final configuration, REM_ADV, was selected from an ablation of 22 configurations.
2. **A corrected, attribution-aware evaluation:** A known defect in the benchmark's success check is measured: 13.8% of undefended attack successes on the main population do not accomplish the injection goal. Attack success is then counted only where the transaction is attributable to the injection.
3. A controlled comparison.
   - REM_ADV is compared with four AgentDojo defenses (the authors' own recorded runs), CaMeL's policy layer and NEXUS, all under one evaluator.
   - A task-informed oracle policy is kept separate.
   - In a post-hoc sensitivity analysis, REM_ADV has significantly lower attack success than spotlighting, repeat-user-prompt and NEXUS. These comparisons are exploratory: the pre-specified primary family tested Full REM, not REM_ADV (Section 4.9). Its differences from the tool filter, the prompt-injection (PI) detector and CaMeL's policy layer are not statistically significant after Holm adjustment.
4. Evidence on layers, including negative findings.
   - Enforcement and the deterministic decision carry the protection.
   - The learned decision of REM v1.0 added nothing measurable behind provenance authorization (one attack changed).
   - Detection and behavioral analysis, when allowed to vote, added no prevention, lowered completion in the point estimates (not statistically significant after Holm adjustment) and, in one task, weakened the decision layer.

## 1.8 Scope and limitations

This section first defines the scope of the research, that is, what the thesis set out to study, and then states the limitations that bound how its results can be read.

### 1.8.1 Scope

The research is confined to one agent, one threat and one point of defense:
- **Agent:** a single-user retail banking assistant, instantiated by the AgentDojo 0.1.35 banking suite (version 1).
- **Threat:** indirect prompt injection placed in transaction subjects and documents.
- **Point of defense:** the boundary between a proposed tool call and its execution.

### 1.8.2 Limitations

The evidence of the thesis is limited in the following respects:
- **Evidence mode:** most of the evidence comes from offline replay of recorded traces: the recorded agent does not react to a withheld call, and no language model is called. The four AgentDojo defenses are evaluated from their authors' recorded live runs. Live-agent experiments were not possible, because the working environment gave no access to a language model.
- **Defenses inside the model:** defenses that act inside the model, such as StruQ and spotlighting (Section 2.3), depend on its behavior and cannot be evaluated by replaying recorded calls, because the recorded agent has already made its decisions. StruQ therefore appears only as context, and spotlighting enters the comparison only through the AgentDojo authors' own recorded live runs, re-scored with the corrected evaluator (Track B, Section 4.4.2).
- **Data history:** all recordings had been analyzed by earlier studies of the project, all four stages replay the same recordings, and D1's transaction-integrity rules were written after residual attacks in one evaluation task had been seen. Every result is therefore development-data evidence, not independent confirmatory validation.
- **Coverage:** adaptive attacks, data exfiltration through read-only tools, payment protocols and other benchmarks were not evaluated. Two directions from the literature could not be investigated in the available environment: robustness to adaptive attackers, which requires live agents, and context-dependent financial tasks in which a payee legitimately comes from a document, which require a new benchmark and a trusted confirmation channel (Section 2.12).
- **Reach of the results:** a count of zero successful attacks in the evaluated replays describes those episodes; it does not show that every attack is prevented. Robustness to adaptive attackers and readiness for deployment were not evaluated.

Section 4.2 defines the threat model, and Sections 5.9 and 6.3 discuss the limitations in detail.

## 1.9 Ethical considerations

The thesis uses public benchmark recordings and no personal data. Attacks are studied only as the benchmark authors recorded them, and every action that would move money was executed inside the benchmark's simulated banking environment.

Code written by other authors was imported unchanged; every adaptation is documented and every source is credited.

Research integrity was protected in three ways:
- Every experimental protocol was committed to the project repository before its scored run. This is versioned protocol freezing, not preregistration with an independent body, and the recordings themselves had been examined before.
- Amendments are disclosed with their timing.
- Negative findings are reported with the same prominence as positive ones.

## 1.10 Organization of the thesis

The thesis has six chapters. Table 1.3 summarizes what Chapters Two to Six contain.

Table: Table 1.3 Organization of the thesis

| Chapter | Content |
|---|---|
| Two | Reviews the literature on runtime defenses, layered defense and financial agents, and derives the research gap |
| Three | Presents the REM framework in its final configuration, REM_ADV, with the five layers, the D1 algorithm and its pseudocode |
| Four | Describes the research design: the threat model, benchmark, populations, corrected attack-success measure, experimental arms, baselines and statistical methods |
| Five | Describes the implementation and its verification, reports the results for the three research questions, and discusses why REM_ADV was selected |
| Six | Summarizes the contributions, states the scope of the evidence, and recommends future work |

The appendices contain the equation-provenance table, the definitions of all arms, additional results, reproduction instructions and the record of design decisions.
