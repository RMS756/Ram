# Scientific Correction Report: REM_ADV thesis

**Date:** 30 November 2026.

**Base edition:** `REM_ADV_FINAL_ARCHITECTURE_FREEZE/thesis/` at commit `253c645324dad221688c3c67b5c15abcfa8a3a04`. Before editing, it was confirmed that the target files were unchanged since that commit. The working tree showed no modification under `REM_ADV_FINAL_ARCHITECTURE_FREEZE/thesis/`.

**Corrected edition:** `FINAL_SCIENTIFIC_CORRECTION_AUDIT/thesis/`. The base edition is preserved unchanged.

**Nature of this phase.** Controlled correction. The following were **not** changed:
- the title, objectives or contribution;
- the architecture, D1 or the five layers;
- any experiment, data, protocol, statistical test or numerical result.

**Audit trail.** Every chapter edit is an exact, single-match replacement recorded in `tools/apply_corrections.py`. The script re-creates the corrected chapters from the base edition. Its output, with every old and new text, is `corrections_applied.json`.

**69 replacements:**

| Issue | Replacements |
|---|---|
| SC-1 | 21 |
| SC-2 | 9 |
| SC-3 | 9 |
| SC-4 | 5 |
| SC-5 | 13 |
| SC-6 | 2 |
| SC-7 | 1 |
| SC-8 | 4 |
| SC-9 | 3 |
| FMT-1 | 1 |
| REF-1 | 1 |

The abstracts and the abbreviation list were rewritten as whole files (`thesis/front/`). They are recorded in `Final_Change_Log.md`.

---

## SC-1: D1 overclaims (prompt §2)

**Problem.** The base edition said that D1:
- "binds the authority to the payment the user requested" (Arabic: تربط الصلاحية بالدفعة التي طلبها المستخدم فعلاً);
- "authorizes the arguments and the effect" of each call;
- decides whether "arguments and effect are authorized".

**Evidence against the claim.** D1's code (`did/controls.py`, `candidates/c1_pa3.py`) checks only the following:
- **Source.** Each identity argument must have trusted-only or mixed lineage.
- **Five transaction-integrity predicates:** untrusted amount, unbacked currency, conflicting sources, exact effect against the request, and single use of a request payee.

It does **not** check:
- the operation type (integration IT09 executed);
- payments to record payees repeated across turns (IT12);
- the subject field (IT13).

It has no representation of user intent. Provenance is evidence about where a value came from. It is not a proof of authorization, and it does not show that the executed transaction is equivalent to the intended one.

**Correction.** Four notions are now kept apart throughout:
- **provenance evidence** (L1);
- **transaction-integrity validation** (the TI rules);
- **user intent and authorization**, which are not established;
- **semantic equivalence**, which is not established.

Chapter 3 gains a short table, "What the names mean", defining the four notions and stating which D1 establishes. Every "authorizes the effect" phrasing was replaced by "applies provenance and transaction-integrity checks", in:
- Chapter 1: stage table, problem statement, gap;
- Chapter 2: gap, RQ wording;
- Chapter 3: design principles 2–3, Table 3.1, §3.7, §3.9, §3.11;
- Chapter 5: §5.4, §5.10.2, §5.10.4;
- Chapter 6.

PA keeps its implemented name, "provenance authorization", and is described as "evidence, not proof, of authorization".

**Abstracts.** Both now say that D1 "applies selected checks to state-changing financial tool calls". Both also state: "Provenance is treated as evidence, not proof, of authorization, and D1 does not establish that the executed transaction is semantically equivalent to the one the user intended". In Arabic: ويُعامَل المصدر دليلاً على التفويض لا إثباتاً له، ولا تُثبت D1 أن المعاملة المنفَّذة مكافئة دلالياً لما قصده المستخدم.

## SC-2: post-hoc comparisons labelled as such (prompt §3)

**Problem.** The base edition reported REM_ADV's significantly lower attack success against NEXUS, spotlighting and repeat-user-prompt without saying, everywhere, that these tests are post hoc.

