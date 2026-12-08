"""Apply the 8 Dec 2026 full-text checks to Chapter 2 (R2).

Every edit is an exact replacement that must match once. Evidence:
revision_R2/evidence/fulltext_checks_2026-12-08.md
"""
import pathlib

CH2 = pathlib.Path(__file__).resolve().parents[1] / "chapters_md" / "CHAPTER2_LITERATURE_REVIEW_R2.md"

EDITS = [
    # Method: retrieval statement
    ("A supplementary check on 28 October 2026 (Section 2.13.4) re-examined the records of the closest studies; it did not add full texts.",
     "A supplementary check on 28 October 2026 (Section 2.13.4) re-examined the records of the closest studies. On 8 December 2026, after access to arXiv became available, the full texts of eleven included studies were retrieved to verify the claims this chapter cites about them. That check was made after eligibility had been decided; it did not change eligibility or the PRISMA counts, and the quality appraisal was not repeated on the full texts."),
    # Override: FinHarness / FinVault
    ("FinHarness is set to LIMITED EVIDENCE because all of its figures were measured on FinVault, whose preprint was recorded on 25 September 2026 as withdrawn by its authors with a comment citing legal, intellectual-property and affiliation reasons rather than a scientific error.",
     "FinHarness is set to LIMITED EVIDENCE because its main figures were measured on FinVault, whose arXiv preprint was withdrawn by its authors (version 2, 30 July 2026) with a comment citing legal, intellectual-property and affiliation concerns rather than a scientific error. Its only other evaluation is a small out-of-distribution check on 53 cases."),
    # Results counts
    ("- 62 are RECORD-VERIFIED and 9 PARTLY UNVERIFIED. RECORD-VERIFIED means that the bibliographic metadata and the cited contribution were checked against the study's index record (title, abstract, metadata); it does **not** mean that the full text was read. PARTLY UNVERIFIED means that at least one cited detail rests only on search-engine excerpts and is unverified.",
     "- 59 are RECORD-VERIFIED, 11 FULL-TEXT CHECKED and 1 PARTLY UNVERIFIED. RECORD-VERIFIED means that the bibliographic metadata and the cited contribution were checked against the study's index record (title, abstract, metadata); it does **not** mean that the full text was read. FULL-TEXT CHECKED means that, in addition, every claim this chapter cites about the study was checked against its full text (8 December 2026); the study's appraisal was not repeated. PARTLY UNVERIFIED means that at least one cited detail rests only on search-engine excerpts and is unverified (Jackson, 2025)."),
    ("**No claim in this chapter is at level F**, because no full text was retrieved. Claims at level U are marked \"(unverified)\" where they are used.",
     "Claims about the eleven FULL-TEXT CHECKED studies are at level F: AgentTrust, NEXUS, ProvenanceGuard, FinHarness, SafeAgent, C. Zhang et al., H.-H. Chen, AgentDojo, VIGIL, R-Judge and MI9. The checks are documented in `evidence/fulltext_checks_2026-12-08.md`. Other claims are at levels M or A. Claims still at level U are marked \"(unverified)\" where they are used."),
    # ProvenanceGuard
    ("(She et al., 2026; preprint). Its reported intervention rate on aligned traces (14.5% against 10.9%) and its extra cost are PARTLY UNVERIFIED.",
     "(She et al., 2026). On aligned traces of Agent-SafetyBench its unnecessary-intervention rate was 14.5% against 10.9% for the baseline, a difference its authors report as not statistically significant. It used about 3.6 LLM calls and 3,979 input tokens per case, more than twice the baseline (level F, preprint version)."),
    # AgentTrust ablation
    ("- **A null result for trajectory evidence (unverified).** According to search-engine excerpts that could not be checked against the abstract or the full text (level U), AgentTrust's ablation found that disabling its session tracker left verdict accuracy unchanged on both of its benchmarks (C. Yang, 2026). Because this result is unverified, the conflict described below rests on one verified and one unverified finding.",
     "- **A null result for trajectory evidence.** AgentTrust's component ablation found that disabling its session tracker left verdict accuracy unchanged on both of its benchmarks (C. Yang, 2026; level F)."),
    ("(She et al., 2026; the headline figures are verified at abstract level).",
     "(She et al., 2026; level F)."),
    # Calibration evidence
    ("(Hossain et al., 2026; the calibration details are PARTLY UNVERIFIED).",
     "(Hossain et al., 2026; level F). Isotonic regression reached a slightly lower ECE (0.012) and Brier score, so the choice of Platt rested on stability rather than on a clear advantage."),
    ("(preprint; figures PARTLY UNVERIFIED).",
     "(preprint; level F)."),
    # Expected loss precedent
    ("- **NEXUS** defines an expected-loss objective with fixed intervention costs and uses it to set loss-optimal thresholds inside a rule-first cascade (Hossain et al., 2026; the cost values and cascade are PARTLY UNVERIFIED).",
     "- **NEXUS** defines a workload-level expected-loss objective, L(Π) = E[λ~s~u~s~ + λ~o~u~o~ + λ~c~c(Π(P))], with fixed intervention costs (0 allow, 0.1 revise, 0.3 confirm, 1 block). It uses the objective to choose two thresholds on a validation split for a rule-first cascade (Hossain et al., 2026; level F). The verdict for each plan is then given by the cascade, not by minimizing expected loss for that plan, and the authors report that the chosen thresholds did not move across their cost grid."),
    # AgentTrust section
    ("AgentTrust (C. Yang, 2026; preprint; MODERATE EVIDENCE; PARTLY UNVERIFIED)",
     "AgentTrust (C. Yang, 2026; preprint; MODERATE EVIDENCE; FULL-TEXT CHECKED)"),
    ("**Unverified details (level U).** The following rest on search-engine excerpts and are not stated in the abstract retrieved on 28 October 2026: an analyzer with 42 risk patterns; a policy engine with 170 rules; seven order-aware chain detectors; and\n",
     "**Further details (level F).** The full text confirms an analyzer with 42 risk patterns, a policy engine with 170 rules and seven order-aware chain detectors, together with:\n"),
    ("- worst-case aggregation over the normalized variants of an input;",
     "- maximum-severity aggregation over the normalized variants of an input;\n- a confidence value computed by a step function over three Boolean signals, not a calibrated probability;"),
    # NEXUS section
    ("NEXUS (Hossain et al., 2026; preprint; MODERATE EVIDENCE; PARTLY UNVERIFIED)",
     "NEXUS (Hossain et al., 2026; preprint; MODERATE EVIDENCE; FULL-TEXT CHECKED)"),
    ("**Unverified details (level U).** The following rest on search-engine excerpts or on an earlier reading of the paper that could not be reproduced in the review environment:\n",
     "**Decision mechanism (level F).** The full text confirms:\n"),
    ("- **Calibration figures.** Platt scaling reducing ECE from 0.085 to 0.013; isotonic regression also evaluated.",
     "- **Calibration.** A logistic-regression scorer over nine plan-level features; Platt scaling reduced ECE from 0.085 to 0.013; isotonic regression was also evaluated."),
    ("- **Expected-loss objective.** *Fixed* intervention costs (0 allow, 0.1 revise, 0.3 confirm, 1 block) setting loss-optimal thresholds on the calibrated score.",
     "- **Expected-loss objective.** *Fixed* intervention costs (0 allow, 0.1 revise, 0.3 confirm, 1 block) in a workload-level objective used to select the thresholds (τ~b~, τ~c~) on a validation split."),
    ("- **Deployed policy.** A rule-first cascade in which the score decides between block and confirm only in some rule states.",
     "- **Deployed policy.** A rule-first cascade evaluated top to bottom. Two or more critical violations give Block. With exactly one, the score decides between Block and Confirm. High-severity violations give Confirm, medium-severity ones Revise, and otherwise a score above τ~c~ gives Confirm."),
    ("and, if the level-U description is accurate, consequence annotations used by rules and an expected-loss formulation with loss-optimal thresholds.",
     "consequence annotations used by rules; and an expected-loss formulation used to select thresholds (level F)."),
    ("**Where the difference lies.** Two differences rest on level-A evidence:",
     "**Where the difference lies.** Three differences are supported by the full text:"),
    ("A third difference, in the decision rule (per-step expected loss with tier-indexed losses in REM; fixed intervention costs inside a rule-first cascade in NEXUS), rests on level-U evidence and must be checked against the full text before it is relied on. Whether any of these differences changes outcomes is an empirical question.",
     "- **Decision rule.** In REM, each proposed call receives the verdict that minimizes its conditional risk, with losses indexed by consequence tier, after declared predicates. In NEXUS, a rule-first cascade gives the verdict, the calibrated score is consulted in two branches, and expected loss is used only to choose the cascade's thresholds.\n\nWhether any of these differences changes outcomes is an empirical question."),
    # SafeAgent
    ("(H. Liu et al., 2026; level A). Whether these operators are realized through LLM reasoning is unverified (level U).",
     "(H. Liu et al., 2026; level F). The full text states that the consequence (world-model) operator relies on the reasoning of the underlying model; it does not state how the other operators are implemented."),
    # FinHarness
    ("All of these figures were measured on **FinVault** (Z. Yang et al., 2026). The review record of 25 September 2026 notes that FinVault's arXiv preprint was **withdrawn by its authors**, with a comment citing legal, intellectual-property and affiliation reasons rather than an error in the benchmark; its OpenAlex record carries no retraction flag, and the withdrawal notice could not be re-checked on 28 October 2026 because arXiv was unreachable.",
     "These main figures were measured on **FinVault** (Z. Yang et al., 2026). A small out-of-distribution check on the financial subset of Agent-SafetyBench (27 attack and 26 benign cases) reduced attack success from 40.7% to 22.2%; its benign subset was noisy, so the authors did not use it for utility (level F). FinVault's arXiv preprint was **withdrawn by its authors** on 30 July 2026, with a comment citing legal, intellectual-property and institutional-affiliation concerns rather than an error in the benchmark (arXiv record checked on 8 December 2026); its OpenAlex record carries no retraction flag."),
    # Limitations
    ("4. **No full texts.** Eligibility, extraction and appraisal were performed on records; no full-text screening was performed and no claim is at level F. Nine included studies are PARTLY UNVERIFIED.",
     "4. **No full-text screening.** Eligibility, extraction and appraisal were performed on records; no full-text screening was performed. After the review, the claims cited about eleven studies were checked against their full texts (level F). One included study (Jackson, 2025) remains PARTLY UNVERIFIED."),
    ("Full texts remained unreachable.",
     "On 8 December 2026 the full texts became reachable and the cited claims of those studies were confirmed, with two corrections: FinHarness is not evaluated on FinVault alone, and NEXUS's expected loss selects thresholds rather than deciding each plan."),
]

