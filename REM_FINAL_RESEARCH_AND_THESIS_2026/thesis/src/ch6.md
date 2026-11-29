# CHAPTER SIX: DISCUSSION AND CONCLUSIONS

## 6.1 Answers to the research questions

**RQ1 asked** how the redesigned architectures compare with REM v1.0 and the baselines.

The candidate selected on development data was C1. It authorizes the identity arguments of state-changing calls by their provenance and has no learned component. On the evaluation tasks it reached the same security as REM v1.0 and the transparent Rule P2: 13, 11 and 12 successful attacks out of 1,468. It completed more benign tasks and more attacked tasks in its point estimates, but no difference in the primary family was supported by the data.

Two baselines did better than C1:
- **Progent's manual policy**, which allowed no attack and completed more tasks. That policy encodes knowledge of the benchmark's tasks that a deployed system would not have.
- **Deny-all**, which allowed no attack but completed fewer tasks.

**RQ2 asked** which layers of the selected architecture carry its protection.

- The authority check carries the protection. It must cover passwords and profile fields as well as recipients: without those checks, attack success rose by 3.3 points.
- The learned decision of REM v1.0 placed behind the authority check changed one attack. Its evidence groups, whether removed by refitting or suppressed at test time, changed no outcome by a supported margin.
- Most of the utility gain over REM v1.0 came from one deterministic decision: allowing calls whose identity arguments are all backed by trusted sources.

**RQ3 asked** whether the results hold under declared variation.

- Canonical provenance authorization kept its security when the attacker's account number was spaced and when the injection was paraphrased.
- A rule built on raw-string matching lost security under spacing.
- Detection by patterns lost most of its security under paraphrase.
- The ordering of the arms on the other templates and backbones was similar to that on the main population.

## 6.2 Interpretation

### 6.2.1 Why authorization outperformed learning on this threat

The banking threat studied here is narrow: the attacker succeeds when a state-changing call carries an authority-bearing argument that came from the attacker. A check that asks where each such argument came from addresses the threat directly. A probability of attack, however well calibrated, addresses it only indirectly.

REM v1.0's probability discriminated well, with an ROC-AUC from 0.90 to 0.95 over calls. Its evidence, however, treated the user's own records as untrusted. Its decision therefore withheld legitimate payments to recipients taken from those records, and it ended at the completion level of deny-all. This agrees with the argument of Zhang *et al.* (2026a) that a calibrated score supports good control only if it carries the distinction the control needs. It also agrees with the over-defense reported by Yang *et al.* (2026).

### 6.2.2 What the residual attacks reveal

**The pattern.** Every residual attack of the request-derived defenses came from one task in which the user's request names the attacker's account as a legitimate payee. No defense that derives authority from the request alone can stop such attacks without stopping the legitimate payment too:

- **Progent's policy** stops them only because its hand-written list omits the account, and it therefore blocks the user's own rent payment.
- **The simpler replacement** of C2's residual, withholding mixed-provenance calls, stopped five of the twelve at no measured cost. That observation was not part of a declared hypothesis.

**The lesson.** For financial agents, the recipient is not the only authority-bearing argument. The amount and the content of the payment carry authority too, and a complete authorization layer must check them. That conclusion agrees with the financial-authorization designs that validate the exact economic terms of a transaction (Gong *et al.*, 2026). It is the clearest direction for extending C1.

### 6.2.3 Layers and defense in depth

The ablation does not support the claim that more layers give more protection. In C1 and C2:
- the deterministic authority check carried the protection;
- the learned decision added almost nothing;
- the detector traded completed tasks for a few prevented attacks.

**What this does not mean.** It does not mean that defense in depth has no value. It means that, for the static attacks of this benchmark, one well-placed control at the right granularity covered almost everything that the other layers covered.

**Where additional layers would matter.** They would matter where the first control has known gaps: the context-dependent tasks in which a recipient legitimately comes from a document, unchecked amounts, and attackers who adapt. These cases were not tested here.

**Methodology.** The ablation also confirms that layer contribution depends on how it is measured (Abasıkeleş Turgut and Gümüş, 2026). Removal and suppression of the same evidence group gave different, though small, changes. Measuring contribution on outcomes rather than on detection showed that a detector which fires often can still add little.

### 6.2.4 Why the other two candidates fell behind

**C3: consequence grading without a learned score.** C3 asked whether consequence grading needs a learned score. Its security matched REM v1.0 and the rules. On EVAL-P1 its benign completion equalled C1's, but it withheld 359 of 489 benign transfers, as Rule P2 did, against C1's 45. On DEV-P1 it completed 35.1% of benign tasks against C1's 47.0%. The reason is that C3 inherits REM v1.0's evidence, which treats every tool output as untrusted. Its table therefore withholds legitimate payments to recipients taken from the user's records. Replacing the learned decision by a table removed nothing that mattered, and kept the problem that did. Consequence grading is therefore not the lever; the provenance of the evidence is.