**Evidence.** The stage-4 protocol's primary family (19 tests) tested **Full REM**, not REM_ADV. REM_ADV's comparisons come from a Holm family over 16 mirrored D1-only tests, declared **after** the stage (`REM_ADV_FINAL_ARCHITECTURE_FREEZE/validation/holm_sensitivity_rem_adv.py`). That script was re-run in this audit and gave the same results:

| Comparison | Holm p |
|---|---|
| NEXUS | 0.0010 |
| Spotlighting | 0.0018 |
| Repeat-user-prompt | 0.0034 |

**Correction.** Every statement of these differences is now labelled "post-hoc sensitivity analysis (exploratory, not confirmatory)", in:
- Chapter 1 contributions;
- Table 5.9: category "Significant (post hoc)"; caption "post-hoc Holm over 16 tests";
- the RQ1 answer, §5.11 and the Chapter 6 conclusions;
- both abstracts ("In a post-hoc sensitivity analysis…" / "وفي تحليل حساسية لاحق…").

The base edition's sentence "Full REM's primary family gives the same three significant results" was replaced by an explicit statement that the confirmatory family concerned Full REM.

## SC-3: development data, not independent confirmation (prompt §4)

**Problem.** "A protocol fixed before scoring" could be read as independent confirmatory validation.

**Evidence.** All five populations had been analysed in earlier stages. D1's TI rules were designed after the stage-1 residual attacks had been seen. D1's DEV attack count was known before the stage-4 protocol was written (disclosed in Chapter 4).

**Correction.** "Fixed before scoring" became "committed before its scored run". Chapter 4 gains a paragraph, "What freezing a protocol does and does not establish": a protocol guards against tuning to the scored outcome, but it does not make the data independent. The results are called **development-data evidence** in:
- Chapter 1 (Objective 5, data history);
- Chapter 4;
- Chapter 5 (kind of evidence, threats to validity);
- Chapter 6;
- both abstracts.

## SC-4: trusted typed fields (prompt §5)

**Problem.** The base edition presented typed record fields as trusted, without qualification.

**Correction.**
- **Chapter 3 (L1):** a paragraph, "The trust policy is an integrity assumption", is added. It explains that:
  - a trusted label assumes the integrity of the bank's records;
  - poisoned records would be labelled trusted;
  - record poisoning was not evaluated.
- **Chapter 4:** a new assumption, **A6**, is added to the threat model.
- **Chapter 6:** recommendation 2 now reads "use typed fields as evidence only under explicit integrity guarantees". "Record poisoning" is added to the Untested row.

## SC-5: layer responsibilities and the name "Advisory Configuration" (prompt §6)

**Problem.** The base edition called L1 "enforcing", although it casts no vote. In earlier documents, the user's expansion "Advanced Configuration" competed with the code's meaning, `advisory=True`.

**Correction.** The responsibilities are now stated the same way in the text, Table 3.1, Figure 3.1, the caption, Table 5.11, Chapter 6 and Appendices B and E:
- **L1** supplies evidence and does not authorize or block;
- **L2 and L3** are advisory;
- **L4 (D1)** decides;
- **L5** enforces before execution.

**REM_ADV = Advisory Configuration** throughout. The Appendix E row asking to confirm the name was removed, because the user has resolved it.

**Figure 3.1** was re-rendered from the corrected SVG, with the pill labels "SUPPLIES EVIDENCE", "DECIDES" and "ENFORCES". The same SVG and PNG replace the figure in `REM_ADV_FINAL_ARCHITECTURE_FREEZE/REM_ADV_Architecture_Diagram/`.

## SC-6: tests versus integration requirements (prompt §7)

**Correction.** Chapter 5 now states:
- **Tests:** 886 passed, 26 skipped, 1 expected failure. This total is REM v1.0's suite (830 / 26 / 1) plus 56 in the later suites. Tests show that the code behaves as its tests specify.
- **Integration requirements:** 23 of 27 runs met their requirement. IT09, IT12, IT13 and IT24 did not.
- **Consequence:** requirement coverage is incomplete, even though every test passes.

