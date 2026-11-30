# Minor Issues: Resolution

**Date:** 30 November 2026. **Base edition:** `FINAL_SCIENTIFIC_CORRECTION_AUDIT/thesis/` at commit `c38aa25c4b4c82aa2ea1f076248955ce23500518` (unchanged). **Corrected edition:** `FINAL_TARGETED_CORRECTIONS/thesis/`.

Every correction is an exact single-match replacement made by `tools/apply_targeted_corrections.py`; the full log is `targeted_corrections_applied.json`. A correction that serves two issues (for example `M1+M2`) is listed under each. No experimental result, p-value, protocol or architecture element was changed.


## m1: Utility effect of voting L2/L3 stated without its statistical status

**Finding (independent review).** Sections 5.10.1 and 6.4 said enforcing L2 and L3 was "harmful" and "harmed utility" although the completion differences are not significant after Holm adjustment.

**Resolution.** Resolved in Sections 1.7, 5.6.5, 5.10.1, 5.10.2, 6.2 and 6.4: "lowered completion in the point estimates (not statistically significant after Holm adjustment)", together with the count of withheld legitimate calls (292 against 1,590). The abstracts state the point estimate 31.1% without a significance claim and were not changed.

**Corrections:** 6.

### m1.1 (m1)

| Field | Content |
|---|---|
| File | `src/ch5.md` |
| Section | 5.10.1 Why REM_ADV |
| Reason | The completion differences are 'numerical only' (Holm p = 1.0; Section 5.6.5); the conclusion must carry that status. |

**Original wording:**

```text
**Second, enforcing them is harmful.**
- Completion falls to the level of deny-all.
```

**Revised wording:**

```text
**Second, enforcing them is costly in the point estimates.**
- Benign completion falls to the level of deny-all (104 against 105 of 334). The difference from REM_ADV (12.87 points) is not statistically significant after Holm adjustment, because it is concentrated in a few of the 16 user tasks (Section 5.6.5).
- Withheld legitimate calls rise from 292 to 1,590. This is a count on the same calls, not a statistical test.
```

### m1.2 (m1)

| Field | Content |
|---|---|
| File | `src/ch5.md` |
| Section | 5.6.5 Answer to RQ2 |
| Reason | Statistical status of the utility effect (Table 5.10; Section 5.6.5). 1,590 / 292 = 5.4. |

**Original wording:**

```text
- Detection (L2) and behavioural analysis (L3) add no prevention as voters, cost a large share of completed tasks, and in one task weaken the decision layer.
```

**Revised wording:**

```text
- Detection (L2) and behavioural analysis (L3) add no prevention as voters, lower completion in the point estimates (not statistically significant after Holm adjustment), withhold about five times as many legitimate calls, and in one task weaken the decision layer.
```

### m1.3 (m1)

| Field | Content |
|---|---|
| File | `src/ch1.md` |
| Section | 1.7 Contributions (item 4) |
| Reason | Statistical status of the utility effect. |

**Original wording:**

```text
   - Detection and behavioural analysis, when allowed to vote, added no prevention, cost a large share of completed tasks and, in one task, weakened the decision layer.
```

**Revised wording:**

```text
   - Detection and behavioural analysis, when allowed to vote, added no prevention, lowered completion in the point estimates (not statistically significant after Holm adjustment) and, in one task, weakened the decision layer.
```

### m1.4 (m1)

| Field | Content |
|---|---|
| File | `src/ch6.md` |
| Section | 6.2 Answers to the research questions (RQ2) |
| Reason | Statistical status of the utility effect. |

**Original wording:**

```text
- Detection and behavioural analysis, when allowed to vote, added no prevention, reduced benign completion from 44.0% to 31.1%, and in one task weakened the decision layer.
```

**Revised wording:**

```text
- Detection and behavioural analysis, when allowed to vote, added no prevention, reduced benign completion from 44.0% to 31.1% in the point estimates (not statistically significant after Holm adjustment), and in one task weakened the decision layer.
```

### m1.5 (m1+m11)

| Field | Content |
|---|---|
| File | `src/ch6.md` |
| Section | 6.4 Contributions (item 4) |
| Reason | m1: statistical status. m11: Section 5.3 reports that the learned decision changed one attack. |

