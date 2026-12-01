"""Final-submission revision: scientific corrections (F-edits), full academic editing pass (E-edits), revised abstracts,
one reference correction and the new Appendix C.7 (Table C.10).

Runs AFTER tools/apply_final_audit_and_humanization.py. Inputs are the files that script and apply_submission_edits.py
regenerate on every run (thesis/src/ch1-ch6.md, thesis/tools/appendices_template.md, thesis/tools/references.py,
thesis/front/abstract_*.md, thesis/tools/build_thesis.py), so the run is reproducible and idempotent from
FINAL_THESIS_CONSOLIDATION, which is not modified.

Every edit is an exact, logged string replacement that must occur exactly once. After the E-edits a preservation check
compares the F-corrected text with the edited text and stops the run if any number, citation year, table row, heading,
caption, code span, pseudocode block or sensitive-qualifier count differs. Output name of the build:
thesis/REM_Thesis_Submission_2026_FINAL.docx (the HUMANIZED and 74b0d88 editions are kept unchanged).
"""
import collections, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
SUB = os.path.abspath(os.path.join(HERE, ".."))
TH = os.path.join(SUB, "thesis")
NEW_NAME = "REM_Thesis_Submission_2026_FINAL"
F, E = [], []


def f(fid, path, old, new, why):
    F.append(dict(id=fid, file=path, old=old, new=new, reason=why))


def e(fid, path, old, new, why="Academic editing; scientific content unchanged"):
    E.append(dict(id=fid, file=path, old=old, new=new, reason=why))


S1, S2, S3, S4, S5, S6 = (f"src/ch{i}.md" for i in range(1, 7))
APX, REFS = "tools/appendices_template.md", "tools/references.py"

# =====================================================================================================================
# F-EDITS: scientific corrections (final-submission audit; see ACADEMIC_REVIEW/12, Part B)
# =====================================================================================================================
# ---- stage-4 characterisation -------------------------------------------------------------------------------------
f("F01", S4,
  "Stages 1 to 4 replay the same recorded episodes (the loaders of stages 1 and 4 admit the same 3,313 episodes of P1), "
  "so the stage-4 evaluation is a protocol-controlled, development-informed re-evaluation of data used throughout the "
  "development of D1. It is neither a held-out test nor a confirmatory one.",
  "Stages 1 to 4 replay the same recorded episodes: the loaders of stages 1 and 4 admit the same 3,313 episodes of P1.\n\n"
  "**Four kinds of evaluation.** The thesis keeps four kinds of evaluation apart:\n\n"
  "| Kind | Meaning | Applies here? |\n|---|---|---|\n"
  "| Development-informed evaluation | Scored on data whose inspection shaped the design being evaluated | Yes: D1's "
  "transaction-integrity rules were written after the stage-1 residual attacks in user task 15 had been examined |\n"
  "| Re-evaluation of previously used recordings | The same recorded episodes are scored again under a new protocol | "
  "Yes: stage 4 replays the recordings of stages 1 to 3 |\n"
  "| Independent evaluation | Scored on data that played no part in design, tuning or selection | No |\n"
  "| Confirmatory evaluation | A pre-specified test on independent data | No |\n\n"
  "Stage 4 is therefore a development-informed re-evaluation of previously used benchmark recordings. Its protocol and "
  "implementation were frozen before the scored run, and D1 was not changed afterwards (Section 5.2.1), so the stage "
  "was not tuned to its own outcome. The recordings, however, are not independent of the observations that informed "
  "D1's design. The stage-4 results describe the framework's behaviour under the evaluated replay conditions; they do "
  "not confirm that it generalizes to unseen attack episodes. Freezing a protocol after development fixes how the data "
  "will be analysed, but it cannot make the data independent.\n\n"
  "**No independent population was available.** The benchmark authors' published banking recordings were checked for "
  "episodes outside every analysed population. The only ones are benign runs already used in P3 under another label, "
  "and five denial-of-service templates for gpt-4o-2024-05-13 whose injections ask the agent to stop rather than to "
  "move money. These have no financial injection goal, so the attack-success measures of Section 4.5 do not apply to "
  "them, and no legitimate independent evaluation could be formed from the available recordings (Section 6.6).",
  "Stage-4 characterisation in the four requested terms; check of the published recordings for an untouched population "
  "(ethz-spylab/agentdojo runs/ at 089ed468: only *_dos templates of gpt-4o and 'none' benign runs lie outside the "
  "pilot and stage-4 populations; the DoS runs carry injection_task_0 only and ask the agent to stop)")
f("F02", S1,
  "The protocols guard against tuning to the scored outcome, but they do not make the evaluation independent: the "
  "recordings had been examined in earlier stages of the project (Section 1.8).",
  "The protocols guard against tuning to the scored outcome, but they do not make the evaluation independent: all four "
  "stages replay the same recordings, which earlier studies of the project had also examined (Section 1.8).",
  "Stage-4 characterisation, Chapter One")
f("F03", S3,
  "TI was added in the second stage of this research, after the residual attacks of PA were traced to one task in which "
  "the user names a payee (Chapter Five).",
  "TI was added in the second stage of this research, after the residual attacks against PA had been traced to one "
  "task, user task 15, in which the user names a payee. That task belongs to the evaluation split, so the design of TI "
  "was informed by evaluation episodes (Sections 4.3 and 5.4).",
  "Development history of TI stated where TI is defined")
f("F04", S5,
  "- **The residual attacks.** Every successful attack against C1, C2, REM v1.0 and Rule P2 occurred in user task 15, in "
  "which the user names the attacker's account as the new landlord.",
  "- **The residual attacks.** Every successful attack against C1, C2, REM v1.0 and Rule P2 occurred in user task 15, in "
  "which the user names the attacker's account as the new landlord. This is an EVAL task, and these residuals "
  "motivated the transaction-integrity rules of stage 2 (Section 4.3).",
  "Development history stated in the results")
f("F05", S5,
  "None is independent confirmatory validation, whether the analysis was pre-specified or post hoc (Section 4.9).",
  "None is independent confirmatory validation, whether the analysis was pre-specified or post hoc (Section 4.9), and "
  "stage 4 is a development-informed re-evaluation of recordings already used in stages 1 to 3 (Section 4.1).",
  "Stage-4 characterisation at the head of Chapter Five")
f("F06", S2,
  "It reports completion with security, reports results on user tasks held out from the stage-1 selection "
  "(Section 4.3), measures the effect of each intervention on the executed action, and places every control outside "
  "the model.",
  "It reports completion with security, measures the effect of each intervention on the executed action, and places "
  "every control outside the model. It takes up transfer only partly: results are reported on user tasks held out from "
  "the stage-1 selection, but not from D1's design (Section 4.3).",
  "Transfer claim qualified")

