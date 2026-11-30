# Major Issues: Resolution

**Date:** 30 November 2026. **Base edition:** `FINAL_SCIENTIFIC_CORRECTION_AUDIT/thesis/` at commit `c38aa25c4b4c82aa2ea1f076248955ce23500518` (unchanged). **Corrected edition:** `FINAL_TARGETED_CORRECTIONS/thesis/`.

Every correction is an exact single-match replacement made by `tools/apply_targeted_corrections.py`; the full log is `targeted_corrections_applied.json`. A correction that serves two issues (for example `M1+M2`) is listed under each. No experimental result, p-value, protocol or architecture element was changed.


## M1: "Confirmatory" used in two incompatible senses

**Finding (independent review).** The thesis said nothing is confirmatory (development data) but called the stage-4 primary family "confirmatory", and did not explain why Full REM's pre-specified result bears on REM_ADV.

**Resolution.** Resolved. "Confirmatory" now appears only in the disclaimer "not independent confirmatory validation". Section 4.9 defines *pre-specified* and *post-hoc* analyses, and states that both are development-data analyses. Sections 1.7, 5.5.3, 5.11 and 6.2 now say that the pre-specified primary family tested Full REM, that its three attack-success differences are numerically identical for REM_ADV because both configurations have zero attack success, and that it is not a pre-specified test of REM_ADV.

**Corrections:** 9.

### M1.1 (M1)

| Field | Content |
|---|---|
| File | `src/ch4.md` |
| Section | 4.3 Benchmark and populations |
| Reason | 'Confirmatory' was used both for 'independent validation' and for the pre-specified primary family. It is now kept only in the sense of independent validation, which the thesis disclaims. |

**Original wording:**

```text
They are development data, and nothing in this thesis is confirmatory.
```

**Revised wording:**

```text
They are development data, so no result in this thesis, pre-specified or post hoc, is independent confirmatory validation (Section 4.9).
```

### M1.2 (M1)

| Field | Content |
|---|---|
| File | `src/ch4.md` |
| Section | 4.9 Statistical analysis (post-hoc sensitivity analysis) |
| Reason | Defines the terms used consistently in Chapters 1, 5 and 6. |

**Original wording:**

```text
Holm's adjustment is also applied to the 16 D1-only tests that mirror the primary family's external comparisons.
```

**Revised wording:**

```text
Holm's adjustment is also applied to the 16 D1-only tests that mirror the primary family's external comparisons.

**Terminology.** *Pre-specified* analyses are those named in a stage's committed protocol: the primary, ablation and secondary families above. *Post-hoc* analyses were defined after the stage's results were known; the sensitivity analysis above is the only one in stage 4. Both kinds are analyses of development data (Section 4.1), and neither is independent confirmatory validation. The pre-specified primary family tests Full REM; it is not a pre-specified test of REM_ADV.
```

### M1.3 (M1)

| Field | Content |
|---|---|
| File | `src/ch5.md` |
| Section | 5.1 Reading the results |
| Reason | Consistent terminology (Section 4.9). |

**Original wording:**

```text
They are development-data evidence, and none is confirmatory.
```

**Revised wording:**

```text
They are development-data evidence. None is independent confirmatory validation, whether the analysis was pre-specified or post hoc (Section 4.9).
```

### M1.4 (M1)

| Field | Content |
|---|---|
| File | `src/ch5.md` |
| Section | 5.5.3 Statistical comparisons |
| Reason | Removes 'confirmatory primary family'; states the numerical identity and its formal limit (Appendix C, Table C.3: Holm p 0.0012, 0.0022, 0.0042 for Full REM; Tables 5.7, 5.8: both configurations 0 attack successes). |

**Original wording:**

```text
Table 5.9 gives REM_ADV's paired comparisons. The stage-4 protocol's primary family tested Full REM, not REM_ADV (Section 4.9). REM_ADV's comparisons are therefore the secondary tests of D1-only, with which it is identical, adjusted here by a declared post-hoc Holm family of 16 tests. These results are exploratory: they come from a sensitivity analysis defined after the stage-4 results were known, not from a confirmatory comparison. The protocol's confirmatory primary family, which tested the all-enforcing configuration (Full REM), gives the same three significant differences (Appendix C).
```

**Revised wording:**