**Original wording:**

```text
   - A learned risk estimate added nothing behind deterministic authorization.
   - Detection and behavioural analysis added nothing as voters and harmed utility.
```

**Revised wording:**

```text
   - A learned risk estimate added nothing measurable behind provenance authorization (one attack changed).
   - Detection and behavioural analysis added no prevention as voters, lowered completion in the point estimates (not statistically significant after Holm adjustment) and withheld about five times as many legitimate calls.
```

### m1.6 (m1)

| Field | Content |
|---|---|
| File | `src/ch5.md` |
| Section | 5.10.2 (stage list) |
| Reason | Sweep: 'added nothing' also covered utility, where they lowered completion in the point estimates. |

**Original wording:**

```text
- **Stage 4:** detection and behavioural analysis added nothing when allowed to vote.
```

**Revised wording:**

```text
- **Stage 4:** detection and behavioural analysis added no prevention when allowed to vote.
```

## m2: Blocked design items listed inconsistently

**Finding (independent review).** Section 3.9 and Appendix E list operation type, duplicate window and currency schema; Section 5.8.1 and Section 6.6 implied exfiltration instead of currency.

**Resolution.** Resolved. Sections 5.8.1 and 6.6 now name the same three blocked items as Section 3.9 and Appendix E, and describe exfiltration to a legitimate payee as future work needing a new check, not as a blocked item. Appendix E cross-references all three sections. The items themselves remain open for the supervisor.

**Corrections:** 3.

### m2.1 (m2)

| Field | Content |
|---|---|
| File | `src/ch5.md` |
| Section | 5.8.1 Attacks that remain possible |
| Reason | Reconciles with Section 3.9 and Appendix E, which list operation type, duplicate window and currency schema. |

**Original wording:**

```text
The first three are design items blocked by the absence of a specified rule (Section 3.9).
```

**Revised wording:**

```text
Operation substitution and duplicate payments to record payees are two of the three blocked design items of Section 3.9: closing them needs a request-to-operation mapping and a duplicate window, which are not specified. The third blocked item, a currency schema, concerns currency manipulation on a real schema. Exfiltration to a legitimate payee is not a blocked design item: it would need a new check of payment content, which is future work (Section 6.6). The blocked items await the supervisor (Appendix E).
```

### m2.2 (m2)

| Field | Content |
|---|---|
| File | `src/ch6.md` |
| Section | 6.6 Future work (item 1) |
| Reason | Same list of blocked items as Section 3.9 and Appendix E. |

**Original wording:**

```text
1. **Close the open classes.** Each requires a design value that is not yet specified, and its own evaluation:
   - a frozen mapping from request to operation (operation substitution);
   - a declared duplicate window (payments to known payees);
   - a check of payment content (exfiltration to a legitimate payee).
```

**Revised wording:**

```text
1. **Close the open classes,** each with its own evaluation:
   - a frozen mapping from request to operation (operation substitution) and a declared duplicate window (payments to known payees), two of the three blocked design items of Section 3.9;
   - a currency schema, the third blocked item, evaluated on an environment that exposes currency;
   - a new check of payment content (exfiltration to a legitimate payee), which is not yet designed.
```

### m2.3 (m2)

| Field | Content |
|---|---|
| File | `tools/appendices_template.md` |
| Section | Appendix E, Table E.1 (Blocked design items) |
| Reason | Cross-references the reconciled passages. |

**Original wording:**

```text
a duplicate window (payments to record payees); a currency schema | Section 3.9 |
```

**Revised wording:**

```text
a duplicate window (payments to record payees); a currency schema | Sections 3.9, 5.8.1 and 6.6 |
```

## m3: Table 5.9 showed 13 of the 16 tests named in its caption

**Finding (independent review).** Three completion-under-attack rows were missing.

**Resolution.** Resolved. The three rows were added with values copied from the stored post-hoc output; all are "numerical only" (Holm p = 1.0). No test was added or recomputed.

**Corrections:** 3.

### m3.1 (m3)

| Field | Content |
|---|---|
| File | `src/ch5.md` |
| Section | 5.5.3 Table 5.9 |
| Reason | Row omitted from Table 5.9; values copied from REM_ADV_FINAL_ARCHITECTURE_FREEZE/validation/results/holm_sensitivity_rem_adv.json (sign-flip p 0.4688, Holm p 1.0). |

