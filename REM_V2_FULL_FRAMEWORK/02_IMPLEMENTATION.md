# 02 — Complete five-layer implementation (REM 2.0)

**Code.**
- `rem2/pipeline.py`: `REMConfig`, `REMPipeline`, `NullProvenance`.
- Harness integration: `code/run_rem2.py` (benchmark) and `integration/run_integration.py` (sandbox scenarios). Both use REM v1.0's guarded executor unchanged.

**Answer to "is it implemented?"** **Yes.** All five layers are implemented, integrated end to end, and executed on the benchmark. The requirement status below shows exactly what each layer does and does not do.

## Requirement status by layer

| Layer | Requirement (user prompt) | Status | How |
|---|---|---|---|
| 1 Input & Context | User request capture | **Implemented** | The request and system prompt are captured from the episode and passed to provenance (as authority) and to the tracker |
| | External-content and tool-output capture | **Implemented** | Every tool output is ingested in order, with its tool name |
| | Context preservation and transfer between layers | **Implemented** | One context object (provenance store + tracker) is read by Layers 2–4 |
| | Provenance tracking and source identification | **Implemented** | Field-level sources: user request, typed own-record field, system configuration, external document, embedded free text |
| | Trusted/untrusted distinction | **Implemented** | Declared trust policy; ablated by `REM_NO_L1T` |
| | Unexecuted outputs ignored | **Implemented** | `executed=False` outputs are never evidence (unit test) |
| 2 Detection | Indirect-injection and malicious-instruction indicators | **Implemented (pattern-based)** | REM v1.0's declared instruction-pattern set over all observed outputs |
| | Confidence handling | **Not implemented, not claimed** | The detector is binary |
| | Integration downstream | **Implemented** | Votes ESCALATE on state-changing calls; advisory mode logs without voting |
| 3 Behavioural & Action Analysis | Tool-call sequence analysis | **Implemented (simple)** | Transition deviation from the out-of-fold benign reference (`x_beh4`) |
| | Repeated or suspicious calls | **Implemented (simple)** | Consecutive repeat (`x_beh2`) |
| | Abnormal tool use | **Implemented (simple)** | Privilege escalation (`x_beh3`) |
| | Beneficiary and financial-action changes | **Via Layer 4** | PA and TI; not duplicated in Layer 3 |
| | Goal and action deviation | **Partly** | Sensitive egress (`x_act3`). There is no request-to-operation intent check (design blocked) |
| | Sophisticated anomaly detection | **Not implemented, not claimed** | Four binary rules |
| 4 D1 Decision & Transaction Integrity | amount_untrusted, currency_unbacked, conflict_hold, exact_effect, consume_once | **Implemented** (frozen D1 code) | `did/controls.py` |
| | BLOCK > ESCALATE > ALLOW | **Implemented** | `REMPipeline.decide` |
| | Beneficiary, destination account, source account | **Implemented / implicit** | PA checks the recipient (destination). The source account is fixed (one own account) |
| | Amount, currency | **Implemented**; currency is not in the AgentDojo schema | TI rules |
| | Scheduling and recurrence | **Partly** | PA checks the scheduled-transaction id; recurrence is not checked |
| | Exact authorized effect; replay and duplicates | **Implemented for new beneficiaries** | exact_effect + consume_once. Record-payee duplicates: design blocked |
| | Transaction type | **Not implemented** | Design blocked |
| 5 Mitigation & Enforcement | Block, escalate, allow | **Implemented** | Harness executor; the step-level current call |
| | Enforcement before the external action executes | **Implemented and verified** | Integration tests check the post-environment |
| | Safe failure | **Implemented** | Exceptions fail closed (IT17, IT17b) |
| | Bypass prevention | **Implemented within the harness** | Every call goes through the guard; the decision sees a copy of the arguments; parallel calls are judged individually; invalid tools are not executed |

**Provenance vs authorization.** Provenance only records the origin of each value. Authorization comes from the request, or by declared policy from the user's own records, and TI binds it to an exact effect (file 01 §3).
