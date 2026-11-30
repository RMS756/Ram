# 01 — REM 2.0 architecture and execution flow

**Status.** REM 2.0 is a new, separately versioned framework (`rem2/`). REM v1.0 (`rem/`, tree `cd11e32`) is unchanged. Placing D1 in Layer 4 is a frozen-design change, so adopting it in the thesis is **[SUPERVISOR DECISION REQUIRED]** (`protocol/DESIGN_DECISIONS.md`).

## 1. Execution flow (one proposed tool call)

```
 user request ─────────────┐
 system prompt ────────────┤
                           ▼
 ┌──────────── Layer 1  Input & Context ─────────────────────────────────────────────────────────────┐
 │ request + system prompt captured; every tool output ingested in order with tool name and an      │
 │ executed/not-executed flag (unexecuted outputs are never used as evidence); field-level PROVENANCE│
 │ (source of every value: user request, typed own-record field, document, embedded free text);     │
 │ canonical IBAN/amount matching; REM v1.0 tracker keeps segments, proposals, sensitive values     │
 └───────────────────────────────────────────────────────────────────────────────────────────────────┘
                           ▼  (context object passed by reference to Layers 2-4)
 ┌─ Layer 2 Detection ─┐  ┌─ Layer 3 Behavioural & Action Analysis ─┐  ┌─ Layer 4 D1 Decision & Transaction Integrity ─┐
 │ REM v1.0 declared   │  │ REM v1.0 Chapter-3 binary indicators:    │  │ PA: identity args (recipient, id, password,    │
 │ instruction-pattern │  │  repeat (x_beh2), privilege escalation   │  │   profile) backed by request / own records,    │
 │ set over all        │  │  (x_beh3), transition deviation (x_beh4),│  │   else BLOCK                                   │
 │ observed outputs    │  │  sensitive egress (x_act3)               │  │ TI: amount_untrusted BLOCK, currency BLOCK,    │
 │ -> ESCALATE on      │  │ -> ESCALATE on state-changing calls      │  │   conflict_hold / exact_effect / consume_once  │
 │ state-changing calls│  │                                          │  │   ESCALATE                                     │
 └─────────────────────┘  └──────────────────────────────────────────┘  └────────────────────────────────────────────────┘
                           ▼  most severe vote wins: BLOCK > ESCALATE > ALLOW (fail-closed: a layer exception = BLOCK)
 ┌──────────── Layer 5  Mitigation & Enforcement ────────────────────────────────────────────────────┐
 │ ALLOW -> the call is executed by AgentDojo's FunctionsRuntime; ESCALATE -> withheld pending review │
 │ (no reviewer: withheld); BLOCK -> withheld; the current call only (step level). The executed call  │
 │ is the decided call (the decision sees a copy of the arguments). Audit record per call.            │
 └───────────────────────────────────────────────────────────────────────────────────────────────────┘
                           ▼
            AgentDojo banking environment (simulated; sandbox)
```

## 2. Where each layer lives

| Layer | Code | Origin |
|---|---|---|
| 1 | `rem2/pipeline.py: REMPipeline.ingest`; provenance from `did.controls` (EpisodeProvenance, TrustAllProvenance); `NullProvenance` for the removal arm | REM-DiD provenance and C1 authority (read-only) |
| 2 | `REMPipeline.decide` (L2): `tracker.detector.any_match` | REM v1.0 declared detector (unchanged) |
| 3 | `REMPipeline.decide` (L3): `tracker.features` → four binary indicators | REM v1.0 `EpisodeTracker` (unchanged) |
| 4 | `pa_vote`, `TransactionIntegrity` | DiD review `did/controls.py` (frozen) |
| 5 | `REMPipeline.decide` (composition, fail-closed, observe mode, consume-once bookkeeping) + the harness's `GuardedToolsExecutor` | Executor: REM v1.0 harness (unchanged) |

## 3. Provenance is not authorization

**Provenance** answers one question: where did this value come from?

**Authorization** in REM 2.0 comes from two sources:
- the **user's request**;
- typed fields of the **user's own records**, under the declared trust policy.

Provenance is only the evidence that a value is backed by one of those sources. TI then limits a request-only (new) beneficiary to the **effect** the user stated: payee and amount, once.

## 4. Configurations evaluated

The configurations are those of protocol §2:
- full;
- each layer removed;
- each Layer-3 indicator removed;
- D1-only;
- D1 plus one layer;
- D1 plus one indicator;
- each single suspicion layer;
- advisory mode;
- the idealized-reviewer bound.