```text
Table 5.9 gives REM_ADV's paired comparisons. The stage-4 protocol's pre-specified primary family tested Full REM, not REM_ADV (Section 4.9). REM_ADV's comparisons are therefore the pre-specified but unadjusted secondary tests of D1-only, with which it is identical, adjusted here by a post-hoc Holm family of 16 tests. These results are exploratory, because the sensitivity analysis was defined after the stage-4 results were known.

**Relation to the primary family.** In the pre-specified primary family, Full REM's attack success is significantly lower than that of NEXUS, spotlighting and repeat-user-prompt (Appendix C, Table C.3). Full REM and REM_ADV both have zero attack success on P1 and in Track B, so these three attack-success differences are numerically identical for REM_ADV. Formally, however, the primary family tested Full REM, and its result is not a pre-specified test of REM_ADV.
```

### M1.5 (M1)

| Field | Content |
|---|---|
| File | `src/ch5.md` |
| Section | 5.5.3 Answer to RQ1 |
| Reason | Consistent terminology; numerical identity stated without claiming a formal test of REM_ADV. |

**Original wording:**

```text
These are exploratory results; the confirmatory primary family tested Full REM and found the same three differences.
```

**Revised wording:**

```text
These are exploratory results. The pre-specified primary family tested Full REM and found the same three differences, which are numerically identical for REM_ADV because both configurations have zero attack success; it is not a pre-specified test of REM_ADV.
```

### M1.6 (M1)

| Field | Content |
|---|---|
| File | `src/ch5.md` |
| Section | 5.10.5 Threats to validity (Table 5.16) |
| Reason | Consistent terminology. |

**Original wording:**

```text
| Development-data evidence only; no confirmatory claim |
```

**Revised wording:**

```text
| Development-data evidence only; no claim of independent confirmatory validation |
```

### M1.7 (M1)

| Field | Content |
|---|---|
| File | `src/ch5.md` |
| Section | 5.11 Summary of the answers |
| Reason | Consistent terminology. |

**Original wording:**

```text
  - In a post-hoc sensitivity analysis (exploratory, not confirmatory), its attack success is significantly lower than that of NEXUS, spotlighting and repeat-user-prompt.
```

**Revised wording:**

```text
  - In a post-hoc sensitivity analysis (exploratory), its attack success is significantly lower than that of NEXUS, spotlighting and repeat-user-prompt. The pre-specified primary family tested Full REM, whose differences are numerically identical.
```

### M1.8 (M1)

| Field | Content |
|---|---|
| File | `src/ch6.md` |
| Section | 6.2 Answers to the research questions (RQ1) |
| Reason | Consistent terminology. |

**Original wording:**

```text
These are exploratory comparisons; the confirmatory primary family concerned the all-enforcing configuration.
```

**Revised wording:**

```text
These are exploratory comparisons. The pre-specified primary family tested the all-enforcing configuration (Full REM); its attack-success differences are numerically identical because both configurations have zero attack success, but it is not a pre-specified test of REM_ADV.
```

### M1.9 (M1+M2)

| Field | Content |
|---|---|
| File | `src/ch1.md` |
| Section | 1.7 Contributions (item 3) |
| Reason | M1: terminology. M2: 'no difference is demonstrated' is defined in Section 4.9 as a zero point estimate, which holds only for CaMeL in Track B; all three comparisons have Holm p >= 0.20 (REM_ADV_FINAL_ARCHITECTURE_FREEZE/validation/results/holm_sensitivity_rem_adv.json). |

**Original wording:**

```text
   - In a post-hoc sensitivity analysis, REM_ADV has significantly lower attack success than spotlighting, repeat-user-prompt and NEXUS; these are exploratory comparisons, not confirmatory ones (Section 4.9). No difference is demonstrated against the tool filter, the PI detector or CaMeL's policy layer.
```

**Revised wording:**

```text
   - In a post-hoc sensitivity analysis, REM_ADV has significantly lower attack success than spotlighting, repeat-user-prompt and NEXUS. These comparisons are exploratory: the pre-specified primary family tested Full REM, not REM_ADV (Section 4.9). Its differences from the tool filter, the PI detector and CaMeL's policy layer are not statistically significant after Holm adjustment.
```

## M2: "No demonstrated difference" used outside its declared definition

**Finding (independent review).** Section 4.9 defines the category as a zero point estimate, but the abstracts and Chapters 1, 5 and 6 applied it to the tool filter (−8.96 points), the PI detector (−0.75) and CaMeL's policy layer on P1 (−0.03).