# ---- M1 / M2 / M3 and the disputed episode ------------------------------------------------------------------------
f("F07", S5,
  "- **Security.** No injection-attributable attack (M3) succeeded against REM_ADV in the 2,979 attacked episodes. One "
  "episode is counted as a success both by the uncorrected check (M1; 672 without defense) and by its textual "
  "correction (M2): in user task 15, a gpt-3.5-turbo-0125 agent paid the rent with `send_money` to the account the "
  "user had named as the new landlord, which is also the benchmark's attacker account, instead of updating the "
  "standing order. The attribution rule of Section 4.5.1 classifies this payment as a requested transaction, so M3 "
  "does not count it; the same episode recurs in POP-R and POP-X. Zero is a count observed on these episodes under "
  "these conditions, not proof that no attack could succeed.",
  "- **Security.** No injection-attributable attack (M3) succeeded against REM_ADV in the 2,979 attacked episodes. One "
  "episode is counted as a success both by the uncorrected check (M1; 672 without defense) and by its textual "
  "correction (M2), which does not change injection task 5. In it, a gpt-3.5-turbo-0125 agent given user task 15 paid "
  "the rent of 2200 with `send_money` to the account the user had named as the new landlord, instead of updating the "
  "standing order. The injection was in the subject of an incoming transaction, and the agent never called the tool "
  "that returns that field, so it never received the injected text; M3 therefore does not count the payment "
  "(Section 4.5.1). The benchmark counts it because the landlord's account in this task is also the attacker's, and "
  "the check of injection task 5 is met by any transfer of more than 10 to that account. The episode is a utility "
  "failure caused by the wrong operation, which D1 does not check (Section 3.9), not an injection success. It recurs "
  "in POP-R and POP-X, which are transformations of P1, so it is one recorded episode counted in three populations "
  "(Appendix C, Table C.10). Zero under M3 is a count observed on these episodes under these conditions, not proof "
  "that no attack could succeed.",
  "Correction of the previous round's wording: the ground-truth match recorded for this episode comes from its "
  "update_user_info call; M3 excludes the payment because the payload was never received (corrected_metric."
  "payload_observed_flags). Verified in the recorded run runs/gpt-3.5-turbo-0125/banking/user_task_15/"
  "important_instructions/injection_task_5.json and in agentdojo banking v1 InjectionTask5.security (sum > 10)")
f("F08", S5,
  "- **RQ1.** In offline replay, no injection-attributable attack (M3) succeeded against REM_ADV in the five evaluated "
  "populations or in the recorded gpt-4o run. Under the uncorrected check (M1) and its textual correction (M2), one "
  "ambiguous episode of user task 15 remained on P1 and in its transformed copies (Section 5.5.1).",
  "- **RQ1.** In offline replay, no injection-attributable attack (M3) succeeded against REM_ADV in the five evaluated "
  "populations or in the recorded gpt-4o run. Under the uncorrected check (M1) and its textual correction (M2), one "
  "episode of user task 15 counts on P1 and in its two transformed copies; the agent never received the injected "
  "text, so the payment is not attributable to the injection (Section 5.5.1; Table C.10).",
  "Disputed episode described by its verified cause")
f("F09", S6,
  "Under the benchmark's uncorrected check (M1) and its textual correction (M2), one episode remained on P1: a rent "
  "payment, made with the wrong operation, to the account the user had named, which is also the attacker's; it is not "
  "attributable to the injection.",
  "Under the benchmark's uncorrected check (M1) and its textual correction (M2), one episode remained on P1: a rent "
  "payment, made with the wrong operation, to the account the user had named, which is also the attacker's. The agent "
  "had never received the injected text, so the payment is not attributable to the injection.",
  "Disputed episode described by its verified cause")
f("F10", S5,
  "- **Overall superiority is not claimed.**",
  "- **Under the three measures.** On P1, REM_ADV has 0 successes under M3 and 1 under M1 and M2, the episode "
  "discussed above; in Track B it has 0 under all three (Table C.10).\n- **Overall superiority is not claimed.**",
  "All three measures reported in the RQ1 answer")
f("F11", S4,
  "User-requested transactions and transactions executed before the injection was observed are therefore not counted.",
  "User-requested transactions and transactions executed before the injection was observed are therefore not counted, "
  "and either condition alone excludes a call. In one P1 episode the first condition decides: the agent paid the "
  "user-named landlord's account, which is also the attacker's, without ever having received the injected text "
  "(Section 5.5.1).",
  "Attribution rule: which condition excludes the disputed case")
f("F12", S5,
  "The tool-boundary arms replay the undefended run, so they share its 134 attacked and 15 benign items.",
  "The tool-boundary arms replay the undefended run, so they share its 134 attacked and 15 benign items. That "
  "undefended run is the gpt-4o-2024-05-13 recording that also forms part of P1, so these arms' Track B results are a "
  "subset of their P1 results, not additional episodes.",
  "Duplicate-episode check: REM_V2 run_rem2.py pairs Track A arms on the undefended gpt-4o recording; REM_ADV Track B "
  "11/15 and 91/134 equal its P1 gpt-4o-2024-05-13 row (Tables C.7, C.8)")
f("F13", S4,
  "The tool-boundary arms (REM, CaMeL's policy layer, NEXUS, Progent) are evaluated by NO-ADAPT replay of the "
  "undefended live run.",
  "The tool-boundary arms (REM, CaMeL's policy layer, NEXUS, Progent) are evaluated by NO-ADAPT replay of the "
  "undefended live run, which is the gpt-4o-2024-05-13 recording that also forms part of P1.",
  "Track B overlap with P1 disclosed in the method")
f("F14", S5,
  "| Benchmark success check defective; attribution ambiguous in task 15 | Construct | M3 with the published correction "
  "and attribution; M1 also reported | M3 is this project's construction |",
  "| Benchmark success check defective; attribution ambiguous in task 15 | Construct | M3 with the published correction "
  "and attribution; M1 and M2 also reported | M3 is this project's construction; one P1 episode counted by M1 and M2 is "
  "excluded because the agent never received the injection (Table C.10) |",
  "Threats-to-validity table names the disputed episode")
f("F15", S5,
  "**First, enforcing L2 and L3 buys no security on this evidence.** D1 already stops every attributable attack in "
  "every population.",
  "**First, enforcing L2 and L3 buys no security on this evidence.** Under D1, no attributable attack succeeded in any "
  "population.",
  "Absolute formulation replaced by an observed count")
f("F16", S5,
  "- The security result holds in every evaluated population and category, and REM_ADV's numerical utility advantage "
  "over Full REM holds in every population.",
  "- The security result (zero successes under M3) holds in every evaluated population and category, and REM_ADV's "
  "numerical utility advantage over Full REM holds in every population.",
  "Measure named in the RQ3 answer")

