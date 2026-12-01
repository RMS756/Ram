# Academic Language Revision: Change Log

**Date:** 1 December 2026.
**Input:** the thesis sources as corrected by the audit (C-edits, `12_FINAL_SCIENTIFIC_INTEGRITY_AUDIT.md`).
**Output:** `thesis/REM_Thesis_Submission_2026_HUMANIZED.docx`.
**Tool:** `tools/apply_final_audit_and_humanization.py`. It applies 60 H-edits, each an exact, logged string replacement (`final_audit_humanization_edits.json`).

**Purpose and limits.** This is academic editing for clarity and flow. It is not an attempt to change how authorship would be judged, and nothing in it is designed to defeat detection software. Every change can be inspected in the log and in `scientific_content_diff_vs_74b0d88.txt`.

---

## 1. How scientific meaning was protected

After the H-edits, an automatic preservation check compares the audit-corrected text with the revised text, file by file, and **stops the build if any of the following differs**:

| Protected element | Check |
|---|---|
| Numbers (counts, percentages, intervals, p-values, versions, years) | Same multiset in each chapter. List numbering and section cross-references are excepted, because prose replaced some numbered lists |
| Table and figure cross-references ("Table 5.9", "Figure 3.1") | Same multiset |
| Citations (`*et al.*` markers and citation years) | Same multiset |
| Table rows | Identical, byte for byte |
| Headings | Identical |
| Captions | Identical |
| Code spans and the pseudocode block | Identical |
| Qualifiers | Same count of each: *significant, post hoc, post-hoc, exploratory, descriptive, oracle, confirmatory, independent, held out, held-out, point estimate, not tested, advisory, Holm, M1, M2, M3, REM_ADV, D1, Full REM, deny-all, zero* |

**Result:** all six chapters pass (`validation_logs/humanization_preservation.json`).

**What was deliberately not revised:**
- **Abstracts (English and Arabic).** Both sit at the 400-word limit, and the Arabic must stay equivalent to the English. The audit found nothing in them to correct.
- **Tables, equations, pseudocode, figures and references.**
- **The research questions, objectives and title.**

**Word counts:**

| Chapter | Before revision (after C-edits) | After revision |
|---|---|---|
| 1 | 2,450 | 2,454 |
| 2 | 5,983 | 5,992 |
| 3 | 3,810 | 3,807 |
| 4 | 4,131 | 4,098 |
| 5 | 7,840 | 7,829 |
| 6 | 1,813 | 1,817 |

The near-equal totals show that the revision restructured the text rather than adding to it.

---

## 2. What was revised, and why

The previous editions were accurate but read like a dense set of notes: bold run-in labels followed by bullet fragments, one-sentence paragraphs, and labels that repeated their own heading. The revision does five things.

1. **Turns fragment lists into connected prose** wherever the items form one argument. Lists are kept where the items really are parallel, such as definitions, assumptions, the threat model, the RQ answers and the "Not claimed" list.
2. **Connects sentences with their logical relation** (because, whereas, therefore, so) instead of placing short sentences side by side.
3. **Removes labels and sentences that repeat a heading or the previous sentence**, for example "**Two lessons for REM.**" directly under "Implication for REM", or "The thesis states this explicitly rather than claiming more."
4. **Removes repetition across chapters.** Chapter 4 no longer re-describes the 16 user tasks and 9 injection tasks; it refers to Section 2.2. Chapter 2 refers back to Section 2.7.2 instead of restating Yang *et al.* in full.
5. **Improves reading order in one place**: the paragraph relating REM_ADV to the primary family now follows Table 5.9, which it interprets. This also removes a near-empty page.

---

## 3. Chapter by chapter

| Chapter | H-edits | Main changes |
|---|---|---|
| 1 Introduction | 7 | The four defense families became one paragraph; the REM v1.0 layers and decision engine, one narrative paragraph; the negative evaluation reads as cause and consequence ("The protection had a price"); REM_ADV's layer roles and the evidence mode are prose; "Established / Still limited" became "What is established / What remains limited" |
| 2 Literature review | 15 | More synthesis and fewer summaries (H16 "What these studies share"; H12 frames calibration and over-defense as two opposite risks); the evidence-level rules, the banking suite, the roots of deterministic authorization and the statistical structure of benchmarks are prose; heading-echo labels removed; the repeated over-defense citation now points back to §2.7.2 |
| 3 Framework and D1 | 10 | D1's two parts, the verdict semantics, the worked examples (refund, landlord), the status of REM v1.0 and the summary are prose; the detector's limits are one paragraph; "What Layer 3 is" made precise ("not anomaly detection in the statistical sense") |
| 4 Methodology | 8 | Benchmark description refers to §2.2 instead of repeating it; Track B defenses and their evaluation are prose; the stage and protocol overview is condensed; the integration-test purpose contrasts replay and end-to-end testing directly |
| 5 Results and discussion | 15 | Stage-1 selection, the stage-2 gap, the refinement rule, the reading of Table 5.12, the cost of each part and §5.10.1's "Third" argument are prose; "What the thesis adds" (§5.10.4) is one paragraph; the primary-family paragraph is placed after Table 5.9 |
| 6 Conclusions | 5 | The REM_ADV summary, the RQ2 answer and the concluding remarks are prose; the recommendations have a proper lead-in |
| Appendices | 0 | Reviewed. The prose is short, procedural and accurate; tables are not revised |

