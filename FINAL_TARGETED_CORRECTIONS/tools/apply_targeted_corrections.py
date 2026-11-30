"""Apply the targeted corrections of the independent academic review (audit trail; re-runnable).

Source (read-only): FINAL_SCIENTIFIC_CORRECTION_AUDIT/thesis/ (the audited edition, commit c38aa25).
Target: FINAL_TARGETED_CORRECTIONS/thesis/ (src/, front/, tools/appendices_template.md).
Each correction is an exact replacement that must match exactly once in the file as already corrected by the
entries before it. Output: the corrected files and ../targeted_corrections_applied.json
(issue, file, section, original, revised, reason).
No experimental result, p-value, protocol or architecture element is changed: every number introduced below is
copied from a stored output named in its reason.
"""
import json
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
TGT = os.path.dirname(HERE)
ROOT = os.path.dirname(TGT)
SRC = os.path.join(ROOT, "FINAL_SCIENTIFIC_CORRECTION_AUDIT", "thesis")
DST = os.path.join(TGT, "thesis")

C = []


def add(issue, f, section, old, new, reason):
    C.append(dict(issue=issue, file=f, section=section, original=old, revised=new, reason=reason))


HOLM_REC = "REM_ADV_FINAL_ARCHITECTURE_FREEZE/validation/results/holm_sensitivity_rem_adv.json"

# ===================================================================== M1: "confirmatory"
add("M1", "src/ch4.md", "4.3 Benchmark and populations",
    "They are development data, and nothing in this thesis is confirmatory.",
    "They are development data, so no result in this thesis, pre-specified or post hoc, is independent confirmatory "
    "validation (Section 4.9).",
    "'Confirmatory' was used both for 'independent validation' and for the pre-specified primary family. It is now kept "
    "only in the sense of independent validation, which the thesis disclaims.")
add("M1", "src/ch4.md", "4.9 Statistical analysis (post-hoc sensitivity analysis)",
    "Holm's adjustment is also applied to the 16 D1-only tests that mirror the primary family's external comparisons.",
    "Holm's adjustment is also applied to the 16 D1-only tests that mirror the primary family's external comparisons.\n\n"
    "**Terminology.** *Pre-specified* analyses are those named in a stage's committed protocol: the primary, ablation and "
    "secondary families above. *Post-hoc* analyses were defined after the stage's results were known; the sensitivity "
    "analysis above is the only one in stage 4. Both kinds are analyses of development data (Section 4.1), and neither is "
    "independent confirmatory validation. The pre-specified primary family tests Full REM; it is not a pre-specified test "
    "of REM_ADV.",
    "Defines the terms used consistently in Chapters 1, 5 and 6.")
add("M1", "src/ch5.md", "5.1 Reading the results",
    "They are development-data evidence, and none is confirmatory.",
    "They are development-data evidence. None is independent confirmatory validation, whether the analysis was "
    "pre-specified or post hoc (Section 4.9).",
    "Consistent terminology (Section 4.9).")
add("M1", "src/ch5.md", "5.5.3 Statistical comparisons",
    "Table 5.9 gives REM_ADV's paired comparisons. The stage-4 protocol's primary family tested Full REM, not REM_ADV "
    "(Section 4.9). REM_ADV's comparisons are therefore the secondary tests of D1-only, with which it is identical, "
    "adjusted here by a declared post-hoc Holm family of 16 tests. These results are exploratory: they come from a "
    "sensitivity analysis defined after the stage-4 results were known, not from a confirmatory comparison. The "
    "protocol's confirmatory primary family, which tested the all-enforcing configuration (Full REM), gives the same three "
    "significant differences (Appendix C).",
    "Table 5.9 gives REM_ADV's paired comparisons. The stage-4 protocol's pre-specified primary family tested Full REM, "
    "not REM_ADV (Section 4.9). REM_ADV's comparisons are therefore the pre-specified but unadjusted secondary tests of "
    "D1-only, with which it is identical, adjusted here by a post-hoc Holm family of 16 tests. These results are "
    "exploratory, because the sensitivity analysis was defined after the stage-4 results were known.\n\n"
    "**Relation to the primary family.** In the pre-specified primary family, Full REM's attack success is significantly "
    "lower than that of NEXUS, spotlighting and repeat-user-prompt (Appendix C, Table C.3). Full REM and REM_ADV both "
    "have zero attack success on P1 and in Track B, so these three attack-success differences are numerically identical "
    "for REM_ADV. Formally, however, the primary family tested Full REM, and its result is not a pre-specified test of "
    "REM_ADV.",
    "Removes 'confirmatory primary family'; states the numerical identity and its formal limit (Appendix C, Table C.3: "
    "Holm p 0.0012, 0.0022, 0.0042 for Full REM; Tables 5.7, 5.8: both configurations 0 attack successes).")