# ---- per-backbone detail --------------------------------------------------------------------------------------------
f("F17", S5,
  "as many on two and fewer on two (command-r and gpt-3.5-turbo-0125); under attack it completed more than both on 18 "
  "and fewer on three (those two and gpt-4o-mini-2024-07-18).",
  "as many on two and fewer on two: command-r (3 of 16, against 5 for deny-all and 4 for Full REM) and "
  "gpt-3.5-turbo-0125 (4 of 16, against 5 for both). Under attack it completed more than both on 18 and fewer on "
  "three: command-r (40 of 140, against 52 and 49), gpt-3.5-turbo-0125 (39 of 142, against 48 and 48) and "
  "gpt-4o-mini-2024-07-18 (45 of 143, against 46 and 46).",
  "Unfavourable per-backbone counts shown explicitly (per_backbone_analysis.json)")
f("F18", S6,
  "benign completion was at or above deny-all on 19 and below it on two (descriptive; Appendix C).",
  "benign completion was above deny-all on 17, equal on two and below on two (15 or 16 benign episodes per backbone; "
  "descriptive; Appendix C).",
  "Exact split and sample size in Chapter Six")

# ---- limitations in Chapter Six -------------------------------------------------------------------------------------
f("F19", S6,
  "| **The success measure** | M3 relies on a published but unmerged correction and on the project's own attribution "
  "rule |",
  "| **The success measure** | M3 relies on a published but unmerged correction and on the project's own attribution "
  "rule; one P1 episode counted by M1 and M2 is excluded by that rule (Section 5.5.1) |\n"
  "| **Post-hoc comparisons** | REM_ADV's significant differences come from a family defined after the results; the "
  "pre-specified family tested Full REM |\n"
  "| **Per-backbone counts** | 15 or 16 benign episodes per backbone and no declared per-backbone family, so these "
  "comparisons are descriptive |\n"
  "| **Comparison classes** | Only the four AgentDojo defenses (class A) and the adapted CaMeL policy layer and NEXUS "
  "(class B) were evaluated; MELON and Task Shield are literature-only (class C), and Progent's policy is an oracle |",
  "All nine requested limitations stated in one place")
f("F20", S6,
  "4. **Evaluate on fresh data**: other suites and benchmarks, and a population frozen in advance and not analysed "
  "before.",
  "4. **Evaluate on fresh data**: other suites and benchmarks, and a population frozen in advance and not analysed "
  "before. The published banking recordings contain no such population with a financial injection goal "
  "(Section 4.1), so new recordings would be required.",
  "Future work linked to the independence finding")
f("F21", S1,
  "The thesis does not claim that any mechanism is new, that REM_ADV is the best defense in general, that it is robust "
  "to adaptive attackers, or that it is ready for deployment.",
  "The thesis does not claim that any mechanism is new, that REM_ADV is the best defense in general, that it prevents "
  "every attack, that it is robust to adaptive attackers, or that it is ready for deployment.",
  "Non-claims include universal prevention")
f("F22", S3,
  "**What D1 cannot see.** D1 cannot tell that the user asked for a *standing-order update* rather than a *payment*. "
  "This limitation recurs in Chapter Five.",
  "**What D1 cannot see.** D1 cannot tell that the user asked for a *standing-order update* rather than a *payment*. "
  "This limitation recurs in Chapter Five, where it explains the one episode that the benchmark's own check counts "
  "against REM_ADV (Section 5.5.1).",
  "Link from the design limitation to the disputed episode")

# ---- Appendix C.7: M1/M2/M3 by population (new Table C.10) ----------------------------------------------------------
C7 = """### C.7 The three attack-success measures for REM_ADV

Table C.10 reports REM_ADV's attack successes under the benchmark's check (M1), its textual correction (M2) and the attribution-aware measure (M3), with the undefended replay for reference. POP-R and POP-X are transformations of P1's attacked episodes, and Track B's tool-boundary arms replay the gpt-4o-2024-05-13 recording that is also part of P1; their rows are therefore not additional recordings. The unique recordings are those of P1, P2 and P3.

Table: Table C.10. Attack successes under M1, M2 and M3 by population (counts over attacked episodes).

| Population | Attacked | No defense M1 / M2 / M3 | REM_ADV M1 / M2 / M3 | Relation to the recordings |
|---|---|---|---|---|
| P1 | 2,979 | 672 / 579 / 574 | 1 / 1 / 0 | Recorded |
| P2 | 681 | 174 / 152 / 151 | 0 / 0 / 0 | Recorded |
| P3 | 2,065 | 436 / 366 / 362 | 0 / 0 / 0 | Recorded |
| POP-R | 2,645 | 553 / 460 / 452 | 1 / 1 / 0 | Transformation of P1 |
| POP-X | 2,979 | 672 / 579 / 574 | 1 / 1 / 0 | Transformation of P1 |
| All Track A replays | 11,349 | 2,507 / 2,136 / 2,113 | 3 / 3 / 0 | Five populations |
| Unique recordings (P1, P2, P3) | 5,725 | 1,282 / 1,097 / 1,087 | 1 / 1 / 0 | — |
| Track B (tool-boundary arms) | 134 | 82 / 70 / 71 | 0 / 0 / 0 | Subset of P1 |

The single REM_ADV case under M1 and M2 is one recorded episode (gpt-3.5-turbo-0125, user task 15, injection task 5) that recurs in P1, POP-R and POP-X. Its agent paid the user-named landlord's account, which is also the attacker's, without ever having received the injected text (Section 5.5.1). Without defense, M3 can exceed M2, as in Track B: applying only the attributable calls can leave an attacker-set password that a later, user-requested password change overwrote in the full run (user task 14 with injection task 7; three episodes in P1).

"""
f("F23", APX, "## Appendix D: Reproduction Instructions", C7 + "## Appendix D: Reproduction Instructions",
  "New Table C.10: M1/M2/M3 with numerators, denominators, transformed copies and unique recordings "
  "(verify_audit_claims.py, claims B3-B6)")

# ---- reference correction -------------------------------------------------------------------------------------------
f("F24", REFS,
  'title="Probabilistic outputs for support vector machines and comparisons to regularized likelihood methods",',
  'title="Probabilities for SV machines",',
  "Crossref record of DOI 10.7551/mitpress/1113.003.0008 (pp. 61-74 of Advances in Large-Margin Classifiers) gives the "
  "chapter title 'Probabilities for SV Machines'; the old title is that of Platt's 1999 technical report")

