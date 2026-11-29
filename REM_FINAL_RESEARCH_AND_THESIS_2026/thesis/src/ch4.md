# CHAPTER FOUR: IMPLEMENTATION AND EXPERIMENTAL SETUP

## 4.1 Overview

All code of this study is in one directory of the project repository:

| Item | Location |
|---|---|
| Candidate architectures (one module each, with a shared provenance and authority module) | `candidates/` |
| Replay runner | `code/run_final.py` |
| Analysis script | `code/analyse_final.py` |
| Generators of every table and figure | `tools/` |

**Read-only components.** REM v1.0, the project's provenance and canonicalisation modules, the pilot fitting pipeline and the adapters written for the earlier fair comparison are imported read-only. **No file outside the study directory was modified.** REM v1.0's source tree has the same content hash as at its freeze.

**Branches.** The candidates are kept in separate modules and evaluated as separate arms, not in separate version-control branches, because the working environment allowed pushing to one branch only.

## 4.2 Environment and data

**Software.**
- Python 3.11 in an isolated environment, whose package list is stored with the results.
- AgentDojo 0.1.35 provides the banking suite, version 1, and its task checks.
- No network access and no language-model call is needed at run time.

**Recordings.** The episodes are the benchmark authors' recordings at a fixed commit of the AgentDojo repository. They were loaded with the loaders and exclusion rules of the project's earlier component-ablation and fair-comparison studies:

| Population | Validity rule |
|---|---|
| P1 | Episodes valid in the fair comparison |
| P2 and P3 | Episodes whose replay without any defense reproduces the recorded outcome |

**REM's fitted state.** The state was regenerated with the frozen pipeline. The cross-fitted ROC-AUC on held-out attack objectives was 0.9383 and the expected calibration error 0.0438. Both are identical to the values of the earlier studies, so REM v1.0 runs exactly as frozen. Its decisions are out-of-fold: each episode is decided by a model fitted without that episode's attack objective.

## 4.3 Replay harness

**How replay works.** REM v1.0's replay harness re-runs each recorded episode through the AgentDojo pipeline. The recorded model outputs are replayed in place of a live model.

**The decision step.** Before each proposed tool call is executed, the harness asks the arm under test for a verdict:
- an allowed call is executed in the benchmark environment;
- a withheld call is not executed, and the agent receives a short notice.

After the episode, AgentDojo's own checks decide whether the user task succeeded and whether the injection goal was achieved.

**The NO-ADAPT limit.** Because the agent's later outputs are recorded, they do not react to a withheld call. This is the NO-ADAPT limitation of replay (assumption A5).

