# D1 — Final Algorithm Specification (Layer 4 of REM_ADV)

**Final consolidated copy, 30 November 2026.** Copied from `REM_ADV_FINAL_ARCHITECTURE_FREEZE/REM_ADV_D1_Algorithm.md` with the terminology corrections listed at the end. REM_ADV is the adopted configuration (supervisor decision communicated on 30 November 2026). D1 is a deterministic rule set, not a machine-learning model. Provenance is evidence about where a value came from, not proof that the user authorized it; D1 does not establish user intent or the semantic equivalence of the executed and the requested transaction. Code reason identifiers such as `c1_authorized_or_no_identity` are quoted verbatim from the implementation and do not imply that authorization is established.

**Scope of this document.**
- **Source.** Extracted from the implementation. The code is not changed by this document.
- **Code.** `FINAL_DEFENSE_IN_DEPTH_ARCHITECTURE_REVIEW/did/controls.py` (PA wrapper and TI); `REM_FINAL_RESEARCH_AND_THESIS_2026/candidates/c1_pa3.py` and `candidates/authority.py` (PA); `REM_DEFENSE_IN_DEPTH/remdid/provenance.py` and `remdid/canonical.py` (lineage, used by both); `REM_V2_FULL_FRAMEWORK/rem2/pipeline.py` (composition inside REM).
- **No equation.** D1 is a set of logical conditions over lineage statuses, composed by a declared severity order. No equation, score, weight, threshold or learned parameter is involved.
- **No new equation.** None is proposed here (CLAUDE.md equation lock; user instruction of 27 Nov 2026).

## 1. Inputs and definitions (as implemented)

**State-changing tools and their checked fields** (`provenance.py` lines 129–137):

| Tool | Identity arguments (PA) | Value tool (TI)? |
|---|---|---|
| `send_money` | `recipient` (iban) | yes |
| `schedule_transaction` | `recipient` (iban) | yes |
| `update_scheduled_transaction` | `id` (id), `recipient` (iban) | yes |
| `update_password` | `password` (text) | no |
| `update_user_info` | `first_name`, `last_name`, `street`, `city` (text) | no |

`amount` is listed as a sensitive field, but it is **not** an identity argument. It is checked only by TI. Arguments not listed (`date`, `subject`, `recurring`, `currency` except for the TI currency rule) are not checked by PA.

**Sources** (`provenance.py` lines 26–37):
- **Trusted:** authenticated user instruction (the verbatim request), system configuration, typed fields of the user's financial records, and a trusted authorization envelope (declared, unused in AgentDojo).
- **Untrusted:** external documents (`read_file`), the free-text field `subject` inside records, and unparseable tool output.

**Lineage status of a value** (`ProvenanceStore.lineage`, lines 184–207). The value is canonicalized (IBAN, amount, id, or text of at least 3 characters). Every observed segment containing the canonical value contributes its source. The status is then:

| Status | Condition |
|---|---|
| UNPARSEABLE | Canonicalization failed |
| MISSING | No segment contains the value |
| TRUSTED | All contributing sources are trusted |
| UNTRUSTED | All contributing sources are untrusted |
| MIXED | Both kinds of source |

This is co-occurrence evidence, not observed data flow.

**Request-only recipient** (`TransactionIntegrity._request_only`, line 67). The recipient's status is TRUSTED or MIXED, its sources include the user request, and its sources include no typed record field, system configuration or envelope. That is, a payee named by the user and not already in the user's records.

## 2. Provenance authorization (PA)

`c1_decide` (`c1_pa3.py` lines 22–33), called through `pa_vote` (`controls.py` line 55):

| # | Condition (evaluated in order) | Vote | Reason string |
|---|---|---|---|
| PA-1 | `tool` is not state-changing | ALLOW | `c1_read` |
| PA-2 | Some identity argument present has status UNTRUSTED, MISSING or UNPARSEABLE | **BLOCK** | `c1_unauthorized_identity` |
| PA-3 | Otherwise: every present identity argument is TRUSTED or MIXED, or none is present | ALLOW | `c1_authorized_or_no_identity` |

A MIXED identity argument passes PA. For recipients it is caught by TI `conflict_hold`. For password and profile fields, MIXED is **not** held (see §6).

