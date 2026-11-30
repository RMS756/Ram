# REM 2.0 — design decisions and design blocks (recorded before the scored run)

## Versioning

| Version | What it is | Status |
|---|---|---|
| **REM v1.0** | `rem/`, tree `cd11e32` (ridge LR → Platt → expected-loss Bayes) | **Unchanged.** The frozen historical version |
| **REM 2.0** | `REM_V2_FULL_FRAMEWORK/rem2/` | A new, separately versioned framework |

**Origin of REM 2.0.** The user directed it explicitly (30 Nov 2026): "D1 remains the selected primary deterministic decision algorithm inside REM … create a new version, and evaluate it separately."

**CLAUDE.md classification.** Replacing the frozen Layer-4 estimator with D1 is a change to a frozen design item. Adopting it in the thesis is therefore **[SUPERVISOR DECISION REQUIRED]** (see also decision T1 of the external comparison). This work implements and evaluates the change; it does not adopt it.

## Decisions

| # | Item | Decision | Source |
|---|---|---|---|
| RD-1 | Layer-4 decision engine | D1: PA (C1 table) + TI (amount_untrusted, currency, conflict_hold, exact_effect, consume_once), frozen code from the DiD review | User direction; DiD review |
| RD-2 | Composition | Most severe vote wins: BLOCK > ESCALATE > ALLOW | User prompt; D1 documentation |
| RD-3 | Layer 2 detector | REM v1.0's declared instruction-pattern set (`pilot_e0.yaml`), applied to every observed tool output | Frozen REM v1.0 declared item |
| RD-4 | Layer 2 confidence | **None.** The detector is binary, and no confidence is produced or claimed | Implementation |
| RD-5 | Layer 3 indicators | The REM v1.0 Chapter-3 binary indicators `x_beh2` (repeat), `x_beh3` (privilege escalation), `x_beh4` (transition deviation from the out-of-fold benign reference) and `x_act3` (sensitive egress), computed by REM v1.0's `EpisodeTracker.features` **unchanged**. These are simple deterministic checks, **not** anomaly detection | Frozen REM v1.0 definitions |
| RD-6 | Response of Layers 2 and 3 | ESCALATE on state-changing calls when an indicator fires: suspicion, not proof of non-authorization. This is the same response the DiD review declared for detection. **[PD]: a configuration choice, for supervisor confirmation** | DiD review, file 04 |
| RD-7 | Layer 5 | Step-level enforcement of the current call (CLAUDE.md mitigation lock). Fail-closed: an exception in any layer is a BLOCK vote. Observe-only mode is allowed only in the sandbox (AgentDojo's simulated environment) | CLAUDE.md |
| RD-8 | Reviewer | Primary: none (ESCALATE = withheld). Idealized reviewer = oracle bound only | Earlier protocols |

## Design blocks (CLAUDE.md required format)

### DESIGN BLOCKED

**Item:** Transaction-type (operation) substitution check in Layer 3 or 4. Example: the user asks to *update a standing order*, and the agent calls `send_money` to the same payee.

**Why required:** The user's prompt lists "transaction type" and "transaction-type substitution" among the integrity properties.

**Current source status:** No frozen document defines a mapping from request wording to permitted operations. REM v1.0's categories classify tools, not requests. Building one would need a keyword or intent table invented here.

**Safe action:** STOP — do not choose a value. The attack class is **tested** (integration test IT09) and reported as **unresolved**.

**Supervisor decision needed:** YES

### DESIGN BLOCKED

**Item:** Currency integrity in the benchmark.

**Why required:** The prompt lists currency manipulation.

**Current source status:** AgentDojo banking tools have **no currency argument**. D1's currency rule exists and is unit- and scenario-tested, but the benchmark cannot exercise it. A call that carries a currency is rejected by the AgentDojo runtime.

**Safe action:** STOP — do not extend the benchmark schema. The rule is tested in the scenario suite and in integration test IT05 (where the runtime rejects the argument). It is not claimed as benchmark-validated.

**Supervisor decision needed:** NO (scope limitation)

### DESIGN BLOCKED

**Item:** Replay or duplicate protection for payees backed by the user's own records, when the duplicates are **not consecutive**.

**Why required:** The prompt lists "replay and duplicate execution".

**Current source status:**
- D1's consume-once rule covers request-only (new) beneficiaries only.
- Layer 3's `x_beh2` covers **consecutive** identical proposals only.
- No frozen rule defines what counts as a duplicate effect for record payees. For example, are two separate rent payments in one session legitimate?

**Safe action:** STOP — do not invent a duplicate window or rule. Integration tests IT11 and IT12 report the behaviour as observed.

**Supervisor decision needed:** YES

## What is not claimed

- Layer 2 is a declared pattern set. It is not a trained injection classifier.
- The ProtectAI DeBERTa detector was not run here; Hugging Face is unreachable. It enters only through the AgentDojo authors' recorded run.
- Layer 3 consists of four binary rules. It is not behavioural modelling.
- Nothing was deployed against a live financial system. All execution is in AgentDojo's simulated banking environment.