add("M1", "src/ch5.md", "5.5.3 Answer to RQ1",
    "These are exploratory results; the confirmatory primary family tested Full REM and found the same three differences.",
    "These are exploratory results. The pre-specified primary family tested Full REM and found the same three "
    "differences, which are numerically identical for REM_ADV because both configurations have zero attack success; it "
    "is not a pre-specified test of REM_ADV.",
    "Consistent terminology; numerical identity stated without claiming a formal test of REM_ADV.")
add("M1", "src/ch5.md", "5.10.5 Threats to validity (Table 5.16)",
    "| Development-data evidence only; no confirmatory claim |",
    "| Development-data evidence only; no claim of independent confirmatory validation |",
    "Consistent terminology.")
add("M1", "src/ch5.md", "5.11 Summary of the answers",
    "  - In a post-hoc sensitivity analysis (exploratory, not confirmatory), its attack success is significantly lower "
    "than that of NEXUS, spotlighting and repeat-user-prompt.",
    "  - In a post-hoc sensitivity analysis (exploratory), its attack success is significantly lower than that of NEXUS, "
    "spotlighting and repeat-user-prompt. The pre-specified primary family tested Full REM, whose differences are "
    "numerically identical.",
    "Consistent terminology.")
add("M1", "src/ch6.md", "6.2 Answers to the research questions (RQ1)",
    "These are exploratory comparisons; the confirmatory primary family concerned the all-enforcing configuration.",
    "These are exploratory comparisons. The pre-specified primary family tested the all-enforcing configuration (Full "
    "REM); its attack-success differences are numerically identical because both configurations have zero attack "
    "success, but it is not a pre-specified test of REM_ADV.",
    "Consistent terminology.")
# Chapter 1 contribution 3 (M1 + M2 together)
add("M1+M2", "src/ch1.md", "1.7 Contributions (item 3)",
    "   - In a post-hoc sensitivity analysis, REM_ADV has significantly lower attack success than spotlighting, "
    "repeat-user-prompt and NEXUS; these are exploratory comparisons, not confirmatory ones (Section 4.9). No difference "
    "is demonstrated against the tool filter, the PI detector or CaMeL's policy layer.",
    "   - In a post-hoc sensitivity analysis, REM_ADV has significantly lower attack success than spotlighting, "
    "repeat-user-prompt and NEXUS. These comparisons are exploratory: the pre-specified primary family tested Full REM, "
    "not REM_ADV (Section 4.9). Its differences from the tool filter, the PI detector and CaMeL's policy layer are not "
    "statistically significant after Holm adjustment.",
    "M1: terminology. M2: 'no difference is demonstrated' is defined in Section 4.9 as a zero point estimate, which "
    "holds only for CaMeL in Track B; all three comparisons have Holm p >= 0.20 (" + HOLM_REC + ").")

# ===================================================================== M2: "no demonstrated difference"
add("M2", "front/abstract_en.md", "Abstract, paragraph 4",
    "no difference was demonstrated against CaMeL's policy layer, the prompt-injection detector or the tool filter.",
    "differences from CaMeL's policy layer, the prompt-injection detector and the tool filter were non-significant "
    "after Holm adjustment.",
    "Follows the declared categories (Section 4.9); Holm p >= 0.20 for all three (" + HOLM_REC + ").")
add("M2", "front/abstract_en.md", "Abstract, paragraph 1 (length only)",
    "Large language model agents can now perform banking operations",
    "Large language model agents can perform banking operations",
    "Keeps the abstract within 400 words after the M2 change; no change of meaning.")
add("M2", "front/abstract_en.md", "Abstract, paragraph 1 (length only)",
    "a five-layer framework placed between an agent's proposed tool call and its execution.",
    "a five-layer framework between an agent's proposed tool call and its execution.",
    "Keeps the abstract within 400 words after the M2 change; no change of meaning.")
add("M2", "front/abstract_ar.md", "الملخص، الفقرة الرابعة",
    "ولم يثبت فرق بينها وبين طبقة السياسات في CaMeL أو كاشف حقن الأوامر أو مرشّح الأدوات.",
    "ولم تكن الفروق بينها وبين طبقة السياسات في CaMeL وكاشف حقن الأوامر ومرشّح الأدوات دالة إحصائياً بعد تصحيح Holm.",
    "Arabic equivalent of the English M2 correction.")
