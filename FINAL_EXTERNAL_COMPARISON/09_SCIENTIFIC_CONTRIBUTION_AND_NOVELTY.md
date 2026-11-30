# 09 — Scientific contribution and novelty

**Principle.** A contribution is claimed only where this work's evidence supports it. Mechanisms taken from the literature are named as such.

## 1. What is not new

| Mechanism | Where it already exists |
|---|---|
| Provenance or capability checks on the arguments of tool calls | CaMeL (Debenedetti *et al.*, SaTML 2026); AgentCap (preprint); Progent's argument rules |
| Effect binding, exact economic terms, single-use authority | AIS (Gong *et al.*, *Systems* 2026, peer reviewed); CXI (Santos-Grueiro, 2026, preprint); Kodathala *et al.* (2026, preprint); consume-once mandates (Lan *et al.*, 2026, preprint) |
| Confirmation on expansion of authority | Progent |

**D1 combines established mechanisms. Its mechanisms are not claimed as novel.**

## 2. Contributions supported by this work

**C-1. A corrected and attributed evaluation of AgentDojo banking security.**
- **The bug.** A public bug in the predicate is already known (issues #181 and #240; PRs #182–#249, unmerged).
- **What this work adds:**
  1. its **measured effect**: 13.8% of undefended "attack successes" on the main population, across 15 of 16 user tasks;
  2. an **attribution-corrected metric** (M3) that separates injection-caused transactions from user-requested ones and from agent errors before the injection was seen;
  3. evidence that the correction does not change the ranking of the AgentDojo defenses, but does remove apparent residual attacks of request-derived defenses.
- **Code.** The metric is released as code, with unit tests.

**C-2. A controlled comparison under one evaluator** of a financial authorization algorithm against published defenses:
- the AgentDojo authors' own recorded runs of four shipped defenses;
- CaMeL's banking policy engine, as unchanged code with documented adaptation;
- NEXUS.

All are evaluated on the same tasks, suite version, model (Track B) or recorded episodes (Track A), with the same statistics. Feasibility is classified for all frameworks requested, including those that could not be executed, without presenting literature numbers as experimental results.

**C-3. An evaluated effect-level authorization algorithm for banking agents (D1).**
- **Supported:** lower corrected attack success than prompt-level defenses and a learned monitor.
- **No supported difference** from the CaMeL policy layer, the PI detector or the tool filter, with comparable or better point estimates of utility.
- **What D1 adds over C1 and the CaMeL policy** is explicit, effect-level financial rules (exact effect, consume-once, amount and currency integrity). These are shown at the mechanism level in the scenario suite.
- In the replay, D1's only measurable gain over C1 lies in one user task, and it is not statistically supported.

**C-4. Negative and corrective findings, reported with equal prominence:**
- REM v1.0's learned decision did not outperform simple rules (final study).
- A design with several sequential components was not Defense in Depth (DiD review).
- Complementarity was not shown.
- A recorded-run replay harness mis-handles the tool filter. This was corrected by a declared post-hoc amendment, and the frozen tool-filter result is withdrawn.

## 3. The defensible novelty statement for the thesis

> This thesis does not propose a new security mechanism. It contributes (i) a corrected, attribution-aware evaluation of financial prompt-injection attacks in AgentDojo, (ii) a controlled comparison of a deterministic, effect-level transaction-authorization algorithm against published defenses under that evaluation, and (iii) evidence on which design elements matter in a banking agent and which do not, including negative results for a learned risk-based design and for a multi-layer design that lacked complementarity.

## 4. Threats to the contribution

- **One benchmark suite**, banking v1, with 16 user tasks.
- **Development data.** It was inspected repeatedly by this project.
- **NO-ADAPT replay** for the tool-boundary defenses.
- **CaMeL is represented by its policy layer only.**
- **Fair modes not executed:** MELON, Task Shield and the LLM-policy mode of Progent need models.
- **Not peer reviewed.** The metric correction relies on PR #249's patch, not on a release by the AgentDojo maintainers.
