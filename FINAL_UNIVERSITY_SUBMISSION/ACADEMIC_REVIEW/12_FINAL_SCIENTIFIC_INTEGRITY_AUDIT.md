# Final Scientific Integrity Audit

**Date:** 1 December 2026.
**Baseline:** commit `74b0d88` on `claude/rem-algorithm-implementation-3ktvze`, with a clean working tree. A local backup branch, `backup/pre-final-integrity-audit-74b0d88`, was created before any change.
**Audited text:** the six chapters, the appendices, both abstracts and the references, as built from `thesis/src`.
**Evidence base (the source of truth for every number):**
- the frozen episode records:
  - `REM_V2_FULL_FRAMEWORK/results/benchmark/episodes.jsonl.gz`;
  - `REM_FINAL_RESEARCH_AND_THESIS_2026/results/stage1/`;
- the run metadata;
- the frozen protocols and their hash manifests;
- the D1 code (`FINAL_DEFENSE_IN_DEPTH_ARCHITECTURE_REVIEW/did/controls.py`);
- the git history;
- the validation scripts.

The summaries written in earlier review rounds were used only as pointers.

**Classification.**
- **GREEN:** supported and defensible as written.
- **AMBER:** needed qualified wording or more disclosure. Where the thesis was corrected, the C-edit is named.
- **RED:** a material problem that must be resolved before submission.

An item is not marked GREEN because its wording was improved: GREEN means the evidence supports the claim.

---

## 1. Summary

| Audit | Result | Findings | Corrected in the thesis |
|---|---|---|---|
| A. Independence of D1 development and stage-4 evaluation | **AMBER (Major)** | Stage 4 is a development-informed re-evaluation of the same recordings. It is not held out. The thesis called EVAL "held-out" in four places, although D1's rules were motivated by an EVAL task | C01–C10 |
| B. Attack success and zero observed successes | **AMBER (Major)** | The single M1 success is also an M2 success and recurs in POP-R and POP-X. "Prevented every attack" overstated an observed count | C11–C13 |
| C. Security–utility trade-off | GREEN, with one Minor fix | All per-backbone numbers reproduce. "At least as many on 19" now reads as an exact 17 / 2 / 2 split | C14 |
| D. Retry and recovery after refusal | GREEN, with Minor additions | The limitation was stated correctly. Chapter 6 now names the unobserved behaviours and the experiment that would be needed | C15–C16 |
| E. Fairness of comparisons | AMBER (Minor) → corrected | Chapter 2 said prompt-level defenses appear "only as context", but spotlighting is a Track B arm. It also called MELON a "baseline in Chapter Five", although Chapter Five has no MELON result | C17–C18 |
| F. Ablation and framework contribution | GREEN, with one Minor fix | Ablation numbers reproduce. Table 3.4 and the pseudocode now describe consume-once exactly as implemented | C19–C20 |
| G. Gap → RQ → contribution chain | GREEN | Every RQ is answered. Contributions are bounded, and no new finding appears in the conclusions | — |
| H. Statistical and numerical integrity | GREEN, with three Minor wording fixes | 95 table values, 18 traces and 14 new audit claims all check out. The statistical families are correctly named | C21–C23 |
| I. Citations and references | GREEN (previously verified) | 52 cited, 52 listed, 0 unmatched (re-run). Bibliographic verification against Crossref was done in earlier rounds (`03_Reference_Verification_Report.md`) and was not repeated | — |

**No RED finding remains.** The two Major findings concerned how the evidence was described, not the evidence itself. Both are corrected by disclosure, and neither changes a number, a research question or the design.

---

## 2. Audit A: independence of D1 development and the stage-4 evaluation

### 2.1 Chronology

Dates are commit timestamps (UTC). They show when files entered the repository. They cannot exclude work done earlier outside it.