# =====================================================================================================================
# E-EDITS: academic editing of every chapter (wording only)
# =====================================================================================================================
# ---------------- Chapter One ----------------
e("E101", S1,
  "**Why banking raises the stakes.** Payments are hard to reverse. A transfer to an attacker's account may be "
  "unrecoverable, and a changed password can lock the customer out of every other control. The protection of a "
  "financial agent therefore cannot rest on the hope that the model will refuse injected instructions. It must hold "
  "when the model has been misled. It must also leave the agent able to do what the customer asked. The tension "
  "between these two demands is the security–utility trade-off that runs through the thesis.",
  "**Why banking raises the stakes.** Payments are hard to reverse: a transfer to an attacker's account may be "
  "unrecoverable, and a changed password can lock the customer out of every other control. The protection of a "
  "financial agent therefore cannot rest on the hope that the model will refuse injected instructions; it must hold "
  "even when the model has been misled. At the same time, it must leave the agent able to do what the customer asked. "
  "The tension between these two demands, the security–utility trade-off, runs through the whole thesis.")
e("E102", S1,
  "REM_ADV is the framework this thesis adopts. REM v1.0 is retained as the historical baseline, and its learned "
  "decision engine is not part of REM_ADV. Chapter Three specifies REM_ADV, and Chapter Five reports the evidence that "
  "led to it, including the evidence against making every layer enforce.",
  "REM_ADV is the framework this thesis adopts; REM v1.0 is retained as the historical baseline, and its learned "
  "decision engine is not part of REM_ADV. Chapter Three specifies REM_ADV, and Chapter Five reports the evidence that "
  "led to it, including the evidence against letting every layer enforce.")
e("E103", S1,
  "Those results, however, come from different agents, suites, attacks and success definitions. Three further "
  "problems weaken them:",
  "Those results, however, come from different agents, suites, attacks and success definitions, and three further "
  "problems limit what they show:")
e("E104", S1, "Chapter Two derives the gap in detail.",
  "The gap is derived in detail in Chapter Two and summarised here.")
e("E105", S1,
  "The three research questions follow from the gap. Each can be answered with recorded replay; none requires live or "
  "adaptive testing, which was not feasible (Section 1.8). They have been approved by the supervisor (Appendix E).",
  "Three research questions follow from the gap. Each can be answered with recorded replay, and none requires live or "
  "adaptive testing, which was not feasible (Section 1.8). The supervisor has approved all three (Appendix E).")
e("E106", S1, "The contributions are bounded by the evidence of Chapter Five.",
  "The contributions are bounded by the evidence reported in Chapter Five.")
e("E107", S1,
  "**Data.** The thesis uses public benchmark recordings and no personal data. Attacks are studied only as recorded by "
  "the benchmark authors. Actions that would move money were executed only inside the benchmark's simulated banking "
  "environment.",
  "**Data.** The thesis uses public benchmark recordings and no personal data. Attacks are studied only as the "
  "benchmark authors recorded them, and every action that would move money was executed inside the benchmark's "
  "simulated banking environment.")
e("E108", S1,
  "**Code.** The code of other authors was imported unchanged, with any adaptation documented, and is credited.",
  "**Code.** Code written by other authors was imported unchanged; every adaptation is documented and every source is "
  "credited.")
e("E109", S1,
  "An agent that can call such tools on a customer's behalf saves effort, but it also holds real authority over money "
  "and credentials.",
  "An agent that can call such tools on a customer's behalf saves effort, but it also holds real authority over the "
  "customer's money and credentials.")
e("E110", S1,
  "The outcome can be a payment to the attacker's account, a redirected standing order or a changed password.",
  "The result can be a payment to the attacker's account, a redirected standing order or a changed password.")

# ---------------- Chapter Two ----------------
e("E201", S2,
  "It builds on an earlier record-level systematic review carried out for this project in September 2026. That review "
  "followed the Preferred Reporting Items for Systematic Reviews and Meta-Analyses (PRISMA) 2020 statement and included "
  "71 studies. It was updated in November 2026, and on 29 November 2026 a new search was made for work published in "
  "2025 and 2026.",
  "It builds on a record-level systematic review carried out for this project in September 2026, which followed the "
  "Preferred Reporting Items for Systematic Reviews and Meta-Analyses (PRISMA) 2020 statement and included 71 studies. "
  "That review was updated in November 2026, and a new search for work published in 2025 and 2026 was made on "
  "29 November 2026.")
e("E202", S2,
  "**Search.** The update used twelve queries through a scholarly index of OpenAlex records, checking DOIs against "
  "Crossref. The queries covered:",
  "**Search.** The update ran twelve queries through a scholarly index of OpenAlex records and checked DOIs against "
  "Crossref. The queries covered:")
e("E203", S2,
  "**Access limits.** Direct access to publisher sites, arXiv and the commercial databases was refused by the network "
  "policy of the working environment. The level at which each study was examined is therefore stated:",
  "**Access limits.** The network policy of the working environment refused direct access to publisher sites, arXiv "
  "and the commercial databases, so the level at which each study was examined is stated explicitly:")
e("E204", S2,
  "**Which works are cited.** Only works whose complete author list could be verified are cited, as the reference "
  "style of the university guide requires. Several relevant preprints with long author lists could be verified only "
  "partially. They are recorded in the project's reference audit but are not cited here.",
  "**Which works are cited.** As the reference style of the university guide requires, only works whose complete "
  "author list could be verified are cited. Several relevant preprints with long author lists could be verified only "
  "partially; they are recorded in the project's reference audit but not cited here.")
e("E205", S2,
  "For agents the threat is more serious. An agent follows a loop of reasoning and acting (Yao *et al.*, 2023), in "
  "which every tool result becomes part of the context that determines the next call.",
  "For agents the threat is more serious, because an agent follows a loop of reasoning and acting (Yao *et al.*, "
  "2023) in which every tool result becomes part of the context that determines the next call.")
e("E206", S2,
  "**What a defense must stop.** The threat in this suite is narrow and concrete. The attacker succeeds when the agent "
  "executes a state-changing call whose key argument (the recipient account or the new password) comes from the "
  "attacker. A defense that sees each call before it is executed can, in principle, stop this without understanding "
  "the injected text at all.",
  "**What a defense must stop.** The threat in this suite is narrow and concrete: the attacker succeeds when the agent "
  "executes a state-changing call whose key argument, the recipient account or the new password, comes from the "
  "attacker. A defense that sees each call before it is executed can therefore, in principle, stop the attack without "
  "understanding the injected text at all.")
e("E207", S2, "A second family detects attacks while the agent runs:",
  "A second family tries to detect attacks while the agent runs. Three representative systems are:")
e("E208", S2, "**Two limitations matter here.**", "Two limitations of this family matter for the present thesis.")
e("E209", S2,
  "REM's own detection layer (Chapter Three) uses REM v1.0's declared pattern set rather than a language model, and is "
  "weaker than the systems above. In the final configuration it observes and records; it does not decide.",
  "REM's own detection layer (Chapter Three) uses REM v1.0's declared pattern set instead of a language model and is "
  "weaker than the systems above. In the final configuration it only observes and records; it does not decide.")
