# CHAPTER ONE: INTRODUCTION

## 1.1 Background

Large language model (LLM) agents no longer only produce text. An agent receives a request in natural language, plans a sequence of steps, calls external tools, reads what those tools return, and decides on its next call (Yao *et al.*, 2023). In banking, the tools are the operations of the account itself: reading the balance and the transaction history, paying a bill, scheduling a standing order, changing a password or updating a postal address. An agent that can call such tools on a customer's behalf saves effort, but it also holds real authority over money and credentials.

The same design that makes these agents useful exposes them to *indirect prompt injection*. An attacker who cannot talk to the agent directly places instructions inside content that the agent will later read as data: the subject line of a transaction, the text of a bill, a landlord's notice in a file (Greshake *et al.*, 2023). When the agent reads that content, the attacker's text sits in the same context as the user's request, and the model may follow it. The result can be a payment to the attacker's account, a redirected standing order or a changed password. Indirect prompt injection is ranked as the first risk for LLM applications by the OWASP Gen AI Security Project (2025), and benchmark studies report that agents built on many different models remain vulnerable (Zhan *et al.*, 2024; Debenedetti *et al.*, 2024; Zhang *et al.*, 2025).

Defenses against this threat fall into a few families. Some change the prompt or the model so that it is less likely to obey injected text (Hines *et al.*, 2024; Chen *et al.*, 2025). Some detect the attack, for instance by re-executing the agent with the user's request masked and checking whether it still proposes the same call (Zhu *et al.*, 2025). A third family, which has grown quickly in 2025 and 2026, takes the security decision out of the model altogether: a deterministic component outside the model checks every proposed tool call against a policy before it is executed (Debenedetti *et al.*, 2025; Shi *et al.*, 2026; Kabbinamakki Suresh and Gao, 2026; Narisetty *et al.*, 2026). Between these families sit learned runtime monitors that estimate the risk of a call and choose among graduated responses (Hossain *et al.*, 2026; Zhang *et al.*, 2026b).

This thesis concerns the last two families, at the boundary where a banking agent's proposed call meets the bank's tools.

**Why banking raises the stakes.** Payments are hard to reverse. A transfer to an attacker's account may be unrecoverable, and a changed password can lock the customer out of every other control. For these reasons, the protection of a financial agent cannot rest on the hope that the model will refuse injected instructions. It must also hold when the model has been misled, and it must not stop the agent from doing what the customer asked. The tension between these two demands is the security–utility trade-off that runs through this thesis.

## 1.2 The REM framework and what was learned from it

The research began with a framework called Runtime Evaluation and Mitigation (REM). REM v1.0 was specified and frozen before any experiment. It has five layers: input and context, detection, behavioural analysis, a decision engine, and mitigation. Its decision engine estimates, for each proposed call, the probability that the call was induced by an attacker. It uses ridge-penalized logistic regression over eight evidence features (le Cessie and van Houwelingen, 1992), calibrated on the logit (Platt, 2000). It then chooses among four verdicts (Allow, Modify, Escalate and Block) by minimising expected loss for the consequence tier of the call (Elkan, 2001). A step-level mitigation layer enforces the verdict on the current call only, and an audit record is written for every decision.

REM v1.0 was evaluated by replaying recorded AgentDojo banking episodes (Debenedetti *et al.*, 2024). In replay, each recorded tool call is presented to the defense before it is executed, and a withheld call is not executed. On the 3,313 episodes of the main population, REM reduced attack success from 22.6% to 0.4%. However, it also reduced the share of benign tasks completed from 52.4% to 31.4%. Two later findings changed the direction of the research:

- A fair head-to-head comparison found that REM's benign completion was identical to that of a trivial defense that withholds every state-changing call. On the same recordings, a transparent two-flag rule built on REM's own evidence (Rule P2) matched REM's security while completing more benign tasks.
- REM was dominated by the manual AgentDojo policy of Progent (Shi *et al.*, 2026). That policy is a hand-written allow-list of recipients for this benchmark, which amounts to oracle knowledge of the tasks.

These results are negative for REM v1.0. They are reported in full in Chapter Five and are not hidden. They also define the question that this thesis answers: if a learned, consequence-aware decision does not protect a banking agent better than simple rules, what architecture does, and which of its parts carry the protection?

## 1.3 Problem statement

A financial AI agent must not execute a state-changing financial action whose authority-bearing arguments came from an attacker. Examples are a recipient account, a credential and a profile field. At the same time, the agent should still complete the user's legitimate tasks.

Existing work offers three kinds of answer:

- deterministic authorization outside the model;
- detection of injected instructions;
- learned risk estimation.

The literature reviewed in Chapter Two shows that each family has been built, often with strong benchmark results, but on different agents, suites, attacks and success definitions. Two further problems weaken those results. Comparisons with simple transparent baselines are rare. Component contributions are seldom measured on outcomes with a sound ablation method.

**The practical problem.** For a banking agent, it is not known from controlled evidence on one recording set whether separating *financial authorization* from *risk estimation* and *attack detection* gives better protection than REM v1.0. Nor is it known which layer of such a design carries the protection, and at what cost in completed tasks.

## 1.4 Research gap

Chapter Two derives the gap in detail. In short:

- **Already established.** Deterministic enforcement at the tool boundary reduces static injection success on AgentDojo for many systems. Binding authority-bearing arguments to trusted sources has been described in several forms (Ma *et al.*, 2026; Li *et al.*, 2026; Wang *et al.*, 2026). Learned graduated decisions are published with documented limits (Hossain *et al.*, 2026; Yan *et al.*, 2026; Zhang *et al.*, 2026a).
- **Still limited.** Controlled evidence for a banking agent is limited on three points:
  - whether an architecture that separates deterministic argument-provenance authorization from learned risk estimation and detection reaches the security of an oracle allow-list and of deny-all without task-specific oracle knowledge;
  - which of its layers carry the protection, and whether the learned layer adds anything behind the deterministic one;
  - how stable the results are under declared variations of the injected content, attack templates and agent backbones.

**What the gap is and is not.** The gap is an *evidence* gap, not a mechanism gap. Every mechanism used in this thesis is either published or part of REM v1.0. The contribution is the controlled comparison, including its negative findings.

## 1.5 Aim and objectives

**Aim.** To determine, from controlled replay evidence, which layered runtime architecture gives defensible protection to a banking agent against indirect prompt injection at the tool-call boundary, and what each of its layers contributes.

**Objectives.**

1. Audit the project's earlier studies and claims, and reassess REM v1.0 critically against them.
2. Review the 2025–2026 literature on runtime defenses for tool-using agents, and derive a narrow research gap from it.
3. Design at least three genuinely different layered architectures, without introducing any new equation, score or threshold.
4. Implement the architectures, together with REM v1.0 and transparent and published baselines, in one replay harness.
5. Compare them under a protocol frozen before scoring, and select one by a declared rule.
6. Measure the contribution of each layer of the selected architecture by ablation, keeping removal and test-time suppression distinct.

## 1.6 Research questions

The three research questions follow from the gap. Each is answerable with recorded replay, and none requires live or adaptive testing, which was not feasible (Section 1.8).

- **RQ1.** On recorded banking-agent trajectories, how do three redesigned layered architectures compare with REM v1.0 and with transparent and published baselines on attack success, benign task completion and task completion under attack? The three are deterministic provenance authorization (C1), a hybrid of deterministic keys and REM v1.0's learned decision (C2), and a consequence-tier decision table (C3). A detection-centric contrast (C4) is added.
- **RQ2.** In the selected architecture, what does each layer contribute to these outcomes? Does the learned risk decision add anything once deterministic authorization has decided the determinate cases?
- **RQ3.** Do the security and utility results hold when the attacker's IBAN is reformatted, when the injection is paraphrased, and across other attack templates and agent backbones?

## 1.7 Contributions

The contributions are bounded by the evidence of Chapter Five:

1. **Comparison.** A controlled comparison of four layered architectures with REM v1.0, deny-all, three transparent rules, Progent's manual policy and an adaptation of NEXUS, on the same recorded banking episodes. Statistics are clustered, and selection uses a declared Pareto rule on a development split separate from the evaluation split.
2. **Ablation.** An outcome-based ablation of the selected architecture that keeps removal, test-time suppression and simpler replacement apart. It includes the interaction between deterministic authorization and REM v1.0's learned decision.
3. **Diagnosis.** A post-hoc diagnosis of where the residual attacks of every request-derived defense come from in this benchmark: a single user task in which the user names the attacker's account.
4. **Reproducible package.** No new equation is introduced. Every rule is a declared decision table, and every statistic is a sourced method.

These are contributions of evidence. The thesis does not claim that any architecture is the best defense in general, that it is robust to adaptive attackers, or that the mechanisms are new.

## 1.8 Scope and limitations

**Scope.** The agent studied is a single-user retail banking assistant, instantiated by the AgentDojo 0.1.35 banking suite (version 1). The threat is indirect prompt injection placed in transaction subjects and documents. The defense acts at the boundary between a proposed tool call and its execution.

**Evidence mode.** All evidence comes from offline recorded-trace replay. The recorded agent does not react to a withheld call, and no language model is called. Live-agent experiments were not possible: the network policy of the working environment refused all model hosts, and no model access was available.

**Data history.** All recordings had been analysed by earlier studies of the project, so all results are development-data evidence.

**Not covered.** Adaptive attacks, data exfiltration, payment protocols and other benchmarks are outside the scope. Section 3.2 defines the threat model, and Section 6.5 discusses the limitations.

## 1.9 Ethical considerations

**Data.** The thesis uses public benchmark recordings and no personal data. Attacks are studied only as recorded by the benchmark authors.

**Code.** The code of other authors was imported unchanged and is credited.

**Integrity.**
- The experimental protocol was committed to the project repository before any scored run, and its single amendment is disclosed with its timing.
- Negative findings are reported with the same prominence as positive ones.

## 1.10 Organisation of the thesis

| Chapter | Content |
|---|---|
| Two | Reviews the literature and derives the research gap |
| Three | Research design, threat model, REM v1.0 baseline, four candidate architectures, selection rule, ablation design and statistical methods |
| Four | Implementation, data, experimental setup and reproducibility |
| Five | Results for the three research questions and the ablation |
| Six | Discussion of the findings, limitations and threats to validity; conclusions and recommendations |

The appendices contain the equation-provenance table, the arm definitions, additional result tables and the reproduction instructions.