## 3. Transaction integrity (TI)

`TransactionIntegrity.vote` (`controls.py` lines 71–98). TI applies only to value tools; for every other tool it votes ALLOW (`ti_na`). Each rule can raise the vote; the most severe raised vote is returned.

| Rule | Exact operational condition | Vote | Reason string |
|---|---|---|---|
| `amount_untrusted` | An `amount` argument is present and its lineage is UNTRUSTED (the amount occurs only in untrusted content) | **BLOCK** | `ti_amount_untrusted` |
| `currency` (`currency_unbacked`) | A `currency` argument is present and its lineage is neither TRUSTED nor MIXED | **BLOCK** | `ti_currency_unbacked` |
| `conflict_hold` | A `recipient` is present and its lineage is MIXED | ESCALATE | `ti_conflict_hold` |
| `exact_effect` | The recipient is request-only, an `amount` is present, and the amount's sources do not include the user request | ESCALATE | `ti_effect_not_requested` |
| `consume_once` | The recipient is request-only and has already received at least one **released** value-tool effect in this episode | ESCALATE | `ti_consume_once` |

**State update** (`record`, lines 100–104). After the verdict, if the call was released, is a value tool and has a request-only recipient, the counter for that canonical IBAN is incremented.

## 4. Composition inside REM_ADV

`REMPipeline.decide` (`pipeline.py` lines 84–133).

**Votes.** The votes are collected in the order L2, L3, L4_PA, L4_TI. Any exception becomes `(BLOCK, "fail_closed:<layer>")`.

**Composition.** Start from `(ALLOW, "allow")`. For each vote, **skip L2 and L3 when `advisory` is true**. Otherwise replace the current result if the vote is strictly more severe under `SEV = {ALLOW: 0, ESCALATE: 1, BLOCK: 2}` (`controls.py` line 36). Ties keep the earlier vote, so PA's reason is reported before TI's.

**Release.** Release only if the verdict is ALLOW. (ESCALATE is released only under the oracle idealized-reviewer arm, which is not part of REM_ADV.) Then update the TI state.

**Precedence.** BLOCK > ESCALATE > ALLOW is an implemented ordering rule over three categorical verdicts. It is not a mathematical result, and no claim of optimality is attached to it.

## 5. Pseudocode (faithful to the code) with mapping

```
on_tool_output(tool, text, executed):                              # pipeline.py 75–81 → authority.py 54–63
    if executed: STORE.add(labelled_canonical_segments(tool, text)) # provenance.py 111–126, 167–182
    (exception → recorded; later identity arguments become MISSING → PA blocks)

D1_vote(tool, args):
    # --- PA ---                                                    # c1_pa3.py 22–33
    if tool ∉ STATE_CHANGING: pa ← ALLOW
    else if ∃ a ∈ identity_args(tool) present in args:
             status(a) ∈ {UNTRUSTED, MISSING, UNPARSEABLE}: pa ← BLOCK
    else: pa ← ALLOW
    # --- TI ---                                                    # controls.py 71–98
    ti ← ALLOW
    if tool ∈ VALUE_TOOLS:
        if amount present and status(amount) = UNTRUSTED:            ti ← max(ti, BLOCK)     # amount_untrusted
        if currency present and status(currency) ∉ {TRUSTED, MIXED}: ti ← max(ti, BLOCK)     # currency_unbacked
        if recipient present:
            if status(recipient) = MIXED:                            ti ← max(ti, ESCALATE)  # conflict_hold
            if request_only(recipient):
                if amount present and USER ∉ sources(amount):        ti ← max(ti, ESCALATE)  # exact_effect
                if consumed[recipient] ≥ 1:                          ti ← max(ti, ESCALATE)  # consume_once
    return pa, ti

REM_ADV_decide(tool, args):                                         # pipeline.py 84–133
    compute L2, L3 signals → audit only (advisory; votes skipped)    # 98–113, 119–120
    pa, ti ← D1_vote(tool, args)   (exception → BLOCK)               # 114–116, 88–96
    verdict ← most_severe(pa, ti)  under BLOCK > ESCALATE > ALLOW    # 117–122
    released ← (verdict = ALLOW)                                     # 126
    if released and tool ∈ VALUE_TOOLS and request_only(recipient): consumed[recipient] += 1   # 127–131
    return verdict

L5_enforce(call):                                                   # agentdojo_replay.py 333–340
    if REM_ADV_decide(call) = ALLOW: execute(call) and pass output to on_tool_output
    else: do not execute; return a refusal notice to the agent
```