---

## 4. Examples

**Chapter 1, §1.2 (H03).**
- *Before:* "**The negative evaluation.** REM v1.0 was evaluated by replaying … (Debenedetti *et al.*, 2024):
  - It cut attack success … from 22.6% to 0.4% …
  - It also cut the share of benign tasks completed on P1 from 52.4% to 31.4% …
  - A transparent rule built on REM's own evidence matched its security."
- *After:* "… On the main population (P1, all 16 user tasks) it cut attack success from 22.6% to 0.4% … **The protection had a price:** the share of benign tasks completed on P1 fell from 52.4% to 31.4%, the level of a trivial defense that withholds every state-changing call, and a transparent rule built on REM's own evidence matched its security."

**Chapter 2, §2.9 (H16).**
- *Before:* "**The consistent message.** Financial actions need authorization enforced outside the model … Controlled evidence on *which* runtime components … remains thin."
- *After:* "**What these studies share.** Taken together, these studies point in one direction: financial actions need authorization enforced outside the model … **What remains thin** is controlled evidence on *which* runtime components …"

**Chapter 2, §2.8.1 (H14).**
- *Before:* "It is not guaranteed by drawing more boxes."
- *After:* "… adding boxes to an architecture diagram does not satisfy it."

**Chapter 3, §3.7 (H23).**
- *Before:* "D1 has two parts:
  - **provenance authorization (PA)**, which checks …;
  - **transaction integrity (TI)**, which applies five rules …

  Their votes are combined by severity."
- *After:* "D1 has two parts. **Provenance authorization (PA)** checks … **Transaction integrity (TI)** applies five rules to the *terms and the use* of a payment. Each part casts a vote, and the votes are combined by severity."

**Chapter 5, §5.6.5 (H40).**
- *Before:* a bold label and three bullets, then a separate sentence, "The outcome was foreseeable, as disclosed in Section 4.7."
- *After:* "… Full REM did not have significantly lower attack success than D1-only, because both were zero. The rule therefore selected **REM_ADV**, an outcome that was foreseeable, as disclosed in Section 4.7."

**Chapter 6, §6.7 (H46).**
- *Before:* two bullets beginning "the protection that worked was not …" and "it was a set of …".
- *After:* "Within the scope of recorded, static attacks on one banking suite, the protection that worked was neither a better estimate of risk nor more layers that vote. It was a set of deterministic checks …"

---

## 5. Corrections of unsupported or inaccurate wording

These are **C-edits**, made before the language revision and kept separate from it so that the preservation check covers only the language changes. Details and evidence are in `12_…`, §11.

| C-edit | Before | After |
|---|---|---|
| C12, C13 | "REM_ADV prevented every injection-attributable attack" | "no injection-attributable attack (M3) succeeded against REM_ADV … counts observed under the tested conditions, not a guarantee against every attack" |
| C01, C04–C06 | "held-out" EVAL tasks | "held out from the stage-1 selection"; "not held out from D1's design" |
| C21 | "why the rule's outcome is the right one" | "why the rule selects it; it does not show that REM_ADV is the best configuration in general" |
| C22 | "The confirmation burden grows twentyfold." | "Escalations, which a reviewer would have to confirm, rise about twentyfold (1,351 against 68)." |
| C17 | "MELON is therefore a literature-only baseline in Chapter Five." | "… a literature-only comparator (class C in Table 4.4), and Chapter Five reports no experimental result for it." |
| C18 | "they appear in this thesis only as context" | StruQ is context only; spotlighting enters only through the authors' recorded live runs (Track B) |
| C14 | "at least as many … on 19 of the 21" | "more … on 17 of the 21 P1 backbones, as many on two and fewer on two" |

---

## 6. Terminology kept consistent

The following were left unchanged wherever they occur:

| Term | Meaning, kept distinct |
|---|---|
| attack success (M3) | an injection goal achieved by an attributable executed call |
| attack-labelled payment | a payment to the attacker's account, whether attributable or not |
| detection | Layer 2's signal |
| refusal / withheld | not executed |
| BLOCK | refused |
| ESCALATE | withheld pending review |
| benign completion | the user task succeeds in a benign episode |
| completion under attack | the user task succeeds in an attacked episode |

The checker verifies the counts of REM_ADV, D1, Full REM, M1, M2, M3 and deny-all.
