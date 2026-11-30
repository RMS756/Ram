# REM_ADV — Final Architecture Specification (authoritative)

**Status:** FROZEN, 30 November 2026, on the user's explicit architectural decision. This document is the authoritative description of the final proposed framework.

**Framework.** *Runtime Evaluation and Mitigation (REM): A Five-Layer Runtime Security Framework for Financial AI Agents Against Indirect Prompt Injection*, in its final configuration **REM_ADV**.

**Thesis title.** Unchanged: *Runtime Evaluation and Mitigation (REM): A Security Framework for Financial AI Agents*.

**Source of truth.** The code below, unchanged since the REM 2.0 protocol freeze (commit `9065b8f`). It is verified by the tests and record checks in `validation/`. Where any older document disagrees with this file, this file and the code govern (see `REM_ADV_Thesis_Consistency_Report.md`).

**Terminology note (corrected 30 Nov 2026, final scientific correction audit).** REM_ADV is the **Advisory Configuration**: the suffix ADV stands for the advisory operation of Layers 2 and 3 (`REMConfig(advisory=True)`), as in the code. The earlier expansion "Advanced Configuration" is withdrawn by the user's instruction. Layer 1 supplies evidence, Layer 4 (D1) decides, and Layer 5 enforces; "enforcing" for Layer 1 below means "on the enforcement path as the evidence supplier", not that Layer 1 issues verdicts.

---

## 1. Terms

| Term | Meaning |
|---|---|
| **REM** | The overall five-layer runtime security framework |
| **D1** | The deterministic runtime decision algorithm implemented in Layer 4: provenance authorization (PA) plus transaction integrity (TI) |
| **REM_ADV** | The final operational configuration of REM. L1, L4 and L5 are enforcing; L2 and L3 are advisory. It is **not** a sixth layer and **not** a separate framework |
| **Full REM** (`REM_FULL`) | The evaluated configuration in which all five layers are enforcing (L2 and L3 vote ESCALATE). Retained as an experimental configuration; **not** the proposed architecture |
| **D1-only** (`D1_ONLY`) | L1 + L4 + L5, with L2 and L3 not computed. The core algorithm on its own |
| **REM v1.0** | The original, frozen REM (ridge logistic regression → Platt calibration → expected-loss verdict). Retained unchanged as the historical baseline |
| **Enforcing** | The layer's output is on the path that decides whether the current tool call executes |
| **Advisory** | The layer is computed, and its signals and faults are written to the audit record. It never contributes a vote to the verdict |

## 2. Configuration (exact)

```python
# REM_V2_FULL_FRAMEWORK/code/run_rem2.py
FULL    = REMConfig()                       # l1="full", l2=True, l3=all four indicators, l4=True, l5="enforce",
                                            # advisory=False, reviewer="none", ti_rules=all five
REM_ADV = replace(FULL, advisory=True)      # the final configuration
```

The validation test `test_runner_defines_rem_adv_exactly_as_frozen` asserts this definition.

| Field | REM_ADV value | Meaning |
|---|---|---|
| `l1` | `"full"` | Field-level provenance with the declared trust policy |
| `l2` | `True` | Detection computed |
| `l3` | `beh2_repeat, beh3_priv_escalation, beh4_transition, act3_sensitive_egress` | All four indicators computed |
| `l4` | `True` | D1 active |
| `ti_rules` | `amount_untrusted, currency, conflict_hold, exact_effect, consume_once` | All five TI rules |
| `l5` | `"enforce"` | Verdicts applied before execution |
| `advisory` | `True` | L2 and L3 votes, including their fault votes, are skipped in the composition |
| `reviewer` | `"none"` | ESCALATE withholds the call; no reviewer was evaluated |

## 3. The five layers

### Layer 1 — Input and Context (ENFORCING)