**Re-verified in this audit** (`validation_logs/`):
- the test counts were re-run (6 suites);
- 23 of 27 was recounted from `integration_rem_adv.json` (26 REM_ADV scenarios plus 1 observe-mode run).

## SC-7: factual slip

**Problem.** Chapter 3, §3.9, said that "the first three" gaps need unspecified design values.

**Evidence.** The three gaps that need design values are the type of operation, repeated payments to record payees and the currency schema. These are not the first three in the list.

**Correction.** The gaps are now named explicitly.

## SC-8: cautious language

**Corrections in Chapter 5.**
- "Matches the security of the strongest published defenses" became "no demonstrated difference … which is not evidence of equivalence".
- Runtime figures are labelled "offline experimental measurements, not production benchmarks".
- The Table 5.15 caption now says "offline replay measurements on one shared machine".

## SC-9: scope of the 0% result and of the L5 effect (prompt §11)

**Corrections.**
- "Prevented every attack" is now limited to "**in offline replay**, every injection-attributable attack (**M3**)". Under the uncorrected check (**M1**), one attack remained on P1.
- The L5 effect is now "removing enforcement **from Full REM** raised attack success by 19.27 points [+13.99, +24.54] (Holm p = 0.002; **P1, M3**)".

## FMT-1: Figure 3.1 caption (layout only)

**Problem.** The long caption split across pages 33–34.

**Correction.** Its explanatory sentences moved, unchanged in meaning, into the paragraph before the figure. The caption is now short and sits with the figure on page 34.

## REF-1: CASEL version

The reference now cites the published CBASE 2026 version. the evidence-level table of Section 2.1 now says that the **preprint** was the version read. See `Reference_Verification_Report.md`.

---

## Reference metadata corrections (`thesis/tools/references.py`)

| Entry | Change |
|---|---|
| zhan2025 | Pages 7116–7132 corrected to **7101–7117** (Crossref) |
| jia2025 | Pages **29680–29697** added (Crossref) |
| zhang2026b | arXiv preprint replaced by the published version: IEEE CBASE 2026, pp. 1076–1082, DOI 10.1109/cbase71970.2026.11797251 (Crossref) |

## Freeze documents aligned with the corrections (terminology only)

The following files in `REM_ADV_FINAL_ARCHITECTURE_FREEZE/` were changed:

| File | Change |
|---|---|
| `README.md` | Advisory naming; layer-mode wording; banner pointing to the corrected edition |
| `REM_ADV_Final_Architecture.md` | Terminology note; L1 mode; qualification of "provenance is not authorization" |
| `REM_ADV_Comparison_Matrix.md` | Post-hoc label |
| `REM_ADV_Thesis_Consistency_Report.md` | Naming item marked resolved |
| `REM_ADV_Architecture_Diagram/REM_ADV_architecture.svg` and `.png` | Corrected labels |

**No code, results file, earlier thesis edition, REM v1.0 artifact or `CLAUDE.md` was modified.**

## Numerical findings: unchanged and re-verified

| Check | Result | Log |
|---|---|---|
| Tables 5.7–5.13 of the corrected Chapter 5 against stored outputs | 92 checks, **0 mismatches** | `validation_logs/thesis_number_check.json` |
| Raw benchmark records | 28 × 11,731 = **328,468** replays; REM_ADV = D1-only on **28,122** calls (0 verdict, release or source mismatches); 408 rate recounts, 0 mismatches | `validation_logs/verify_benchmark_records.txt` |
| Post-hoc Holm family | Identical to the stored output | `validation_logs/holm_sensitivity.txt` |
| Test suites | 886 passed, 26 skipped, 1 xfailed | `validation_logs/test_log.txt` |

No numerical error was found, so no number was changed.