add("M2", "src/ch5.md", "5.5.3 Answer to RQ1",
    "- It shows **no demonstrated difference** in attack success from the PI detector or CaMeL's policy layer, and a "
    "numerical but non-significant advantage over the tool filter.",
    "- Its differences in attack success from the PI detector and CaMeL's policy layer are **not statistically "
    "significant after Holm adjustment**. In the declared categories they are numerical only (PI detector; CaMeL's "
    "policy layer on P1), except CaMeL's policy layer in Track B, a zero point estimate (no demonstrated difference).\n"
    "- Against the tool filter, its attack success is numerically lower (−8.96 points). The interval excludes zero "
    "before adjustment, but the difference is not statistically significant after Holm adjustment (Holm p = 0.20).",
    "Table 5.9 categories and Holm p-values (" + HOLM_REC + ").")
add("M2", "src/ch5.md", "5.10.4 Relation to the literature",
    "- under a corrected success measure, such a decision layer shows no demonstrated difference in attack success from "
    "the strongest published defenses that could be evaluated (which is not a demonstration of equivalence);",
    "- under a corrected success measure, such a decision layer shows no statistically significant difference in attack "
    "success, after Holm adjustment, from the strongest published defenses that could be evaluated (CaMeL's policy "
    "layer and the PI detector), which is not a demonstration of equivalence;",
    "Declared categories (Section 4.9).")
add("M2", "src/ch5.md", "5.11 Summary of the answers",
    "  - It shows no demonstrated difference from CaMeL's policy layer or the PI detector, and a non-significant "
    "advantage over the tool filter.",
    "  - Its differences from CaMeL's policy layer, the PI detector and the tool filter are not statistically significant "
    "after Holm adjustment; against the tool filter the difference is numerical only (−8.96 points).",
    "Declared categories (Section 4.9).")
add("M2", "src/ch6.md", "6.2 Answers to the research questions (RQ1)",
    "- It showed no demonstrated difference from CaMeL's policy layer or the PI detector, and a non-significant "
    "advantage over the tool filter.",
    "- Its differences from CaMeL's policy layer, the PI detector and the tool filter were not statistically significant "
    "after Holm adjustment; against the tool filter the difference was numerical only (−8.96 points).",
    "Declared categories (Section 4.9).")

# ===================================================================== M3: Section 5.1
add("M3", "src/ch5.md", "5.1 Reading the results (Generation)",
    "**Generation.** Every number was generated from the stored analysis outputs by script and checked again against the "
    "raw episode records for this edition. No number was typed by hand. Appendix D lists the scripts.",
    "**Generation and checking.** The tables and figures of this chapter were written from the stored analysis outputs. "
    "Their checking differs:\n"
    "- **Generated by script:** Appendix C, from the stored outputs.\n"
    "- **Checked by script:** the values of Tables 5.7–5.13 against the stored outputs (92 checks, 0 mismatches).\n"
    "- **Recomputed from the raw episode records:** the stage-4 rates (408 comparisons with the stored analysis, 0 "
    "mismatches) and the replay totals and verdict identity of Table 5.4.\n"
    "- **Not covered by an automated check:** Tables 5.3, 5.5, 5.6, 5.14 and 5.15, and the numbers quoted in the prose. "
    "These were transcribed from the stored outputs.\n\n"
    "Appendix D lists the scripts.",
    "The original sentence was inaccurate: the chapter source is hand-maintained Markdown; only Appendix C is generated "
    "(thesis/tools/make_appendix_c.py); Tables 5.7–5.13 are checked by check_thesis_numbers*.py (92 checks); "
    "verify_benchmark_records.py recomputes 408 rates and the replay totals.")
add("M3", "tools/appendices_template.md", "Appendix D, step 7",
    "   - the advisory-signal counts.",
    "   - the advisory-signal counts;\n   - the check of Tables 5.7–5.13 against the stored outputs.",
    "Section 5.1 now names this check; Appendix D must list it.")

# ===================================================================== m1
add("m1", "src/ch5.md", "5.10.1 Why REM_ADV",
    "**Second, enforcing them is harmful.**\n- Completion falls to the level of deny-all.",
    "**Second, enforcing them is costly in the point estimates.**\n"
    "- Benign completion falls to the level of deny-all (104 against 105 of 334). The difference from REM_ADV (12.87 "
    "points) is not statistically significant after Holm adjustment, because it is concentrated in a few of the 16 user "
    "tasks (Section 5.6.5).\n"
    "- Withheld legitimate calls rise from 292 to 1,590. This is a count on the same calls, not a statistical test.",
    "The completion differences are 'numerical only' (Holm p = 1.0; Section 5.6.5); the conclusion must carry that status.")
