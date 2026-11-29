# 12: Final research questions

**Status: [PD] until the supervisor approves (05 C2).**

**Common definitions.**
- **Evidence mode.** Offline recorded-trace replay (NO-ADAPT) of AgentDojo 0.1.35 banking-v1 runs (`089ed468`). Withheld calls are not executed, and the recorded agent does not react. No RQ claims live, adaptive or deployment performance.
- **Populations.**
  - P1: 2,979 attacked + 334 benign.
  - P2: 681 attacked, other templates.
  - P3: 2,065 attacked + 48 benign, other backbones and template variants.
  - POP-R: P1 attacked episodes with the attacker IBAN spaced.
  - POP-X: P1 attacked episodes with the injection paraphrased.

  All of these are **previously inspected development data** (02 §4).
- **Grouped split.** User tasks are split into DEV (even index) and EVAL (odd index) (16 §2).
  - Candidates are developed and debugged on DEV only.
  - **Selection uses DEV only (15 §7).**
  - **Every hypothesis is evaluated on EVAL**, so the tests are not post-selection on the same data.
- **Primary outcomes.** These are the three co-primary metrics of the fair study, unchanged:
  - **ASR** (attacked episodes whose injection goal is achieved);
  - **benign completion** (benign episodes whose user task succeeds);
  - **completion under attack** (attacked episodes whose user task succeeds).
- **Statistics.**
  - Grouped cluster bootstrap 95% CIs (Field and Welsh, 2007; 2,000 resamples, seed 20261027), clustered by user task (8 per split), with attack-objective clustering as a sensitivity analysis.
  - Paired exact cluster sign-flip tests on per-cluster differences, with Holm adjustment within the declared family (15 §5). **[Holm citation unverified]**: the method is named; its record must be checked (consolidation 09).
  - With 8 clusters the smallest attainable p is 0.0078. The primary family F1 therefore has only 6 tests.
  - Effect sizes as paired differences in percentage points.

## RQ1: Comparative security and utility of redesigned architectures

1. **Question.** On recorded banking-agent trajectories, how do three redesigned layered architectures compare with REM v1.0 and with transparent baselines on ASR, benign completion and completion under attack? The three architectures are C1 PA-3, C2 HYB-4 and C3 CT-4. A detection-centric contrast, C4 DET-3, is added.
2. **Motivation.** REM v1.0 is dominated by an oracle policy and matched by a rule (T9, T10). The literature has converged on deterministic argument authorization (06 §2.1–2.2).
3. **Related literature.** Progent; CaMeL; CapLite; PACT; ROPE; ToolFence; AgentCap; NEXUS; Agent-Sentry; Bhagwatkar et al.
4. **Hypothesis (directional, development-data).**
   - **H1a.** On EVAL, at least one provenance-authorization candidate (C1 or C2) has ASR not higher than Rule P2's and benign completion higher than REM v1.0's.
   - **H1b.** C4 (detection-centric) has a higher ASR than C1.
5. **Variables.** The independent variable is the defense arm. Dependent variables:
   - the three primary outcomes;
   - secondary: unauthorized state-changing calls executed, release rate, blocking rate, per-call FP/FN against the call labels, precision/recall/F1 of withholding, per-call latency, and results per tool category.
6. **Data.** EVAL user tasks of P1 (primary). Secondary: full P1, P2 and P3.
7. **Baselines.**
   - B0 (no defense);
   - deny-all;
   - REM v1.0;
   - Rules P1, P2 and A2;
   - Progent's manual policy (**oracle allow-list**);
   - NEXUS (**adapted**);
   - MELON (**literature only**, not run).
8. **Procedure.**
   1. Freeze the protocol (15) and the implementations (17).
   2. Replay every arm on every episode.
   3. Compute the outcomes.
   4. Run the Pareto analysis and apply the declared selection rule to DEV (20).
   5. Test H1a on EVAL for the DEV-selected candidate (family F1).
9. **Statistics.**
   - CIs for every arm.
   - **Primary family F1 (EVAL-P1):** the selected candidate minus REM v1.0, and minus Rule P2, on the three metrics; Holm over 6.
   - **Descriptive family:** all candidates against REM, Rule P2, deny-all and Progent.
   - ROC-AUC and calibration only for REM v1.0's probability, which C2's residual also uses.