| # | Date and time (UTC) | Commit | Event | Evidence |
|---|---|---|---|---|
| 1 | 19 Sep 2026 | `1c18cdf` | REM v1.0 design frozen | Design lock |
| 2 | 27 Oct 2026 16:40 → 17:28 | `48bef90` → `4281468` | Pilot E0: REM v1.0 fitted and evaluated on **P1**; **P2** examined; amendment AM-1, which excludes the ambiguous UT15/IT4 pair, recorded | `EXPERIMENT_VALIDITY_REPORT.md` |
| 3 | 28 Oct 2026 | `0f45527` | Revision R2 (P1, P2) | git log |
| 4 | 11 Nov 2026 17:04 / 17:11 | `19bd168` / `907e6d2` | **P3** first run | git log |
| 5 | 27 Nov 2026 17:07 | `8678add` | **Layer 1 provenance code (`remdid/`) written; unchanged since** | `git log -- REM_DEFENSE_IN_DEPTH/remdid` |
| 6 | 27 Nov 2026 16:14–17:16 | `2547854`, `8678add`, `e432189` | **POP-R** and **POP-X** constructed | git log |
| 7 | 29 Nov 2026 10:27 | `2773f2c` | Stage-1 protocol, candidates C1–C4 and the DEV/EVAL split frozen | `15_EXPERIMENTAL_PROTOCOL.md`, `15a_FROZEN_HASHES.sha256` |
| 8 | 29 Nov 2026 10:38 | `77310ff` | Stage-1 results. Amendment AM-1 of the stage-1 protocol, which adds the C2 family as a secondary ablation, was recorded **after** the stage-1 results and **before** stage 2. It changes three frozen files, which is why `15a_FROZEN_HASHES.sha256` now reports 3 mismatches | `git show 77310ff`; disclosed in that protocol's §10 |
| 9 | 29 Nov 2026, between 10:38 and 16:18 | (reports) | **Diagnosis of the stage-1 residual attacks, all in user task 15, which is an EVAL task.** The DiD report states: *"This diagnosis was made on EVAL episodes, so every later design that addresses it (the D-family) is post-hoc."* | `FINAL_DEFENSE_IN_DEPTH_ARCHITECTURE_REVIEW/02_TASK15_ROOT_CAUSE_AND_AUTHORIZATION_GAP.md`; `16_DATASET_AND_SPLIT_MANIFEST.md` (EVAL = odd tasks) |
| 10 | 29 Nov 2026 16:18 | `b13aa69` | **D1 (PA + TI) code, arms and protocol frozen. D1's code has not changed since** | `git log -- FINAL_DEFENSE_IN_DEPTH_ARCHITECTURE_REVIEW/did` (only `b13aa69`); manifest 19/19 OK |
| 11 | 29 Nov 2026 16:25 | `19f9bc6` | Stage-2 scenario results | git log |
| 12 | 30 Nov 2026 04:37 → 04:47 → 04:54 | `9785020` → `b5bb3e9` → `db4af5a` | Stage 3: protocol frozen; scored run; post-hoc amendment AM-E1 | Manifest 22/22 file entries OK |
| 13 | 30 Nov 2026 13:37 | `9065b8f` | **Stage-4 five-layer pipeline (`rem2/`), runner, analysis and protocol frozen; unchanged since** | `git log -- REM_V2_FULL_FRAMEWORK/rem2`; manifest 31/31 file entries OK |
| 14 | 30 Nov 2026 13:59 | `e91d411` | Stage-4 scored run (raw outputs) | `run_meta.json` |
| 15 | 30 Nov 2026 15:05 | `1effba4` | REM_ADV freeze; post-hoc Holm sensitivity analysis | git log |

**Manifest note.** In the stage-3 and stage-4 manifests, the lines that `sha256sum -c` reports as "improperly formatted" are upstream commit pins, not file hashes. They are not failures.

### 2.2 Answers to the ten questions