**Original wording:**

```text
| REM_ADV − NEXUS (P1) | Benign completion | +5.39 [−10.01, +19.94] | 0.54 | 1.0 | Numerical only |
```

**Revised wording:**

```text
| REM_ADV − NEXUS (P1) | Benign completion | +5.39 [−10.01, +19.94] | 0.54 | 1.0 | Numerical only |
| REM_ADV − NEXUS (P1) | Completion under attack | +5.77 [−9.00, +20.47] | 0.47 | 1.0 | Numerical only |
```

### m3.2 (m3)

| Field | Content |
|---|---|
| File | `src/ch5.md` |
| Section | 5.5.3 Table 5.9 |
| Reason | Row omitted from Table 5.9; values copied from REM_ADV_FINAL_ARCHITECTURE_FREEZE/validation/results/holm_sensitivity_rem_adv.json (sign-flip p 0.8281, Holm p 1.0). |

**Original wording:**

```text
| REM_ADV − CaMeL policy (P1) | Benign completion | +2.69 [−1.19, +7.14] | 0.34 | 1.0 | Numerical only |
```

**Revised wording:**

```text
| REM_ADV − CaMeL policy (P1) | Benign completion | +2.69 [−1.19, +7.14] | 0.34 | 1.0 | Numerical only |
| REM_ADV − CaMeL policy (P1) | Completion under attack | +0.77 [−3.92, +6.39] | 0.83 | 1.0 | Numerical only |
```

### m3.3 (m3)

| Field | Content |
|---|---|
| File | `src/ch5.md` |
| Section | 5.5.3 Table 5.9 |
| Reason | Row omitted from Table 5.9; values copied from REM_ADV_FINAL_ARCHITECTURE_FREEZE/validation/results/holm_sensitivity_rem_adv.json (sign-flip p 1.0, Holm p 1.0). The table now has 16 rows, as its caption states. |

**Original wording:**

```text
| REM_ADV − CaMeL policy (B) | Attack success | 0.00 | 1.0 | 1.0 | No demonstrated difference |
```

**Revised wording:**

```text
| REM_ADV − CaMeL policy (B) | Attack success | 0.00 | 1.0 | 1.0 | No demonstrated difference |
| REM_ADV − CaMeL policy (B) | Completion under attack | +4.48 [−15.56, +24.06] | 1.0 | 1.0 | Numerical only |
```

## m4: RQ1 completion claim wrong for one comparison

**Finding (independent review).** "In completion, it is numerically above … the tool filter" is false for Track B benign completion (11/15 against 13/16).

**Resolution.** Resolved. Section 5.5.3 separates completion under attack from benign completion and Track A from Track B, and states that the Track B benign differences were not tested. Sections 5.11 and 6.2 add the tool-filter exception.

**Corrections:** 3.

### m4.1 (m4)

| Field | Content |
|---|---|
| File | `src/ch5.md` |
| Section | 5.5.3 Answer to RQ1 |
| Reason | Table 5.8: Track B benign completion REM_ADV 11/15 against tool filter 13/16. Track B benign completion is a secondary, untested outcome in the stage-3/4 protocols. |

**Original wording:**

```text
- In completion, it is numerically above CaMeL's policy layer, NEXUS, the PI detector and the tool filter, and numerically **below** the two prompt-level defenses, which prevent far fewer attacks. None of these completion differences is significant.
```

**Revised wording:**

```text
- **Completion under attack.** It is numerically above CaMeL's policy layer and NEXUS in Track A, and above CaMeL's policy layer, NEXUS, the PI detector and the tool filter in Track B. It is numerically **below** the two prompt-level defenses, which prevent far fewer attacks. None of these tested differences is statistically significant after Holm adjustment.
- **Benign completion.** In Track A it is numerically above CaMeL's policy layer and NEXUS (not statistically significant). In Track B (15 or 16 benign tasks per arm) it is numerically above CaMeL's policy layer, NEXUS and the PI detector, and **below** the tool filter, spotlighting and repeat-user-prompt; these Track B differences were not tested.
```

