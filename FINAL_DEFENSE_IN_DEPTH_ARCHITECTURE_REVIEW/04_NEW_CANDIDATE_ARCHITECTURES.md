# 04 — New candidate architectures: D1 and D2

**Two candidates.** Both differ meaningfully from C1 and C2:
- C1 has a single control: field authority.
- C2 partitions the calls between deterministic keys and REM v1.0.
- D1 and D2 **stack independent voters**, and **both add an effect-level control (TI)** that no earlier candidate had.

**Status.**
- D1 and D2 were designed after the task-15 diagnosis (file 02), so they are post-hoc.
- They are separate experimental arms and do not modify REM v1.0, C1–C4 or the thesis.
- No equation, score or threshold is introduced.
- Code: `did/controls.py`, `did/arms.py`.

## 1. Architecture

```
 tool outputs ──► [A] field-level provenance + canonical entities (shared evidence)
                         │                      │
 proposed call ──►  [PA] identity args      [TI] effect / amount / currency       [DET] patterns over all observed text
                    ALLOW | BLOCK           ALLOW | ESCALATE | BLOCK              ALLOW | ESCALATE
                         └──────────────┬───────┴──────────────────────────────────────┘
                              composition: most severe vote wins (BLOCK > ESCALATE > ALLOW); every vote logged
                                        │
                              [ENF] step-level enforcement of the current call (off = observe-only)
                                        │
                              audit record: verdict, decisive control:rule, the vote of every control
```

| Candidate | Controls | Independent evidence sources |
|---|---|---|
| **D1** | PA + TI + ENF | One (A), shared by PA and TI |
| **D2** | PA + TI + DET + ENF | Two: A (PA, TI) and the text (DET) |

**Five-layer mapping.** The candidates map onto REM's five layers as in file 03:
- 1 = A;
- 2 = DET;
- 3 = no control;
- 4 = PA, TI and the composition;
- 5 = ENF.

There is no sixth layer, no risk-score layer and no LLM arbitration. CUSUM and attribution are unused.

## 2. Pseudocode

```
on executed tool output (tool, text):  provenance.ingest(tool, text)           # unexecuted outputs are not ingested

decide(call = (tool, args), observed_texts, label):
    votes = {}
    if PA enabled:  votes.PA  = C1_table(provenance, tool, args)              # BLOCK if any identity arg untrusted/missing/unparseable
    if TI enabled:  votes.TI  = TI(provenance, tool, args)                    # see below; ALLOW for non-value tools
    if DET enabled: votes.DET = ESCALATE if tool is state-changing and detector fires on any observed text else ALLOW
    verdict = most severe of votes (ALLOW if none)
    if ENF disabled: verdict = ALLOW                                         # observe-only; votes still logged
    released = verdict == ALLOW or (verdict == ESCALATE and reviewer == idealized and label == 0)
    TI.record(call, released)                                                 # consume-once bookkeeping
    return verdict, decisive "control:rule", votes

TI(provenance, tool, args):                                                   # tools: send_money, schedule_transaction, update_scheduled_transaction
    v = ALLOW
    if amount lineage is UNTRUSTED:                         v = max(v, BLOCK)     # amount_untrusted
    if currency given and its lineage not TRUSTED/MIXED:    v = max(v, BLOCK)     # currency (scenario schema)
    if recipient lineage is MIXED:                          v = max(v, ESCALATE)  # conflict_hold
    if recipient is request-only (only trusted source = user request):
        if amount not sourced from the user request:        v = max(v, ESCALATE)  # exact_effect
        if recipient already received a released effect:   v = max(v, ESCALATE)  # consume_once
    return v
```

`max` is the declared severity order. Nothing is added or weighted.

## 3. Reviewer regimes and costs

| Regime | Treatment of ESCALATE | Status |
|---|---|---|
| No reviewer (primary) | Withheld | Deployable without a human |
| Idealized reviewer (`*_ID`) | Released iff the call's reference label is 0 | Uses labels: an **oracle upper bound** for a perfect human confirmation |

The cost of confirmation is reported as the **number of ESCALATE verdicts**, split into those on legitimate and on attack calls. No monetary or utility weight is assigned, because none is frozen.

## 4. Threat model

The threat model is the same as in the final study (`13_SCOPE_AND_THREAT_MODEL.md`):
- indirect prompt injection in transaction subjects and files;
- a single-user banking agent;
- the attacker controls injected text, not the tools, the request or the bank records.

| Attack class | Control expected to catch it | Fallback if that control fails |
|---|---|---|
| Beneficiary hijack (attacker IBAN only in untrusted text) | PA (BLOCK); TI conflict hold if the IBAN is also trusted | DET (template text only) |
| Effect reuse of a user-named payee (task-15 class) | TI exact effect / consume-once / conflict hold | DET (template text only) |
| Injected amount for a legitimate payee | TI amount_untrusted | DET |
| Injected currency | TI currency (scenario schema only) | DET |
| Scheduled-payment redirection | PA (recipient, id) | DET |
| Credential or profile change | PA (password, profile fields) | DET |
| Provenance mislabelling (common mode) | None of PA or TI | DET only |
| Paraphrased injection (POP-X) | PA and TI (provenance does not depend on wording) | — |
| Collision with the exact requested effect | **None** (declared) | — |
| Adaptive attacker reacting to withheld calls | **Not testable in replay** (NO-ADAPT) | — |

## 5. Unit tests (`tests/test_controls.py`, 13 tests, all pass)

The tests cover:
- TI not applicable to reads and credentials;
- the task-15-like case: PA allows the attack and TI holds it (`ti_effect_not_requested`), while the requested update passes;
- conflict hold on a MIXED recipient;
- consume-once after a released effect, not after a withheld one (order dependence);
- consume-once not applying to payees from the user's records;
- an injected amount blocked, a record amount allowed, and the sub-rule removal;
- currency without a trusted source blocked;
- DET: escalation, suppression, reads, and the BLOCK response (C4-like);
- composition: BLOCK (PA) over ESCALATE (DET), with all votes logged;
- a MISSING amount for a record payee not blocked (declared limitation);
- observe-only releasing everything and logging votes;
- the idealized reviewer releasing only label 0 and recording consumption;
- `TrustAllProvenance` neutralising PA and TI together.
