"""Write Major_Issues_Resolution.md and Minor_Issues_Resolution.md from targeted_corrections_applied.json.

Every original and revised wording is copied from the correction log, so the reports cannot drift from the edits.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
TGT = os.path.dirname(HERE)
LOG = json.load(open(os.path.join(TGT, "targeted_corrections_applied.json"), encoding="utf-8"))

ISSUES = {
    "M1": ("\"Confirmatory\" used in two incompatible senses",
           "The thesis said nothing is confirmatory (development data) but called the stage-4 primary family "
           "\"confirmatory\", and did not explain why Full REM's pre-specified result bears on REM_ADV.",
           "Resolved. \"Confirmatory\" now appears only in the disclaimer \"not independent confirmatory validation\". "
           "Section 4.9 defines *pre-specified* and *post-hoc* analyses, and states that both are development-data "
           "analyses. Sections 1.7, 5.5.3, 5.11 and 6.2 now say that the pre-specified primary family tested Full REM, "
           "that its three attack-success differences are numerically identical for REM_ADV because both configurations "
           "have zero attack success, and that it is not a pre-specified test of REM_ADV."),
    "M2": ("\"No demonstrated difference\" used outside its declared definition",
           "Section 4.9 defines the category as a zero point estimate, but the abstracts and Chapters 1, 5 and 6 applied "
           "it to the tool filter (−8.96 points), the PI detector (−0.75) and CaMeL's policy layer on P1 (−0.03).",
           "Resolved. These comparisons are now described as \"not statistically significant after Holm adjustment\" "
           "(Holm p = 0.20 to 1.0 in the stored post-hoc family). \"No demonstrated difference\" is kept only for zero "
           "point estimates: CaMeL's policy layer in Track B, and REM_ADV against Full REM in attack success. The tool "
           "filter's interval, which excludes zero before adjustment, is stated in Section 5.5.3. Both abstracts were "
           "changed equivalently; the English abstract stays at 400 words (two words with no content were removed)."),
    "M3": ("Section 5.1 overstated how the numbers were produced",
           "\"No number was typed by hand\" was inaccurate: the chapter source is hand-maintained, and only Appendix C is "
           "generated.",
           "Resolved. Section 5.1 now states what is generated (Appendix C), script-checked (Tables 5.7–5.13; now 95 "
           "checks, 0 mismatches, because Table 5.9 gained three rows), recomputed from the raw records (408 rates; "
           "Table 5.4), and not covered by an automated check (Tables 5.3, 5.5, 5.6, 5.14, 5.15 and the prose). Appendix "
           "D now lists the table check."),
    "m1": ("Utility effect of voting L2/L3 stated without its statistical status",
           "Sections 5.10.1 and 6.4 said enforcing L2 and L3 was \"harmful\" and \"harmed utility\" although the "
           "completion differences are not significant after Holm adjustment.",
           "Resolved in Sections 1.7, 5.6.5, 5.10.1, 5.10.2, 6.2 and 6.4: \"lowered completion in the point estimates "
           "(not statistically significant after Holm adjustment)\", together with the count of withheld legitimate "
           "calls (292 against 1,590). The abstracts state the point estimate 31.1% without a significance claim and were "
           "not changed."),
    "m2": ("Blocked design items listed inconsistently",
           "Section 3.9 and Appendix E list operation type, duplicate window and currency schema; Section 5.8.1 and "
           "Section 6.6 implied exfiltration instead of currency.",
           "Resolved. Sections 5.8.1 and 6.6 now name the same three blocked items as Section 3.9 and Appendix E, and "
           "describe exfiltration to a legitimate payee as future work needing a new check, not as a blocked item. "
           "Appendix E cross-references all three sections. The items themselves remain open for the supervisor."),
    "m3": ("Table 5.9 showed 13 of the 16 tests named in its caption",
           "Three completion-under-attack rows were missing.",
           "Resolved. The three rows were added with values copied from the stored post-hoc output; all are \"numerical "
           "only\" (Holm p = 1.0). No test was added or recomputed."),
    "m4": ("RQ1 completion claim wrong for one comparison",
           "\"In completion, it is numerically above … the tool filter\" is false for Track B benign completion (11/15 "
           "against 13/16).",
           "Resolved. Section 5.5.3 separates completion under attack from benign completion and Track A from Track B, "
           "and states that the Track B benign differences were not tested. Sections 5.11 and 6.2 add the tool-filter "
           "exception."),
    "m5": ("Unqualified \"highest\" claims",
           "\"Highest benign completion\" was a tie with C1; \"highest in every population\" was untested.",
           "Resolved: \"numerically highest … tied with C1 (147 of 334 each)\"; \"numerically the highest … (point "
           "estimates)\"; and the RQ3 answer's \"numerical utility advantage over Full REM\"."),
    "m6": ("Consume-once interaction: status of the extra attack-labelled payments",
           "Readers could take the rise from 2 to 17 attack-labelled payments for successful attacks.",
           "Resolved after verification in the stored episode records: all such payments are in user task 15, none is "
           "injection-attributable, and none is an M3 success. Section 5.6.4 now says so."),
    "m7": ("Table 5.10 called Layer 1 an enforcing layer",
           "The column header \"Enforcing layers\" listed Layer 1, which issues no verdict.",
           "Resolved: the column is now \"Layers on the enforcement path\"."),
    "m8": ("Episode-tracker fault aborts the step although Layer 3 is advisory",
           "Integration scenario IT17b showed this, but Chapter 3 did not describe it.",
           "Resolved: Section 3.6 describes the availability coupling, and Table 3.5 gains the corresponding row. The "
           "behaviour is reported as implemented; nothing was changed in the code."),
    "m9": ("Leftover terminology implying effect authorization",
           "Table 2.2, the Section 5.4 heading, Section 5.10.2 and the gap statements of Sections 1.4 and 2.12 used "
           "\"effect authorization\", \"effect integrity\" or \"deterministic authorization\" for D1.",
           "Resolved. D1 is now described as provenance and transaction-integrity checks in each place. The literature "
           "family name \"deterministic authorization\" (Sections 1.1, 1.3, 2.5) and the definitional discussion of "
           "effect authorization in Section 5.4, which states that D1 does not establish it, were deliberately kept."),
    "m10": ("REM v1.0 headline figures without measure or population",
            "Section 1.2 gave 22.6% → 0.4% without saying it is M1 on P1.",
            "Resolved: labelled \"P1, all 16 user tasks … M1\", verified against the stage-1 results (672/2979 and "
            "11/2979; benign 175/334 and 105/334)."),
    "m11": ("\"Added nothing\" stronger than the evidence",
            "Section 5.3 reports that the learned decision changed one attack.",
            "Resolved in Sections 1.7, 5.10.2 and 6.4: \"added nothing measurable … (one attack changed)\"."),
    "m12": ("Full-text paper count and DRIFT's status",
            "Section 2.1 said six full-text papers although Yang et al. (2026) is also marked as read in full, and did "
            "not list DRIFT's repository.",
            "Resolved: seven papers, including AgentBoundary; DRIFT added to the repository row, consistent with the "
            "reference records (yang2026 level F; li2025drift level A+R)."),
    "m13": ("Chapter 6 omitted the integration result and the refused legitimate work",
            "The 23-of-27 result and IT24 were absent from the conclusions.",
            "Resolved: Section 6.3 gains a \"Requirement coverage\" paragraph (886 tests; 23 of 27 requirements; IT09, "
            "IT12, IT13, IT24) and a \"Refused by design or by parsing\" row."),
    "m14": ("IT18 explanation overstated",
            "\"Shows that enforcement, not the decision, protects\".",
            "Resolved: \"Shows that a verdict protects only when it is enforced\"."),
    "m15": ("Track B denominators unexplained",
            "Table 5.8 shows 134/15 for the tool-boundary arms and 135–138/16 for the AgentDojo defenses.",
            "Resolved from verified records (no reason invented): each run has 144 attacked pairs and 16 benign tasks; "
            "one ambiguous pair is excluded; the validity rule removes items whose re-application differs (9 + 1 for the "
            "undefended run; 6, 5, 8 and 8 attacked items for the four defenses). The tool-boundary arms share the "
            "undefended run's 134 and 15 items."),
}


def block(c):
    return ("| Field | Content |\n|---|---|\n"
            f"| File | `{c['file']}` |\n| Section | {c['section']} |\n| Reason | {c['reason']} |\n\n"
            f"**Original wording:**\n\n```text\n{c['original']}\n```\n\n"
            f"**Revised wording:**\n\n```text\n{c['revised']}\n```\n")


def report(keys, title, intro):
    out = [f"# {title}\n", intro, ""]
    for k in keys:
        name, problem, resolution = ISSUES[k]
        recs = [c for c in LOG if k in c["issue"].split("+")]
        out.append(f"## {k}: {name}\n")
        out.append(f"**Finding (independent review).** {problem}\n")
        out.append(f"**Resolution.** {resolution}\n")
        out.append(f"**Corrections:** {len(recs)}.\n")
        for i, c in enumerate(recs, 1):
            out.append(f"### {k}.{i} ({c['issue']})\n")
            out.append(block(c))
    return "\n".join(out)


INTRO = ("**Date:** 30 November 2026. **Base edition:** `FINAL_SCIENTIFIC_CORRECTION_AUDIT/thesis/` at commit "
         "`c38aa25c4b4c82aa2ea1f076248955ce23500518` (unchanged). **Corrected edition:** `FINAL_TARGETED_CORRECTIONS/thesis/`.\n\n"
         "Every correction is an exact single-match replacement made by `tools/apply_targeted_corrections.py`; the full "
         "log is `targeted_corrections_applied.json`. A correction that serves two issues (for example `M1+M2`) is "
         "listed under each. No experimental result, p-value, protocol or architecture element was changed.\n")

open(os.path.join(TGT, "Major_Issues_Resolution.md"), "w", encoding="utf-8").write(
    report(["M1", "M2", "M3"], "Major Issues: Resolution", INTRO))
open(os.path.join(TGT, "Minor_Issues_Resolution.md"), "w", encoding="utf-8").write(
    report([f"m{i}" for i in range(1, 16)], "Minor Issues: Resolution", INTRO))
print("written")