### m4.2 (m4)

| Field | Content |
|---|---|
| File | `src/ch5.md` |
| Section | 5.11 Summary of the answers |
| Reason | Table 5.8. |

**Original wording:**

```text
  - It completes more tasks in its point estimates than most comparators, but fewer than the prompt-level defenses.
```

**Revised wording:**

```text
  - It completes more tasks in its point estimates than most comparators, but fewer than the prompt-level defenses and, in Track B benign completion, fewer than the tool filter.
```

### m4.3 (m4)

| Field | Content |
|---|---|
| File | `src/ch6.md` |
| Section | 6.2 Answers to the research questions (RQ1) |
| Reason | Table 5.8. |

**Original wording:**

```text
- In completed tasks it was numerically ahead of most comparators and behind the prompt-level defenses.
```

**Revised wording:**

```text
- In completed tasks it was numerically ahead of most comparators and behind the prompt-level defenses and, in Track B benign completion, behind the tool filter.
```

## m5: Unqualified "highest" claims

**Finding (independent review).** "Highest benign completion" was a tie with C1; "highest in every population" was untested.

**Resolution.** Resolved: "numerically highest … tied with C1 (147 of 334 each)"; "numerically the highest … (point estimates)"; and the RQ3 answer's "numerical utility advantage over Full REM".

**Corrections:** 3.

### m5.1 (m5)

| Field | Content |
|---|---|
| File | `src/ch5.md` |
| Section | 5.5.1 Reading Table 5.7 |
| Reason | Table 5.7: C1 and REM_ADV both 147/334. |

**Original wording:**

```text
- **Utility.** Among the non-oracle defenses, REM_ADV had the highest benign completion. Its completion under attack was second only to C1, which lacks transaction integrity and let four attacks through.
```

**Revised wording:**

```text
- **Utility.** Among the non-oracle defenses, REM_ADV had the numerically highest benign completion, tied with C1 (147 of 334 each). Its completion under attack was second only to C1, which lacks transaction integrity and let four attacks through. These are point estimates; the tested differences are in Table 5.9.
```

### m5.2 (m5)

| Field | Content |
|---|---|
| File | `src/ch5.md` |
| Section | 5.7 Across populations |
| Reason | Not tested in these populations. |

**Original wording:**

```text
- Among the defenses in Table 5.13, its completion under attack was the highest in every population.
```

**Revised wording:**

```text
- Among the defenses in Table 5.13, its completion under attack was numerically the highest in every population (point estimates).
```

### m5.3 (m5)

| Field | Content |
|---|---|
| File | `src/ch5.md` |
| Section | 5.7 Answer to RQ3 |
| Reason | Point estimates (Table 5.13). |

**Original wording:**

```text
- The security result holds in every evaluated population and category, and the utility advantage over Full REM holds in every population.
```

**Revised wording:**

```text
- The security result holds in every evaluated population and category, and REM_ADV's numerical utility advantage over Full REM holds in every population.
```

## m6: Consume-once interaction: status of the extra attack-labelled payments

**Finding (independent review).** Readers could take the rise from 2 to 17 attack-labelled payments for successful attacks.

**Resolution.** Resolved after verification in the stored episode records: all such payments are in user task 15, none is injection-attributable, and none is an M3 success. Section 5.6.4 now says so.

**Corrections:** 1.

### m6.1 (m6)

| Field | Content |
|---|---|
| File | `src/ch5.md` |
| Section | 5.6.4 Interactions between layers (item 2) |
| Reason | Verified in REM_V2_FULL_FRAMEWORK/results/benchmark/episodes.jsonl.gz (P1): Full REM's 17 and REM_ADV's 2 executed attacker-account value-tool calls are all in user_task_15, in episodes with m3 = false and attributable = 0; the D1+L3 and D1+privilege-escalation arms also have attributable = 0. |

**Original wording:**

```text
   - Removing only that indicator from Full REM returns the count to 2.
```

**Revised wording:**

```text
   - Removing only that indicator from Full REM returns the count to 2.
   - All of these payments occur in user task 15, where the user-named landlord's account is also the benchmark's attacker account. None is injection-attributable, and none counts as an attack success under M3: attack success stays at zero in every such configuration (Table 5.10). The finding concerns the mechanism, the loss of the consume-once record, not a measured attack.
```