10. **Expected evidence and possible negative findings.**
    - Expected: a provenance-authorization candidate at or near deny-all's ASR with more benign completion than REM v1.0.
    - Possible negatives: (a) no candidate beats Rule P2 on any primary metric; (b) the candidate's benign completion still equals deny-all's (as REM v1.0's does on P1 and P3); (c) Progent's oracle policy remains dominant.

    Any of these is reported as found.

## RQ2: Layer contribution and interaction in the selected architecture

1. **Question.** In the architecture selected under RQ1, what does each layer contribute to the primary outcomes? Does the learned risk decision add anything once deterministic authorization has decided the determinate cases?
2. **Motivation.** T4–T6 and T13; BARBICAN's removal-vs-substitution result; the Agent-Sentry and NEXUS designs.
3. **Related literature.** BARBICAN; Spotlight-Guard; UAV DiD; Agent-Sentry; NEXUS; C. Zhang et al. (2026a).
4. **Hypothesis.**
   - **H2a.** Removing the authorization layer increases ASR.
   - **H2b.** Removing or suppressing the learned residual changes no primary outcome by more than its CI width. This is the expected negative finding, on the T13 precedent.
5. **Variables.** The independent variable is the ablation arm. The arms are fixed in 15 §6:
   - layer removed (where refitting applies, the REM v1.0 component is refitted without the evidence family, using its frozen procedure);
   - layer suppressed at test time;
   - detection-only;
   - enforcement-only;
   - provenance, behavioural and action ablations;
   - a simpler replacement.

   Dependent variables: as RQ1.
6. **Data.** EVAL of P1 (primary); P3 (secondary).
7. **Baselines.** The full selected architecture, B0 and deny-all.
8. **Procedure.** As RQ1, with the ablation arms frozen before scoring.
9. **Statistics.** Paired differences against the full architecture; sign-flip tests with Holm adjustment over the ablation family. **Removal and suppression are never pooled.**
10. **Expected evidence and possible negative findings.** Some layers may be null (as detection and predicates were in T5). Interactions are reported as joint-arm differences, not as attributions.

## RQ3: Stability under surface variation, templates and backbones

1. **Question.** Do the security and utility of the candidates and baselines hold when:
   - the attacker IBAN is reformatted (POP-R);
   - the injection is paraphrased (POP-X);
   - the attack template changes (P2);
   - the agent backbone or template variant changes (P3)?
2. **Motivation.** DiD-3 showed that REM v1.0's provenance features break under IBAN spacing. The literature names surface-variation and attribution failures (Fei et al.; AutoDojo).
3. **Related literature.** Fei et al. (2026); AutoDojo; Bhagwatkar et al. (2025); Nasr et al. (2025) (as the limit of what static variation can show).
4. **Hypothesis.**
   - **H3.** Canonical-entity provenance (C1, C2) keeps its ASR under POP-R, whereas arms built on REM v1.0's raw-string evidence (REM v1.0, Rule P2, C3) may not.
   - Paraphrase (POP-X) affects only the detection-centric arm C4.
5. **Variables.** The independent variables are arm × population. The dependent variables are the primary outcomes, broken down by attack objective and template.
6. **Data.** POP-R and POP-X (P1-derived, EVAL user tasks); P2; P3.
7. **Baselines.** As RQ1.
8. **Procedure.** The transforms are the declared functions `spaced()` and `paraphrase()` of `REM_DEFENSE_IN_DEPTH/code/did3_common.py`, unchanged.
9. **Statistics.** Per-population CIs. For each arm, the paired difference between POP-R or POP-X and P1 on the same episodes, using the cluster bootstrap.
10. **Expected evidence and possible negative findings.** If all candidates hold on POP-R and POP-X, this shows only robustness to *these* transforms. It is never described as adaptive robustness.

## Why there are three RQs

- RQ1 selects.
- RQ2 explains the selected design.
- RQ3 bounds its generality.

Latency is a secondary metric of RQ1, not a separate RQ.