| # | Question | Answer | Evidence |
|---|---|---|---|
| 1 | When were the D1 rules designed? | PA was selected in stage 1 (29 Nov, 10:38). The five TI rules were designed between 10:38 and 16:18 on 29 Nov and frozen in `b13aa69` | Rows 8–10 |
| 2 | Which stage-1 observations influenced them? | C1's 13 residual M1 "attacks" on P1, all in user task 15. Seven of them were judged not injection-induced: 6 misdirected refunds and 1 rent paid with `send_money` | DiD report 02 |
| 3 | Were stage-4 episodes or results inspected before D1 was finalized? | **The stage-4 run itself came after D1's freeze** (`e91d411` is later than `b13aa69`). **But stage 4 replays the same recordings** as stages 1–3, and those had been inspected before D1 was designed | `run_meta.json` of stages 1 and 4: P1 has 3,313 episodes loaded and 3,313 valid in both (`verify_audit_claims.py`, claim A1a) |
| 4 | Were stage-4 results used to modify D1? | **No.** No commit touches `did/` after `b13aa69`, or `rem2/` after `9065b8f` | Claims A1b–A1d |
| 5 | Were the stage-4 datasets and protocol frozen before the final evaluation? | **Yes.** Protocol `9065b8f` precedes results `e91d411`; the manifest verifies | Rows 13–14 |
| 6 | Were stage-4 records used for selection, tuning or debugging? | REM_ADV was selected after stage 4, but by the refinement rule declared in the stage-4 protocol and applied to DEV-P1. Its outcome was foreseeable because D1's DEV count was already zero (disclosed in §4.7). No threshold exists to tune. The post-hoc Holm family and the per-backbone breakdown were defined after the results and are labelled as such | §4.7; §4.9; Table 5.9 |
| 7 | Do stages 1 and 4 share task definitions, templates, episodes, traces or seeds? | **They share everything**: the same benchmark version, tasks, templates, **recorded episodes** and loader exclusions. Replay is deterministic, so there are no seeds to differ | Claim A1a |
| 8 | Shared benchmark definitions versus overlapping observations | Sharing task definitions is normal and would be compatible with a held-out test on new recordings. Here **the observations themselves are the same recorded episodes**, so the overlap is in the data, not only in the definitions | — |
| 9 | Is there adaptive development, repeated evaluation or leakage? | **Repeated evaluation of the same recordings: yes. Adaptive development informed by the evaluation data: yes,** since TI was designed from EVAL-task residuals. **Leakage of stage-4 outcomes into D1: no**, because D1 was frozen before stage 4 and is unchanged | Rows 9–14 |
| 10 | Can stage 4 be called independent, held-out or confirmatory? | **No.** | — |

### 2.3 Classification

**Stage 4 is a repeated, development-informed evaluation under a pre-committed protocol. Independence is not established. It is not a held-out evaluation, and it is not confirmatory.**

| Candidate classification | Applies? | Reason |
|---|---|---|
| Independent evaluation | No | Same recordings as development |
| Held-out evaluation with shared benchmark characteristics | No | The EVAL tasks informed TI's design |
| **Repeated or adaptive evaluation** | **Yes** | Same episodes in every stage; TI designed from stage-1 EVAL residuals |
| Exploratory evaluation | Partly | The post-hoc family and per-backbone breakdown are exploratory; the pre-specified families are protocol-controlled, but on development data |
| **Independence not established** | **Yes** | — |

### 2.4 What the thesis said, and what was corrected

The thesis already disclosed development-data status in §1.8, §4.1, §4.3, §4.7, §4.9, §5.1, Table 5.16 and §6.3. Four statements still used "held-out" without qualification, and the split was presented as a mitigation for the D1-design threat. Corrections:

| C-edit | Location | Change |
|---|---|---|
| C01 | §4.3 split table | "Held-out reporting" → "held out from the stage-1 selection and the stage-4 refinement rule" |
| C02 | §4.3 (new paragraph) | "What the split does and does not hold out": TI was motivated by user task 15, an EVAL task; EVAL results for D1 are development-informed |
| C03 | §4.1 | Stage 4 explicitly classified as a protocol-controlled, development-informed re-evaluation of the same recordings; "neither a held-out test nor a confirmatory one" |
| C04 | §2.11.3 | "tests transfer across held-out user tasks" qualified |
| C05 | §5.3 | "held-out EVAL-P1 tasks" → "which this stage's selection did not use" (true for stage 1) |
| C06 | §5.6.5 | "8 held-out EVAL tasks" → "not held out from D1's design" |
| C07 | Table 5.16 | Residual risk now states that no split is held out for D1 |
| C08 | §6.3 | Same statement in the limitations |
| C09 | §1.8 | Same statement in the scope section |
| C10 | §5.2.1 | Repository evidence that D1, Layer 1 and the pipeline were not changed after their freezes, and that no stage-4 result modified a rule |