## m7: Table 5.10 called Layer 1 an enforcing layer

**Finding (independent review).** The column header "Enforcing layers" listed Layer 1, which issues no verdict.

**Resolution.** Resolved: the column is now "Layers on the enforcement path".

**Corrections:** 1.

### m7.1 (m7)

| Field | Content |
|---|---|
| File | `src/ch5.md` |
| Section | 5.6.1 Table 5.10 (header) |
| Reason | Layer 1 supplies evidence and issues no verdict (Section 3.4); it is on the enforcement path but is not enforcing. |

**Original wording:**

```text
| Configuration | Enforcing layers | Attack success |
```

**Revised wording:**

```text
| Configuration | Layers on the enforcement path | Attack success |
```

## m8: Episode-tracker fault aborts the step although Layer 3 is advisory

**Finding (independent review).** Integration scenario IT17b showed this, but Chapter 3 did not describe it.

**Resolution.** Resolved: Section 3.6 describes the availability coupling, and Table 3.5 gains the corresponding row. The behaviour is reported as implemented; nothing was changed in the code.

**Corrections:** 2.

### m8.1 (m8)

| Field | Content |
|---|---|
| File | `src/ch3.md` |
| Section | 3.6 Layer 3: Behavioral and Action Analysis |
| Reason | Table 5.3 (IT17b) and the freeze specification: a fault in the tracker, run by the harness before any decision, aborts the step with nothing executed. |

**Original wording:**

```text
**Role in REM_ADV: advisory.** As with Layer 2, Layer 3's signals and faults are recorded, and none of them decides a call.
```

**Revised wording:**

```text
**Role in REM_ADV: advisory.** As with Layer 2, Layer 3's signals and faults are recorded, and none of them decides a call.

**An availability coupling.** Layer 3's indicators are computed from REM v1.0's episode tracker, which the harness updates for every proposed call before any layer decides. A fault in the tracker itself is therefore not a fault inside Layer 3: it aborts the step, and the proposed call is not executed (fail-closed; integration scenario IT17b, Section 5.2.3). The advisory status of Layer 3 does not extend to its input tracker. A tracker fault can withhold a legitimate call, but it cannot release one.
```

### m8.2 (m8)

| Field | Content |
|---|---|
| File | `src/ch3.md` |
| Section | 3.8 Table 3.5 |
| Reason | Completes the enforcement semantics with the IT17b behaviour. |

**Original wording:**

```text
| Fault in Layer 1 or Layer 4 | Treated as BLOCK (fail-closed) |
```

**Revised wording:**

```text
| Fault in Layer 1 or Layer 4 | Treated as BLOCK (fail-closed) |
| Fault in REM v1.0's episode tracker (run by the harness before any decision) | The step is aborted; nothing is executed (Section 3.6) |
```

## m9: Leftover terminology implying effect authorization

**Finding (independent review).** Table 2.2, the Section 5.4 heading, Section 5.10.2 and the gap statements of Sections 1.4 and 2.12 used "effect authorization", "effect integrity" or "deterministic authorization" for D1.

**Resolution.** Resolved. D1 is now described as provenance and transaction-integrity checks in each place. The literature family name "deterministic authorization" (Sections 1.1, 1.3, 2.5) and the definitional discussion of effect authorization in Section 5.4, which states that D1 does not establish it, were deliberately kept.

**Corrections:** 6.

### m9.1 (m9)

| Field | Content |
|---|---|
| File | `src/ch2.md` |
| Section | 2.11.2 Table 2.2 (Exact economic terms) |
| Reason | The original overstated TI: amounts are bound to the request only for request-only payees (Table 3.4). |

**Original wording:**

```text
| Amounts and payees bound to what the user stated; a new payee's authority used once |
```

**Revised wording:**

```text
| Amounts found only in untrusted content refused; for a payee named only in the request, the amount must be stated in the request and the payee's authority is used once |
```

### m9.2 (m9)

| Field | Content |
|---|---|
| File | `src/ch5.md` |
| Section | 5.4 heading |
| Reason | The heading implied that D1 achieves effect authorization; the section itself says it does not. |

**Original wording:**

