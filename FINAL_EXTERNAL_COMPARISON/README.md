> **Status (30 Nov 2026).** Historical stage 3. The selected D1 is the decision engine of the frozen final architecture REM_ADV (`../REM_ADV_FINAL_ARCHITECTURE_FREEZE/`). Results here are unchanged.

# Fair comparison against published defense frameworks

**Scope.** This directory holds the principal evaluation of the final algorithm against published defenses. Nothing outside it was modified: REM v1.0, the final study, the DiD review, the thesis and the recorded runs are unchanged.

**Evidence.**
- Track A: offline NO-ADAPT replay of the same recorded episodes.
- Track B: the AgentDojo authors' own recorded live defense runs, re-evaluated.
- AgentDojo 0.1.35, banking v1. Development evidence. No model calls.

**Protocol.** Frozen in commit `9785020` before scoring (`05_UNIFIED_EXPERIMENTAL_PROTOCOL.md`, `protocol/MANIFEST.sha256`).

**Amendment.** One post-hoc amendment, **AM-E1**: direct re-application of the recorded runs, because the replay harness mis-handles the tool filter's recorded LLM step. It is disclosed in files 06 and 07. The frozen tool-filter result is withdrawn.

**Outcome.**
- **D1 is selected** by the declared rules R1–R3.
- **Supported:** D1 has lower corrected attack success than spotlighting, repeat user prompt and NEXUS.
- **No supported difference** from CaMeL's policy layer, the PI detector or the tool filter.
- CaMeL (full system), MELON, Task Shield and LLM-policy Progent are literature-only here.

## Reports

| File | Content |
|---|---|
| 01_PUBLISHED_FRAMEWORKS_VERIFICATION.md | Papers, authors, status, repositories, versions, mechanisms |
| 02_EXTERNAL_BASELINE_FEASIBILITY_MATRIX.md | Classes A, B, C |
| 03_AGENTDOJO_CORRECTED_METRIC_REPORT.md | The defect, M1/M2/M3, the audit |
| 04_EXTERNAL_BASELINES_IMPLEMENTATION_REPORT.md | Code, versions, deviations |
| 05_UNIFIED_EXPERIMENTAL_PROTOCOL.md | The frozen protocol and selection rules |
| 06_EXTERNAL_COMPARISON_RESULTS.md | Track A, Track B (frozen and AM-E1), literature-only comparators |
| 07_STATISTICAL_ANALYSIS.md | Primary family with Holm, AM-E1 sensitivity, secondary results |
| 08_FINAL_ALGORITHM_SELECTION.md | Rule check, the selected algorithm, permitted claims |
| 09_SCIENTIFIC_CONTRIBUTION_AND_NOVELTY.md | What is and is not new |
| 10_THESIS_INTEGRATION_RECOMMENDATIONS.md | Decisions T1–T6, chapter plan, [PD] research questions |

## Reproduction (repository root)

```
/home/user/venvs/rem_fair/bin/python -m pytest FINAL_EXTERNAL_COMPARISON/tests
PILOT_RESULTS_DIR=/home/user/work/pilot_final PYTHONHASHSEED=0 PROGENT_REPO=/home/user/sunblaze-ucb/progent \
  PROGENT_UPSTREAM=/home/user/upstream/progent_3e79753 NEXUS_REPO=/home/user/eliashossain001/nexus \
  /home/user/venvs/rem_fair/bin/python FINAL_EXTERNAL_COMPARISON/code/run_external.py          # frozen run
/home/user/venvs/rem_fair/bin/python FINAL_EXTERNAL_COMPARISON/code/analyse_external.py         # frozen analysis
PILOT_RESULTS_DIR=/home/user/work/pilot_final /home/user/venvs/rem_fair/bin/python FINAL_EXTERNAL_COMPARISON/code/amend_e1_recorded_direct.py   # AM-E1 (post-hoc)
/home/user/venvs/rem_fair/bin/python FINAL_EXTERNAL_COMPARISON/code/analyse_amend_e1.py         # AM-E1 analysis
```

**External repositories.** CaMeL must be cloned to `/home/user/google-research/camel-prompt-injection` at `f083b6b`. The other repositories' commits are listed in `protocol/MANIFEST.sha256`.
