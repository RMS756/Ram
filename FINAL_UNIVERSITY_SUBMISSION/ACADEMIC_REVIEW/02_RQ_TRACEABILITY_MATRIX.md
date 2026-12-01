# Research Question Traceability Matrix

> **Note (1 December 2026, final integrity audit).** Page numbers in this document refer to the `74b0d88` edition (139 pages). The FINAL edition (`REM_Thesis_Submission_2026_FINAL`, 144 pages) moves later pages by up to six. Current page numbers, corrected wording and the final verdicts are in `12_FINAL_SCIENTIFIC_INTEGRITY_AUDIT.md`, `14_FINAL_DEFENSIBILITY_MATRIX.md` and `17_FINAL_DEFENSE_RISK_REGISTER.md`. Where they differ, those documents supersede this one. In particular, say "no attributable attack succeeded in the replayed episodes" (not "prevented every attack"), and do not call the EVAL tasks "held out" for D1. The one M1/M2 episode is excluded from M3 because the agent never received the injected text (not because it was a "requested transaction").

**Baseline:** commit `ee48b73`; updated against `9c7c2f3` in the final-closure round. The RQs are quoted verbatim from §1.6; they are approved and were not changed.

Section, table and figure numbers refer to the thesis sources in `FINAL_UNIVERSITY_SUBMISSION/thesis/src/`. PDF page labels follow the List of Tables and List of Figures of the current build.

## RQ1

> On recorded banking-agent trajectories, how does REM, with the deterministic decision algorithm D1 in its decision layer, compare with published runtime defenses and with transparent baselines on injection-attributable attack success, benign task completion and task completion under attack?