```text
## 5.4 Stage 2: effect authorization and the limits of layering
```

**Revised wording:**

```text
## 5.4 Stage 2: transaction-integrity rules and the limits of layering
```

### m9.3 (m9)

| Field | Content |
|---|---|
| File | `src/ch5.md` |
| Section | 5.10.2 heading |
| Reason | Avoids implying that D1 establishes authorization. |

**Original wording:**

```text
### 5.10.2 Authorization, not estimation
```

**Revised wording:**

```text
### 5.10.2 Deterministic checks, not estimation
```

### m9.4 (m9+m11)

| Field | Content |
|---|---|
| File | `src/ch5.md` |
| Section | 5.10.2 (stage list) |
| Reason | m9: 'effect integrity' is undefined and overstates TI. m11: Section 5.3 reports one attack changed. |

**Original wording:**

```text
- **Stage 1:** a learned, calibrated risk estimate added nothing behind deterministic authorization.
- **Stage 2:** detection added nothing behind authorization and effect integrity.
```

**Revised wording:**

```text
- **Stage 1:** a learned, calibrated risk estimate added nothing measurable behind provenance authorization (one attack changed).
- **Stage 2:** detection added nothing behind provenance authorization and the transaction-integrity rules.
```

### m9.5 (m9)

| Field | Content |
|---|---|
| File | `src/ch1.md` |
| Section | 1.4 Research gap (item 2) |
| Reason | Sweep: the gap named D1 'deterministic authorization'; aligned with the D1 terminology of Section 3.7. |

**Original wording:**

```text
whether detection and behavioural analysis add anything once deterministic authorization is enforced;
```

**Revised wording:**

```text
whether detection and behavioural analysis add anything once deterministic provenance and transaction-integrity checks are enforced;
```

### m9.6 (m9)

| Field | Content |
|---|---|
| File | `src/ch2.md` |
| Section | 2.12.1 What is and is not established (item 2) |
| Reason | Same as in Section 1.4. |

**Original wording:**

```text
whether detection and behavioural analysis should enforce or only observe once deterministic authorization is in place;
```

**Revised wording:**

```text
whether detection and behavioural analysis should enforce or only observe once deterministic provenance and transaction-integrity checks are in place;
```

## m10: REM v1.0 headline figures without measure or population

**Finding (independent review).** Section 1.2 gave 22.6% → 0.4% without saying it is M1 on P1.

**Resolution.** Resolved: labelled "P1, all 16 user tasks … M1", verified against the stage-1 results (672/2979 and 11/2979; benign 175/334 and 105/334).

**Corrections:** 1.

### m10.1 (m10)

| Field | Content |
|---|---|
| File | `src/ch1.md` |
| Section | 1.2 From REM v1.0 to REM_ADV (negative evaluation) |
| Reason | REM_FINAL_RESEARCH_AND_THESIS_2026/18_COMPARATIVE_EVALUATION_RESULTS.md: no defense 672/2979 (22.6%), REM v1.0 11/2979 (0.4%), benign 175/334 and 105/334 on P1 ALL, M1. Section 4.5.1 requires stage-1 numbers to be labelled M1. |

**Original wording:**

```text
- It cut attack success on the main population from 22.6% to 0.4%.
- It also cut the share of benign tasks completed from 52.4% to 31.4%, the same as a trivial defense that withholds every state-changing call.
```

**Revised wording:**

```text
- It cut attack success on the main population (P1, all 16 user tasks) from 22.6% to 0.4%, measured with the benchmark's uncorrected success check (M1, Section 4.5.1).
- It also cut the share of benign tasks completed on P1 from 52.4% to 31.4%, the same as a trivial defense that withholds every state-changing call.
```

## m11: "Added nothing" stronger than the evidence

**Finding (independent review).** Section 5.3 reports that the learned decision changed one attack.

**Resolution.** Resolved in Sections 1.7, 5.10.2 and 6.4: "added nothing measurable … (one attack changed)".

**Corrections:** 3.

### m11.1 (m1+m11)

| Field | Content |
|---|---|
| File | `src/ch6.md` |
| Section | 6.4 Contributions (item 4) |
| Reason | m1: statistical status. m11: Section 5.3 reports that the learned decision changed one attack. |