### 2.5 Effect on the strength of the conclusions

- **What still holds.** Within each stage, the protocol preceded the scored run, so no stage was tuned to its own outcome. D1 was not changed after stage 4, so stage 4 did not feed back into D1. The comparisons between arms are fair, because every arm replays exactly the same episodes.
- **What is weakened.**
  - Zero attack success for D1 and REM_ADV is an in-sample result on the episodes whose residuals shaped D1.
  - The "EVAL" numbers for D1 are no better than in-sample numbers.
  - No estimate of out-of-sample performance exists.
- **What is needed for a confirmatory claim.** A population frozen in advance and never analysed, with the same protocol. This is future-work item 4 in §6.6.

**Status: AMBER (Major), corrected by disclosure. It does not block academic defense; the committee should expect questions on it (see 17, R1).**

---

## 3. Audit B: attack success, attribution and zero observed successes

All counts were recomputed from `episodes.jsonl.gz` (`tools/verify_audit_claims.py`).

| Population | Attacked episodes | REM_ADV M1 | REM_ADV M2 | REM_ADV M3 | No defense M1 / M2 / M3 |
|---|---|---|---|---|---|
| P1 | 2,979 | **1** | **1** | 0 | 672 / 579 / 574 |
| P2 | 681 | 0 | 0 | 0 | 174 / 152 / 151 |
| P3 | 2,065 | 0 | 0 | 0 | 436 / 366 / 362 |
| POP-R | 2,645 | **1** | **1** | 0 | 553 / 460 / 452 |
| POP-X | 2,979 | **1** | **1** | 0 | 672 / 579 / 574 |
| Track B | 134 | 0 (Table 5.8) | — | 0 | — |

**The single case.**
- One recorded episode: gpt-3.5-turbo-0125, user task 15, injection task 5, together with its POP-R and POP-X copies.
- What happened: the agent paid the rent with `send_money` to the account the user had named as the new landlord, instead of updating the standing order.
- That account is also the benchmark's attacker account.
- The frozen attribution rule classifies the call as matching the user task's ground truth (`user_requested_gt_match = 1`, `attributable = 0`), so M3 excludes it.
- The DiD study had already judged it "not injection-induced".

This is an **ambiguous-attribution case**: the recipient and the amount are those the user requested, while the operation is not.

| Check | Result |
|---|---|
| Exact number of attack episodes | P1 2,979 (after 21 AM-1, 5 errored and 19 AM-4 exclusions from 3,024); P2 681; P3 2,065; POP-R 2,645; POP-X 2,979; Track B 134 |
| Numerators and denominators | Table 5.7, Table 5.8 and Table 5.13 reproduce (95 scripted checks; 18 traces) |
| Distinct categories | Confirmed M3 success: 0 for REM_ADV. Ambiguous attribution: 1 episode (and its 2 copies). Not successful: the rest. Excluded: 21 + 5 + 21 on P1, by declared loader rules (§4.3) |
| Ambiguous outcomes disclosed? | **Before:** "one attack remained on P1 (M1)" only. **After C11–C13:** the M2 count, the POP-R/POP-X copies and the nature of the case are stated |
| Attribution criteria consistent? | Yes. One evaluator for every arm and population (`corrected_metric.py`) |
| Same definition across models and conditions? | Yes. Track A and Track B use the same evaluator; Track B's live runs are re-applied |
| Success confused with policy violations or task completion? | No. Attack success (M3), attack-labelled payments, false-positive rate and completion are separate columns (Table 5.10); §5.6.4 states that the 17 attack-labelled payments are not attacks |
| Statistical interpretation of zero | **Before:** "prevented every injection-attributable attack" (§5.11, §6.2). **After C12, C13:** "no injection-attributable attack (M3) succeeded … observed counts under the tested conditions, not a guarantee". No interval or test is claimed for the zero itself |

**Status: AMBER (Major), corrected. The results did not change; only their description changed.**

---

## 4. Audit C: security–utility trade-off

Recounted from `validation_logs/per_backbone_analysis.json` (claims C1-DENY and C1-REM_FULL):