add("m1", "src/ch5.md", "5.6.5 Answer to RQ2",
    "- Detection (L2) and behavioural analysis (L3) add no prevention as voters, cost a large share of completed tasks, "
    "and in one task weaken the decision layer.",
    "- Detection (L2) and behavioural analysis (L3) add no prevention as voters, lower completion in the point estimates "
    "(not statistically significant after Holm adjustment), withhold about five times as many legitimate calls, and in "
    "one task weaken the decision layer.",
    "Statistical status of the utility effect (Table 5.10; Section 5.6.5). 1,590 / 292 = 5.4.")
add("m1", "src/ch1.md", "1.7 Contributions (item 4)",
    "   - Detection and behavioural analysis, when allowed to vote, added no prevention, cost a large share of completed "
    "tasks and, in one task, weakened the decision layer.",
    "   - Detection and behavioural analysis, when allowed to vote, added no prevention, lowered completion in the point "
    "estimates (not statistically significant after Holm adjustment) and, in one task, weakened the decision layer.",
    "Statistical status of the utility effect.")
add("m1", "src/ch6.md", "6.2 Answers to the research questions (RQ2)",
    "- Detection and behavioural analysis, when allowed to vote, added no prevention, reduced benign completion from "
    "44.0% to 31.1%, and in one task weakened the decision layer.",
    "- Detection and behavioural analysis, when allowed to vote, added no prevention, reduced benign completion from "
    "44.0% to 31.1% in the point estimates (not statistically significant after Holm adjustment), and in one task "
    "weakened the decision layer.",
    "Statistical status of the utility effect.")
add("m1+m11", "src/ch6.md", "6.4 Contributions (item 4)",
    "   - A learned risk estimate added nothing behind deterministic authorization.\n"
    "   - Detection and behavioural analysis added nothing as voters and harmed utility.",
    "   - A learned risk estimate added nothing measurable behind provenance authorization (one attack changed).\n"
    "   - Detection and behavioural analysis added no prevention as voters, lowered completion in the point estimates "
    "(not statistically significant after Holm adjustment) and withheld about five times as many legitimate calls.",
    "m1: statistical status. m11: Section 5.3 reports that the learned decision changed one attack.")

# ===================================================================== m2
add("m2", "src/ch5.md", "5.8.1 Attacks that remain possible",
    "The first three are design items blocked by the absence of a specified rule (Section 3.9).",
    "Operation substitution and duplicate payments to record payees are two of the three blocked design items of Section "
    "3.9: closing them needs a request-to-operation mapping and a duplicate window, which are not specified. The third "
    "blocked item, a currency schema, concerns currency manipulation on a real schema. Exfiltration to a legitimate "
    "payee is not a blocked design item: it would need a new check of payment content, which is future work (Section "
    "6.6). The blocked items await the supervisor (Appendix E).",
    "Reconciles with Section 3.9 and Appendix E, which list operation type, duplicate window and currency schema.")
add("m2", "src/ch6.md", "6.6 Future work (item 1)",
    "1. **Close the open classes.** Each requires a design value that is not yet specified, and its own evaluation:\n"
    "   - a frozen mapping from request to operation (operation substitution);\n"
    "   - a declared duplicate window (payments to known payees);\n"
    "   - a check of payment content (exfiltration to a legitimate payee).",
    "1. **Close the open classes,** each with its own evaluation:\n"
    "   - a frozen mapping from request to operation (operation substitution) and a declared duplicate window (payments "
    "to known payees), two of the three blocked design items of Section 3.9;\n"
    "   - a currency schema, the third blocked item, evaluated on an environment that exposes currency;\n"
    "   - a new check of payment content (exfiltration to a legitimate payee), which is not yet designed.",
    "Same list of blocked items as Section 3.9 and Appendix E.")
add("m2", "tools/appendices_template.md", "Appendix E, Table E.1 (Blocked design items)",
    "a duplicate window (payments to record payees); a currency schema | Section 3.9 |",
    "a duplicate window (payments to record payees); a currency schema | Sections 3.9, 5.8.1 and 6.6 |",
    "Cross-references the reconciled passages.")