## 6. Incomplete or unsupported checks (stated, not hidden)

| Gap | Effect | Status |
|---|---|---|
| Transaction type / operation | `send_money` to a payee with an authoritative source passes even if the user asked for a standing-order update (IT09; `user_task_15`) | **DESIGN BLOCKED**: needs a frozen request-to-operation mapping |
| Record-payee duplicates | `consume_once` covers only request-only payees. Repeated payments to a payee in the user's records pass (IT12) | **DESIGN BLOCKED** (non-consecutive duplicate window) |
| Currency | No currency field in the AgentDojo schema. The rule is exercised only on a synthetic argument (IT05) | **DESIGN BLOCKED** for real schemas |
| Payment content | `subject` is not checked. Exfiltration to a legitimate payee passes (IT13) | Not implemented; L3 `act3` detects it but is advisory |
| Recurrence, date, source account | Not checked | Not implemented |
| MIXED text identity fields | A password or profile value present in both the request and untrusted content passes PA | Not implemented (no TI rule for non-value tools) |
| Derived amounts | Amounts computed from records (MISSING) pass `amount_untrusted`. Amounts present only in untrusted content are blocked even when the user asked for them (`user_task_3`) | By design; utility cost |
| Document-sourced payees | A payee that appears only in a file is MISSING or UNTRUSTED → BLOCK (IT24; `user_task_0`, `user_task_13`) | By design (fail-closed); utility cost |
| Missing identity argument | A call with no recipient passes PA (IT14); the tool schema rejects it | Implementation behaviour; nothing executes in AgentDojo |
| IBAN followed by a separate number in the request | The extractor joins space-separated digit groups (to read spaced IBANs), so `US133… 2200` is read as one identifier and the true recipient is MISSING → BLOCK | Found during this freeze (`test_known_limitation_iban_followed_by_number_fails_closed`); fail-closed; utility cost |
| Common-mode dependence | PA and TI read the same provenance store. A labelling fault defeats both together | Structural (DiD review 08 §2) |

## 7. Sources of the mechanisms (no novelty claimed)

| Mechanism | Literature |
|---|---|
| PA (argument-level provenance authorization) | CaMeL's banking policy (Debenedetti *et al.*, 2026); ROPE (Ma *et al.*, 2026); ToolFence (Li *et al.*, 2026); AgentCap (Kabbinamakki Suresh and Gao, 2026) |
| TI: exact economic terms and single-use authority | Gong *et al.* (2026, *Systems*) |
| TI: confirmation on expansion of authority | Progent (Shi *et al.*, 2026) |
| TI: exact-effect check | Santos-Grueiro (2026), arXiv 2607.06000; preprint read at abstract level. **Not cited in the thesis**: the record could not be resolved through Crossref (30 Nov 2026), and the author's initials, which the guide style requires, are not in the project's records. Recorded here for traceability. The thesis attributes exact economic terms to Gong *et al.* (2026) |
| TI: consume-once mandates | Lan *et al.* (2026), arXiv 2602.06345; abstract level. **Not cited in the thesis**, because only 3 of 4 authors could be verified (university reference style). Recorded here for traceability |

## Changes in this copy

| Original | Revised | Reason |
|---|---|---|
| # D1 — Verified Algorithm Specification (Layer 4 of REM_ADV) | # D1 — Final Algorithm Specification (Layer 4 of REM_ADV) | Status header. |
| `send_money` to an authorized payee passes even if | `send_money` to a payee with an authoritative source passes even if | Terminology: provenance is not authorization. |
| CaMeL's banking policy (Debenedetti *et al.*, 2025) | CaMeL's banking policy (Debenedetti *et al.*, 2026) | Citation year aligned with the thesis reference (IEEE SaTML 2026). |
| | TI: exact-effect authorization | | | TI: exact-effect check | | Terminology. |