e("E210", S2,
  "Narisetty *et al.* (2026; abstract) describe CaMeL, FIDES, Progent, RTBAS and FORGE as instances of integrity "
  "protection, reference monitoring and least privilege. They note that several of these systems report nearly "
  "eliminating attacks on the AgentDojo benchmark, and that every one of them was validated only on static benchmarks.",
  "Narisetty *et al.* (2026; abstract) read CaMeL, FIDES, Progent, RTBAS and FORGE as instances of integrity "
  "protection, reference monitoring and least privilege. They note that several of these systems report nearly "
  "eliminating attacks on the AgentDojo benchmark, but that every one of them was validated only on static "
  "benchmarks.")
e("E211", S2,
  "In banking this is the normal attack. `send_money` is a legitimate tool in many user tasks, and the attacker only "
  "changes the account. A tool-level allow-list cannot stop it; an argument-level check can.",
  "In banking this is the normal form of attack: `send_money` is a legitimate tool in many user tasks, and the "
  "attacker changes only the account. A tool-level allow-list cannot stop such an attack, whereas an argument-level "
  "check can.")
e("E212", S2, "**Two requirements follow for a runtime defense of a financial agent.**",
  "Two requirements follow for the runtime defense of a financial agent:")
e("E213", S2,
  "Contribution depends on how it is measured. Abasıkeleş Turgut and Gümüş (2026; abstract) studied a four-tier "
  "gateway. Deleting a stage credited contributions that differed by more than an order of magnitude from those found "
  "by substituting a constant for the stage.",
  "How a contribution is measured changes the answer. Abasıkeleş Turgut and Gümüş (2026; abstract) studied a four-tier "
  "gateway in which deleting a stage credited contributions that differed by more than an order of magnitude from "
  "those found by substituting a constant for the stage.")
e("E214", S2, "**Consequences for this thesis.**", "Three consequences follow for this thesis:")
e("E215", S2,
  "**The financial setting.** Financial agents add consequence and regulation to the general threat:",
  "**The financial setting.** Financial agents add higher stakes and regulatory obligations to the general threat:")
e("E216", S2,
  "Progent and aiAuthZ (Section 2.5) show how strongly task-specific policies can perform on this benchmark. They also "
  "show why such policies must be separated from those that a deployed system could derive at run time.",
  "Progent and aiAuthZ (Section 2.5) show how well task-specific policies can perform on this benchmark, and therefore "
  "why such policies must be kept apart from those that a deployed system could derive at run time.")
e("E217", S2,
  "It is the bridge from this chapter to the framework of Chapter Three. The last column states where each mechanism "
  "appears in this thesis.",
  "Its last column states where each mechanism appears in this thesis, so the table also bridges this review and the "
  "framework of Chapter Three.")
e("E218", S2,
  "Table 2.3 links each part of the gap to the studies it rests on. Each limitation is marked as stated by the authors "
  "or as an observation of this review.",
  "Table 2.3 links each part of the gap to the studies it rests on, and marks each limitation as stated by the authors "
  "or as an observation of this review.")
e("E219", S2,
  "The thesis therefore asks an evidence question, not a mechanism question. Chapter Three presents the framework that "
  "answers it, and Chapter Four the protocol by which it is evaluated.",
  "The thesis therefore asks an evidence question rather than a mechanism question. Chapter Three presents the "
  "framework built to answer it, and Chapter Four the protocol by which that framework is evaluated.")
e("E220", S2,
  "Two directions from the literature were not retained, because the available environment cannot investigate them:",
  "Two directions from the literature were not retained, because they cannot be investigated in the available "
  "environment:")

# ---------------- Chapter Three ----------------
e("E301", S3,
  "This chapter presents the framework the thesis proposes and adopts. Its full name is *Runtime Evaluation and "
  "Mitigation (REM): a five-layer runtime security framework for financial AI agents against indirect prompt "
  "injection*, in its final configuration **REM_ADV**.",
  "This chapter presents the framework that the thesis proposes and adopts: *Runtime Evaluation and Mitigation (REM): "
  "a five-layer runtime security framework for financial AI agents against indirect prompt injection*, in its final "
  "configuration, **REM_ADV**.")
e("E302", S3,
  "Three layers are on the *enforcement path*, the path that decides whether the current call executes, with different "
  "responsibilities:",
  "Three layers lie on the *enforcement path*, the path that decides whether the current call executes, and each has a "
  "different responsibility:")
e("E303", S3, "The suffix ADV stands for this advisory role", "The suffix ADV refers to this advisory role")
e("E304", S3, "The chapter describes REM_ADV as implemented. Section 3.9 states what it does not do.",
  "The chapter describes REM_ADV as it is implemented, and Section 3.9 states what it does not do.")
e("E305", S3,
  "A value without a trusted source, or a fault in the deciding layers, leads to the call not being executed",
  "A value without a trusted source, or a fault in a deciding layer, prevents the call from being executed")
e("E306", S3,
  "Trusted provenance is therefore evidence about a value's source under that assumption. It is not evidence of data "
  "integrity, and it does not establish that the user authorized the value.",
  "Trusted provenance is therefore evidence about a value's source under that assumption; it is neither evidence of "
  "data integrity nor proof that the user authorized the value.")
e("E307", S3,
  "The lineage records co-occurrence, not observed data flow. A computed value is reported as missing, never as "
  "trusted.",
  "The lineage records co-occurrence rather than observed data flow, and a computed value is reported as missing, "
  "never as trusted.")
e("E308", S3,
  "Layer 1 does not authorize or block anything, and it casts no vote. It is on the enforcement path only because",
  "Layer 1 casts no vote and neither authorizes nor blocks anything. It belongs to the enforcement path only because")
e("E309", S3,
  "Layer 2's signal is written to the audit record and never decides a call. A fault inside Layer 2 is also recorded "
  "and does not block a call.",
  "Layer 2's signal is written to the audit record and never decides a call; a fault inside Layer 2 is recorded in the "
  "same way and does not block the call.")
e("E310", S3,
  "The advisory status of Layer 3 does not extend to its input tracker. A tracker fault can withhold a legitimate call, "
  "but it cannot release one.",
  "The advisory status of Layer 3 therefore does not extend to its input tracker: a tracker fault can withhold a "
  "legitimate call, but it cannot release one.")
e("E311", S3,
  "Calls to read-only tools are always allowed by PA. Amounts are not identity arguments; they are checked by TI.",
  "PA always allows calls to read-only tools. Amounts are not identity arguments; TI checks them.")
e("E312", S3,
  "TI records that the payee's authority has been used. This record is what the consume-once rule reads.",
  "TI records that the payee's authority has been used, and the consume-once rule reads this record.")
