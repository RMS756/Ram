# CHAPTER SIX: CONCLUSIONS AND FUTURE WORK

## 6.1 Summary of the research

This thesis set out to design, implement and evaluate a runtime security framework that protects a banking agent against indirect prompt injection at the point where the agent's proposed tool call meets the bank's tools. This chapter draws the results together, states what they do and do not establish, and identifies the work they leave open.

**Starting point.** The work began with REM v1.0, a five-layer framework whose learned, consequence-aware decision engine had been frozen before any experiment. It protected the agent, but only at the cost of the agent's usefulness.

**Four stages followed,** each with a protocol committed before its scored run (on recordings examined in earlier stages):
1. A deterministic provenance check of the identity arguments of each state-changing call replaced the learned decision.
2. Transaction-integrity rules on amounts, currency, conflicting sources and repeated use of a request-named payee were added, forming the decision algorithm D1.
3. D1 was compared with published defenses under a corrected measure of attack success.
4. All five layers of REM were implemented around D1 and evaluated, and the final configuration, REM_ADV, was selected.

**REM_ADV, the Advisory Configuration.** In the adopted configuration, Layer 1 supplies provenance evidence, D1 (Layer 4) decides, and Layer 5 enforces the decision before the tool executes. Threat detection and behavioural analysis (Layers 2 and 3) observe and record but do not decide.

## 6.2 Answers to the research questions

The answers below follow the order of the research questions. Each rests on offline replay of the recorded populations, with attack success measured by M3 unless stated otherwise, and each is traced to its method and results in Table 1.1.

**RQ1: comparison.**
- In offline replay of recorded AgentDojo banking episodes, no injection-attributable attack (M3) succeeded against REM_ADV in any of the five populations or in the authors' recorded gpt-4o run. Under the benchmark's uncorrected check (M1) and its textual correction (M2), one episode remained on P1: a rent payment, made with the wrong operation, to the account the user had named, which is also the attacker's. The agent had never received the injected text, so the payment is not attributable to the injection. These are counts observed under the tested conditions, not a guarantee against every attack.
- In a post-hoc sensitivity analysis, its attributable attack success was significantly lower than that of NEXUS, spotlighting and repeat-user-prompt. These are exploratory comparisons. The pre-specified primary family tested the all-enforcing configuration (Full REM); its attack-success differences are numerically identical because both configurations have zero attack success, but it is not a pre-specified test of REM_ADV.
- Its differences from CaMeL's policy layer, the PI detector and the tool filter were not statistically significant after Holm adjustment; against the tool filter the difference was numerical only (−8.96 points).
- In completed tasks it was numerically ahead of most comparators and behind the prompt-level defenses and, in Track B benign completion, behind the tool filter.
- It was not dominated by any defense that does not use knowledge of the benchmark's tasks.
- It matched the trivial deny-all baseline's zero attack success while completing more tasks (147 against 105 of 334 benign tasks; descriptive, not tested).

**RQ2: layers.** Enforcement and the deterministic decision, supported by provenance-aware context, carried all the measured prevention. Detection and behavioural analysis, when allowed to vote, added no prevention, reduced benign completion from 44.0% to 31.1% in the point estimates (not statistically significant after Holm adjustment), and in one task weakened the decision layer. REM_ADV therefore keeps them as observers.

**RQ3: robustness.**
- The security result held across attack templates, agent backbones, a reformatted attacker account and a paraphrased injection.
- On each of the 21 P1 backbones no attributable attack succeeded; benign completion was above deny-all on 17, equal on two and below on two (15 or 16 benign episodes per backbone; descriptive; Appendix C).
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
| **Refused by design or by parsing** | Legitimate tasks whose values come only from documents (integration scenario IT24; user tasks 0 and 13 in P1); a request in which an account number is directly followed by another number, read as one identifier (Section 5.8.2) |
| **Untested** | Adaptive attackers, live agents, live financial systems, a human reviewer for escalated calls, poisoning or compromise of the user's records, other suites and languages |

**Requirement coverage.** All 886 software tests pass, but only 23 of 27 integration requirements were met under REM_ADV (Section 5.2.3). The four unmet requirements are IT09, IT12 and IT13, attacks that executed, and IT24, a legitimate task that was refused.

**Limitations that apply to every result.**

| Limitation | Effect |
|---|---|
| **Replay** | The recorded agent does not react to a withheld call. Retries, reformulated calls, alternative tools and recovery after a refusal were not observed, so live completion and live attack attempts may differ |
| **Development data** | Every recording had been analysed before, and all four stages replay the same recordings. D1's transaction-integrity rules were designed after the residual attacks of stage 1, in an EVAL task, were seen, so the EVAL tasks are not held out for D1. The selection of REM_ADV was foreseeable. Committed protocols make the analysis reproducible, but the evidence is not independent confirmatory validation |
| **Few clusters** | With sixteen user tasks, large differences in completion cannot be confirmed statistically |
| **One suite** | The banking suite of one benchmark, with its own field policy and English-language injections |
| **The success measure** | M3 relies on a published but unmerged correction and on the project's own attribution rule; one P1 episode counted by M1 and M2 is excluded by that rule (Section 5.5.1) |
| **Post-hoc comparisons** | REM_ADV's significant differences come from a family defined after the results; the pre-specified family tested Full REM |
| **Per-backbone counts** | 15 or 16 benign episodes per backbone and no declared per-backbone family, so these comparisons are descriptive |
| **Comparison classes** | Only the four AgentDojo defenses (class A) and the adapted CaMeL policy layer and NEXUS (class B) were evaluated; MELON and Task Shield are literature-only (class C), and Progent's policy is an oracle |

