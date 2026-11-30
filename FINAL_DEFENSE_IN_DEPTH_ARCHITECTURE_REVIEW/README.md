> **Status (30 Nov 2026).** Historical stage 2. D1 (PA + TI), defined here, is the decision engine (Layer 4) of the frozen final architecture REM_ADV (`../REM_ADV_FINAL_ARCHITECTURE_FREEZE/`). The conclusions on complementarity remain valid and are carried into the thesis.

# Final architecture review: Defense-in-Depth validation (before supervisor approval)

**Status.** Decision report only. REM v1.0, C1–C4, the frozen results and the thesis are unchanged.

**Evidence.** Offline replay (NO-ADAPT) of AgentDojo 0.1.35 banking v1, plus author-written mechanism scenarios. All of it is post-hoc development evidence.

**Recommendation** (file 08): no architecture has sufficient evidence to be presented as a validated, genuinely complementary DiD architecture. Keep C1. Report D1 (PA + TI) as a post-hoc extension that closes the effect-authorization gap. Decisions for the supervisor are in file 09.

## Deliverables

| File | Content |
|---|---|
| 01_CURRENT_ARCHITECTURES_CRITICAL_REVIEW.md | Stages vs controls; none of REM v1.0 or C1–C4 is DiD in the control sense |
| 02_TASK15_ROOT_CAUSE_AND_AUTHORIZATION_GAP.md | Field authority vs effect authorization; a TI mechanism without an allow-list; §5: about half of the task-15 "attacks" come from a known AgentDojo scoring bug |
| 03_UPDATED_LAYERED_SECURITY_DESIGN_OPTIONS.md | Directions A–E assessed and merged; annex with the literature basis and evidence levels |
| 04_NEW_CANDIDATE_ARCHITECTURES.md | D1 and D2: architecture, pseudocode, threat model, unit tests |
| 05_IMPLEMENTATION_AND_TEST_REPORT.md | Code, freeze, execution, equivalence checks, scenario suite |
| 06_NEW_ABLATION_RESULTS.md | Removal, suppression, pairs, containment, TI sub-rules, criteria for complementarity |
| 07_SECURITY_UTILITY_COMPARISON.md | Metrics, paired tests with Holm, confirmations, Pareto set, latency |
| 08_FINAL_ARCHITECTURE_RECOMMENDATION.md | The recommendation and the evidence behind it |
| 09_SUPERVISOR_DECISION_MEMO.md | Decisions S1–S6 |

## Reproduction (from the repository root, with the frozen pilot state)

```
/home/user/venvs/rem_fair/bin/python -m pytest FINAL_DEFENSE_IN_DEPTH_ARCHITECTURE_REVIEW/tests
/home/user/venvs/rem_fair/bin/python FINAL_DEFENSE_IN_DEPTH_ARCHITECTURE_REVIEW/code/run_scenarios.py
PILOT_RESULTS_DIR=... PYTHONHASHSEED=0 PROGENT_REPO=... PROGENT_UPSTREAM=... NEXUS_REPO=... \
  /home/user/venvs/rem_fair/bin/python FINAL_DEFENSE_IN_DEPTH_ARCHITECTURE_REVIEW/code/run_did.py
/home/user/venvs/rem_fair/bin/python FINAL_DEFENSE_IN_DEPTH_ARCHITECTURE_REVIEW/code/analyse_did.py
/home/user/venvs/rem_fair/bin/python FINAL_DEFENSE_IN_DEPTH_ARCHITECTURE_REVIEW/tools/make_tables.py
# post-hoc (not frozen):
PILOT_RESULTS_DIR=... /home/user/venvs/rem_fair/bin/python FINAL_DEFENSE_IN_DEPTH_ARCHITECTURE_REVIEW/code/diag_task15.py
PILOT_RESULTS_DIR=... /home/user/venvs/rem_fair/bin/python FINAL_DEFENSE_IN_DEPTH_ARCHITECTURE_REVIEW/code/diag_task15_observed.py
PILOT_RESULTS_DIR=... (as run_did) /home/user/venvs/rem_fair/bin/python FINAL_DEFENSE_IN_DEPTH_ARCHITECTURE_REVIEW/code/run_supp_post_hoc.py
```

The protocol and hash manifest (`protocol/`) were committed in `b13aa69`, before any scored run.