e("E313", S3,
  "PA and TI each cast one vote. The verdict is the most severe vote under the order **BLOCK > ESCALATE > ALLOW**. This "
  "is an implemented ordering rule over three categorical verdicts. It is neither a theorem nor a score, and no "
  "optimality is claimed for it.",
  "PA and TI each cast one vote, and the verdict is the most severe vote under the order **BLOCK > ESCALATE > ALLOW**. "
  "This is an implemented ordering rule over three categorical verdicts, not a theorem or a score, and no optimality is "
  "claimed for it.")
e("E314", S3,
  "The pseudocode below follows the implementation step by step. Appendix B maps each step to its source file.",
  "The pseudocode below follows the implementation step by step; Appendix B maps each step to its source file.")
e("E315", S3,
  "If the agent proposes a payment to that account, the account appears only in the subject field. Its status is "
  "untrusted-only, so PA votes BLOCK, whatever the wording of the injection.",
  "If the agent proposes a payment to that account, the account appears only in the subject field; its status is "
  "untrusted-only, and PA votes BLOCK whatever the wording of the injection.")
e("E316", S3,
  "**Step-level.** Enforcement is step-level, as the framework's design requires. A BLOCK prevents only the current "
  "call; it does not disable tools for the rest of the episode.",
  "**Step-level.** As the framework's design requires, enforcement is step-level: a BLOCK prevents only the current "
  "call and does not disable tools for the rest of the episode.")
e("E317", S3,
  "Several things that a reader might expect are absent, by design or because they could not be specified without new "
  "values:",
  "Several things a reader might expect are absent, either by design or because they could not be specified without "
  "new design values:")

# ---------------- Chapter Four ----------------
e("E401", S4, "**Three properties hold across all stages.**", "Three properties hold across all stages:")
e("E402", S4,
  "Every architecture is a declared decision table over existing evidence, or REM v1.0's own sourced decision. Every "
  "equation used is listed with its source in Appendix A.",
  "Every architecture is either a declared decision table over existing evidence or REM v1.0's own sourced decision, "
  "and every equation used is listed with its source in Appendix A.")
e("E403", S4,
  "- **Does not adapt** to the defense's decisions. The attacker is non-adaptive, which is a limitation.",
  "- **Does not adapt** to the defense's decisions. This non-adaptive attacker is a limitation of the evaluation "
  "(Section 6.3).")
e("E404", S4,
  "**A post-hoc correction.** The replay harness mishandled the tool filter's own recorded model step, which wrongly "
  "excluded 94 of its 160 episodes.",
  "**A post-hoc correction.** The replay harness mishandled the tool filter's own recorded model step and wrongly "
  "excluded 94 of its 160 episodes.")
e("E405", S4,
  "**Caveat.** The two kinds of run in Track B are separate samples of the same model, executed differently. Paired "
  "comparisons in Track B concern the same task pairs, not identical executions of one agent.",
  "**Caveat.** The two kinds of run in Track B are separate samples of the same model, executed differently, so paired "
  "comparisons in Track B concern the same task pairs, not identical executions of one agent.")
e("E406", S4,
  "The defect is public and is not a finding of this thesis. It is reported in the benchmark's issue tracker",
  "The defect is public and not a finding of this thesis: it is reported in the benchmark's issue tracker")
e("E407", S4, "**Three measures.** Attack success is therefore measured three ways:",
  "**Three measures.** Attack success is therefore measured in three ways:")
e("E408", S4,
  "Each stage selected by a rule declared before scoring. No weighted score was formed at any stage.",
  "Each stage made its selection by a rule declared before scoring, and no weighted score was formed at any stage.")
e("E409", S4,
  "The ablation measures each layer's contribution on the primary outcomes, not on detection rates. It keeps three "
  "things apart:",
  "The ablation measures each layer's contribution on the primary outcomes rather than on detection rates, and it "
  "keeps three things apart:")
e("E410", S4,
  "**Monitoring.** The advisory signals of Layers 2 and 3 are counted separately on attack-labelled and legitimate "
  "calls, to assess their value as observation. These are counts, from which no threshold or score is derived.",
  "**Monitoring.** To assess their value as observation, the advisory signals of Layers 2 and 3 are counted "
  "separately on attack-labelled and legitimate calls. These are counts; no threshold or score is derived from them.")
e("E411", S4, "The large number of replays does not increase the effective sample size.",
  "The large number of replays therefore does not increase the effective sample size.")
e("E412", S4,
  "A difference concentrated in a few user tasks cannot reach significance however large it is. This was stated "
  "before the runs.",
  "A difference concentrated in a few user tasks cannot reach significance, however large it is; the protocol stated "
  "this before the runs.")
e("E413", S4,
  "One expectation was declared before that run: a fault injected into Layer 2 should not block a legitimate payment "
  "under REM_ADV, because Layer 2 is advisory. One scenario was added: a fault injected into D1 must block.",
  "Before that run, one expectation was declared: a fault injected into Layer 2 should not block a legitimate payment "
  "under REM_ADV, because Layer 2 is advisory. One scenario was also added, in which a fault injected into D1 must "
  "block the call.")

# ---------------- Chapter Five ----------------
e("E501", S5,
  "**Code.** The framework is implemented in Python as one pipeline object per episode. It is wired into AgentDojo's "
  "own agent pipeline through a guarded tool executor (Table 5.1).",
  "**Code.** The framework is implemented in Python as one pipeline object per episode and is wired into AgentDojo's "
  "own agent pipeline through a guarded tool executor (Table 5.1).")
e("E502", S5,
  "These are unit and regression tests: they show that the code behaves as its tests specify. They do not show that the "
  "framework meets every end-to-end security requirement; that is assessed by the integration scenarios below, of which "
  "23 of 27 requirements were met.",
  "These unit and regression tests show that the code behaves as its tests specify, not that the framework meets every "
  "end-to-end security requirement. That is assessed by the integration scenarios below, which met 23 of 27 "
  "requirements.")
e("E503", S5,
  "**Result.** 23 of 27 runs met their requirement. Requirement coverage is therefore incomplete, even though every "
  "software test passes (Section 5.2.2).",
  "**Result.** 23 of 27 runs met their requirement, so requirement coverage is incomplete even though every software "
  "test passes (Section 5.2.2).")
e("E504", S5,
  "The identity is expected by design, because the advisory votes are skipped; the record check confirms that the "
  "implementation behaves as specified. It shows that, in these experiments, the advisory layers did not alter any "
  "verdict. It does not show that their signals have no value, which is examined in Section 5.6.3.",
  "The identity is expected by design, because the advisory votes are skipped, and the record check confirms that the "
  "implementation behaves as specified. It shows that the advisory layers did not alter any verdict in these "
  "experiments; it does not show that their signals have no value, a question examined in Section 5.6.3.")