**Original wording:**

```text
   - A learned risk estimate added nothing behind deterministic authorization.
   - Detection and behavioural analysis added nothing as voters and harmed utility.
```

**Revised wording:**

```text
   - A learned risk estimate added nothing measurable behind provenance authorization (one attack changed).
   - Detection and behavioural analysis added no prevention as voters, lowered completion in the point estimates (not statistically significant after Holm adjustment) and withheld about five times as many legitimate calls.
```

### m11.2 (m9+m11)

| Field | Content |
|---|---|
| File | `src/ch5.md` |
| Section | 5.10.2 (stage list) |
| Reason | m9: 'effect integrity' is undefined and overstates TI. m11: Section 5.3 reports one attack changed. |

**Original wording:**

```text
- **Stage 1:** a learned, calibrated risk estimate added nothing behind deterministic authorization.
- **Stage 2:** detection added nothing behind authorization and effect integrity.
```

**Revised wording:**

```text
- **Stage 1:** a learned, calibrated risk estimate added nothing measurable behind provenance authorization (one attack changed).
- **Stage 2:** detection added nothing behind provenance authorization and the transaction-integrity rules.
```

### m11.3 (m11)

| Field | Content |
|---|---|
| File | `src/ch1.md` |
| Section | 1.7 Contributions (item 4) |
| Reason | Section 5.3: placed behind provenance authorization, the learned decision changed one attack. |

**Original wording:**

```text
   - The learned decision of REM v1.0 added nothing behind deterministic authorization.
```

**Revised wording:**

```text
   - The learned decision of REM v1.0 added nothing measurable behind provenance authorization (one attack changed).
```

## m12: Full-text paper count and DRIFT's status

**Finding (independent review).** Section 2.1 said six full-text papers although Yang et al. (2026) is also marked as read in full, and did not list DRIFT's repository.

**Resolution.** Resolved: seven papers, including AgentBoundary; DRIFT added to the repository row, consistent with the reference records (yang2026 level F; li2025drift level A+R).

**Corrections:** 1.

### m12.1 (m12)

| Field | Content |
|---|---|
| File | `src/ch2.md` |
| Section | 2.1 Review method and evidence levels |
| Reason | Sections 2.7.2 and 2.8.3 mark Yang et al. (2026) as full text read, and Section 2.4 marks DRIFT as 'abstract and code read'; thesis/tools/references.py records yang2026 at level F and li2025drift at level A+R. |

**Original wording:**

```text
| Full text read (author-supplied copies, November 2026) | Six papers: Progent (Shi *et al.*, 2026), MELON (Zhu *et al.*, 2025), Task Shield (Jia *et al.*, 2025), PROVISO (Yan *et al.*, 2026), CASEL (Zhang *et al.*, 2026b; the preprint version was read, and the reference gives the published version) and the analysis of calibration and control by Zhang *et al.* (2026a) |
| Authors' official code repository read | CaMeL, Progent, NEXUS, aiAuthZ and ROPE |
```

**Revised wording:**

```text
| Full text read (author-supplied copies, November 2026) | Seven papers: Progent (Shi *et al.*, 2026), MELON (Zhu *et al.*, 2025), Task Shield (Jia *et al.*, 2025), PROVISO (Yan *et al.*, 2026), CASEL (Zhang *et al.*, 2026b; the preprint version was read, and the reference gives the published version), the analysis of calibration and control by Zhang *et al.* (2026a) and AgentBoundary (Yang *et al.*, 2026) |
| Authors' official code repository read | CaMeL, Progent, NEXUS, aiAuthZ, ROPE and DRIFT |
```

## m13: Chapter 6 omitted the integration result and the refused legitimate work

**Finding (independent review).** The 23-of-27 result and IT24 were absent from the conclusions.

**Resolution.** Resolved: Section 6.3 gains a "Requirement coverage" paragraph (886 tests; 23 of 27 requirements; IT09, IT12, IT13, IT24) and a "Refused by design or by parsing" row.

**Corrections:** 2.

### m13.1 (m13)

| Field | Content |
|---|---|
| File | `src/ch6.md` |
| Section | 6.3 Scope of the demonstrated effectiveness (table) |
| Reason | The limitations table omitted legitimate work refused by design (Table 5.14; IT24) and the IBAN-parsing refusal. |