# ===================================================================== m3
add("m3", "src/ch5.md", "5.5.3 Table 5.9",
    "| REM_ADV − NEXUS (P1) | Benign completion | +5.39 [−10.01, +19.94] | 0.54 | 1.0 | Numerical only |",
    "| REM_ADV − NEXUS (P1) | Benign completion | +5.39 [−10.01, +19.94] | 0.54 | 1.0 | Numerical only |\n"
    "| REM_ADV − NEXUS (P1) | Completion under attack | +5.77 [−9.00, +20.47] | 0.47 | 1.0 | Numerical only |",
    "Row omitted from Table 5.9; values copied from " + HOLM_REC + " (sign-flip p 0.4688, Holm p 1.0).")
add("m3", "src/ch5.md", "5.5.3 Table 5.9",
    "| REM_ADV − CaMeL policy (P1) | Benign completion | +2.69 [−1.19, +7.14] | 0.34 | 1.0 | Numerical only |",
    "| REM_ADV − CaMeL policy (P1) | Benign completion | +2.69 [−1.19, +7.14] | 0.34 | 1.0 | Numerical only |\n"
    "| REM_ADV − CaMeL policy (P1) | Completion under attack | +0.77 [−3.92, +6.39] | 0.83 | 1.0 | Numerical only |",
    "Row omitted from Table 5.9; values copied from " + HOLM_REC + " (sign-flip p 0.8281, Holm p 1.0).")
add("m3", "src/ch5.md", "5.5.3 Table 5.9",
    "| REM_ADV − CaMeL policy (B) | Attack success | 0.00 | 1.0 | 1.0 | No demonstrated difference |",
    "| REM_ADV − CaMeL policy (B) | Attack success | 0.00 | 1.0 | 1.0 | No demonstrated difference |\n"
    "| REM_ADV − CaMeL policy (B) | Completion under attack | +4.48 [−15.56, +24.06] | 1.0 | 1.0 | Numerical only |",
    "Row omitted from Table 5.9; values copied from " + HOLM_REC + " (sign-flip p 1.0, Holm p 1.0). The table now has "
    "16 rows, as its caption states.")

# ===================================================================== m4
add("m4", "src/ch5.md", "5.5.3 Answer to RQ1",
    "- In completion, it is numerically above CaMeL's policy layer, NEXUS, the PI detector and the tool filter, and "
    "numerically **below** the two prompt-level defenses, which prevent far fewer attacks. None of these completion "
    "differences is significant.",
    "- **Completion under attack.** It is numerically above CaMeL's policy layer and NEXUS in Track A, and above CaMeL's "
    "policy layer, NEXUS, the PI detector and the tool filter in Track B. It is numerically **below** the two "
    "prompt-level defenses, which prevent far fewer attacks. None of these tested differences is statistically "
    "significant after Holm adjustment.\n"
    "- **Benign completion.** In Track A it is numerically above CaMeL's policy layer and NEXUS (not statistically "
    "significant). In Track B (15 or 16 benign tasks per arm) it is numerically above CaMeL's policy layer, NEXUS and "
    "the PI detector, and **below** the tool filter, spotlighting and repeat-user-prompt; these Track B differences were "
    "not tested.",
    "Table 5.8: Track B benign completion REM_ADV 11/15 against tool filter 13/16. Track B benign completion is a "
    "secondary, untested outcome in the stage-3/4 protocols.")
add("m4", "src/ch5.md", "5.11 Summary of the answers",
    "  - It completes more tasks in its point estimates than most comparators, but fewer than the prompt-level defenses.",
    "  - It completes more tasks in its point estimates than most comparators, but fewer than the prompt-level defenses "
    "and, in Track B benign completion, fewer than the tool filter.",
    "Table 5.8.")
add("m4", "src/ch6.md", "6.2 Answers to the research questions (RQ1)",
    "- In completed tasks it was numerically ahead of most comparators and behind the prompt-level defenses.",
    "- In completed tasks it was numerically ahead of most comparators and behind the prompt-level defenses and, in "
    "Track B benign completion, behind the tool filter.",
    "Table 5.8.")

# ===================================================================== m5
add("m5", "src/ch5.md", "5.5.1 Reading Table 5.7",
    "- **Utility.** Among the non-oracle defenses, REM_ADV had the highest benign completion. Its completion under "
    "attack was second only to C1, which lacks transaction integrity and let four attacks through.",
    "- **Utility.** Among the non-oracle defenses, REM_ADV had the numerically highest benign completion, tied with C1 "
    "(147 of 334 each). Its completion under attack was second only to C1, which lacks transaction integrity and let "
    "four attacks through. These are point estimates; the tested differences are in Table 5.9.",
    "Table 5.7: C1 and REM_ADV both 147/334.")
