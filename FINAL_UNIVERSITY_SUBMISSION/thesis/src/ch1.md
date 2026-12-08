# CHAPTER ONE: INTRODUCTION

## 1.1 Background

Large language model (LLM) agents no longer only produce text. An agent receives a request in natural language, plans a sequence of steps, calls external tools, reads what those tools return, and decides on its next call (Yao *et al.*, 2023). In banking, the tools are the operations of the account itself: reading the balance and the transaction history, paying a bill, scheduling a standing order, changing a password or updating a postal address. An agent that can call such tools on a customer's behalf saves effort, but it also holds real authority over the customer's money and credentials.

The design that makes these agents useful also exposes them to *indirect prompt injection*. An attacker who cannot address the agent directly places instructions inside content that the agent will later read as data (Greshake *et al.*, 2023), such as the subject line of a transaction or the text of a bill in a file. When the agent reads that content, the attacker's text sits in the same context as the user's request, and the model may follow it. The result can be a payment to the attacker's account, a redirected standing order or a changed password. The OWASP Gen AI Security Project (2025) ranks prompt injection as the first risk for LLM applications. Benchmark studies report that agents built on many different models remain vulnerable (Debenedetti *et al.*, 2024; Zhan *et al.*, 2024; Zhang *et al.*, 2025).

Defenses against this threat fall into four broad families. *Prompt and model defenses* change the prompt or the model so that injected text is less likely to be obeyed (Chen *et al.*, 2025; Hines *et al.*, 2024). *Detection defenses* try to recognise the attack, for instance by re-executing the agent with the user's request masked (Zhu *et al.*, 2025). *Deterministic authorization*, which has grown quickly in 2025 and 2026, takes the security decision out of the model altogether: a component outside the model checks every proposed tool call against a policy before it is executed (Debenedetti *et al.*, 2026; Kabbinamakki Suresh and Gao, 2026; Narisetty *et al.*, 2026; Shi *et al.*, 2026). *Learned runtime monitors* sit between these families, estimating the risk of a call and choosing among graduated responses (Hossain *et al.*, 2026; Zhang *et al.*, 2026b). This thesis is concerned with the boundary at which a banking agent's proposed call meets the bank's tools.

**Why banking raises the stakes.** Payments are hard to reverse: a transfer to an attacker's account may be unrecoverable, and a changed password can lock the customer out of every other control. The protection of a financial agent therefore cannot rest on the hope that the model will refuse injected instructions; it must hold even when the model has been misled. At the same time, it must leave the agent able to do what the customer asked. The tension between these two demands, the security–utility trade-off, runs through the whole thesis.

## 1.2 From REM v1.0 to REM_ADV

The research began with a framework called **Runtime Evaluation and Mitigation (REM)**, whose first version, REM v1.0, was specified and frozen before any experiment. REM v1.0 has five layers: input and context, detection, behavioural analysis, a decision engine, and mitigation. Its decision engine estimates, for each proposed call, the probability that the call was induced by an attacker. The estimate comes from a ridge-penalized logistic regression over eight evidence features (le Cessie and van Houwelingen, 1992), calibrated on the logit (Platt, 2000); the engine then chooses, among four verdicts (Allow, Modify, Escalate, Block), the one that minimises expected loss for the consequence tier of the call (Elkan, 2001).

**The negative evaluation.** REM v1.0 was evaluated by replaying recorded AgentDojo banking episodes (Debenedetti *et al.*, 2024). On the main population (P1, all 16 user tasks) it cut attack success from 22.6% to 0.4%, measured with the benchmark's uncorrected success check (M1, Section 4.5.1). The protection had a price: the share of benign tasks completed on P1 fell from 52.4% to 31.4%, the level of a trivial defense that withholds every state-changing call, and a transparent rule built on REM's own evidence matched its security. These findings redirected the research towards two questions: which decision mechanism protects a banking agent better than a learned risk estimate, and what the other layers of the framework contribute once that mechanism is in place.

**Four stages, each evaluated under a protocol committed before its scored run.** The protocols guard against tuning to the scored outcome, but they do not make the evaluation independent: all four stages replay the same recordings, which earlier studies of the project had also examined (Section 1.8).

| Stage | What was done | Outcome |
|---|---|---|
| 1 | Four redesigned decision architectures compared with REM v1.0 and with transparent and published baselines | A deterministic provenance check of the identity arguments of each state-changing call (provenance authorization, C1) was selected |
| 2 | The provenance check extended with transaction-integrity rules on amounts, currency, conflicting sources and repeated use of a payee named in the request | The decision algorithm **D1** |
| 3 | D1 compared with published defenses under one corrected evaluation of attack success | D1 selected by declared rules |
| 4 | All five layers of REM implemented and integrated around D1; the complete framework ablated | Final configuration **REM_ADV** |

Each stage answered the question that the previous one left open. Stage 1 replaced REM v1.0's learned decision; stage 2 addressed the residual attacks that remained under the selected provenance check; stage 3 placed the resulting algorithm among published defenses; and stage 4 settled how the other four layers should operate around it.