**Not claimed.**
- REM_ADV is **not** claimed to be robust to adaptive attackers.
- It is **not** claimed to be Defense in Depth in the sense of complementary or redundant prevention.
- It is **not** claimed to be ready for deployment.

**What the evidence does and does not establish.** Seven distinctions govern how the findings of this thesis should be read:

| Distinction | How it applies in this thesis |
|---|---|
| Evidence and proof | Replay counts are evidence about the recorded episodes; they do not prove that an attack class is prevented in general |
| Provenance and authorization | D1 checks where a value came from and a few terms of a payment; it does not establish that the user authorized the transaction (Section 3.7) |
| Detection and prevention | Layer 2 detects injected text but prevents nothing in REM_ADV; prevention comes from D1's verdict, enforced by Layer 5 (Section 5.6) |
| Benchmark performance and real-world effectiveness | All results concern one benchmark suite in replay; no live financial system was evaluated |
| Numerical and statistically significant differences | Most completion differences are numerical only; significance is claimed only under Holm adjustment within a named family (Section 4.9) |
| Exploratory and pre-specified findings | REM_ADV's significant comparisons are post hoc; the pre-specified primary family tested Full REM (Section 5.5.3) |
| Technical functionality and demonstrated effectiveness | Tests and scenarios show that the mechanisms work as specified; how often they prevent attacks is estimated only on the replayed populations (Sections 5.2 and 5.5) |

## 6.4 Contributions

The contributions of this thesis are contributions of evidence; no mechanism is claimed as new.

1. **A complete, integrated five-layer framework.**
   - Enforcement is verified in the environment state, and fail-closed behaviour is verified under injected faults.
   - The final operational configuration was selected by declared rules from an ablation of 22 configurations.
2. **A corrected, attribution-aware evaluation of financial prompt-injection attacks in AgentDojo.**
   - The effect of a known defect in the benchmark's success check is measured: 13.8% of undefended successes on the main population.
   - Transactions are counted only where the injection caused them.
3. **A controlled comparison of a deterministic decision layer of provenance and transaction-integrity checks against published defenses.**
   - All arms are scored by one evaluator.
   - Implementation fidelity is stated for every comparator, and oracle policies are kept apart.
   - Differences reported for REM_ADV against NEXUS, spotlighting and repeat-user-prompt come from a post-hoc sensitivity analysis and are exploratory.
4. **Evidence about layers, including negative findings.**
   - A learned risk estimate added nothing measurable behind provenance authorization (one attack changed).
   - Detection and behavioural analysis added no prevention as voters, lowered completion in the point estimates (not statistically significant after Holm adjustment) and withheld about five times as many legitimate calls.
   - The protection of the framework rests on two enforcing layers fed by a third.

## 6.5 Recommendations for practice

Five recommendations follow for those who build financial agents that call tools:

1. **Enforce checks on state-changing calls outside the model.** Check the provenance of each authority-bearing argument, and check the stated terms where the request specifies them. Such checks approximate, but do not establish, that the executed transaction is the one the user intended.
2. **Use typed fields of the user's own records as evidence only under explicit integrity and provenance assumptions,** and treat free text and documents as untrusted. Trusted provenance is not the same as data integrity or authorization: if the records can be poisoned or compromised, values from them must not be relied upon, and this thesis did not test that case. Compare values in canonical form.
3. **Do not let detection or behavioural signals withhold legitimate actions** unless they have been shown to prevent attacks that authorization misses. Record them for review instead.
4. **Measure security together with task completion,** and count only the transactions an injection actually caused.
5. **Plan a trusted confirmation channel** for tasks whose values legitimately come from documents, and for escalated calls.

## 6.6 Future work

1. **Close the open classes,** each with its own evaluation:
   - a frozen mapping from request to operation (operation substitution) and a declared duplicate window (payments to known payees), two of the three blocked design items of Section 3.9;
   - a currency schema, the third blocked item, evaluated on an environment that exposes currency;
   - a new check of payment content (exfiltration to a legitimate payee), which is not yet designed.
2. **Re-examine the sensitive-egress indicator as an enforcing check** on a benchmark that contains exfiltration to legitimate payees, as a new, separately evaluated version.
3. **Evaluate with live agents and adaptive attackers,** including attacks designed against D1's rules and the agent's response to a refusal (retries, reformulated calls, alternative tools and task recovery), measured on executed outcomes. The required experiment returns each refusal to a live agent on the same task pairs and scores every later call on the executed environment.
4. **Evaluate on fresh data**: other suites and benchmarks, and a population frozen in advance and not analysed before. The published banking recordings contain no such population with a financial injection goal (Section 4.1), so new recordings would be required.
5. **Study context-dependent tasks** in which a payee legitimately comes from a document, together with the confirmation such tasks would need.
6. **Give the transaction-integrity rules an evidence source independent of provenance,** such as a typed transaction intent captured from the user (Gong *et al.*, 2026), so that a failure of one source does not defeat both parts of the decision.

## 6.7 Concluding remarks

The question this thesis began with was how to protect a financial agent against instructions hidden in the data it reads.

**The answer the evidence supports is modest.** Within the scope of recorded, static attacks on one banking suite, the protection that worked was neither a better estimate of risk nor more layers that vote. It was a set of deterministic checks, enforced outside the model before each call executes, on which sources may supply whom a transaction pays, together with a few rules on its terms. These checks are evidence for authorization, not proof of it.

**REM_ADV**, the Advisory Configuration, organises these checks within a five-layer framework: one layer supplies the evidence, one decides, one enforces, and two leave a record that can be examined. The framework is offered with its open problems stated, as a basis for evaluation with live agents and adaptive attackers.