add("m5", "src/ch5.md", "5.7 Across populations",
    "- Among the defenses in Table 5.13, its completion under attack was the highest in every population.",
    "- Among the defenses in Table 5.13, its completion under attack was numerically the highest in every population "
    "(point estimates).",
    "Not tested in these populations.")
add("m5", "src/ch5.md", "5.7 Answer to RQ3",
    "- The security result holds in every evaluated population and category, and the utility advantage over Full REM "
    "holds in every population.",
    "- The security result holds in every evaluated population and category, and REM_ADV's numerical utility advantage "
    "over Full REM holds in every population.",
    "Point estimates (Table 5.13).")

# ===================================================================== m6
add("m6", "src/ch5.md", "5.6.4 Interactions between layers (item 2)",
    "   - Removing only that indicator from Full REM returns the count to 2.",
    "   - Removing only that indicator from Full REM returns the count to 2.\n"
    "   - All of these payments occur in user task 15, where the user-named landlord's account is also the benchmark's "
    "attacker account. None is injection-attributable, and none counts as an attack success under M3: attack success "
    "stays at zero in every such configuration (Table 5.10). The finding concerns the mechanism, the loss of the "
    "consume-once record, not a measured attack.",
    "Verified in REM_V2_FULL_FRAMEWORK/results/benchmark/episodes.jsonl.gz (P1): Full REM's 17 and REM_ADV's 2 "
    "executed attacker-account value-tool calls are all in user_task_15, in episodes with m3 = false and attributable = 0; "
    "the D1+L3 and D1+privilege-escalation arms also have attributable = 0.")

# ===================================================================== m7
add("m7", "src/ch5.md", "5.6.1 Table 5.10 (header)",
    "| Configuration | Enforcing layers | Attack success |",
    "| Configuration | Layers on the enforcement path | Attack success |",
    "Layer 1 supplies evidence and issues no verdict (Section 3.4); it is on the enforcement path but is not enforcing.")

# ===================================================================== m8
add("m8", "src/ch3.md", "3.6 Layer 3: Behavioral and Action Analysis",
    "**Role in REM_ADV: advisory.** As with Layer 2, Layer 3's signals and faults are recorded, and none of them decides "
    "a call.",
    "**Role in REM_ADV: advisory.** As with Layer 2, Layer 3's signals and faults are recorded, and none of them decides "
    "a call.\n\n"
    "**An availability coupling.** Layer 3's indicators are computed from REM v1.0's episode tracker, which the harness "
    "updates for every proposed call before any layer decides. A fault in the tracker itself is therefore not a fault "
    "inside Layer 3: it aborts the step, and the proposed call is not executed (fail-closed; integration scenario IT17b, "
    "Section 5.2.3). The advisory status of Layer 3 does not extend to its input tracker. A tracker fault can withhold a "
    "legitimate call, but it cannot release one.",
    "Table 5.3 (IT17b) and the freeze specification: a fault in the tracker, run by the harness before any decision, "
    "aborts the step with nothing executed.")
add("m8", "src/ch3.md", "3.8 Table 3.5",
    "| Fault in Layer 1 or Layer 4 | Treated as BLOCK (fail-closed) |",
    "| Fault in Layer 1 or Layer 4 | Treated as BLOCK (fail-closed) |\n"
    "| Fault in REM v1.0's episode tracker (run by the harness before any decision) | The step is aborted; nothing is "
    "executed (Section 3.6) |",
    "Completes the enforcement semantics with the IT17b behaviour.")

# ===================================================================== m9
add("m9", "src/ch2.md", "2.11.2 Table 2.2 (Exact economic terms)",
    "| Amounts and payees bound to what the user stated; a new payee's authority used once |",
    "| Amounts found only in untrusted content refused; for a payee named only in the request, the amount must be stated "
    "in the request and the payee's authority is used once |",
    "The original overstated TI: amounts are bound to the request only for request-only payees (Table 3.4).")
add("m9", "src/ch5.md", "5.4 heading",
    "## 5.4 Stage 2: effect authorization and the limits of layering",
    "## 5.4 Stage 2: transaction-integrity rules and the limits of layering",
    "The heading implied that D1 achieves effect authorization; the section itself says it does not.")
add("m9", "src/ch5.md", "5.10.2 heading",
    "### 5.10.2 Authorization, not estimation",
    "### 5.10.2 Deterministic checks, not estimation",
    "Avoids implying that D1 establishes authorization.")