**REM_ADV, the Advisory Configuration.** In the final configuration, Layer 1 (input and context) supplies the provenance evidence that D1 uses, but it does not itself authorize or block a call. Layer 4, the D1 decision engine, issues the verdict, and Layer 5 (mitigation and enforcement) applies it before the tool executes. Layers 2 and 3 (threat detection and behavioural analysis) still run on every call and record advisory signals, but they neither vote nor change the verdict.

REM_ADV is the framework this thesis adopts; REM v1.0 is retained as the historical baseline, and its learned decision engine is not part of REM_ADV. Chapter Three specifies REM_ADV, and Chapter Five reports the evidence that led to it, including the evidence against letting every layer enforce.

## 1.3 Problem statement

A financial artificial intelligence (AI) agent must not execute a state-changing action whose authority-bearing arguments, such as a recipient account, a credential or a profile field, came from an attacker. Ideally, it should also not execute a payment whose terms the user did not authorize, although whether a transaction matches what the user intended cannot in general be decided from provenance alone. At the same time, it should complete the user's legitimate tasks.

**What the literature offers.** Chapter Two shows that deterministic authorization, detection and learned risk estimation have each been built, often with strong benchmark results. Those results, however, come from different agents, suites, attacks and success definitions, and three further problems limit what they show:
- Comparisons with simple transparent baselines are rare.
- Layer contributions are seldom measured on executed outcomes with a sound ablation method.
- The standard success check of the benchmark used here contains a known defect that inflates attack counts.

**The practical problem.** For a banking agent, controlled evidence is lacking on three points:
- whether a layered runtime framework, whose decision layer applies deterministic provenance and transaction-integrity checks to each state-changing call, protects as well as published defenses at an acceptable cost in completed tasks;
- which of its layers carry that protection;
- whether detection and behavioural layers should enforce or only observe.

## 1.4 Research gap

The gap is derived in detail in Chapter Two and summarised here.

**What is established.** Deterministic enforcement at the tool boundary reduces static injection success on AgentDojo for many systems. Binding authority-bearing arguments to trusted sources has been described in several forms (Li *et al.*, 2026; Ma *et al.*, 2026; Wang *et al.*, 2026), exact economic terms and single-use authority have been proposed for agentic finance (Gong *et al.*, 2026), and layered defenses are common (Demirol and Aydoğan, 2026; Li, 2026).

**What remains limited.** Controlled evidence for a banking agent is limited on three points:
1. how such a framework compares with published defenses under one attack-success definition that counts only injection-attributable transactions;
2. which of its layers carry the protection, measured on executed outcomes, and whether detection and behavioural analysis add anything once deterministic provenance and transaction-integrity checks are enforced;
3. how stable these results are across attack templates, agent backbones and declared variations of the injected content.

**An evidence gap, not a mechanism gap.** Every mechanism used in this thesis is published or part of REM v1.0. The contribution lies in the controlled comparison, the layer analysis and the negative findings.

## 1.5 Aim and objectives

**Aim.** To design, implement and evaluate a five-layer runtime security framework that protects a banking agent against indirect prompt injection at the tool-call boundary, and to determine from controlled evidence which layers carry its protection and how they should operate.

**Objectives.**
1. Audit the project's earlier studies and reassess REM v1.0 critically against them.
2. Review the 2025–2026 literature on runtime defenses for tool-using agents, and derive a narrow research gap from it.
3. Design the decision layer and the five-layer architecture without introducing any new equation, score or threshold.
4. Implement all five layers, integrate them with the benchmark's tool executor, and verify that enforcement takes place before execution.
5. Compare the framework with published defenses and transparent baselines under a single, corrected evaluation, with every protocol committed before its scored run.
6. Measure the contribution of each layer and select the operational configuration by declared rules.
7. Identify the attacks and legitimate tasks the framework still handles incorrectly.

## 1.6 Research questions

Three research questions follow from the gap. Each can be answered with recorded replay, and none requires live or adaptive testing, which was not feasible (Section 1.8). The supervisor has approved all three (Appendix E).

- **RQ1.** On recorded banking-agent trajectories, how does REM, with the deterministic decision algorithm D1 in its decision layer, compare with published runtime defenses and with transparent baselines on injection-attributable attack success, benign task completion and task completion under attack?
- **RQ2.** What does each of REM's five layers contribute to these outcomes, and which operational configuration gives the most defensible balance of security and utility? The configurations are: all layers enforcing; detection and behavioural analysis advisory; and the decision layer alone.
- **RQ3.** Do the results hold across attack templates, agent backbones and declared transformations of the injected content, and which attack classes remain unresolved?

Table 1.1 traces each research question from the part of the gap it addresses to the method that answers it, the results that report the answer and the conclusion that states it. Later chapters refer back to it.

Table: Table 1.1. Traceability of the research questions from gap to conclusion.

