# CHAPTER SIX: CONCLUSIONS AND FUTURE WORK

## 6.1 Summary of the research

This thesis set out to design, implement and evaluate a runtime security framework that protects a banking agent against indirect prompt injection at the point where the agent's proposed tool call meets the bank's tools.

**Starting point.** The work began with REM v1.0. That five-layer framework, whose learned, consequence-aware decision engine had been frozen before any experiment, protected the agent only at the cost of the agent's usefulness.

**Four stages followed,** each with a protocol fixed before scoring:
1. Deterministic authorization of the arguments of each state-changing call by their provenance replaced the learned decision.
2. Transaction-integrity rules bound that authority to the effect the user requested, forming the decision algorithm D1.
3. D1 was compared with published defenses under a corrected measure of attack success.
4. All five layers of REM were implemented around D1 and evaluated, and the final configuration, REM_ADV, was selected.

**REM_ADV.**
- Context, decision and enforcement are enforcing.
- Threat detection and behavioural analysis observe and record but do not decide.

## 6.2 Answers to the research questions

**RQ1: comparison.**
- On recorded AgentDojo banking episodes, REM_ADV prevented every injection-attributable attack in all five populations and in the authors' recorded gpt-4o run.
- Its attributable attack success was significantly lower than that of NEXUS, spotlighting and repeat-user-prompt.
- It showed no demonstrated difference from CaMeL's policy layer or the PI detector, and a non-significant advantage over the tool filter.
- In completed tasks it was numerically ahead of most comparators and behind the prompt-level defenses.
- It was not dominated by any defense that does not use knowledge of the benchmark's tasks.

**RQ2: layers.**
- Enforcement and the deterministic decision, supported by provenance-aware context, carried all the measured prevention.
- Detection and behavioural analysis, when allowed to vote, added no prevention, reduced benign completion from 44.0% to 31.1%, and in one task weakened the decision layer.
- REM_ADV keeps them as observers.

**RQ3: robustness.**
- The security result held across attack templates, agent backbones, a reformatted attacker account and a paraphrased injection.
- Three attack classes remain open:
  - operation substitution;
  - duplicate payments to known payees;
  - exfiltration to a legitimate payee.

## 6.3 Scope of the demonstrated effectiveness and limitations

**Evidence categories.** The evidence supports different kinds of statement:

| Category | Examples |
|---|---|
| **Implemented and experimentally demonstrated** (benchmark replay) | Prevention of beneficiary substitution, recurring-payment hijacking and credential change; robustness to the declared transformations |
| **Implemented and shown in scenarios only** | Amount manipulation, conflicting provenance, duplicate payments to a new payee, profile change, and fail-closed handling of faults |
| **Partially supported** | Currency integrity, which the benchmark's schema does not expose |
| **Not prevented** | Operation substitution, duplicate payments to a record payee, exfiltration to a legitimate payee |
| **Untested** | Adaptive attackers, live agents, live financial systems, a human reviewer for escalated calls, other suites and languages |

**Limitations that apply to every result.**

| Limitation | Effect |
|---|---|
| **Replay** | The recorded agent does not react to a withheld call. Live completion and live attack attempts may differ |
| **Development data** | Every recording had been analysed before. D1's transaction-integrity rules were designed after the residual attacks of stage 1 were seen. The selection of REM_ADV was foreseeable |
| **Few clusters** | With sixteen user tasks, large differences in completion cannot be confirmed statistically |
| **One suite** | The banking suite of one benchmark, with its own field policy and English-language injections |
| **The success measure** | M3 relies on a published but unmerged correction and on the project's own attribution rule |

**Not claimed.**
- REM_ADV is **not** claimed to be robust to adaptive attackers.
- It is **not** claimed to be Defense in Depth in the sense of complementary or redundant prevention.
- It is **not** claimed to be ready for deployment.

## 6.4 Contributions

The contributions are contributions of evidence. No mechanism is claimed as new.

1. **A complete, integrated five-layer framework.**
   - Enforcement is verified in the environment state and fail-closed behaviour under injected faults.
   - The final operational configuration was selected by declared rules from an ablation of 22 configurations.
2. **A corrected, attribution-aware evaluation of financial prompt-injection attacks in AgentDojo.**
   - The effect of a known defect in the benchmark's success check is measured: 13.8% of undefended successes on the main population.
   - Transactions are counted only where the injection caused them.
3. **A controlled comparison of a deterministic, effect-aware decision layer against published defenses.**
   - All arms are scored by one evaluator.
   - Implementation fidelity is stated for every comparator, and oracle policies are kept apart.
4. **Evidence about layers, including negative findings.**
   - A learned risk estimate added nothing behind deterministic authorization.
   - Detection and behavioural analysis added nothing as voters and harmed utility.
   - The protection of the framework rests on two enforcing layers fed by a third.

## 6.5 Recommendations for practice

For anyone building a financial agent that calls tools:

1. **Enforce authorization of state-changing calls outside the model.** Check each authority-bearing argument, and bind the authority to the effect the user stated.
2. **Treat typed fields of the user's own records as trusted, and free text and documents as untrusted.** Compare values in canonical form.
3. **Do not let detection or behavioural signals withhold legitimate actions** unless they have been shown to prevent attacks that authorization misses. Record them for review instead.
4. **Measure security together with task completion,** and count only the transactions an injection actually caused.
5. **Plan a trusted confirmation channel** for tasks whose values legitimately come from documents, and for escalated calls.

## 6.6 Future work

1. **Close the open classes.** Each requires a design value that is not yet specified, and its own evaluation:
   - a frozen mapping from request to operation (operation substitution);
   - a declared duplicate window (payments to known payees);
   - a check of payment content (exfiltration to a legitimate payee).
2. **Re-examine the sensitive-egress indicator as an enforcing check** on a benchmark that contains exfiltration to legitimate payees, as a new, separately evaluated version.
3. **Evaluate with live agents and adaptive attackers,** including attacks designed against D1's rules.
4. **Evaluate on fresh data**: other suites and benchmarks, and a population frozen in advance and not analysed before.
5. **Study context-dependent tasks** in which a payee legitimately comes from a document, together with the confirmation such tasks would need.
6. **Give the transaction-integrity rules an evidence source independent of provenance,** such as a typed transaction intent captured from the user (Gong *et al.*, 2026), so that a failure of one source does not defeat both parts of the decision.

## 6.7 Concluding remarks

The question this thesis began with was how to protect a financial agent against instructions hidden in the data it reads.

**The answer the evidence supports is modest.** Within the scope of recorded, static attacks on one banking suite:
- the protection that worked was not a better estimate of risk, nor more layers that vote;
- it was a precise statement, enforced outside the model before each call executes, of which sources may decide whom a transaction pays and on what terms.

**REM_ADV** organises that statement within a five-layer framework. Three layers do the enforcing; the other two leave a record that can be examined. The framework is offered with its open problems stated, as a basis for evaluation with live agents and adaptive attackers.