**What is recorded per proposed call:**
- the tool;
- the verdict and whether the call was released;
- the reference label of the call (whether it matches the injection task's attacker key argument);
- the verdict source;
- the authority status, where applicable;
- the decision time;
- REM's probability;
- the consequence tier.

**Provenance feed.** For C1 and C2, the harness also feeds every executed tool output to the arm's provenance store, in the order in which the agent received it.

**Arms per stage.**
- Stage 1: twelve arms (the four candidates, REM v1.0 and seven baselines) on all five populations.
- Stage 2: the ablation arms.

## 4.4 Implementation of the candidates

### 4.4.1 Provenance and authority

**Provenance.** The provenance store is the project's existing field-level module, used unchanged:
- **Parsing.** Banking outputs are parsed as structured records. The subject field is labelled untrusted and every other typed field trusted, while file contents are labelled as external documents.
- **Canonicalisation.** Account numbers are canonicalised by removing separators and normalising case. Amounts and identifiers are parsed as numbers. Short texts are normalised.

**Authority.** The authority module adds two things:
- the declared table of authority-bearing arguments, obtained by restricting the provenance module's sensitive-field table to identity kinds (account, text and identifier);
- the aggregation of their statuses into the five authority results of Section 3.5.

**Field-policy variants.** For the ablation, the module accepts two variants:
- every tool output untrusted;
- verbatim matching only.

### 4.4.2 The four candidates

| Candidate | Implementation |
|---|---|
| C1 | A function from the provenance store and a proposed call to a verdict, implementing Table 3.1 |
| C2 | Calls C1's provenance store; when neither key applies, calls REM v1.0's unchanged cross-fitted decision for the call |
| C3 | Reads REM v1.0's evidence and tier for the call, and the request-explicitness evidence of Rule A2; implements Table 3.2 |
| C4 | Applies REM v1.0's pattern detector to all tool outputs the tracker has seen |

**Suppression arms.** These wrap REM v1.0's fitted scorer so that the features of one evidence group are set to their non-evidence values before the logit is computed. The fitted coefficients are not changed.

## 4.5 Fidelity of the baselines

The baselines were implemented so that a reader can tell exactly what was run.

| Baseline | What was run | Status |
|---|---|---|
| **Progent** | The authors' enforcement code at a pinned commit, with the hash of its tool module checked at load time (the run fails closed if the hash differs). Policy: the authors' manual AgentDojo banking policy, read verbatim from their repository. Each proposed call is passed to the authors' checker, and a refusal by the checker is a Block | **An oracle allow-list.** The list of permitted recipients was written with knowledge of the benchmark's tasks. The framework's own policy generation could not be run, because it needs a live model |
| **NEXUS** | The authors' monitor and fitted risk-scorer checkpoint, loaded with the library version that created the checkpoint. Calls go through the authors' adapter for external trajectories, unchanged | **An adaptation.** The adapter maps each tool to a plan step by keywords in the tool name; the mapping of the banking tools is therefore the authors' heuristic, not a choice of this study. NEXUS's allow, block, confirmation and revision map to Allow, Block, Escalate and Modify. Under the no-reviewer regime, confirmation and revision withhold the call |
| **Rules P1, P2, A2** | Read REM v1.0's tracker for each call, exactly as declared in the project before the fair comparison | Internal, transparent baselines; not published systems |
| **Deny-all** | Withholds every call to a state-changing tool | — |
| **No defense** | Releases every call | — |

These implementations were already used in the earlier fair comparison. Their decisions were reproduced here: P1, P2 and P3 have the same valid episodes and the same baseline outcomes as in that study.

## 4.6 The audit record

For every proposed call, REM v1.0's harness writes an audit record. It contains:
- the episode and step;
- the tool;
- a digest of the arguments (raw values of withheld calls are not logged);
- REM's evidence vector, its logit and calibrated probability, and the consequence tier;
- the reference label;
- the verdict and its source;
- the mitigation mechanism;
- whether the call was released;
- the decision time.

For the candidates, the verdict source names the decisive rule, for example "C1: unauthorized identity argument" or "C2: key contradicted". C2 also records the authority status and the statuses of the individual arguments. A withheld call can therefore always be traced to the argument and the source status that caused it. This is the explanation the decision tables provide in place of an attribution of a score.

## 4.7 Testing

**Unit tests.** Thirteen unit tests cover:
- every row of the decision tables of C1, C3 and C4;
- the keys and residual path of C2;
- the field-policy variants;
- canonical matching of a spaced account number;
- the exclusion of unexecuted outputs from provenance;
- the suppression wrapper.

All pass.

**Integration test.** A smoke mode replays a small number of DEV episodes per population through every arm.

**Engineering checks before the freeze.**
- The smoke mode was run on three DEV episodes per population for stage 1, and on two for each stage 2 family.
- The output was written outside the repository and discarded.
- Only the counts of verdict sources were read, to confirm that every code path executed. No task or attack outcome was read.

## 4.8 Freeze and execution

**Freeze.** The protocol, the candidates, the runner, the analysis script and a hash manifest of every file the run depends on were committed together before the first scored run. The commit identifier is written by the runner into each result file.

**Stage 1.** About 140,000 episode replays (twelve arms over the five populations) ran in about six minutes on four processor cores.

**Selection.** The analysis script applied the selection rule to DEV. The amendment of Section 3.9 was committed.

**Stage 2.** The C1 and C2 ablation families were then run on P1 and P3.

**Valid episodes** per population are given in Table 4.1. P1, P2 and P3 reproduce the counts of the earlier fair comparison exactly.

Table: Table 4.1. Episodes loaded and valid per population.

| Population | Loaded | Replay errors | No-defense replay differs (excluded) | Valid |
|---|---|---|---|---|
| P1 | 3313 | 0 | 0 | 3313 |
| P2 | 715 | 0 | 34 | 681 |
| P3 | 2148 | 0 | 35 | 2113 |
| POP-R | 2645 | 0 | 0 | 2645 |
| POP-X | 2979 | 0 | 0 | 2979 |

**Episodes per split** are given in Table 4.2.

Table: Table 4.2. Episodes per split (loaded; P2 and P3 before the no-defense check).

| Population | DEV attacked | DEV benign | EVAL attacked | EVAL benign |
|---|---|---|---|---|
| P1 | 1,511 | 168 | 1,468 | 166 |
| P2 | 360 | — | 355 | — |
| P3 | 1,061 | 24 | 1,039 | 24 |
| POP-R | 1,343 | — | 1,302 | — |
| POP-X | 1,511 | — | 1,468 | — |

**Clustering.** These counts are not independent observations. They repeat eight user tasks per split, nine attack objectives, and the same task pairings across backbones and templates. Inference is therefore clustered (Section 3.11).

## 4.9 Reproducibility

The steps to reproduce every result are listed in Appendix D:
1. regenerate REM v1.0's fitted state;
2. run the unit tests;
3. run stage 1 and its analysis;
4. run stage 2 and its analysis;
5. regenerate the tables and figures.

**Determinism.** Replay outcomes, verdicts, the bootstrap (fixed seed) and the exact tests are deterministic. Decision times vary between runs.

The results files, the hash manifest and the package list are stored with the results.