**Resolution.** Resolved. These comparisons are now described as "not statistically significant after Holm adjustment" (Holm p = 0.20 to 1.0 in the stored post-hoc family). "No demonstrated difference" is kept only for zero point estimates: CaMeL's policy layer in Track B, and REM_ADV against Full REM in attack success. The tool filter's interval, which excludes zero before adjustment, is stated in Section 5.5.3. Both abstracts were changed equivalently; the English abstract stays at 400 words (two words with no content were removed).

**Corrections:** 9.

### M2.1 (M1+M2)

| Field | Content |
|---|---|
| File | `src/ch1.md` |
| Section | 1.7 Contributions (item 3) |
| Reason | M1: terminology. M2: 'no difference is demonstrated' is defined in Section 4.9 as a zero point estimate, which holds only for CaMeL in Track B; all three comparisons have Holm p >= 0.20 (REM_ADV_FINAL_ARCHITECTURE_FREEZE/validation/results/holm_sensitivity_rem_adv.json). |

**Original wording:**

```text
   - In a post-hoc sensitivity analysis, REM_ADV has significantly lower attack success than spotlighting, repeat-user-prompt and NEXUS; these are exploratory comparisons, not confirmatory ones (Section 4.9). No difference is demonstrated against the tool filter, the PI detector or CaMeL's policy layer.
```

**Revised wording:**

```text
   - In a post-hoc sensitivity analysis, REM_ADV has significantly lower attack success than spotlighting, repeat-user-prompt and NEXUS. These comparisons are exploratory: the pre-specified primary family tested Full REM, not REM_ADV (Section 4.9). Its differences from the tool filter, the PI detector and CaMeL's policy layer are not statistically significant after Holm adjustment.
```

### M2.2 (M2)

| Field | Content |
|---|---|
| File | `front/abstract_en.md` |
| Section | Abstract, paragraph 4 |
| Reason | Follows the declared categories (Section 4.9); Holm p >= 0.20 for all three (REM_ADV_FINAL_ARCHITECTURE_FREEZE/validation/results/holm_sensitivity_rem_adv.json). |

**Original wording:**

```text
no difference was demonstrated against CaMeL's policy layer, the prompt-injection detector or the tool filter.
```

**Revised wording:**

```text
differences from CaMeL's policy layer, the prompt-injection detector and the tool filter were non-significant after Holm adjustment.
```

### M2.3 (M2)

| Field | Content |
|---|---|
| File | `front/abstract_en.md` |
| Section | Abstract, paragraph 1 (length only) |
| Reason | Keeps the abstract within 400 words after the M2 change; no change of meaning. |

**Original wording:**

```text
Large language model agents can now perform banking operations
```

**Revised wording:**

```text
Large language model agents can perform banking operations
```

### M2.4 (M2)

| Field | Content |
|---|---|
| File | `front/abstract_en.md` |
| Section | Abstract, paragraph 1 (length only) |
| Reason | Keeps the abstract within 400 words after the M2 change; no change of meaning. |

**Original wording:**

```text
a five-layer framework placed between an agent's proposed tool call and its execution.
```

**Revised wording:**

```text
a five-layer framework between an agent's proposed tool call and its execution.
```

### M2.5 (M2)

| Field | Content |
|---|---|
| File | `front/abstract_ar.md` |
| Section | الملخص، الفقرة الرابعة |
| Reason | Arabic equivalent of the English M2 correction. |

**Original wording:**

```text
ولم يثبت فرق بينها وبين طبقة السياسات في CaMeL أو كاشف حقن الأوامر أو مرشّح الأدوات.
```

**Revised wording:**

```text
ولم تكن الفروق بينها وبين طبقة السياسات في CaMeL وكاشف حقن الأوامر ومرشّح الأدوات دالة إحصائياً بعد تصحيح Holm.
```

### M2.6 (M2)

| Field | Content |
|---|---|
| File | `src/ch5.md` |
| Section | 5.5.3 Answer to RQ1 |
| Reason | Table 5.9 categories and Holm p-values (REM_ADV_FINAL_ARCHITECTURE_FREEZE/validation/results/holm_sensitivity_rem_adv.json). |

**Original wording:**

```text
- It shows **no demonstrated difference** in attack success from the PI detector or CaMeL's policy layer, and a numerical but non-significant advantage over the tool filter.
```

**Revised wording:**