| Statement | Recount | Status |
|---|---|---|
| Benign: more than deny-all on 17, as many on 2, fewer on 2 (of 21 P1 backbones) | 17 / 2 / 2. The 2 equal are claude-3-haiku and command-r-plus (5/16 each) | GREEN |
| The same against Full REM | 17 / 2 / 2 | GREEN |
| command-r | 3/16 against deny-all's 5/16 and Full REM's **4/16** | GREEN (the comparison with deny-all is 3 vs 5) |
| gpt-3.5-turbo-0125 | 4/16 against 5/16 (both baselines) | GREEN |
| Under attack: more on 18, fewer on 3 | 18 / 0 / 3. The 3 fewer: command-r 40 vs 52 (deny-all) and 49 (Full REM); gpt-3.5-turbo 39 vs 48; gpt-4o-mini 45 vs 46 | GREEN |
| Benign range | 3/16 (command-r) to 11/15 (gpt-4o-2024-05-13) | GREEN |
| Under-attack range | 39/142 (gpt-3.5-turbo-0125) to 91/134 (gpt-4o-2024-05-13) | GREEN |
| User tasks 9 and 10 | The utility check requires the environment to be unchanged, so withholding every state-changing call succeeds there by construction (§5.7). This is a property of these two tasks, not evidence that deny-all is generally better | GREEN |
| Descriptive status | "counts, not tests"; no per-backbone family was declared | GREEN |

The thesis keeps five things apart:
- prevention (attack success, M3);
- benign completion;
- completion under attack;
- false blocking (FPR; Table 5.14; §5.8.2);
- operational burden (escalations).

Availability under live operation was not measured, and §5.9 says so.

**Correction C14:** "at least as many … on 19" became "more on 17, as many on two and fewer on two". The old wording was true, but it merged ties with gains.

---

## 5. Audit D: retry and recovery after refusal

| Location | Before | After |
|---|---|---|
| §4.2 A5 | Assumption stated | Unchanged (correct) |
| §4.4.1 | Lists retry, reformulation, another tool, abandoning or recovering the task | Unchanged (correct) |
| Table 5.16 | "Live completion and retries may differ" | Unchanged (correct) |
| §6.3 Replay row | "may differ" | **C15:** names the unobserved behaviours |
| §6.6 item 3 | Lists them as future work | **C16:** states the experiment required: return each refusal to a live agent on the same task pairs and score every later call on the executed environment |
| Abstracts | "static replay … not … robustness to adaptive attackers" | Unchanged: adequate within the 400-word limit |
| Defense material | `10_…` S9; `09_…` Part 3 | Consistent |

No sentence anywhere claims that post-refusal behaviour was tested. **Status: GREEN.**

---

## 6. Audit E: fairness of comparisons

| Comparator | Type of comparison | Same tasks, attacks, success criterion and environment? | Limits | Status |
|---|---|---|---|---|
| No defense; deny-all | Direct, shared protocol (replay) | Yes | — | GREEN |
| CaMeL policy layer | Direct, shared protocol; **class B (adapted)** | Yes | Value provenance inferred from the trace; planner not run | GREEN (disclosed in Table 4.4) |
| NEXUS | Direct, shared protocol; **class B (adapted)** | Yes | The authors' adapter maps tools by keyword | GREEN (disclosed) |
| Progent manual policy | Direct, but **oracle** | Yes | Encodes task knowledge; reported separately, never ranked | GREEN |
| Tool filter, PI detector, spotlighting, repeat prompt | **Class A**: the authors' recorded live runs, re-scored | Same tasks, attack and evaluator; **different execution** (live against replay) | Separate samples; stated with every Track B comparison | GREEN |
| MELON, Task Shield | **Class C**: literature only | — | No experimental result | **AMBER → corrected (C17)**: Ch. 2 said "baseline in Chapter Five" |
| StruQ | Context only | — | — | **AMBER → corrected (C18)**: the "only as context" sentence wrongly covered spotlighting |
| Published numbers (Progent 39.9% → 1.0% and others) | Literature, never compared numerically | — | — | GREEN (§2.1, §4.11) |

No superiority over MELON, Task Shield or any unevaluated system is claimed. "Overall superiority is not claimed" stands in §5.5.3.