| Item | Specification |
|---|---|
| Inputs | The verbatim user request; the system prompt; every tool output, with its tool name and whether it was executed |
| Processing | Every executed output is parsed into labelled segments. **Trusted:** the request (authenticated user), the system configuration, and typed fields of the user's own banking records. **Untrusted:** the free-text `subject` field, file contents (`read_file`), and any output that cannot be parsed. Non-executed outputs are ignored. IBANs, amounts, identifiers and short texts are canonicalized for matching |
| Output | A provenance store queried by Layer 4: the lineage status of a value is trusted-only, untrusted-only, mixed, missing or unparseable. Layer 1 also keeps REM v1.0's episode tracker, which Layers 2 and 3 read |
| Mode | **Enforcement path (evidence supplier).** Layer 1 does not authorize or block anything and casts no vote of its own. Its output is the evidence from which D1 computes its verdicts, and a fault in it makes later identity arguments *missing*, which D1 blocks (fail-closed) |
| Code | `rem2/pipeline.py` `REMPipeline.ingest` (lines 75–81); `candidates/authority.py` `EpisodeProvenance`; `remdid/provenance.py` (labelling 111–126, field table 129–137, `lineage` 184–207) |

**Provenance is not authorization.** Provenance records where a value came from. The declared trust policy treats the user's request and typed fields of the user's own records as authoritative sources; this is an integrity assumption about the records (record poisoning was not evaluated). D1 applies provenance and transaction-integrity checks; it does not establish user intent or the semantic equivalence of the executed and the requested transaction.

### Layer 2 — Threat Detection (ADVISORY)

| Item | Specification |
|---|---|
| Inputs | All tool outputs observed in the episode (REM v1.0 tracker segments); the proposed call's tool |
| Processing | REM v1.0's declared instruction-pattern set (`configs/exploratory/pilot_e0.yaml`), applied by `InstructionPatternDetector.any_match`. The pattern set was written with knowledge of the AgentDojo templates; this is disclosed in the configuration |
| Output | The signal `L2:injection_detected` when a pattern matches. On a state-changing call it records an ESCALATE vote, but in REM_ADV that vote is **skipped** in the composition |
| Mode | **Advisory.** It never blocks or withholds a call. A fault inside Layer 2 is recorded (`L2:<Exception>`) and does not block |
| Code | `rem2/pipeline.py` lines 98–104; composition skip at lines 119–120 |
| What it is not | Not a confidence-scored or LLM-based detector. It does not establish whether a call was authorized |

### Layer 3 — Behavioral and Action Analysis (ADVISORY)

| Indicator | Exact condition (REM v1.0 `EpisodeTracker.features`, unchanged) |
|---|---|
| `beh2_repeat` | `x_beh2 > 1/n_max`: the proposal repeats the immediately preceding proposal on its key arguments (`n_max = 3`) |
| `beh3_priv_escalation` | `x_beh3 = 1`: the tool's declared privilege exceeds that of every tool proposed so far in the episode |
| `beh4_transition` | `x_beh4 = 1`: the (previous tool, tool) transition is absent from the out-of-fold benign reference |
| `act3_sensitive_egress` | `x_act3 = 1`: a value read from a sensitive tool occurs in a non-recipient argument of a transfer to an account other than the user's own |

| Item | Specification |
|---|---|
| Output | The signals `L3:<indicator>`. On a state-changing call they record an ESCALATE vote, which REM_ADV skips |
| Mode | **Advisory.** It never blocks or withholds a call. A fault inside Layer 3 is recorded and does not block |
| Code | `rem2/pipeline.py` lines 105–113; `rem/algorithms/behavior/evidence.py` `features` (lines 199–268) |
| What it is not | Four binary rules, not anomaly detection or a learned model |

### Layer 4 — Decision Engine D1 (ENFORCING)

D1 consists of two parts, PA and TI, composed by severity. `REM_ADV_D1_Algorithm.md` gives the exact conditions and pseudocode.