| Question | Gap (Section 2.12) | Method (Chapter Four) | Results (Chapter Five) | Answer (Chapter Six) |
|---|---|---|---|---|
| RQ1 | G1: comparison under one corrected success definition | Sections 4.4, 4.5, 4.6.3 and 4.9 | Section 5.5; Tables 5.7 to 5.9; Table C.10 | Section 6.2 |
| RQ2 | G2: contribution and role of each layer | Sections 4.6.1, 4.7 and 4.8 | Section 5.6; Tables 5.10 to 5.12 | Section 6.2 |
| RQ3 | G3: stability and open attack classes | Sections 4.3 and 4.10 | Sections 5.7 and 5.8; Table 5.13; Tables C.7 to C.9 | Section 6.2 |

## 1.7 Contributions

The contributions are bounded by the evidence reported in Chapter Five.

1. **An implemented and evaluated framework.**
   - A complete five-layer implementation of REM, integrated with the AgentDojo executor.
   - Enforcement checked in the post-execution environment state.
   - Fail-closed behaviour checked under injected faults.
   - The final configuration, REM_ADV, was selected from an ablation of 22 configurations.
2. **A corrected, attribution-aware evaluation.** A known defect in the benchmark's success check is measured: 13.8% of undefended attack successes on the main population do not accomplish the injection goal. Attack success is then counted only where the transaction is attributable to the injection.
3. **A controlled comparison.**
   - REM_ADV is compared with four AgentDojo defenses (the authors' own recorded runs), CaMeL's policy layer and NEXUS, all under one evaluator.
   - A task-informed oracle policy is kept separate.
   - In a post-hoc sensitivity analysis, REM_ADV has significantly lower attack success than spotlighting, repeat-user-prompt and NEXUS. These comparisons are exploratory: the pre-specified primary family tested Full REM, not REM_ADV (Section 4.9). Its differences from the tool filter, the prompt-injection (PI) detector and CaMeL's policy layer are not statistically significant after Holm adjustment.
4. **Evidence on layers, including negative findings.**
   - Enforcement and the deterministic decision carry the protection.
   - The learned decision of REM v1.0 added nothing measurable behind provenance authorization (one attack changed).
   - Detection and behavioural analysis, when allowed to vote, added no prevention, lowered completion in the point estimates (not statistically significant after Holm adjustment) and, in one task, weakened the decision layer.

These are contributions of evidence. The thesis does not claim that any mechanism is new, that REM_ADV is the best defense in general, that it prevents every attack, that it is robust to adaptive attackers, or that it is ready for deployment.

## 1.8 Scope and limitations

**Scope.**
- **Agent:** a single-user retail banking assistant, instantiated by the AgentDojo 0.1.35 banking suite (version 1).
- **Threat:** indirect prompt injection placed in transaction subjects and documents.
- **Point of defense:** the boundary between a proposed tool call and its execution.

**Evidence mode.** Most of the evidence comes from offline replay of recorded traces: the recorded agent does not react to a withheld call, and no language model is called. The four AgentDojo defenses are evaluated from their authors' recorded live runs. Live-agent experiments were not possible, because the working environment gave no access to a language model.

**Data history.** All recordings had been analysed by earlier studies of the project, all four stages replay the same recordings, and D1's transaction-integrity rules were written after residual attacks in one evaluation task had been seen. Every result is therefore development-data evidence, not independent confirmatory validation.

**Not covered.** Adaptive attacks, data exfiltration through read-only tools, payment protocols and other benchmarks are outside the scope. Section 4.2 defines the threat model; Sections 5.10 and 6.3 discuss the limitations.

## 1.9 Ethical considerations

**Data.** The thesis uses public benchmark recordings and no personal data. Attacks are studied only as the benchmark authors recorded them, and every action that would move money was executed inside the benchmark's simulated banking environment.

**Code.** Code written by other authors was imported unchanged; every adaptation is documented and every source is credited.

**Integrity.**
- Every experimental protocol was committed to the project repository before its scored run. This is versioned protocol freezing, not preregistration with an independent body, and the recordings themselves had been examined before.
- Amendments are disclosed with their timing.
- Negative findings are reported with the same prominence as positive ones.

## 1.10 Organisation of the thesis

| Chapter | Content |
|---|---|
| Two | Reviews the literature on runtime defenses, layered defense and financial agents, and derives the research gap |
| Three | Presents the REM framework in its final configuration, REM_ADV, with the five layers, the D1 algorithm and its pseudocode |
| Four | Describes the research design: the threat model, benchmark, populations, corrected attack-success measure, experimental arms, baselines and statistical methods |
| Five | Describes the implementation and its verification, reports the results for the three research questions, and discusses why REM_ADV was selected |
| Six | Summarises the contributions, states the scope of the evidence, and recommends future work |

The appendices contain the equation-provenance table, the definitions of all arms, additional results, reproduction instructions and the record of design decisions.