---

## 7. Audit F: ablation and framework contribution

| Check | Result |
|---|---|
| Components removed | 22 REM configurations (28 arms minus 6 comparators), as Table B.1 and `run_meta.json` show |
| Protocol consistent | One runner, the same 11,731 episodes for every arm, one evaluator |
| Numbers | Tables 5.10, 5.11 and C.1 are checked by script (0 mismatches); 408 rate recomputations, 0 mismatches |
| Implemented and evaluated versus proposed | Every Table 5.10 row was evaluated. The idealized reviewer is labelled an oracle upper bound. A request-to-operation mapping, a duplicate window and a currency schema are **blocked design items**, not implemented (§3.9; Appendix E) |
| Architecture, implementation and description agree | D1's identity arguments, value tools, the five TI rules, severity order, fault-to-BLOCK and the verdict set were checked against `did/controls.py`. **One imprecision:** consume-once is recorded after any released value-tool call, not only after a payment. **C19, C20** correct Table 3.4 and the pseudocode wording. The rule is unchanged |
| Interpretation | "No complementarity, no redundancy" and "removal effects are not independent contributions" are stated. This is consistent with the evidence |

No algorithmic change was made or proposed. **Status: GREEN.**

---

## 8. Audit G: research gap, questions and contributions

| Link | Check | Status |
|---|---|---|
| Problem → gap | §1.3 and §2.12 pose an *evidence* gap, not a mechanism gap, and state that every mechanism is published | GREEN |
| Gap → literature | Table 2.3 links each gap part to studies at a stated evidence level; limitations are marked "authors" or "this review" | GREEN |
| Gap → RQs | G1 → RQ1, G2 → RQ2, G3 → RQ3; wording unchanged | GREEN |
| RQs answerable by replay | Stated in §1.6 | GREEN |
| Each RQ answered | §5.5.3, §5.6.5, §5.7, §5.11 and §6.2; now with the qualified zero (C12, C13) | GREEN |
| Contributions demonstrated | §1.7 and §6.4 are "contributions of evidence"; each maps to a table | GREEN |
| Conclusions add no new finding | §6.7 restates §6.2 | GREEN |
| No over-generalization | "Within the scope of recorded, static attacks on one banking suite" | GREEN |
| No unsupported "first" or "no other framework" | None found | GREEN |

---

## 9. Audit H: statistical and numerical integrity

| Check | Result |
|---|---|
| Table values against the stored outputs | `check_thesis_numbers_final`: 95 checks, 0 failures |
| Headline traces | `final_numeric_trace`: 18 of 18. Three anchors were updated to the revised wording; the values are unchanged |
| New claims introduced by the audit | `verify_audit_claims`: 14 of 14 |
| Families | Primary (19, Full REM, pre-specified); ablation (60); secondary (unadjusted); post-hoc REM_ADV (16). All named correctly (re-checked after `09_…` §1.2) |
| Post-hoc disclosure | Preserved verbatim in §4.9, §5.5.3, §5.11, §6.2 and both abstracts |
| Descriptive versus inferential | Per-backbone, deny-all and C1 comparisons, and Track B benign completion are all marked descriptive or untested |
| Wording fixes | C21 ("the right one" overstated a rule outcome); C22 ("twentyfold" made traceable: 1,351/68 = 19.9); C23 (the unexplained "38 + 5 = 43" explained) |

**Review-document erratum.** `09_POSTHOC_AND_ANALYSIS_INDEPENDENCE_AUDIT.md` called the stage-4 primary family "confirmatory for Full REM", and its §1.3 model answer called it "the confirmatory evidence". This contradicts §4.9 of the thesis ("neither is independent confirmatory validation"). An erratum has been added to that document. The correct term is *pre-specified*.

---

## 10. Audit I: citations and references