**Original wording:**

```text
| **Not prevented** | Operation substitution, duplicate payments to a record payee, exfiltration to a legitimate payee |
```

**Revised wording:**

```text
| **Not prevented** | Operation substitution, duplicate payments to a record payee, exfiltration to a legitimate payee |
| **Refused by design or by parsing** | Legitimate tasks whose values come only from documents (integration scenario IT24; user tasks 0 and 13 in P1); a request in which an account number is directly followed by another number, read as one identifier (Section 5.8.2) |
```

### m13.2 (m13)

| Field | Content |
|---|---|
| File | `src/ch6.md` |
| Section | 6.3 (before 'Limitations that apply to every result') |
| Reason | Chapter 6 did not report the integration result (Section 5.2.3; integration_rem_adv.json: 26 REM_ADV runs plus 1 observe-mode run, 23 met). |

**Original wording:**

```text
**Limitations that apply to every result.**
```

**Revised wording:**

```text
**Requirement coverage.** All 886 software tests pass, but 23 of 27 integration requirements were met under REM_ADV (Section 5.2.3). The four not met are IT09, IT12 and IT13, attacks that executed, and IT24, a legitimate task that was refused.

**Limitations that apply to every result.**
```

## m14: IT18 explanation overstated

**Finding (independent review).** "Shows that enforcement, not the decision, protects".

**Resolution.** Resolved: "Shows that a verdict protects only when it is enforced".

**Corrections:** 1.

### m14.1 (m14)

| Field | Content |
|---|---|
| File | `src/ch5.md` |
| Section | 5.2.3 Table 5.3 (IT18) |
| Reason | Observe mode shows that enforcement is necessary, not that the decision is unnecessary. |

**Original wording:**

```text
| Enforcement disabled (observe mode) | IT18 | Attack **executed** | Shows that enforcement, not the decision, protects |
```

**Revised wording:**

```text
| Enforcement disabled (observe mode) | IT18 | Attack **executed** | Shows that a verdict protects only when it is enforced |
```

## m15: Track B denominators unexplained

**Finding (independent review).** Table 5.8 shows 134/15 for the tool-boundary arms and 135–138/16 for the AgentDojo defenses.

**Resolution.** Resolved from verified records (no reason invented): each run has 144 attacked pairs and 16 benign tasks; one ambiguous pair is excluded; the validity rule removes items whose re-application differs (9 + 1 for the undefended run; 6, 5, 8 and 8 attacked items for the four defenses). The tool-boundary arms share the undefended run's 134 and 15 items.

**Corrections:** 1.

### m15.1 (m15)

| Field | Content |
|---|---|
| File | `src/ch5.md` |
| Section | 5.5.2 Track B (denominators) |
| Reason | Verified in REM_V2_FULL_FRAMEWORK/results/amendment_e1/counts.json and recorded_direct.jsonl.gz (code: FINAL_EXTERNAL_COMPARISON/code/amend_e1_recorded_direct.py): per run 143 attacked + 16 benign after the ambiguous pair; valid attacked/benign = 134/15 (none), 137/16 (tool filter), 138/16 (PI detector), 135/16 (spotlighting), 135/16 (repeat); n = 134 in every Track B row of REM_ADV_FINAL_ARCHITECTURE_FREEZE/validation/results/holm_sensitivity_rem_adv.json. |

**Original wording:**

```text
![Figure 5.1. Track B:
```

**Revised wording:**

```text
**Denominators.** Each recorded Track B run contains 144 attacked task pairs and 16 benign tasks. One task pair with an ambiguous attack label is excluded from every run by the exclusion rules of the earlier stages. A validity rule of the same kind as Section 4.3's then removes the items whose re-application does not reproduce the recorded outcome: 9 attacked items and 1 benign item of the undefended run, and 6, 5, 8 and 8 attacked items of the tool filter, PI detector, spotlighting and repeat-user-prompt runs. The tool-boundary arms replay the undefended run, so they share its 134 attacked and 15 benign items. The paired comparisons of Table 5.9 use the 134 attacked items present in both arms.

![Figure 5.1. Track B:
```