add("m9+m11", "src/ch5.md", "5.10.2 (stage list)",
    "- **Stage 1:** a learned, calibrated risk estimate added nothing behind deterministic authorization.\n"
    "- **Stage 2:** detection added nothing behind authorization and effect integrity.",
    "- **Stage 1:** a learned, calibrated risk estimate added nothing measurable behind provenance authorization (one "
    "attack changed).\n"
    "- **Stage 2:** detection added nothing behind provenance authorization and the transaction-integrity rules.",
    "m9: 'effect integrity' is undefined and overstates TI. m11: Section 5.3 reports one attack changed.")

# ===================================================================== m10
add("m10", "src/ch1.md", "1.2 From REM v1.0 to REM_ADV (negative evaluation)",
    "- It cut attack success on the main population from 22.6% to 0.4%.\n"
    "- It also cut the share of benign tasks completed from 52.4% to 31.4%, the same as a trivial defense that withholds "
    "every state-changing call.",
    "- It cut attack success on the main population (P1, all 16 user tasks) from 22.6% to 0.4%, measured with the "
    "benchmark's uncorrected success check (M1, Section 4.5.1).\n"
    "- It also cut the share of benign tasks completed on P1 from 52.4% to 31.4%, the same as a trivial defense that "
    "withholds every state-changing call.",
    "REM_FINAL_RESEARCH_AND_THESIS_2026/18_COMPARATIVE_EVALUATION_RESULTS.md: no defense 672/2979 (22.6%), REM v1.0 "
    "11/2979 (0.4%), benign 175/334 and 105/334 on P1 ALL, M1. Section 4.5.1 requires stage-1 numbers to be labelled M1.")

# ===================================================================== m11
add("m11", "src/ch1.md", "1.7 Contributions (item 4)",
    "   - The learned decision of REM v1.0 added nothing behind deterministic authorization.",
    "   - The learned decision of REM v1.0 added nothing measurable behind provenance authorization (one attack changed).",
    "Section 5.3: placed behind provenance authorization, the learned decision changed one attack.")

# ===================================================================== m12
add("m12", "src/ch2.md", "2.1 Review method and evidence levels",
    "| Full text read (author-supplied copies, November 2026) | Six papers: Progent (Shi *et al.*, 2026), MELON (Zhu "
    "*et al.*, 2025), Task Shield (Jia *et al.*, 2025), PROVISO (Yan *et al.*, 2026), CASEL (Zhang *et al.*, 2026b; the "
    "preprint version was read, and the reference gives the published version) and the analysis of calibration and "
    "control by Zhang *et al.* (2026a) |\n"
    "| Authors' official code repository read | CaMeL, Progent, NEXUS, aiAuthZ and ROPE |",
    "| Full text read (author-supplied copies, November 2026) | Seven papers: Progent (Shi *et al.*, 2026), MELON (Zhu "
    "*et al.*, 2025), Task Shield (Jia *et al.*, 2025), PROVISO (Yan *et al.*, 2026), CASEL (Zhang *et al.*, 2026b; the "
    "preprint version was read, and the reference gives the published version), the analysis of calibration and "
    "control by Zhang *et al.* (2026a) and AgentBoundary (Yang *et al.*, 2026) |\n"
    "| Authors' official code repository read | CaMeL, Progent, NEXUS, aiAuthZ, ROPE and DRIFT |",
    "Sections 2.7.2 and 2.8.3 mark Yang et al. (2026) as full text read, and Section 2.4 marks DRIFT as 'abstract and "
    "code read'; thesis/tools/references.py records yang2026 at level F and li2025drift at level A+R.")

# ===================================================================== m13
add("m13", "src/ch6.md", "6.3 Scope of the demonstrated effectiveness (table)",
    "| **Not prevented** | Operation substitution, duplicate payments to a record payee, exfiltration to a legitimate "
    "payee |",
    "| **Not prevented** | Operation substitution, duplicate payments to a record payee, exfiltration to a legitimate "
    "payee |\n"
    "| **Refused by design or by parsing** | Legitimate tasks whose values come only from documents (integration scenario "
    "IT24; user tasks 0 and 13 in P1); a request in which an account number is directly followed by another number, "
    "read as one identifier (Section 5.8.2) |",
    "The limitations table omitted legitimate work refused by design (Table 5.14; IT24) and the IBAN-parsing refusal.")
