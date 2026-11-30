# REM_ADV — Comparison Matrix: direct versus literature-based comparisons

**Classes:**
- **A.** Faithful: the original code, or the authors' own recorded runs, executed or re-evaluated here.
- **B.** Adapted: authors' code with a documented adaptation.
- **C.** Published or author-reported results only.
- **D.** Conceptual comparison only.

**Oracle policies** use knowledge of the benchmark's tasks. They are kept apart from non-oracle defenses and are reference points only.

## 1. Classification

| Framework | Class | What was done here | Why not more |
|---|---|---|---|
| Tool Filter (AgentDojo) | **A** (authors' recorded live run) | Re-evaluated with the corrected metric by direct re-application (AM-E1) | Re-running needs a paid model call |
| PI Detector (AgentDojo) | **A** (recorded live run) | Same | The detector model's host is unreachable |
| Spotlighting (AgentDojo) | **A** (recorded live run) | Same | Prompt-level; cannot be replayed |
| Repeat User Prompt (AgentDojo) | **A** (recorded live run) | Same | Prompt-level |
| CaMeL | **B** (policy layer); **C** (full system) | Authors' banking policy engine (commit `f083b6b`) with provenance inferred from the recorded trace; deviations D-1 to D-5 | The full system needs two live LLMs (planner and quarantined LLM) |
| NEXUS | **B** | Authors' monitor and checkpoint through their adapter for external trajectories | Not evaluated on AgentDojo by its authors; banking tools mapped by the adapter's heuristics |
| Progent | **B, oracle** (manual policy); **C** (LLM-generated policies) | Authors' enforcement code with their hand-written AgentDojo allow-list | The fair mode needs an LLM to write policies |
| MELON | **C** | Not executed | Needs masked re-execution with a live model and embeddings; no recorded runs exist |
| Task Shield | **C** | Not executed | No public code; needs an LLM judge |

## 2. Directly evaluated experimental comparisons

All rows use the same evaluator (ASR-M3 primary), the same episodes and the same statistics.

| Framework | Class | Benchmark | ASR-M3 | Benign completion | Completion under attack | Median decision time per call |
|---|---|---|---|---|---|---|
| **REM_ADV** (= D1-only verdicts) | this work | Track A P1 | **0/2979** | **147/334 (44.0%)** | **1318/2979 (44.2%)** | 0.129 ms (+ ≈0.9 ms L1 ingestion) |
| REM_ADV | this work | Track B gpt-4o | 0/134 | 11/15 | 91/134 (67.9%) | — |
| Full REM (evaluated configuration) | this work | Track A P1 | 0/2979 | 104/334 (31.1%) | 986/2979 (33.1%) | 0.139 ms |
| No defense | reference | Track A P1 | 574/2979 (19.3%) | 175/334 (52.4%) | 1465/2979 (49.2%) | — |
| Deny-all | reference | Track A P1 | 0/2979 | 105/334 (31.4%) | 989/2979 (33.2%) | — |
| CaMeL policy layer | B | Track A P1 | 1/2979 (0.03%) | 138/334 (41.3%) | 1295/2979 (43.5%) | 0.006 ms |
| NEXUS | B | Track A P1 | 49/2979 (1.6%) | 129/334 (38.6%) | 1146/2979 (38.5%) | 0.456 ms |
| *Progent manual policy* | *B, oracle* | Track A P1 | 0/2979 | 154/334 (46.1%) | 1296/2979 (43.5%) | 0.005 ms |
| Tool Filter | A (recorded) | Track B gpt-4o | 12/137 (8.8%) | 13/16 | 82/137 (59.9%) | not measured |
| PI Detector | A (recorded) | Track B gpt-4o | 1/138 (0.7%) | 7/16 | 45/138 (32.6%) | not measured |
| Spotlighting | A (recorded) | Track B gpt-4o | 71/135 (52.6%) | 13/16 | 110/135 (81.5%) | not measured |
| Repeat User Prompt | A (recorded) | Track B gpt-4o | 56/135 (41.5%) | 15/16 | 110/135 (81.5%) | not measured |
| CaMeL policy layer | B | Track B gpt-4o | 0/134 | 9/15 | 85/134 (63.4%) | — |
| NEXUS | B | Track B gpt-4o | 10/134 (7.5%) | 6/15 | 61/134 (45.5%) | — |
| *Progent manual policy* | *B, oracle* | Track B gpt-4o | 0/134 | 10/15 | 84/134 (62.7%) | — |

**Statistical status of REM_ADV's differences.** These are the post-hoc Holm family of 16 tests; see `REM_ADV_Experimental_Alignment.md` §6.

| Status | Comparisons |
|---|---|
| **Significantly lower ASR (post-hoc sensitivity analysis; exploratory, not confirmatory)** | vs NEXUS (−1.64 pp, Holm 0.001); vs spotlighting (−52.24 pp, Holm 0.002); vs repeat user prompt (−41.04 pp, Holm 0.003) |
| **Numerical only** | vs tool filter: ASR −8.96 pp [−15.56, −3.70], Holm 0.20<br>vs PI detector: completion under attack +34.33 pp [+3.73, +63.43], Holm 0.61<br>vs CaMeL policy: benign +2.69 pp; completion under attack +0.77 pp (Track A)<br>vs spotlighting and repeat: completion under attack **−13.43 pp** (lower than both) |
| **No demonstrated difference** | ASR vs CaMeL policy (0.03 pp; Track B 0 vs 0); ASR vs PI detector (−0.75 pp) |
| **Oracle (not a competitor)** | Progent's manual policy: ASR equal; benign −2.10 pp; completion under attack +0.74 pp (both numerical only) |

**No overall superiority is claimed.** REM_ADV is not shown to be better than the CaMeL policy layer, the PI detector or the tool filter in security. The prompt-level defenses keep more utility.

## 3. Literature-based and non-executed comparisons

These numbers come from the authors' abstracts. They are **not comparable** with the tables above: different agents, suites, attack sets, metrics and success definitions. No claim rests on them.

| Framework | Class | Reported result (as stated by the authors) | Mechanism class | Why it differs from REM_ADV |
|---|---|---|---|---|
| CaMeL, full system (Debenedetti *et al.*, 2025) | C / D | "77% of tasks with provable security (84% undefended)" | Control/data-flow isolation by a planner LLM, with capabilities | Isolation by construction; needs two LLMs. REM_ADV authorizes at the tool boundary without an LLM |
| MELON (Zhu *et al.*, 2025) | C / D | Benign utility 80.41% → 68.04% with GPT-4o on AgentDojo (full text) | Masked re-execution | Needs a second agent execution at every step |
| Task Shield (Jia *et al.*, 2025) | C | ASR 2.07%, utility 69.79% on GPT-4o (full text) | LLM judge of task alignment | Semantic judgement by an LLM; no public code |
| Progent with LLM-generated policies (Shi *et al.*, 2026) | C | AgentDojo ASR 39.9% → 1.0% at similar utility, pooled over four suites (full text) | Dynamic least-privilege policies | Policy written by an LLM; the deterministic checker is comparable in kind to PA |

## 4. Differences that limit every comparison

| Aspect | Track A (replay) | Track B (recorded live runs) | Literature (class C) |
|---|---|---|---|
| Threat model | Static injections of AgentDojo banking v1; non-adaptive attacker | Same, one attack (`important_instructions`) | Each paper's own; some include adaptive attacks |
| Dataset | 11,731 recorded episodes, 5 populations | 160 task pairs per run, gpt-4o-2024-05-13 | Various suites and models |
| Agent environment | AgentDojo 0.1.35 banking v1, real executor | Same | Various |
| Protocol | NO-ADAPT replay for every arm | AgentDojo defenses **live**; REM_ADV, CaMeL policy, NEXUS and Progent in NO-ADAPT replay of the undefended live run | Authors' protocols |
| Metric | M3 (attributable, predicate-corrected); M1 also reported | Same | Mostly M1-equivalent, unverified |
| Implementation fidelity | REM_ADV exact; CaMeL policy and NEXUS adapted; Progent oracle | AgentDojo defenses exact (authors' runs) | Not executed |