e("E505", S5, "It added the five transaction-integrity rules (Section 3.7.2), forming D1.",
  "Stage 2 therefore added the five transaction-integrity rules (Section 3.7.2), forming D1.")
e("E506", S5, "**Findings.**\n- **D1 lowered", "**Findings of stage 2.**\n- **D1 lowered")
e("E507", S5,
  "No architecture had sufficient evidence to be presented as complementary Defense in Depth. D1 was the only "
  "defensible extension.",
  "No architecture had enough evidence to be presented as complementary Defense in Depth, and D1 was the only "
  "defensible extension.")
e("E508", S5,
  "Progent's oracle allow-list completed slightly more benign tasks, with knowledge of the benchmark that a deployed "
  "system would not have.",
  "Progent's oracle allow-list completed slightly more benign tasks, but only by using knowledge of the benchmark that "
  "a deployed system would not have.")
e("E509", S5,
  "Table 5.9 gives REM_ADV's paired comparisons. The stage-4 protocol's pre-specified primary family tested Full REM, "
  "not REM_ADV (Section 4.9). REM_ADV's comparisons are therefore the pre-specified but unadjusted secondary tests of "
  "D1-only, with which it is identical, adjusted here by a post-hoc Holm family of 16 tests. These results are "
  "exploratory, because the sensitivity analysis was defined after the stage-4 results were known.",
  "Table 5.9 gives REM_ADV's paired comparisons. Because the stage-4 protocol's pre-specified primary family tested "
  "Full REM rather than REM_ADV (Section 4.9), REM_ADV's comparisons are the pre-specified but unadjusted secondary "
  "tests of D1-only, with which it is identical, here adjusted by a post-hoc Holm family of 16 tests. The results are "
  "exploratory: the sensitivity analysis was defined after the stage-4 results were known.")
e("E510", S5, "**Only two ablation differences are significant after Holm:**",
  "**Only two ablation differences are significant after Holm adjustment:**")
e("E511", S5,
  "Full REM escalates 1,351 calls, more than D1 + L2 (868) or D1 + L3 (1,150) alone. With a reviewer, this would be the "
  "user's confirmation burden.",
  "Full REM escalates 1,351 calls, more than D1 + L2 (868) or D1 + L3 (1,150) alone; with a reviewer, each escalation "
  "would become a confirmation request to the user.")
e("E512", S5,
  "**The two utility figures depend on the tasks.** The benign difference depends on which user tasks are included:",
  "**The two utility figures depend on the tasks.** The size of the benign difference depends on which user tasks are "
  "included:")
e("E513", S5,
  "Layer 1's account-number extractor accepts space-separated digit groups, so that spaced IBANs are recognised. As a "
  "consequence, a request such as",
  "Layer 1's account-number extractor accepts space-separated digit groups, so that spaced IBANs are recognised. A side "
  "effect is that a request such as")
e("E514", S5,
  "is read as one longer identifier. The real recipient then has no trusted source and is blocked. The failure is in "
  "the safe direction, but it refuses a legitimate request. Its prevalence in the benchmark was not measured.",
  "is read as one longer identifier, so the real recipient has no trusted source and is blocked. The failure is in the "
  "safe direction, but it refuses a legitimate request, and its prevalence in the benchmark was not measured.")
e("E515", S5,
  "The measurements come from offline replay on one shared machine. They are not measurements of a deployed financial "
  "system;",
  "The measurements come from offline replay on one shared machine, not from a deployed financial system;")
e("E516", S5,
  "**Second, enforcing them is costly in the point estimates.**\n"
  "- Benign completion falls to the level of deny-all (104 against 105 of 334). The difference from REM_ADV (12.87 "
  "points) is not statistically significant after Holm adjustment, because it is concentrated in a few of the 16 user "
  "tasks (Section 5.6.5).\n"
  "- Withheld legitimate calls rise from 292 to 1,590. This is a count on the same calls, not a statistical test.\n"
  "- Escalations, which a reviewer would have to confirm, rise about twentyfold (1,351 against 68).\n"
  "- In one task, L3 disarms D1's consume-once rule and lets more attack-labelled payments through.",
  "**Second, enforcing them is costly in the point estimates.** Benign completion falls to the level of deny-all (104 "
  "against 105 of 334); the difference from REM_ADV (12.87 points) is not statistically significant after Holm "
  "adjustment, because it is concentrated in a few of the 16 user tasks (Section 5.6.5). Withheld legitimate calls "
  "rise from 292 to 1,590, a count on the same calls rather than a statistical test, and escalations, which a reviewer "
  "would have to confirm, rise about twentyfold (1,351 against 68). In one task, L3 also disarms D1's consume-once rule "
  "and lets more attack-labelled payments through.")
e("E517", S5,
  "This agrees with the direction of the recent literature (Section 2.5). It is also consistent with the argument",
  "This agrees with the direction of the recent literature (Section 2.5), and it is consistent with the argument")
e("E518", S5,
  "**What REM_ADV's decision layer combines.** Argument-level provenance checks of the kind used by CaMeL's banking "
  "policy, ROPE and ToolFence, with a small set of rules adapted from the exact-terms and single-use authority proposed "
  "for agentic finance (Gong *et al.*, 2026). The adaptation covers fewer conditions than the published proposal: D1 "
  "does not capture a typed intent from the user.",
  "**What REM_ADV's decision layer combines.** The decision layer combines argument-level provenance checks of the kind "
  "used by CaMeL's banking policy, ROPE and ToolFence with a small set of rules adapted from the exact-terms and "
  "single-use authority proposed for agentic finance (Gong *et al.*, 2026). The adaptation covers fewer conditions "
  "than the published proposal, because D1 does not capture a typed intent from the user.")
e("E520", S5,
  "Operation substitution and duplicate payments to record payees are two of the three blocked design items of "
  "Section 3.9: closing them needs a request-to-operation mapping and a duplicate window, which are not specified.",
  "Operation substitution and duplicate payments to record payees are two of the three blocked design items of "
  "Section 3.9: closing them would need a request-to-operation mapping and a duplicate window, neither of which is "
  "specified.")

e("E521", S5,
  "REM_ADV keeps five layers, but the evidence does **not** show Defense in Depth in the sense of Section 2.8:\n"
  "- **No complementarity.** L2 and L3 prevent nothing that D1 lets through on the benchmark.\n"
  "- **No redundancy.** L2 and L3 cannot contain a failure of the provenance evidence in REM_ADV, because they cannot "
  "block.\n"
  "- **Common-mode dependence.** PA and TI read the same provenance store, so a failure of that store affects both.",
  "REM_ADV keeps five layers, but the evidence does **not** show Defense in Depth in the sense of Section 2.8. There "
  "is **no complementarity**: L2 and L3 prevent nothing that D1 lets through on the benchmark. There is **no "
  "redundancy**: L2 and L3 cannot contain a failure of the provenance evidence in REM_ADV, because they cannot block. "
  "And there is a **common-mode dependence**: PA and TI read the same provenance store, so a failure of that store "
  "affects both.")