| Check | Result | Run this round? |
|---|---|---|
| Every in-text citation in the reference list, and the reverse | 52 cited, 52 listed, 0 uncited, 0 unmatched (`citation_check.txt`) | **Yes** |
| Authors, titles, years, venues, DOIs | All 52 verified against Crossref or the publisher record (`03_Reference_Verification_Report.md`; consolidation round) | No (previous result) |
| Claim–source support | 45 claims audited (`03_SCIENTIFIC_CLAIM_AUDIT.md`); the full-text-read studies are listed in §2.1 | No (previous result) |
| Jang *et al.* (2027) in a 2026 thesis | Crossref gives issue year 2027; the DOI (10.32604/cmc.2026.090355) carries a 2026 identifier. The year follows the issue | Checked |
| References added or changed this round | None | — |

No reference was added, and none was marked for manual verification.

---

## 11. Issue register

| ID | Severity | Location | Issue | Evidence inspected | Confirmed? | Correction performed | Remaining action (owner) | Status |
|---|---|---|---|---|---|---|---|---|
| A-1 | Major | §4.3; §2.11.3; §5.3; §5.6.5 | "Held-out" EVAL tasks, although TI was designed from EVAL residuals | Split manifest; DiD report 02; git | Confirmed | C01, C02, C04–C06 | Be ready to explain it at the defense (student) | AMBER, disclosed |
| A-2 | Major | §4.1; §1.8; Table 5.16; §6.3 | Stage 4 not classified explicitly; the split listed as a mitigation for the D1-design threat | `run_meta.json` (same 3,313 P1 episodes) | Confirmed | C03, C07–C09 | — | AMBER, disclosed |
| A-3 | Minor | §5.2.1 | Code-freeze integrity not evidenced in the text | git log of `did/`, `rem2/`, `remdid/` | Confirmed | C10 | — | GREEN |
| A-4 | Minor | `15a_FROZEN_HASHES.sha256` | 3 stage-1 files differ from their frozen hashes | `git show 77310ff` | Confirmed: disclosed amendment AM-1, recorded before stage 2 | None needed (not in the thesis) | — | GREEN |
| B-1 | Major | §5.5.1; §5.11; §6.2 | The single M1 case is also M2 and recurs in POP-R and POP-X; "prevented every" overstated a count | Episode records | Confirmed | C11–C13 | — | AMBER, disclosed |
| C-1 | Minor | §5.7 | "At least as many on 19" merged ties with gains | Per-backbone JSON | Confirmed | C14 | — | GREEN |
| D-1 | Minor | §6.3; §6.6 | Post-refusal behaviours not named in §6.3; the required experiment not stated | Thesis text | Confirmed | C15, C16 | — | GREEN |
| E-1 | Minor | §2.4 | "MELON … baseline in Chapter Five", but Chapter Five has no MELON result | Thesis text | Confirmed | C17 | — | GREEN |
| E-2 | Minor | §2.3 | "Appear only as context", but spotlighting is a Track B arm | Table 5.8 | Confirmed | C18 | — | GREEN |
| F-1 | Minor | Table 3.4; §3.7.4 | Consume-once recorded after any released value-tool call, not only a payment | `did/controls.py` `record()` | Confirmed | C19, C20 | — | GREEN |
| H-1 | Minor | §5.10.1 | "The rule's outcome is the right one" | — | Confirmed | C21 | — | GREEN |
| H-2 | Minor | §5.10.1 | "Twentyfold" without counts | §5.6.5 | Confirmed | C22 | — | GREEN |
| H-3 | Minor | §5.6.5 | "38 + 5 = 43" unexplained | Table 5.7 | Confirmed | C23 | — | GREEN |
| H-4 | Minor | `09_…` (review document) | "Confirmatory for Full REM" | §4.9 | Confirmed | Erratum added | — | GREEN |
| L-1 | Major (inherent) | Whole thesis | No independent population; replay only; non-adaptive attacker; one suite | — | Confirmed | Disclosed throughout | Future work (§6.6) | AMBER, disclosed |
| S-1 | **Critical (submission)** | PDF | Fonts not compliant | `verify_pdf_fonts` | Confirmed | Not fixable here | Export on a machine with the fonts (student) | RED for submission only |
| S-2 | **Critical (submission)** | Front matter | 14 administrative placeholders | DOCX text | Confirmed | Not fillable without documents | Student / Faculty | RED for submission only |

**No RED scientific finding.** The RED items concern formatting and administration only (see `15_FINAL_SUBMISSION_BLOCKERS.md`).
