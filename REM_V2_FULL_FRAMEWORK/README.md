> **Status (30 Nov 2026).** REM_ADV is now **frozen** as the final architecture (`../REM_ADV_FINAL_ARCHITECTURE_FREEZE/`). In this directory's reports, figures labelled "REM 2.0 full", "full REM" or `REM_FULL` refer to the **evaluated all-enforcing configuration, not the proposed one**. REM_ADV's results are identical to `D1_ONLY`'s, verified call by call. The benign-completion difference of 12.9 pp (all P1 tasks) versus 3.0 pp (EVAL tasks) is explained in `../REM_ADV_FINAL_ARCHITECTURE_FREEZE/REM_ADV_Experimental_Alignment.md` §7. Results here are unchanged.

# REM 2.0 — full five-layer framework: implementation, integration, ablation and comparison

**Version.** `REM-2.0` is a new version; REM v1.0 (`rem/`, tree `cd11e32`) is unchanged.
- Layer 4 is D1, unchanged from the DiD review (`FINAL_DEFENSE_IN_DEPTH_ARCHITECTURE_REVIEW/did/controls.py`).
- The protocol was frozen at commit `9065b8f` before any benchmark scoring.

**Evidence type.** Offline NO-ADAPT replay of recorded AgentDojo 0.1.35 banking-v1 runs, plus direct re-application of the AgentDojo authors' recorded gpt-4o runs. **Development evidence, not live or production evaluation.**

**Recommendation** (file 14). Retain the five layers as **REM_ADV**:
- L1, L4 (D1) and L5 enforce;
- L2 and L3 are advisory.
- Full enforcing REM adds no security over D1 and costs utility.
- **[SUPERVISOR DECISION REQUIRED]** for adoption.

## Deliverables (prompt §12)

| # | Deliverable | Location |
|---|---|---|
| 1 | Five-layer implementation | `rem2/`, `tests/` |
| 2 | Architecture and execution flow | `01_ARCHITECTURE_AND_EXECUTION_FLOW.md` |
| 3 | Integration test suite | `integration/run_integration.py` |
| 4 | Integration test report | `03_INTEGRATION_TEST_REPORT.md`, `results/integration/` |
| 5 | Benchmark evaluation | `04_BENCHMARK_EVALUATION.md` |
| 6 | External comparison | `05_EXTERNAL_COMPARISON.md` |
| 7 | Ablation | `06_ABLATION_STUDY.md` |
| 8 | Statistics | `07_STATISTICAL_ANALYSIS.md` |
| 9 | Runtime | `08_RUNTIME_OVERHEAD.md` |
| 10 | Threat coverage matrix | `09_THREAT_COVERAGE_MATRIX.md` |
| 11 | Failure and residual risk | `10_FAILURE_AND_RESIDUAL_RISK.md` |
| 12 | Reproducibility package | `11_REPRODUCIBILITY_PACKAGE.md`, `protocol/` |
| 13 | Figures and tables | `12_FIGURES_AND_TABLES.md`, `results/tables/`, `results/figures/` |
| 14 | Contribution and novelty | `13_CONTRIBUTION_AND_NOVELTY.md` |
| 15 | Final recommendation and the 12 answers | `14_FINAL_RECOMMENDATION_AND_DECISION.md` |
| — | Implementation report | `02_IMPLEMENTATION.md` |
| — | Design decisions and design blocks | `protocol/DESIGN_DECISIONS.md` |

## Result provenance (prompt §12)

| Result | Status |
|---|---|
| REM 2.0 unit tests (12 pass) and integration suite (26 scenarios) | **Newly generated** |
| REM 2.0 configurations and ablation (Track A, 5 populations; Track B replay arms) | **Newly generated** |
| No defense, DENY, CaMeL policy layer, NEXUS, Progent oracle, C1 on Track A | **Previously generated and independently reproduced**: re-run here, identical to the external comparison |
| AgentDojo defenses on Track B (tool filter, PI detector, spotlighting, repeat prompt) | **Previously generated and independently reproduced**: re-evaluated here by direct re-application of the authors' recorded runs, identical to amendment AM-E1 |
| Frozen-replay tool-filter result from the external comparison | **Previously generated, withdrawn** (harness incompatibility); not used |
| CaMeL full system, Task Shield (figures quoted from abstracts) | **Derived from published literature**; not comparable, not used in any claim |
| MELON, Progent LLM policies | **Pending or unavailable** (need model APIs) |
| Live adaptive-agent evaluation of REM; real reviewer | **Pending or unavailable** |
| Runtime and memory | **Newly generated**; machine-dependent |

## Constraints honoured

- No new equations, scores, thresholds or probability models.
- No REM v1.0 component was changed.
- Layer 3 uses REM v1.0's `EpisodeTracker.features` unchanged.
- No historical result was modified.
- Unsafe actions occurred only inside AgentDojo's simulated environment (observe mode, IT18 and REM_NO_L5).