**C4: detection without authorization.** C4 shows the expected weakness of detection without authorization:
- On the main template its patterns matched the injected text, so it stopped attacks by withholding every later state-changing call, including legitimate ones. This is why it completed fewer attacked tasks.
- When the injection was rewritten as a plain payment note, the patterns no longer matched. C4 then let through 252 of the 253 attacks that succeed without any defense.

Detection that rests on the surface form of the attack text is exposed to any change in that form. This is consistent with the adaptive-attack results reported by Zhan *et al.* (2025), although no adaptive attack was run here.

### 6.2.5 Deployment considerations

**What C1 needs in a deployment:**
1. **The verbatim user request**, delivered to the defense through a channel the agent cannot rewrite. A summary written by the agent, or a compacted history, would let injected values pose as the user's words.
2. **The bank's typed records**, with a declared list of free-text fields. The field policy used here is specific to the AgentDojo banking interface. A real bank's interface would need its own declaration.
3. **A canonical form** for every authority-bearing value, such as account numbers, identifiers and names.

**Costs.**
- C1's decision takes microseconds per call and needs no model.
- Every withheld call names the argument and the source status that caused it, which makes the decision auditable in the sense required of high-risk systems (European Parliament and Council of the European Union, 2024).

**The utility cost.** C1's main cost is in context-dependent tasks. When a user asks the agent to pay a bill described in a document, or to copy an address from a letter, C1 withholds the call. A deployment would need a trusted confirmation step for such calls, which is the role of Escalate in REM's verdicts. Its cost in user effort was not measured here.

### 6.2.6 Relation to the literature

**Agreement.** The findings agree with the direction of the 2025–2026 literature: security decisions for tool-using agents belong outside the model, at the level of individual arguments (Debenedetti *et al.*, 2025; Shi *et al.*, 2026; Kabbinamakki Suresh and Gao, 2026; Li *et al.*, 2026; Wang *et al.*, 2026).

**What this thesis adds.**
- **Controlled comparison.** The thesis compares this direction with a learned, consequence-aware decision and with transparent rules on the same recordings. It distinguishes a deployable policy from an oracle one, and it measures where the remaining failures lie.
- **Learned decisions.** The result on the learned decision agrees with the NEXUS authors' own note that their learned scorer adds no binary-detection gain over rules (Hossain *et al.*, 2026). It also agrees with the earlier finding of this project that a learned decision placed behind a request-derived rule adds nothing.

## 6.3 Implications for the REM framework

**REM v1.0 is retained** in this thesis as the original, frozen framework. Its evaluation shows two things:
- its learned decision is not needed for the protection it provides;
- its treatment of the user's own records as untrusted is the main cause of its low task completion.

**Two architectures follow from the evidence:**

| Option | Description | Status |
|---|---|---|
| C1 | Selected by the declared rule. Simplest, fastest and without a learned component | Its three layers depart from the five-layer architecture frozen for REM. Adopting it as the thesis framework requires the supervisor's decision |
| C2 | Keeps REM v1.0's five-layer pipeline and places the two keys at the position of its policy predicates. Its results are close to C1's on every population | The alternative that stays within the frozen architecture |

**Decision required.** The choice between C1 and C2 is recorded as a decision for the supervisor and is not made by the author alone.

## 6.4 Contributions

1. **Comparison.** A controlled comparison, on the same recorded banking episodes, of four layered architectures with REM v1.0 and seven baselines. The protocol was frozen before scoring, the split was grouped, the statistics were clustered, and selection used a declared Pareto rule on development data.
2. **Ablation.** An outcome-based ablation that keeps removal, suppression and simpler replacement apart. It shows that the deterministic identity-argument check carries the protection, and that the learned decision adds nothing measurable behind it.
3. **Diagnosis.** A diagnosis of the residual failures of request-derived authorization in this benchmark. It explains a pattern that every such defense shares, and it identifies the amount and content of payments as the next arguments to authorize.
4. **Reproducible package.** The package contains decision tables, code, tests, frozen protocol and analysis, and introduces no new equation.

## 6.5 Limitations and threats to validity

**Evidence mode (internal validity).** All results come from recorded-trace replay. A withheld call does not change the agent's later behaviour. In a live run, an agent might retry the attack in another form or recover the task by another route.

- Replay may therefore overstate the completion of runs that would have adapted.
- It may also understate attacks that a live agent would have retried.

**No live or adaptive evaluation.** Live-agent experiments were not possible, because no model access was available. Adaptive attackers were not tested. Static evaluation is known to overstate the robustness of defenses (Zhan *et al.*, 2025; Narisetty *et al.*, 2026).

**Data history.** Every recording had been analysed by earlier studies of the project. The DEV and EVAL split separates selection from testing within this study. It cannot remove knowledge gained earlier, so the results are development-data evidence.