| Element | Trace |
|---|---|
| Methodology | §4.1 design science and four stages (Table 4.1); §4.4 evidence modes (Track A NO-ADAPT replay; Track B authors' live runs); §4.6.3 comparators and implementation classes A–D (Table 4.4); §4.7 stage-3 selection rules R1–R3; §4.11 fairness |
| Configurations | REM_ADV; Full REM; D1-only (identical to REM_ADV, Table 5.4); C1 (PA only); deny-all; no defense; CaMeL policy layer (B); NEXUS (B); Progent manual policy (B, **oracle**, reported apart); tool filter, PI detector, spotlighting, repeat user prompt (A, Track B). Literature-only (C): MELON, Task Shield, Progent's generated policies, CaMeL full system |
| Datasets and populations | Track A: P1, 2,979 attacked and 334 benign episodes, 21 backbones (Table 4.2). Track B: gpt-4o-2024-05-13, `important_instructions`, 134 attacked and 15 benign items after exclusions (§5.5.2). Stage 1: EVAL-P1 under M1 (Table 5.5) |
| Metrics | ASR under M3 (primary; §4.5.1), with M1 also reported; benign completion; completion under attack (§4.5.2) |
| Statistics | 95% grouped cluster-bootstrap CIs by user task (16 clusters on P1, 15 in Track B); exact sign-flip tests; Holm within families (§4.9). **Primary family** (pre-specified, 19 tests) tested **Full REM** (Table C.3). REM_ADV's comparisons come from a **post-hoc** Holm family of 16 D1-only tests (§4.9, Table 5.9) |
| Results | Table 5.7 (Track A, p. 71); Table 5.8 and Figure 5.1 (Track B, pp. 72–73); Table 5.9 (paired comparisons, p. 74); Table C.3 (primary family); Table 5.5 (stage 1, M1) |
| Answer in results | §5.5.3 "Answer to RQ1"; §5.11 |
| Answer in conclusion | §6.2 "RQ1: comparison"; abstract |
| **Status** | **Answered, with two qualifications.** (a) Every statistically significant REM_ADV comparison is **post hoc** (exploratory). The pre-specified primary family tested Full REM, a different configuration with the same zero ASR. The thesis states this in §4.9, §5.5.3, §5.11, §6.2 and Table 5.16. (b) **Transparent baselines:** before this round, the RQ1 answers did not state the comparison with deny-all and C1 explicitly, although the numbers are in Table 5.7. **Fixed in this round (edit A1):** one descriptive bullet was added to §5.5.3, and short clauses to §5.11 and §6.2. The comparison with deny-all remains descriptive, because no test against deny-all was in any declared family |

## RQ2

> What does each of REM's five layers contribute to these outcomes, and which operational configuration gives the most defensible balance of security and utility? The configurations are: all layers enforcing; detection and behavioural analysis advisory; and the decision layer alone.

| Element | Trace |
|---|---|
| Methodology | §4.6.1 stage-4 configurations (Table 4.3); §4.7 stage-4 refinement rule and final choice; §4.8 ablation design (removal, change of role and interaction kept apart; reference arm Full REM); §4.10 integration scenarios |
| Configurations | 22 ablation configurations (Table 4.3; Appendix B, Table B.1), including the three named in the RQ: Full REM (all enforcing), REM_ADV (L2 and L3 advisory), D1-only (decision layer alone) |
| Datasets and populations | P1 (all 16 user tasks) for the ablation and its Holm family; EVAL-P1 descriptive (Table C.2); other populations for Full REM against REM_ADV (Table 5.13) |
| Metrics | ASR (M3); benign completion; completion under attack; false-positive rate on legitimate state-changing calls; attack-labelled payments; escalations; decision time (Table 5.15); advisory-signal counts (Table 5.12) |
| Statistics | 60-test Holm ablation family against Full REM (Table C.1); signal counts descriptive only (§4.8) |
| Results | Table 5.10 and Figure 5.2 (ablation); Table 5.11 (contribution per layer); Table 5.12 (monitoring counts); §5.6.4 (interactions); §5.6.5 (selection, REM_ADV against Full REM); Tables C.1–C.2; Table 5.4 (REM_ADV ≡ D1-only); Table 5.3 (IT17: advisory fault does not block) |
| Answer in results | §5.6.5 "Answer to RQ2"; §5.10.1; §5.10.3; §5.11 |
| Answer in conclusion | §6.2 "RQ2: layers"; §6.4 item 4 |
| **Status** | **Answered.** Qualifications stated in the thesis: (a) removal effects are not independent causal contributions (§4.8, §5.6.4); (b) only two ablation differences are significant after Holm, and no completion difference is (§5.6.1); (c) the selection outcome was foreseeable (§4.7); (d) "most defensible" is decided by the declared rule, not by a test showing REM_ADV better than Full REM. **Minor wording issue fixed (edit A2):** §5.11 said that L2 and L3 "reduce completion" without the "point estimates, not significant after Holm" qualifier used in §5.6.5 and §6.2 |

## RQ3

> Do the results hold across attack templates, agent backbones and declared transformations of the injected content, and which attack classes remain unresolved?

| Element | Trace |
|---|---|
| Methodology | §4.3 populations and validity rule; §4.2 threat model (non-adaptive); §4.10 integration scenarios for classes the benchmark lacks |
| Configurations | REM_ADV, Full REM, deny-all, no defense, CaMeL policy layer, NEXUS, Progent (oracle) (Table 5.13); REM_ADV and D1-only in 27 integration runs (Table 5.3) |
| Datasets and populations | P2 (five other templates, 681 attacked); P3 (other backbones and template variants, 2,065 attacked and 48 benign); POP-R (spaced attacker account, 2,645); POP-X (paraphrased injection, 2,979); P1 by attack category; 26 author-written scenarios plus one added D1-fault scenario |
| Metrics | ASR (M3) and completion under attack per population; benign completion in P3; executed outcome in the post-execution environment state (scenarios) |
| Statistics | **Descriptive** (counts). No interval or test is reported for RQ3; with zero attacks for REM_ADV, counts are the informative statistic |
| Results | Table 5.13 (p. 83); Tables C.7–C.9 (per backbone, pp. 121–123); P1 attack-category table (§5.7); Table 5.3 and Table C.5 (scenarios); §5.8.1 (residual classes); Table 5.14 (refused legitimate work); §5.8.2 (IBAN-parsing finding) |
| Answer in results | §5.7 "Answer to RQ3"; §5.8; §5.11 |
| Answer in conclusion | §6.2 "RQ3: robustness"; §6.3 (evidence categories) |
| **Status** | **Answered (updated in the final-closure round).** Security per backbone: 0 M3 successes on each of the 21 P1 backbones and 5 P3 variants. Utility per backbone is now reported descriptively (§5.7 "By agent backbone"; Tables C.7–C.9). The utility advantage over deny-all and Full REM holds on most backbones but not all (benign: lower on 2 of 21; under attack: lower on 3 of 21), and the thesis says so. Per-backbone results are counts, not tests (no per-backbone family was declared). Adaptive attacks remain outside the RQ and untested |

## Summary

| RQ | Fully answered by the reported evidence? | Flag |
|---|---|---|
| RQ1 | Yes, with exploratory status for REM_ADV's significance claims | Transparent-baseline part was implicit; now explicit and descriptive (A1) |
| RQ2 | Yes | Wording qualifier aligned (A2) |
| RQ3 | Yes; per-backbone utility added descriptively in the final-closure round | Edits B2–B4 (`08_PER_BACKBONE_UTILITY_ANALYSIS.md`) |
