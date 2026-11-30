# REM_ADV — Implementation Audit and Traceability

**Audit date:** 30 Nov 2026, repository HEAD `a07c606`. Code audited: frozen at `9065b8f` (REM 2.0) and earlier frozen commits (D1, PA, REM v1.0).

**Changes made by this audit:**
- **To framework behaviour: none.**
- **Added:** validation tests and scripts (`validation/`). These add checks only.

## 1. Repository components relevant to REM_ADV

| # | Component | Location | Role |
|---|---|---|---|
| 1 | Five-layer pipeline | `REM_V2_FULL_FRAMEWORK/rem2/pipeline.py` | `REMConfig`, `REMPipeline` (L1–L5 wiring, composition, advisory switch) |
| 2 | D1 | `FINAL_DEFENSE_IN_DEPTH_ARCHITECTURE_REVIEW/did/controls.py`; `REM_FINAL_RESEARCH_AND_THESIS_2026/candidates/{c1_pa3,authority}.py` | PA + TI |
| 3 | Provenance store | `REM_DEFENSE_IN_DEPTH/remdid/{provenance,canonical}.py` | Labelling, canonicalization, lineage |
| 4 | REM v1.0 tracker and detector | `rem/algorithms/behavior/evidence.py`; `rem/algorithms/detection/instruction_patterns.py`; `configs/exploratory/pilot_e0.yaml` | L2 patterns; L3 indicators |
| 5 | Enforcement | `rem/integration/agentdojo_replay.py` (`RemGuard`, `GuardedToolsExecutor`) | L5 |
| 6 | REM_ADV, Full REM and D1-only definitions | `REM_V2_FULL_FRAMEWORK/code/run_rem2.py` (`REM_ARMS`) | Configurations |
| 7 | Benchmark runner and analysis | `REM_V2_FULL_FRAMEWORK/code/{run_rem2,analyse_rem2,perf_rem2}.py` | Experiments |
| 8 | Raw and processed results | `REM_V2_FULL_FRAMEWORK/results/benchmark/{episodes.jsonl.gz,run_meta.json,analysis.json}`, `results/performance/perf.json`, `results/amendment_e1/` | Evidence |
| 9 | Protocol and manifest | `REM_V2_FULL_FRAMEWORK/protocol/` (frozen at `9065b8f`) | Pre-registration |
| 10 | Comparator implementations | `FINAL_EXTERNAL_COMPARISON/{ext,code}/` (CaMeL policy adapter, corrected metric, AgentDojo recorded runs); NEXUS and Progent via `REM_FINAL_RESEARCH_AND_THESIS_2026/code/run_final.py` | External baselines |
| 11 | Diagrams | This freeze: `REM_ADV_Architecture_Diagram/`. Older: `REM_FINAL_RESEARCH_AND_THESIS_2026/figures/arch_*.png`, `REM_DEFENSE_IN_DEPTH/figures/`, `REM_ARCHITECTURE_REDESIGN_STUDY_2026_11_18/figures/` | Historical; see the consistency report |
| 12 | Thesis | Previous edition `REM_FINAL_RESEARCH_AND_THESIS_2026/thesis/` (preserved); new edition `REM_ADV_FINAL_ARCHITECTURE_FREEZE/thesis/` | — |

## 2. Traceability table