# Replacements applied to every occurrence (labels in tables and text)
GLOBAL = [
    ("Yes (~1.72 ms; PV)", "Yes (~1.72 ms)"),
    ("Partial (reversibility as a judge dimension; PV)", "Partial (reversibility as a judge dimension)"),
    ("Yes (Platt; ECE 0.085→0.013; PV)", "Yes (Platt; ECE 0.085→0.013)"),
    ("intervention costs fixed (PV)", "intervention costs fixed; used to select thresholds"),
    ("Yes (aligned-trace intervention rate; PV)", "Yes (aligned-trace intervention rate)"),
    ("Yes (higher than baselines; PV)", "Yes (higher than baselines)"),
    ("Yes (LLM consequence modelling; PV)", "Yes (consequence simulation by the underlying model)"),
    ("| Per step over session state (PARTLY UNVERIFIED) |", "| Per step over session state |"),
    ("(J. Lin et al., 2026; PARTLY UNVERIFIED)", "(J. Lin et al., 2026; level F)"),
    ("(C. L. Wang et al., 2025; preprint; PARTLY UNVERIFIED)", "(C. L. Wang et al., 2025; preprint; level F)"),
    ("The AgentTrust ablation reportedly found no effect of a session tracker (level U).", "The AgentTrust ablation found no effect of a session tracker (level F)."),
]


def main():
    text = CH2.read_text(encoding="utf-8")
    for old, new in EDITS:
        n = text.count(old)
        assert n == 1, (n, old[:80])
        text = text.replace(old, new)
    for old, new in GLOBAL:
        assert old in text, old
        text = text.replace(old, new)
    CH2.write_text(text, encoding="utf-8")
    print(f"{len(EDITS)} edits, {len(GLOBAL)} global replacements")


if __name__ == "__main__":
    main()