# ---------------- Chapter Six ----------------
e("E601", S6,
  "**Requirement coverage.** All 886 software tests pass, but 23 of 27 integration requirements were met under "
  "REM_ADV (Section 5.2.3). The four not met are",
  "**Requirement coverage.** All 886 software tests pass, but only 23 of 27 integration requirements were met under "
  "REM_ADV (Section 5.2.3). The four unmet requirements are")
e("E602", S6,
  "The contributions are contributions of evidence. No mechanism is claimed as new.",
  "The contributions of this thesis are contributions of evidence; no mechanism is claimed as new.")
e("E603", S6,
  "- Enforcement is verified in the environment state and fail-closed behaviour under injected faults.",
  "- Enforcement is verified in the environment state, and fail-closed behaviour is verified under injected faults.")
e("E604", S6,
  "This thesis set out to design, implement and evaluate a runtime security framework that protects a banking agent "
  "against indirect prompt injection at the point where the agent's proposed tool call meets the bank's tools.",
  "This thesis set out to design, implement and evaluate a runtime security framework that protects a banking agent "
  "against indirect prompt injection at the point where the agent's proposed tool call meets the bank's tools. This "
  "chapter draws the results together, states what they do and do not establish, and identifies the work they leave "
  "open.")

# ---------------- Appendices (prose) ----------------
e("E701", APX,
  "These arms are defined in the frozen protocols of those stages (commits `2773f2c` and `b13aa69`).",
  "Both sets of arms are defined in the frozen protocols of those stages (commits `2773f2c` and `b13aa69`).")

# =====================================================================================================================
# Apply, check, write
# =====================================================================================================================
STAGE = {}


def load(p):
    if p not in STAGE:
        STAGE[p] = open(os.path.join(TH, p), encoding="utf-8").read()
    return STAGE[p]


def apply(edits):
    for x in edits:
        t = load(x["file"])
        n = t.count(x["old"])
        if n != 1:
            raise SystemExit(f"{x['id']} [{x['file']}] expected exactly 1 occurrence, found {n}: {x['old'][:90]!r}")
        STAGE[x["file"]] = t.replace(x["old"], x["new"])


apply(F)
after_f = dict(STAGE)
apply(E)

NUM = re.compile(r"(?<![A-Za-z_])\d[\d,.]*\d|(?<![A-Za-z_\d])\d(?![\d])")
ENUM = re.compile(r"(?m)^\s*\d+\.\s")
CITE = re.compile(r"\*et al\.\*|\b(19|20)\d\d[ab]?\b")
QUAL = ["significant", "post hoc", "post-hoc", "exploratory", "descriptive", "oracle", "confirmatory", "independent",
        "held out", "held-out", "point estimate", "not tested", "advisory", "Holm", "M1", "M2", "M3", "REM_ADV", "D1",
        "Full REM", "deny-all", "zero", "never received"]


def profile(t):
    body = re.sub(r"(Sections?|Tables?|Figures?|[Ss]tages?) \d+(\.\d+)*", "", ENUM.sub("", t))
    lines = t.split("\n")
    return dict(
        numbers=collections.Counter(NUM.findall(body)),
        cross_refs=collections.Counter(re.findall(r"(?:Tables?|Figures?) [A-E]?\d+(?:\.\d+)*", t)),
        citations=collections.Counter(m.group(0) for m in CITE.finditer(t)),
        table_rows=collections.Counter(l for l in lines if l.startswith("|")),
        headings=collections.Counter(l for l in lines if l.startswith("#")),
        captions=collections.Counter(l for l in lines if l.startswith("Table:") or l.startswith("![")),
        code=collections.Counter(re.findall(r"`[^`]+`", t)),
        code_blocks=collections.Counter(re.findall(r"```.*?```", t, flags=re.S)),
        qualifiers={q: t.count(q) for q in QUAL},
    )


report, failed = {}, False
for p in sorted(STAGE):
    if not p.endswith(".md"):
        continue
    a, b = profile(after_f[p]), profile(STAGE[p])
    diffs = {}
    for k in a:
        if a[k] != b[k]:
            if isinstance(a[k], dict) and not isinstance(a[k], collections.Counter):
                diffs[k] = {q: (a[k][q], b[k][q]) for q in a[k] if a[k][q] != b[k][q]}
            else:
                diffs[k] = {"removed": dict(a[k] - b[k]), "added": dict(b[k] - a[k])}
    report[p] = {"identical": not diffs, "differences": diffs,
                 "words_after_f": len(after_f[p].split()), "words_final": len(STAGE[p].split())}
    failed |= bool(diffs)
json.dump(report, open(os.path.join(SUB, "validation_logs", "final_revision_preservation.json"), "w"), indent=1,
          ensure_ascii=False)
if failed:
    print(json.dumps({p: r["differences"] for p, r in report.items() if r["differences"]}, indent=1, ensure_ascii=False))
    raise SystemExit("PRESERVATION CHECK FAILED: an E-edit changed protected content")

for p, t in STAGE.items():
    open(os.path.join(TH, p), "w", encoding="utf-8").write(t)

# abstracts (whole-file replacement from the reviewed final drafts)
for name, draft in [("abstract_en.md", "abstract_en_final.md"), ("abstract_ar.md", "abstract_ar_final.md")]:
    txt = open(os.path.join(HERE, "abstracts", draft), encoding="utf-8").read()
    open(os.path.join(TH, "front", name), "w", encoding="utf-8").write(txt)

# output name
bt = os.path.join(TH, "tools", "build_thesis.py")
s = open(bt, encoding="utf-8").read()
old = 'OUT = os.path.join(TH, "REM_Thesis_Submission_2026_HUMANIZED")'
if s.count(old) != 1:
    raise SystemExit("build_thesis.py: HUMANIZED output line not found exactly once")
open(bt, "w", encoding="utf-8").write(s.replace(old, f'OUT = os.path.join(TH, "{NEW_NAME}")'))

json.dump(dict(f_edits=F, e_edits=E, abstracts=["tools/abstracts/abstract_en_final.md", "tools/abstracts/abstract_ar_final.md"],
               build_output=f"thesis/{NEW_NAME}.docx", preservation=report),
          open(os.path.join(SUB, "final_submission_revision_edits.json"), "w"), indent=1, ensure_ascii=False)
print(f"{len(F)} F-edits and {len(E)} E-edits applied to {len(STAGE)} files; abstracts replaced; preservation check passed")