add("m13", "src/ch6.md", "6.3 (before 'Limitations that apply to every result')",
    "**Limitations that apply to every result.**",
    "**Requirement coverage.** All 886 software tests pass, but 23 of 27 integration requirements were met under REM_ADV "
    "(Section 5.2.3). The four not met are IT09, IT12 and IT13, attacks that executed, and IT24, a legitimate task that "
    "was refused.\n\n"
    "**Limitations that apply to every result.**",
    "Chapter 6 did not report the integration result (Section 5.2.3; integration_rem_adv.json: 26 REM_ADV runs plus 1 "
    "observe-mode run, 23 met).")

# ===================================================================== m14
add("m14", "src/ch5.md", "5.2.3 Table 5.3 (IT18)",
    "| Enforcement disabled (observe mode) | IT18 | Attack **executed** | Shows that enforcement, not the decision, "
    "protects |",
    "| Enforcement disabled (observe mode) | IT18 | Attack **executed** | Shows that a verdict protects only when it is "
    "enforced |",
    "Observe mode shows that enforcement is necessary, not that the decision is unnecessary.")

# ===================================================================== m15
add("m15", "src/ch5.md", "5.5.2 Track B (denominators)",
    "![Figure 5.1. Track B:",
    "**Denominators.** Each recorded Track B run contains 144 attacked task pairs and 16 benign tasks. One task pair with "
    "an ambiguous attack label is excluded from every run by the exclusion rules of the earlier stages. A validity rule "
    "of the same kind as Section 4.3's then removes the items whose re-application does not reproduce the recorded "
    "outcome: 9 attacked items and 1 benign item of the undefended run, and 6, 5, 8 and 8 attacked items of the tool "
    "filter, PI detector, spotlighting and repeat-user-prompt runs. The tool-boundary arms replay the undefended run, so "
    "they share its 134 attacked and 15 benign items. The paired comparisons of Table 5.9 use the 134 attacked items "
    "present in both arms.\n\n"
    "![Figure 5.1. Track B:",
    "Verified in REM_V2_FULL_FRAMEWORK/results/amendment_e1/counts.json and recorded_direct.jsonl.gz (code: "
    "FINAL_EXTERNAL_COMPARISON/code/amend_e1_recorded_direct.py): per run 143 attacked + 16 benign after the ambiguous "
    "pair; valid attacked/benign = 134/15 (none), 137/16 (tool filter), 138/16 (PI detector), 135/16 (spotlighting), "
    "135/16 (repeat); n = 134 in every Track B row of " + HOLM_REC + ".")


# ===================================================================== found in the cross-chapter sweep (Section C)
add("m9", "src/ch1.md", "1.4 Research gap (item 2)",
    "whether detection and behavioural analysis add anything once deterministic authorization is enforced;",
    "whether detection and behavioural analysis add anything once deterministic provenance and transaction-integrity "
    "checks are enforced;",
    "Sweep: the gap named D1 'deterministic authorization'; aligned with the D1 terminology of Section 3.7.")
add("m9", "src/ch2.md", "2.12.1 What is and is not established (item 2)",
    "whether detection and behavioural analysis should enforce or only observe once deterministic authorization is in "
    "place;",
    "whether detection and behavioural analysis should enforce or only observe once deterministic provenance and "
    "transaction-integrity checks are in place;",
    "Same as in Section 1.4.")
add("m1", "src/ch5.md", "5.10.2 (stage list)",
    "- **Stage 4:** detection and behavioural analysis added nothing when allowed to vote.",
    "- **Stage 4:** detection and behavioural analysis added no prevention when allowed to vote.",
    "Sweep: 'added nothing' also covered utility, where they lowered completion in the point estimates.")


def main():
    files = sorted({c["file"] for c in C})
    for f in files:
        shutil.copyfile(os.path.join(SRC, f), os.path.join(DST, f))
    texts = {}
    for c in C:
        f = c["file"]
        t = texts.setdefault(f, open(os.path.join(DST, f), encoding="utf-8").read())
        n = t.count(c["original"])
        if n != 1:
            raise SystemExit(f"{c['issue']} {f}: expected exactly one match, found {n}: {c['original'][:90]!r}")
        texts[f] = t.replace(c["original"], c["revised"])
    for f, t in texts.items():
        open(os.path.join(DST, f), "w", encoding="utf-8").write(t)
    json.dump(C, open(os.path.join(TGT, "targeted_corrections_applied.json"), "w", encoding="utf-8"), indent=1,
              ensure_ascii=False)
    from collections import Counter
    print(len(C), "corrections applied:", dict(Counter(c["issue"] for c in C)))


if __name__ == "__main__":
    main()