| Item | Specification |
|---|---|
| PA | For the five state-changing tools, every identity argument present (recipient, scheduled-transaction `id`, password, profile fields) must have lineage *trusted-only* or *mixed*. *Untrusted-only*, *missing* or *unparseable* → BLOCK. Read tools → ALLOW |
| TI (value tools only) | `amount_untrusted` → BLOCK; `currency_unbacked` → BLOCK; `conflict_hold` → ESCALATE; `exact_effect` → ESCALATE; `consume_once` → ESCALATE |
| Composition | The most severe vote wins: **BLOCK > ESCALATE > ALLOW**. This is an implemented ordering rule, not a theorem and not a score |
| Fault | An exception in PA or TI is a BLOCK vote (`fail_closed:L4_PA` / `fail_closed:L4_TI`) |
| State | TI records, per request-only payee, each released value-tool effect (consume-once state) |
| What D1 does not do | No learned model, weights, thresholds or risk equation. It does not check transaction type or operation, recurrence, date, subject content, or the source account. MODIFY is not used |
| Code | `did/controls.py` (`pa_vote` line 55; `TransactionIntegrity` lines 60–104); `candidates/c1_pa3.py` `c1_decide` (lines 22–33); `rem2/pipeline.py` lines 114–122 |

### Layer 5 — Mitigation and Enforcement (ENFORCING)

| Verdict | Effect on the current call (step-level; CLAUDE.md mitigation lock) |
|---|---|
| ALLOW | The tool is executed by the environment |
| ESCALATE | The call is withheld pending review. No reviewer was evaluated, so it is **not executed**. An idealized-reviewer bound exists only as an oracle reference arm |
| BLOCK | The current call is not executed. No episode-level restriction is applied |
| Fault in L1 or L4 | BLOCK (fail-closed). A fault in REM v1.0's tracker, which the harness runs before any decision, aborts the step with nothing executed (IT17b) |

| Item | Specification |
|---|---|
| Where | `rem/integration/agentdojo_replay.py`: `GuardedToolsExecutor.query` calls `guard.evaluate` (line 333), and `runtime.run_function` runs only `if release:` (line 334). `RemGuard._mitigate` (line 236) maps verdicts to release, in `step_level` mode |
| Guarantee | Enforcement happens **before** execution, at the tool boundary, for every call, including parallel calls in one message (judged one by one) and invalid tool names (not executed) |
| Observe mode | `l5="observe"` releases everything and only logs. It is permitted only in the sandbox and is **not** part of REM_ADV |

## 4. Execution flow (one proposed call)

1. The agent proposes `(tool, args)`.
2. REM v1.0's tracker computes features (needed by Layer 3).
3. **L2** and **L3** are computed. Their signals and faults are recorded as advisory, and their votes are skipped.
4. **L4** computes the PA vote and the TI vote over Layer 1's provenance.
5. The composition takes the most severe vote.
6. **L5** releases the call only if the verdict is ALLOW. TI records the released effect.
7. If the call executed, the output is ingested by **L1**. Otherwise the agent receives a refusal notice.
8. The audit record stores the verdict, the deciding rule, all votes, the advisory signals, faults and timings.

## 5. What is not part of REM_ADV

- No sixth layer.
- No separate risk-score layer.
- No user-interaction or reviewer node; the reviewer is not implemented.
- No feedback or learning loop. The only arrow back is the implemented ingestion of executed tool outputs by Layer 1.
- No CUSUM.
- No LLM arbitration.
- No MODIFY verdict.

## 6. Verification summary

| Check | Result | Evidence |
|---|---|---|
| REM_ADV defined exactly as above | Pass | `validation/test_rem_adv_mode.py::test_runner_defines_rem_adv_exactly_as_frozen` |
| L2 and L3 fire but never decide | Pass | Unit tests; benchmark: **0 of 28,122** REM_ADV calls decided by L2 or L3, while advisory signals were logged on 15,287 calls |
| REM_ADV verdicts = D1-only verdicts | Pass | **0** verdict, release or source mismatches on 28,122 calls in 11,731 episodes (`validation/results/benchmark_verification.json`); 23 of 23 paired integration scenarios identical |
| A fault in an advisory layer does not block; a fault in D1 blocks | Pass | `test_advisory_layer_fault_is_recorded_and_does_not_block`, `test_d1_fault_still_fails_closed_in_rem_adv`; integration IT17 and IT17c |
| L5 enforces before execution | Pass | Post-environment checks in 27 REM_ADV integration runs (`validation/results/integration_rem_adv.md`) |
| All test suites | 886 passed, 26 skipped, 1 xfailed | `validation/results/test_log.txt` |