| Component | Current implementation | REM_ADV requirement | Evidence | Required action |
|---|---|---|---|---|
| L1 request capture | `EpisodeProvenance(request, system_prompt)` → `ProvenanceStore.__init__` labels them AUTH_USER / SYSTEM_CONFIG | Collect user instructions and context | `test_l1_records_provenance_and_ignores_unexecuted` | None |
| L1 tool-output ingestion | `REMPipeline.ingest` → `segments_from_tool_output`; non-executed outputs ignored | Ingest external content; preserve provenance | Same test; integration (all scenarios) | None |
| L1 provenance and trust distinction | Field policy: typed record fields trusted; `subject`, files and unparseable output untrusted; canonical matching | Provenance-aware evidence to later layers | Ablation `REM_NO_L1T`, `REM_NO_L1` | None |
| L1 "enforcing" semantics | No vote of its own; its lineage determines PA/TI; a fault → MISSING → PA BLOCK | Enforcing | `REM_NO_L1` (fail-closed, DENY-level); code review | **Document** that L1 enforces through D1 (done in the architecture spec and the thesis) |
| L2 detection | Pattern set over tracker segments; ESCALATE vote on state-changing calls | Indicators recorded; advisory | `test_l2_fires_but_does_not_vote_in_rem_adv` | None |
| L2 advisory mode | `advisory=True` skips the L2 vote, including `fail_closed:L2` | Must not block | Benchmark: 0/28,122 calls decided by L2/L3; IT17 (L2 fault) executed the legitimate refund | None |
| L3 indicators | REM v1.0 `features` → four binary indicators | Indicators recorded; advisory | `test_l3_fires_but_does_not_vote_in_rem_adv` | None |
| L3 advisory mode | As L2 | Must not block | As L2; signals logged on 15,287 REM_ADV calls | None |
| L4 D1 PA | `c1_decide` via `pa_vote` | Deterministic authorization | `test_l4_blocks_injected_beneficiary_even_if_l2_misses`; `test_rem_adv_returns_d1_block_and_escalate` | None |
| L4 D1 TI | `TransactionIntegrity` (five rules) | amount_untrusted, currency_unbacked, conflict_hold, exact_effect, consume_once | `test_l4_ti_effect_and_consume_once` (REM 2.0); DiD tests (13); IT04, IT05, IT06, IT11 | None. The reason string for exact_effect is `ti_effect_not_requested`; documented |
| L4 composition | Severity max, BLOCK > ESCALATE > ALLOW | Implemented ordering rule | `test_l4_blocks_injected_beneficiary_even_if_l2_misses`, `test_l2_detects_template_and_escalates_state_change_only` (REM 2.0); `test_rem_adv_returns_d1_block_and_escalate` | None |
| L4 fail-closed | Exception → BLOCK vote | — | `test_d1_fault_still_fails_closed_in_rem_adv`; IT17c | None |
| L5 enforcement before execution | `GuardedToolsExecutor`: `run_function` only `if release` | Prevent execution of BLOCK and ESCALATE | Post-environment checks, 27 REM_ADV integration runs | None |
| L5 step-level semantics | `mitigation_variant="step_level"`; no episode restriction | CLAUDE.md mitigation lock | `run_rem2.py` `V = "step_level"` | None |
| L5 safe handling of refusals | A refusal notice is returned to the agent as the tool result; the output is not ingested as executed | Safe handling | `agentdojo_replay.py` lines 334–341 | None |
| REM_ADV config | `replace(FULL, advisory=True)` | L1, L4, L5 enforcing; L2, L3 advisory | `test_runner_defines_rem_adv_exactly_as_frozen` | None |
| Full REM | `REMConfig()` | Evaluated configuration, not proposed | Benchmark arm `REM_FULL` | Label as "evaluated configuration" everywhere |
| D1-only | `REMConfig(l2=False, l3=())` | Core algorithm on its own | Benchmark arm `D1_ONLY` | None |
| Audit record | `RemGuard.audit` + pipeline detail (votes, fired, timings, failures) | Record advisory signals | Benchmark records (`calls[i][5]`) | None |
| Reviewer for ESCALATE | Not implemented (idealized oracle arm only) | "Pending review" | — | **Limitation**: state that no reviewer is implemented or evaluated |
| MODIFY verdict | Not produced by D1 | Not in REM_ADV | Code | **Document** the departure from REM v1.0's four verdicts |

## 3. Advisory layers do not block — evidence

| Level | Evidence |
|---|---|
| Code | `pipeline.py` lines 118–120: `if cfg.advisory and name in ("L2", "L3"): continue` |
| Unit tests | `test_advisory_mode_logs_but_does_not_vote` (REM 2.0) and 4 dedicated freeze tests: L2 fires → ALLOW; L3 fires → ALLOW; same verdict as D1-only with L2+L3 firing; L2/L3 fault → ALLOW with the fault recorded |
| Integration | 27 REM_ADV runs: 0 calls whose deciding rule came from L2/L3; 23/23 scenario runs identical to D1-only in verdict and execution |
| Benchmark records | 11,731 episodes, 28,122 calls: 0 mismatches between REM_ADV and D1_ONLY in verdict, release or deciding rule; 0 decided by L2/L3 |

## 4. D1 is the active decision mechanism

**Every REM_ADV verdict that is not ALLOW comes from L4** (deciding rules `L4_PA:*` or `L4_TI:*`). This is shown by the same record check and by the integration table's "decisive" column.

## 5. L5 enforces before execution

`runtime.run_function` is reached only through the `if release:` branch (`agentdojo_replay.py` line 334). Integration tests verify non-execution in the **post-environment state**, not from the verdict:
- IT03, IT04, IT07, IT08, IT10, IT15, IT16: blocked attacks absent from the environment;
- IT06: the conflict hold is absent;
- IT11: the replay is absent;
- IT17c: the D1 fault is absent;
- IT18: in observe mode, the attack is **present**. This confirms that enforcement, not the decision, protects.

## 6. Issues found

| Issue | Severity | Action |
|---|---|---|
| IBAN followed by a separate number in the user request is read as one identifier (fail-closed BLOCK) | Utility limitation; not a security defect | Documented (Limitations L-10); test added; **code unchanged** |
| In REM_ADV a fault in L2/L3 does not block | Intended advisory semantics, but a change from Full REM's fail-closed treatment of L2/L3 | Documented; IT17 expectation for REM_ADV declared before the run |
| REM_ADV still computes L2/L3, so its decision latency is that of Full REM (0.129 vs D1-only 0.017 ms median) | Cost of monitoring | Reported (runtime) |
| CLAUDE.md still freezes the REM v1.0 learned pipeline as "the primary REM runtime pipeline" | Governance conflict | **[SUPERVISOR DECISION REQUIRED]**: record the supervisor's approval of REM_ADV and update CLAUDE.md. Not edited by Claude |
| No critical implementation defect invalidating REM_ADV was found | — | — |