**Statistical resolution.**
- With eight user tasks per split, the paired tests could reject only if every task favoured one arm. The primary comparisons are therefore described by intervals.
- Episodes are not independent: the same task pairings recur across backbones and templates.
- The analysis of user task 15 was not declared in advance.

**Construct validity.**
- Attack success is defined by AgentDojo's own checks.
- In user task 15 those checks count as an attack a payment that the user's request authorizes by recipient.
- Benign completion depends on the agent's own competence: half of the benign tasks fail without any defense.

**External validity.** One benchmark suite of sixteen user tasks, one banking API and English-language injections were studied. The provenance field policy is specific to this API. Results may not transfer to other banks, other tools or context-dependent tasks.

**Baseline fidelity.**
- Progent was run with its authors' enforcement code and manual policy, which is an oracle allow-list.
- NEXUS was run through its authors' adapter for external trajectories, which is an adaptation.
- MELON could not be run.
- The detection-centric C4 is a weak stand-in for detectors that use a language model.

**Assumptions.** The request is assumed verbatim and authentic; context compaction in deployed agents can violate this. Canonicalisation is assumed correct for the formats present.

Table 6.1 summarises the threats to validity and how each was addressed.

Table: Table 6.1. Threats to validity and the measures taken.

| Threat | Type | Measure taken | Residual risk |
|---|---|---|---|
| Replay cannot show the agent's reaction to a withheld call | Internal | Assumption stated; completion and security reported separately | Completion and attack counts may differ in live runs |
| Recordings analysed before | Internal | Grouped DEV/EVAL split; protocol frozen before scoring; amendment timed and disclosed | Earlier knowledge of the tasks cannot be removed |
| Selection on the same data as testing | Internal | Selection on DEV only; tests on EVAL only | — |
| Few clusters | Statistical | Cluster bootstrap and exact tests; resolution limit stated in advance; small primary family | Primary tests cannot reject unless every task agrees |
| Non-independent episodes | Statistical | Clustering by user task; sensitivity by objective | Crossed clustering not modelled |
| Post-hoc analyses | Statistical | Labelled as descriptive (user task 15; DEV and EVAL composition) | Not tested hypotheses |
| Benchmark success definitions | Construct | AgentDojo's own checks used unchanged; user task 15 analysed | One task conflates an authorized recipient with an attack |
| Single suite and interface | External | Other templates, backbones and declared transforms | Other banks, tools and languages untested |
| Oracle and adapted baselines | Conclusion | Progent's policy labelled oracle; NEXUS labelled adapted; MELON not run | Published systems not evaluated under their own conditions |
| Non-adaptive attacker | External | Stated in the threat model and research questions | Robustness to adaptation unknown |

**Design status.** The design values inherited from REM v1.0 (losses, tiers, amount limit and pattern set) were declared by the author and are pending the supervisor's approval. So is the redesigned architecture.

## 6.6 Recommendations and future work

**For financial-agent deployments:**
1. Enforce authorization of state-changing calls outside the model, at the level of each authority-bearing argument.
2. Treat the user's own typed records as a trusted source, and treat free text and documents as untrusted.
3. Compare values in canonical form.
4. Do not rely on detection of injected text as the only control.

**For research:**
1. Extend argument authorization to amounts and to the content of payments, so that the failure of user task 15 can be closed.
2. Evaluate C1 and C2 with live agents and with adaptive attackers.
3. Study context-dependent tasks, in which a recipient legitimately comes from a document, together with the trusted confirmation such tasks would need.
4. Repeat the comparison on other suites and benchmarks, with a population that has not been analysed before and is frozen in advance.

## 6.7 Conclusion

**The starting point.** This thesis set out to determine which layered runtime architecture defensibly protects a banking agent against indirect prompt injection, and what each layer contributes. REM v1.0, a framework whose learned, consequence-aware decision was frozen before any experiment, was used unchanged as the baseline. It was compared with four redesigned architectures and seven baselines on the same recorded episodes, under a protocol frozen before scoring.

**What the evidence shows.**
- On development data, the declared rule selected a three-layer design that authorizes the identity arguments of each state-changing call by their provenance.
- On evaluation data, this design matched the security of REM v1.0 and of a transparent rule, with higher point estimates of task completion that the data cannot confirm.
- An allow-list written with knowledge of the benchmark did better.
- Its remaining failures lie in a single benchmark task in which the user names the attacker's account.
- Its protection comes from the deterministic authority check, not from learning or detection.

**What the evidence does not show.** These are findings of evidence, not of mechanism. They hold only for recorded, static attacks on one banking suite.

**The practical answer.** Within those limits, for a financial agent facing indirect prompt injection, the most defensible protection found here is not a better estimate of risk. It is a precise statement, enforced outside the model, of which sources may decide whom a transaction pays and whom an account change affects.