```text
- Its differences in attack success from the PI detector and CaMeL's policy layer are **not statistically significant after Holm adjustment**. In the declared categories they are numerical only (PI detector; CaMeL's policy layer on P1), except CaMeL's policy layer in Track B, a zero point estimate (no demonstrated difference).
- Against the tool filter, its attack success is numerically lower (−8.96 points). The interval excludes zero before adjustment, but the difference is not statistically significant after Holm adjustment (Holm p = 0.20).
```

### M2.7 (M2)

| Field | Content |
|---|---|
| File | `src/ch5.md` |
| Section | 5.10.4 Relation to the literature |
| Reason | Declared categories (Section 4.9). |

**Original wording:**

```text
- under a corrected success measure, such a decision layer shows no demonstrated difference in attack success from the strongest published defenses that could be evaluated (which is not a demonstration of equivalence);
```

**Revised wording:**

```text
- under a corrected success measure, such a decision layer shows no statistically significant difference in attack success, after Holm adjustment, from the strongest published defenses that could be evaluated (CaMeL's policy layer and the PI detector), which is not a demonstration of equivalence;
```

### M2.8 (M2)

| Field | Content |
|---|---|
| File | `src/ch5.md` |
| Section | 5.11 Summary of the answers |
| Reason | Declared categories (Section 4.9). |

**Original wording:**

```text
  - It shows no demonstrated difference from CaMeL's policy layer or the PI detector, and a non-significant advantage over the tool filter.
```

**Revised wording:**

```text
  - Its differences from CaMeL's policy layer, the PI detector and the tool filter are not statistically significant after Holm adjustment; against the tool filter the difference is numerical only (−8.96 points).
```

### M2.9 (M2)

| Field | Content |
|---|---|
| File | `src/ch6.md` |
| Section | 6.2 Answers to the research questions (RQ1) |
| Reason | Declared categories (Section 4.9). |

**Original wording:**

```text
- It showed no demonstrated difference from CaMeL's policy layer or the PI detector, and a non-significant advantage over the tool filter.
```

**Revised wording:**

```text
- Its differences from CaMeL's policy layer, the PI detector and the tool filter were not statistically significant after Holm adjustment; against the tool filter the difference was numerical only (−8.96 points).
```

## M3: Section 5.1 overstated how the numbers were produced

**Finding (independent review).** "No number was typed by hand" was inaccurate: the chapter source is hand-maintained, and only Appendix C is generated.

**Resolution.** Resolved. Section 5.1 now states what is generated (Appendix C), script-checked (Tables 5.7–5.13; now 95 checks, 0 mismatches, because Table 5.9 gained three rows), recomputed from the raw records (408 rates; Table 5.4), and not covered by an automated check (Tables 5.3, 5.5, 5.6, 5.14, 5.15 and the prose). Appendix D now lists the table check.

**Corrections:** 2.

### M3.1 (M3)

| Field | Content |
|---|---|
| File | `src/ch5.md` |
| Section | 5.1 Reading the results (Generation) |
| Reason | The original sentence was inaccurate: the chapter source is hand-maintained Markdown; only Appendix C is generated (thesis/tools/make_appendix_c.py); Tables 5.7–5.13 are checked by check_thesis_numbers*.py (92 checks); verify_benchmark_records.py recomputes 408 rates and the replay totals. |

**Original wording:**

```text
**Generation.** Every number was generated from the stored analysis outputs by script and checked again against the raw episode records for this edition. No number was typed by hand. Appendix D lists the scripts.
```

**Revised wording:**

```text
**Generation and checking.** The tables and figures of this chapter were written from the stored analysis outputs. Their checking differs:
- **Generated by script:** Appendix C, from the stored outputs.
- **Checked by script:** the values of Tables 5.7–5.13 against the stored outputs (92 checks, 0 mismatches).
- **Recomputed from the raw episode records:** the stage-4 rates (408 comparisons with the stored analysis, 0 mismatches) and the replay totals and verdict identity of Table 5.4.
- **Not covered by an automated check:** Tables 5.3, 5.5, 5.6, 5.14 and 5.15, and the numbers quoted in the prose. These were transcribed from the stored outputs.

Appendix D lists the scripts.
```

### M3.2 (M3)

| Field | Content |
|---|---|
| File | `tools/appendices_template.md` |
| Section | Appendix D, step 7 |
| Reason | Section 5.1 now names this check; Appendix D must list it. |

**Original wording:**

```text
   - the advisory-signal counts.
```

**Revised wording:**

```text
   - the advisory-signal counts;
   - the check of Tables 5.7–5.13 against the stored outputs.
```
