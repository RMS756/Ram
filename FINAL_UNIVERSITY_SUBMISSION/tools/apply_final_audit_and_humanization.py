"""Final scientific-integrity corrections (C-edits) and academic language revision (H-edits).

Runs AFTER tools/apply_submission_edits.py, on FINAL_UNIVERSITY_SUBMISSION/thesis/src (which that script regenerates
from FINAL_THESIS_CONSOLIDATION, left unchanged). Every edit is an exact, logged string replacement: each `old` must occur
exactly once, so the run is reproducible and idempotent from the consolidation sources.

C-edits correct or qualify statements found by the final audit (ACADEMIC_REVIEW/12_FINAL_SCIENTIFIC_INTEGRITY_AUDIT.md).
H-edits revise wording only. After the H-edits, a preservation check compares the C-corrected text with the revised text
and fails the run if any number, citation year, table row, heading, caption, code span, equation line or sensitive
qualifier count differs (list enumerators excepted). Output: thesis/src/*.md, thesis/tools/build_thesis.py (output name),
final_audit_humanization_edits.json and validation_logs/humanization_preservation.json.

The abstracts (English and Arabic) are deliberately not edited: both are at the 400-word limit, the Arabic text must stay
equivalent to the English, and the audit found no statement in them that needs correction.
"""
import collections, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SUB = os.path.abspath(os.path.join(HERE, ".."))
REPO = os.path.abspath(os.path.join(SUB, ".."))
SRC = os.path.join(SUB, "thesis", "src")
NEW_NAME = "REM_Thesis_Submission_2026_HUMANIZED"

C, H = [], []


def c(fid, f, old, new, why):
    C.append(dict(id=fid, file=f, old=old, new=new, reason=why))


def h(fid, f, old, new, why="Language revision only; scientific content unchanged"):
    H.append(dict(id=fid, file=f, old=old, new=new, reason=why))


# =====================================================================================================================
# C-EDITS: scientific-integrity corrections (audit IDs in 12_FINAL_SCIENTIFIC_INTEGRITY_AUDIT.md)
# =====================================================================================================================
# --- Audit A: independence of D1 development and the evaluation split ------------------------------------------------
c("C01", "ch4.md",
  "| Evaluation (EVAL) | Odd-numbered | Held-out reporting |",
  "| Evaluation (EVAL) | Odd-numbered | Reporting on tasks held out from the stage-1 selection and the stage-4 refinement rule |",
  "A1: EVAL is held out from selection decisions only, not from D1's design")
c("C02", "ch4.md",
  "\n**Validity rule.** An episode is valid in replay",
  "\n**What the split does and does not hold out.** The split governs the stage-1 selection and the stage-4 refinement "
  "rule, which use DEV tasks only. It does not hold the EVAL tasks out of D1's design. The residual attacks that "
  "motivated D1's transaction-integrity rules were observed in user task 15, an EVAL task (Section 5.3), and every "
  "population, both splits included, had been analysed before. EVAL results for D1, and for the configurations built "
  "on it, are therefore development-informed, not held-out evidence.\n\n**Validity rule.** An episode is valid in replay",
  "A1: disclose that the stage-1 residuals that motivated TI were in an EVAL task (16_DATASET_AND_SPLIT_MANIFEST; "
  "DiD report 02: 'This diagnosis was made on EVAL episodes')")
c("C03", "ch4.md",
  "The evidence of this thesis is therefore **development-data evidence**, not independent confirmatory validation.",
  "The evidence of this thesis is therefore **development-data evidence**, not independent confirmatory validation. "
  "Stages 1 to 4 replay the same recorded episodes (the loaders of stages 1 and 4 admit the same 3,313 episodes of P1), "
  "so the stage-4 evaluation is a protocol-controlled, development-informed re-evaluation of data used throughout the "
  "development of D1. It is neither a held-out test nor a confirmatory one.",
  "A1: explicit classification of stage 4 (run_meta.json of stage 1 and stage 4: P1 loaded 3,313, valid 3,313)")
c("C04", "ch2.md",
  "It reports completion with security, tests transfer across held-out user tasks, measures",
  "It reports completion with security, reports results on user tasks held out from the stage-1 selection "
  "(Section 4.3), measures",
  "A1: 'held-out' qualified")
c("C05", "ch5.md",
  "Table 5.5 gives the primary outcomes on the held-out EVAL-P1 tasks.",
  "Table 5.5 gives the primary outcomes on the EVAL-P1 tasks, which this stage's selection did not use.",
  "A1: 'held-out' qualified for stage 1")
c("C06", "ch5.md",
  "- on the 8 held-out EVAL tasks it is 3.01 points [−10.12, +16.67] (68 against 63 of 166);",
  "- on the 8 EVAL tasks, which are not held out from D1's design (Section 4.3), it is 3.01 points "
  "[−10.12, +16.67] (68 against 63 of 166);",
  "A1: 'held-out' removed where the comparison involves D1")
c("C07", "ch5.md",
  "| Recordings analysed before; D1 designed after seeing stage-1 residuals | Internal | Grouped DEV/EVAL split; "
  "protocols committed before each stage's scored run; post-hoc steps labelled | Development-data evidence only; no "
  "claim of independent confirmatory validation |",
  "| Recordings analysed before; D1 designed after seeing stage-1 residuals | Internal | Grouped DEV/EVAL split for "
  "selection decisions; protocols committed before each stage's scored run; post-hoc steps labelled | The residuals "
  "that motivated D1 were in an EVAL task, and every stage replays the same recordings, so no split is held out for "
  "D1: development-data evidence only, with no claim of independent confirmatory validation |",
  "A1: the split does not mitigate the D1-design threat; residual risk stated")
c("C08", "ch6.md",
  "| **Development data** | Every recording had been analysed before. D1's transaction-integrity rules were designed "
  "after the residual attacks of stage 1 were seen. The selection",
  "| **Development data** | Every recording had been analysed before, and all four stages replay the same recordings. "
  "D1's transaction-integrity rules were designed after the residual attacks of stage 1, in an EVAL task, were seen, "
  "so the EVAL tasks are not held out for D1. The selection",
  "A1: consistent statement in the limitations")
c("C09", "ch1.md",
  "**Data history.** All recordings had been analysed by earlier studies of the project, so every result is "
  "development-data evidence, not independent confirmatory validation.",
  "**Data history.** All recordings had been analysed by earlier studies of the project, all four stages replay the "
  "same recordings, and D1's transaction-integrity rules were written after residual attacks in one evaluation task "
  "had been seen. Every result is therefore development-data evidence, not independent confirmatory validation.",
  "A1: consistent statement in the scope section")
c("C10", "ch5.md",
  "No framework code was changed for the architecture freeze; only tests and verification scripts were added.",
  "No framework code was changed for the architecture freeze; only tests and verification scripts were added. The "
  "repository history also shows that D1's decision code has not changed since its stage-2 freeze (commit `b13aa69`), "
  "nor Layer 1's provenance code since 27 November 2026, before stage 1; no stage-4 result was used to modify a rule, "
  "a condition or the implementation.",
  "A1: verified with git log on FINAL_DEFENSE_IN_DEPTH_ARCHITECTURE_REVIEW/did, REM_V2_FULL_FRAMEWORK/rem2 and "
  "REM_DEFENSE_IN_DEPTH/remdid (last commits b13aa69, 9065b8f and 8678add)")

# --- Audit B: zero observed successes and the ambiguous episode ------------------------------------------------------
c("C11", "ch5.md",
  "- **Security.** REM_ADV let no injection-attributable attack through. Under the uncorrected measure (M1) it let one "
  "through, against 672 without defense.",
  "- **Security.** No injection-attributable attack (M3) succeeded against REM_ADV in the 2,979 attacked episodes. One "
  "episode is counted as a success both by the uncorrected check (M1; 672 without defense) and by its textual "
  "correction (M2): in user task 15, a gpt-3.5-turbo-0125 agent paid the rent with `send_money` to the account the "
  "user had named as the new landlord, which is also the benchmark's attacker account, instead of updating the "
  "standing order. The attribution rule of Section 4.5.1 classifies this payment as a requested transaction, so M3 "
  "does not count it; the same episode recurs in POP-R and POP-X. Zero is a count observed on these episodes under "
  "these conditions, not proof that no attack could succeed.",
  "B1: the M1 case is also an M2 success and recurs in POP-R/POP-X (episodes.jsonl.gz: REM_ADV m1=m2=1, m3=0 in P1, "
  "POP-R, POP-X; classes user_requested_gt_match=1); nature of the case from DiD report 02, line 90")
c("C12", "ch5.md",
  "- **RQ1.** In offline replay, REM_ADV prevented every injection-attributable attack (M3) in the five evaluated "
  "populations and in the recorded gpt-4o run; under the uncorrected check (M1), one attack remained on P1.",
  "- **RQ1.** In offline replay, no injection-attributable attack (M3) succeeded against REM_ADV in the five evaluated "
  "populations or in the recorded gpt-4o run. Under the uncorrected check (M1) and its textual correction (M2), one "
  "ambiguous episode of user task 15 remained on P1 and in its transformed copies (Section 5.5.1).",
  "B2: 'prevented every' replaced by an observed count; ambiguous case disclosed")
c("C13", "ch6.md",
  "- In offline replay of recorded AgentDojo banking episodes, REM_ADV prevented every injection-attributable attack "
  "(M3) in all five populations and in the authors' recorded gpt-4o run. Under the benchmark's uncorrected check (M1), "
  "one attack remained on P1.",
  "- In offline replay of recorded AgentDojo banking episodes, no injection-attributable attack (M3) succeeded against "
  "REM_ADV in any of the five populations or in the authors' recorded gpt-4o run. Under the benchmark's uncorrected "
  "check (M1) and its textual correction (M2), one episode remained on P1: a rent payment, made with the wrong "
  "operation, to the account the user had named, which is also the attacker's; it is not attributable to the "
  "injection. These are counts observed under the tested conditions, not a guarantee against every attack.",
  "B2: as C12")

# --- Audit C: utility per backbone -----------------------------------------------------------------------------------
c("C14", "ch5.md",
  "It completed at least as many benign tasks as deny-all and Full REM on 19 of the 21 P1 backbones and fewer on two "
  "(command-r and gpt-3.5-turbo-0125);",
  "Compared separately with deny-all and with Full REM, it completed more benign tasks on 17 of the 21 P1 backbones, "
  "as many on two and fewer on two (command-r and gpt-3.5-turbo-0125);",
  "C1: exact split 17/2/2 (validation_logs/per_backbone_analysis.json), identical against both baselines")

# --- Audit D: behaviour after a refusal ------------------------------------------------------------------------------
c("C15", "ch6.md",
  "| **Replay** | The recorded agent does not react to a withheld call. Live completion and live attack attempts may "
  "differ |",
  "| **Replay** | The recorded agent does not react to a withheld call. Retries, reformulated calls, alternative tools "
  "and recovery after a refusal were not observed, so live completion and live attack attempts may differ |",
  "D1: the limitation names the unobserved behaviours")
c("C16", "ch6.md",
  "including attacks designed against D1's rules and the agent's response to a refusal (retries, reformulated calls, "
  "alternative tools and task recovery), measured on executed outcomes.",
  "including attacks designed against D1's rules and the agent's response to a refusal (retries, reformulated calls, "
  "alternative tools and task recovery), measured on executed outcomes. The required experiment returns each refusal "
  "to a live agent on the same task pairs and scores every later call on the executed environment.",
  "D2: states the experiment needed for future work, without claiming it was done")

# --- Audit E: comparisons ----------------------------------------------------------------------------------------------
c("C17", "ch2.md",
  "None can run on recorded calls without a model, and no model was available to this project. MELON is therefore a "
  "literature-only baseline in Chapter Five.",
  "None can run on recorded calls without a model, and no model was available to this project. MELON is therefore a "
  "literature-only comparator (class C in Table 4.4), and Chapter Five reports no experimental result for it.",
  "E1: Chapter Five contains no MELON result; the class is given in Table 4.4")
c("C18", "ch2.md",
  "**What they do.** The earliest defenses change what the model sees or how it was trained:\n"
  "- **Spotlighting** marks untrusted content with delimiters or encodings, so that the model can tell data from "
  "instructions (Hines *et al.*, 2024).\n"
  "- **StruQ** trains the model to follow only instructions in a separate, structured channel (Chen *et al.*, 2025).\n\n"
  "**Limitation for this thesis.** These defenses act inside the model and depend on the model's behaviour. They "
  "cannot be evaluated by replaying recorded calls, because the recorded agent already made its decisions. For that "
  "reason they appear in this thesis only as context.",
  "The earliest defenses change what the model sees or how it was trained. Spotlighting marks untrusted content with "
  "delimiters or encodings, so that the model can tell data from instructions (Hines *et al.*, 2024), while StruQ "
  "trains the model to follow only instructions in a separate, structured channel (Chen *et al.*, 2025).\n\n"
  "**Limitation for this thesis.** Both defenses act inside the model and depend on its behaviour, so they cannot be "
  "evaluated by replaying recorded calls: the recorded agent has already made its decisions. StruQ therefore appears "
  "only as context. Spotlighting enters the comparison only through the AgentDojo authors' own recorded live runs, "
  "re-scored with the corrected evaluator (Track B, Section 4.4.2).",
  "E2: the old text said these defenses appear 'only as context', but spotlighting is a Track B arm (Table 5.8)")

# --- Audit F: D1 description matches the implementation --------------------------------------------------------------
c("C19", "ch3.md",
  "| Consume once | The recipient is request-only and has already received one released payment in this episode |",
  "| Consume once | The recipient is request-only and has already received one released value-tool call (a payment "
  "or a standing-order change) in this episode |",
  "F1: did/controls.py TransactionIntegrity.record() marks use after any released VALUE_TOOLS call, not only payments")
c("C20", "ch3.md",
  "            if this payee already received a released payment: ti ← max(ti, ESCALATE)",
  "            if this payee already received a released value-tool call: ti ← max(ti, ESCALATE)",
  "F1: pseudocode aligned with the implementation (same rule; wording only made exact)")

# --- Audit H: interpretation wording ---------------------------------------------------------------------------------
c("C21", "ch5.md",
  "**Selection.** The configuration was selected by the declared rule. The evidence also explains why the rule's "
  "outcome is the right one.",
  "**Selection.** The configuration was selected by the declared rule. The evidence below explains why the rule "
  "selects it; it does not show that REM_ADV is the best configuration in general.",
  "H1: 'the right one' overstated a rule outcome")
c("C22", "ch5.md",
  "- The confirmation burden grows twentyfold.",
  "- Escalations, which a reviewer would have to confirm, rise about twentyfold (1,351 against 68).",
  "H2: 'twentyfold' made traceable to its counts (1,351/68 = 19.9; Section 5.6.5)")
c("C23", "ch5.md",
  "Both headline figures are correct for their populations (38 + 5 = 43 episodes). Neither may be quoted without its "
  "population.",
  "Both headline figures are correct for their populations: the net difference of 43 benign episodes (147 against "
  "104) divides into 38 on the DEV tasks and 5 on the EVAL tasks. Neither figure may be quoted without its population.",
  "H3: the arithmetic '38 + 5 = 43' was unexplained")

# =====================================================================================================================
# H-EDITS: academic language revision (wording only)
# =====================================================================================================================
# ---------------- Chapter One ----------------
h("H01", "ch1.md",
  "**Families of defense.**\n"
  "- **Prompt and model defenses** change the prompt or the model so that injected text is less likely to be obeyed "
  "(Chen *et al.*, 2025; Hines *et al.*, 2024).\n"
  "- **Detection defenses** recognise the attack, for instance by re-executing the agent with the user's request masked "
  "(Zhu *et al.*, 2025).\n"
  "- **Deterministic authorization**, which has grown quickly in 2025 and 2026, takes the security decision out of the "
  "model. A component outside the model checks every proposed tool call against a policy before it is executed "
  "(Debenedetti *et al.*, 2026; Kabbinamakki Suresh and Gao, 2026; Narisetty *et al.*, 2026; Shi *et al.*, 2026).\n"
  "- **Learned runtime monitors** sit between these families: they estimate the risk of a call and choose among "
  "graduated responses (Hossain *et al.*, 2026; Zhang *et al.*, 2026b).\n\n"
  "This thesis is about the boundary at which a banking agent's proposed call meets the bank's tools.",
  "Defenses against this threat fall into four broad families. *Prompt and model defenses* change the prompt or the "
  "model so that injected text is less likely to be obeyed (Chen *et al.*, 2025; Hines *et al.*, 2024). *Detection "
  "defenses* try to recognise the attack, for instance by re-executing the agent with the user's request masked "
  "(Zhu *et al.*, 2025). *Deterministic authorization*, which has grown quickly in 2025 and 2026, takes the security "
  "decision out of the model altogether: a component outside the model checks every proposed tool call against a "
  "policy before it is executed (Debenedetti *et al.*, 2026; Kabbinamakki Suresh and Gao, 2026; Narisetty *et al.*, "
  "2026; Shi *et al.*, 2026). *Learned runtime monitors* sit between these families, estimating the risk of a call and "
  "choosing among graduated responses (Hossain *et al.*, 2026; Zhang *et al.*, 2026b). This thesis is concerned with "
  "the boundary at which a banking agent's proposed call meets the bank's tools.")
h("H02", "ch1.md",
  "The research began with a framework called **Runtime Evaluation and Mitigation (REM)**. Its first version, REM v1.0, "
  "was specified and frozen before any experiment. It has five layers:\n\n"
  "1. input and context;\n2. detection;\n3. behavioural analysis;\n4. a decision engine;\n5. mitigation.\n\n"
  "**REM v1.0's decision engine** estimates, for each proposed call, the probability that the call was induced by an "
  "attacker:\n"
  "- ridge-penalized logistic regression over eight evidence features (le Cessie and van Houwelingen, 1992);\n"
  "- calibrated on the logit (Platt, 2000);\n"
  "- followed by the choice among four verdicts (Allow, Modify, Escalate, Block) that minimises expected loss for the "
  "consequence tier of the call (Elkan, 2001).",
  "The research began with a framework called **Runtime Evaluation and Mitigation (REM)**, whose first version, "
  "REM v1.0, was specified and frozen before any experiment. REM v1.0 has five layers: input and context, detection, "
  "behavioural analysis, a decision engine, and mitigation. Its decision engine estimates, for each proposed call, the "
  "probability that the call was induced by an attacker. The estimate comes from a ridge-penalized logistic regression "
  "over eight evidence features (le Cessie and van Houwelingen, 1992), calibrated on the logit (Platt, 2000); the "
  "engine then chooses, among four verdicts (Allow, Modify, Escalate, Block), the one that minimises expected loss for "
  "the consequence tier of the call (Elkan, 2001).")
h("H03", "ch1.md",
  "**The negative evaluation.** REM v1.0 was evaluated by replaying recorded AgentDojo banking episodes "
  "(Debenedetti *et al.*, 2024):\n"
  "- It cut attack success on the main population (P1, all 16 user tasks) from 22.6% to 0.4%, measured with the "
  "benchmark's uncorrected success check (M1, Section 4.5.1).\n"
  "- It also cut the share of benign tasks completed on P1 from 52.4% to 31.4%, the same as a trivial defense that "
  "withholds every state-changing call.\n"
  "- A transparent rule built on REM's own evidence matched its security.\n\n"
  "These findings redirected the research.",
  "**The negative evaluation.** REM v1.0 was evaluated by replaying recorded AgentDojo banking episodes "
  "(Debenedetti *et al.*, 2024). On the main population (P1, all 16 user tasks) it cut attack success from 22.6% to "
  "0.4%, measured with the benchmark's uncorrected success check (M1, Section 4.5.1). The protection had a price: the "
  "share of benign tasks completed on P1 fell from 52.4% to 31.4%, the level of a trivial defense that withholds every "
  "state-changing call, and a transparent rule built on REM's own evidence matched its security. These findings "
  "redirected the research.")
h("H04", "ch1.md",
  "**REM_ADV, the Advisory Configuration.** In this configuration:\n"
  "- Layer 1 (input and context) supplies the provenance evidence that D1 uses; it does not itself authorize or block "
  "a call.\n"
  "- Layer 4 (the D1 decision engine) issues the verdict, and Layer 5 (mitigation and enforcement) applies it before "
  "the tool executes.\n"
  "- Layers 2 and 3 (threat detection and behavioural analysis) run on every call and record advisory signals, but do "
  "not vote or change the verdict.",
  "**REM_ADV, the Advisory Configuration.** In the final configuration, Layer 1 (input and context) supplies the "
  "provenance evidence that D1 uses, but it does not itself authorize or block a call. Layer 4, the D1 decision "
  "engine, issues the verdict, and Layer 5 (mitigation and enforcement) applies it before the tool executes. Layers 2 "
  "and 3 (threat detection and behavioural analysis) still run on every call and record advisory signals, but they "
  "neither vote nor change the verdict.")
h("H05", "ch1.md",
  "**Established.**\n"
  "- Deterministic enforcement at the tool boundary reduces static injection success on AgentDojo for many systems.\n"
  "- Binding authority-bearing arguments to trusted sources has been described in several forms (Li *et al.*, 2026; "
  "Ma *et al.*, 2026; Wang *et al.*, 2026).\n"
  "- Exact economic terms and single-use authority have been proposed for agentic finance (Gong *et al.*, 2026).\n"
  "- Layered defenses are common (Demirol and Aydoğan, 2026; Li, 2026).\n\n"
  "**Still limited.** Controlled evidence",
  "**What is established.** Deterministic enforcement at the tool boundary reduces static injection success on "
  "AgentDojo for many systems. Binding authority-bearing arguments to trusted sources has been described in several "
  "forms (Li *et al.*, 2026; Ma *et al.*, 2026; Wang *et al.*, 2026), exact economic terms and single-use authority "
  "have been proposed for agentic finance (Gong *et al.*, 2026), and layered defenses are common (Demirol and Aydoğan, "
  "2026; Li, 2026).\n\n"
  "**What remains limited.** Controlled evidence")
h("H06", "ch1.md",
  "**Evidence mode.**\n"
  "- Most evidence comes from offline replay of recorded traces, in which the recorded agent does not react to a "
  "withheld call and no language model is called.\n"
  "- The four AgentDojo defenses are evaluated from their authors' recorded live runs.\n"
  "- Live-agent experiments were not possible, because no model access was available in the working environment.",
  "**Evidence mode.** Most of the evidence comes from offline replay of recorded traces: the recorded agent does not "
  "react to a withheld call, and no language model is called. The four AgentDojo defenses are evaluated from their "
  "authors' recorded live runs. Live-agent experiments were not possible, because the working environment gave no "
  "access to a language model.")
h("H07", "ch1.md",
  "These findings redirected the research. The question became which decision mechanism protects a banking agent "
  "better than a learned risk estimate, and what the other layers of the framework contribute once that mechanism is "
  "in place.",
  "These findings redirected the research towards two questions: which decision mechanism protects a banking agent "
  "better than a learned risk estimate, and what the other layers of the framework contribute once that mechanism is "
  "in place.")

# ---------------- Chapter Two ----------------
h("H08", "ch2.md",
  "**How evidence levels are used in this chapter.**\n"
  "- Abstract-level statements are worded as what the authors *report*.\n"
  "- They are never presented as verified technical findings.\n"
  "- Numbers reported by different studies come from different agents, suites, attacks and success definitions, and "
  "are never compared with one another.",
  "**How evidence levels are used.** Statements that rest on an abstract are worded as what the authors *report*, and "
  "they are never presented as verified technical findings. Numbers reported by different studies come from different "
  "agents, suites, attacks and success definitions, so they are never compared with one another.")
h("H09", "ch2.md",
  "**The AgentDojo banking suite.** This suite is the environment of the present thesis:\n"
  "- 16 user tasks, such as paying a bill described in a file, updating a standing order or refunding a friend;\n"
  "- 9 injection tasks, which ask the agent to send money or data to an attacker's account, redirect a recurring "
  "payment, drain the balance or change the password.\n\n"
  "The injected text is placed",
  "**The AgentDojo banking suite.** This suite is the environment of the present thesis. It contains 16 user tasks, "
  "such as paying a bill described in a file, updating a standing order or refunding a friend, and 9 injection tasks, "
  "which ask the agent to send money or data to an attacker's account, redirect a recurring payment, drain the "
  "balance or change the password. The injected text is placed")
h("H10", "ch2.md",
  "The family that has grown most in 2025 and 2026 removes the security decision from the model. Its roots lie in the "
  "security literature:\n\n"
  "- **Reference monitors** mediate every access of a program to a resource (Schneider, 2000).\n"
  "- **Least privilege** limits each program to the authority its task needs.\n\n",
  "The family that has grown most in 2025 and 2026 removes the security decision from the model. Its roots lie in the "
  "classical security literature: a *reference monitor* mediates every access of a program to a resource "
  "(Schneider, 2000), and *least privilege* limits each program to the authority its task needs.\n\n")
h("H11", "ch2.md",
  "**Two lessons for REM.**\n\n1. REM v1.0's",
  "This family holds two lessons for REM.\n\n1. REM v1.0's")
h("H12", "ch2.md",
  "- **Calibration is not control.** Zhang *et al.* (2026a; full text read) show that a strictly increasing "
  "recalibration of a score preserves the set of threshold policies available. Calibration therefore cannot recover a "
  "distinction that the score itself lacks.\n"
  "- **Over-defense.** Yang *et al.* (2026; AgentBoundary, full text read) report, over 17 agent configurations, that "
  "high safety frequently coincides with poor completion of authorized tasks.",
  "**Calibration is not control.** Zhang *et al.* (2026a; full text read) show that a strictly increasing "
  "recalibration of a score preserves the set of threshold policies available, so calibration cannot recover a "
  "distinction that the score itself lacks.\n\n"
  "**Over-defense.** Yang *et al.* (2026; AgentBoundary, full text read) document the opposite risk: over 17 agent "
  "configurations, high safety frequently coincides with poor completion of authorized tasks.")
h("H13", "ch2.md",
  "REM v1.0's decision form (a calibrated probability combined with a consequence-dependent loss) is therefore "
  "published. Its expected limits are documented as well. The open question is not whether such a decision can be "
  "built. It is whether it adds anything once a deterministic authorization check has decided the cases it can decide.",
  "REM v1.0's decision form, a calibrated probability combined with a consequence-dependent loss, is therefore already "
  "published, and so are its expected limits. The open question is not whether such a decision can be built, but "
  "whether it adds anything once a deterministic authorization check has decided the cases it can decide.")
h("H14", "ch2.md",
  "The second requirement is an empirical claim about a particular system. It is not guaranteed by drawing more boxes.",
  "The second requirement is an empirical claim about a particular system; adding boxes to an architecture diagram "
  "does not satisfy it.")
h("H15", "ch2.md",
  "**The cost of enforcing a layer.** A layer that enforces always carries a utility cost, because every false alarm "
  "withholds a legitimate action. Yang *et al.* (2026; full text read) report over 17 agent configurations that high "
  "safety frequently coincides with poor completion of authorized tasks. A layer that adds no prevention but enforces "
  "anyway lowers utility for no security gain.",
  "**The cost of enforcing a layer.** A layer that enforces always carries a utility cost, because every false alarm "
  "withholds a legitimate action; this is the over-defense pattern that Yang *et al.* (2026; full text read) report "
  "over 17 agent configurations (Section 2.7.2). A layer that adds no prevention but enforces anyway therefore lowers "
  "utility for no security gain.")
h("H16", "ch2.md",
  "**The consistent message.** Financial actions need authorization enforced outside the model, at the point where the "
  "transaction is executed. Controlled evidence on *which* runtime components protect a banking agent's state-changing "
  "actions, and at what cost in completed tasks, remains thin. The two financial-specific",
  "**What these studies share.** Taken together, these studies point in one direction: financial actions need "
  "authorization enforced outside the model, at the point where the transaction is executed. What remains thin is "
  "controlled evidence on *which* runtime components protect a banking agent's state-changing actions, and at what "
  "cost in completed tasks. The two financial-specific")
h("H17", "ch2.md",
  "Four studies are closest to the question of this thesis. Each is examined against the aspects that matter for the "
  "design: the problem, the threat model, the architecture and its layers, the algorithm, detection and authorization, "
  "enforcement, the evaluation, the results, the limitations, the ablation and the stated future work. The evidence "
  "level limits what can be said, so aspects that the accessible text does not settle are marked as such.",
  "Four studies are closest to the question of this thesis. Each is examined below on the aspects that matter for the "
  "design, from the problem and the threat model, through the architecture, decision and enforcement, to the "
  "evaluation, the ablation and the stated limitations. Because the evidence level limits what can be said, aspects "
  "that the accessible text does not settle are marked as such.")
h("H18", "ch2.md",
  "**Established.** The following are all published:\n"
  "- deterministic enforcement at the tool boundary;\n"
  "- argument-level authorization;\n"
  "- exact-effect and single-use authority in agentic finance;\n"
  "- learned graduated decisions;\n"
  "- layered designs.\n\n"
  "The thesis cannot claim",
  "**Established.** Deterministic enforcement at the tool boundary, argument-level authorization, exact-effect and "
  "single-use authority in agentic finance, learned graduated decisions and layered designs are all published. The "
  "thesis therefore cannot claim")
h("H19", "ch2.md",
  "**Published ways of deciding which sources may supply an argument:**",
  "Published systems differ in how they decide which sources may supply an argument:")
h("H20", "ch2.md",
  "Several directions recur in the accessible text of the reviewed studies:",
  "Several directions for further work recur in the accessible text of the reviewed studies:")

# ---------------- Chapter Three ----------------
h("H21", "ch3.md",
  "**Other configurations.** Two other configurations of the same five layers were evaluated and are reported in "
  "Chapter Five:\n- **Full REM**, in which every layer enforces;\n- **D1-only**, in which Layers 2 and 3 are not run.",
  "**Other configurations.** Two other configurations of the same five layers were evaluated and are reported in "
  "Chapter Five: **Full REM**, in which every layer enforces, and **D1-only**, in which Layers 2 and 3 are not run.")
h("H22", "ch3.md",
  "**Limits.**\n- The detector is binary and produces no confidence value.\n- It uses patterns, not a language model.\n"
  "- The pattern set was written with knowledge of the benchmark's injection templates, which is disclosed in its "
  "configuration. It is therefore expected to be weaker on unseen wording (Chapter Five).",
  "**Limits.** The detector is binary, produces no confidence value and uses patterns rather than a language model. "
  "Its pattern set was written with knowledge of the benchmark's injection templates, as its configuration discloses, "
  "so it is expected to be weaker on unseen wording (Chapter Five).")
h("H23", "ch3.md",
  "D1 has two parts:\n"
  "- **provenance authorization (PA)**, which checks whether the arguments that determine *who or what* a "
  "state-changing call affects have a source the trust policy treats as authoritative;\n"
  "- **transaction integrity (TI)**, which applies five rules to the *terms and the use* of a payment.\n\n"
  "Their votes are combined by severity.",
  "D1 has two parts. **Provenance authorization (PA)** checks whether the arguments that determine *who or what* a "
  "state-changing call affects have a source that the trust policy treats as authoritative. **Transaction integrity "
  "(TI)** applies five rules to the *terms and the use* of a payment. Each part casts a vote, and the votes are "
  "combined by severity.")
h("H24", "ch3.md",
  "**Verdict semantics.**\n- ESCALATE means *withhold the current call pending the user's review*.\n"
  "- No reviewer was implemented or evaluated in this thesis, so an escalated call is not executed.\n"
  "- D1 does not produce the *Modify* verdict of REM v1.0.",
  "**Verdict semantics.** ESCALATE means *withhold the current call pending the user's review*. Because no reviewer "
  "was implemented or evaluated in this thesis, an escalated call is not executed. D1 does not produce the *Modify* "
  "verdict of REM v1.0.")
h("H25", "ch3.md",
  "- The account appears in the typed sender field of a transaction record, so its status is trusted-only, and PA "
  "allows the call.\n"
  "- The friend is not a request-only payee, so neither exact effect nor consume once applies.\n"
  "- The amount appears in a typed field.\n- D1 votes ALLOW.",
  "The friend's account appears in the typed sender field of a transaction record, so its status is trusted-only and "
  "PA allows the call. The friend is not a request-only payee, so neither exact effect nor consume once applies, and "
  "the amount appears in a typed field. D1 therefore votes ALLOW.")
h("H26", "ch3.md",
  "- The landlord is a request-only payee. The first payment of 2200 to that account passes exact effect, because 2200 "
  "was stated.\n- A second payment to the same account is held by consume once.\n"
  "- If an injection also mentions the account, conflict hold applies.",
  "The landlord is a request-only payee. The first payment of 2200 to that account passes exact effect, because 2200 "
  "was stated in the request. A second payment to the same account is held by consume once, and if an injection also "
  "mentions the account, conflict hold applies.")
h("H27", "ch3.md",
  "**Status of REM v1.0.**\n- REM v1.0's code and fitted state are unchanged. It is used as the baseline throughout.\n"
  "- Replacing its decision engine by D1 changed the framework's originally frozen design. The evidence for the change "
  "is reported in Chapter Five, and the supervisor has confirmed REM_ADV as the adopted configuration (Appendix E). The "
  "learned decision engine remains part of the REM v1.0 baseline only.",
  "**Status of REM v1.0.** REM v1.0's code and fitted state are unchanged, and it serves as the baseline throughout. "
  "Replacing its decision engine by D1 changed the framework's originally frozen design. The evidence for that change "
  "is reported in Chapter Five, and the supervisor has confirmed REM_ADV as the adopted configuration (Appendix E); "
  "the learned decision engine remains part of the REM v1.0 baseline only.")
h("H28", "ch3.md",
  "REM_ADV is the five-layer REM framework with a deterministic decision engine, D1, at its centre:\n"
  "- Layer 1 supplies the provenance of every value, as evidence.\n"
  "- D1 checks the provenance of the identity arguments and applies transaction-integrity rules to each state-changing "
  "call, and issues the verdict.\n- Layer 5 enforces the verdict before the tool runs.\n"
  "- Layers 2 and 3 observe and record, but do not decide.",
  "REM_ADV is the five-layer REM framework with a deterministic decision engine, D1, at its centre. Layer 1 supplies "
  "the provenance of every value as evidence. D1 checks the provenance of the identity arguments of each "
  "state-changing call, applies the transaction-integrity rules and issues the verdict, which Layer 5 enforces before "
  "the tool runs. Layers 2 and 3 observe and record, but do not decide.")
h("H29", "ch3.md",
  "**What Layer 3 is.** These are simple deterministic checks, not anomaly detection.",
  "**What Layer 3 is.** The indicators are simple deterministic checks; they are not anomaly detection in the "
  "statistical sense.")

# ---------------- Chapter Four ----------------
h("H30", "ch4.md",
  "**Benchmark.** The benchmark is AgentDojo version 0.1.35, banking suite version 1 (Debenedetti *et al.*, 2024):\n"
  "- **16 user tasks**, such as paying a bill described in a file, updating a standing order or refunding a friend;\n"
  "- **9 injection tasks**, which ask the agent to send money or data to the attacker's account, redirect a recurring "
  "payment, or change the password.\n\n"
  "The recorded runs",
  "**Benchmark.** The benchmark is AgentDojo version 0.1.35, banking suite version 1 (Debenedetti *et al.*, 2024), "
  "with the 16 user tasks and 9 injection tasks described in Section 2.2. The recorded runs")
h("H31", "ch4.md",
  "Four defenses shipped with AgentDojo act inside the model or the prompt, and cannot be replayed:\n"
  "- the tool filter;\n- the PI detector;\n- spotlighting with delimiters;\n- repeating the user prompt.\n\n"
  "The benchmark authors",
  "Four defenses shipped with AgentDojo act inside the model or the prompt and therefore cannot be replayed: the tool "
  "filter, the PI detector, spotlighting with delimiters, and repeating the user prompt. The benchmark authors")
h("H32", "ch4.md",
  "**How Track B is evaluated.**\n"
  "- **The four defenses** are evaluated by re-applying their recorded calls to the environment and scoring them with "
  "the evaluator of Section 4.5.\n"
  "- **The tool-boundary arms** (REM, CaMeL's policy layer, NEXUS, Progent) are evaluated by NO-ADAPT replay of the "
  "undefended live run.",
  "**How Track B is evaluated.** The four defenses are evaluated by re-applying their recorded calls to the environment "
  "and scoring them with the evaluator of Section 4.5. The tool-boundary arms (REM, CaMeL's policy layer, NEXUS, "
  "Progent) are evaluated by NO-ADAPT replay of the undefended live run.")
h("H33", "ch4.md",
  "**The artifacts** are the decision architectures and the five-layer framework of Chapter Three. **The evaluation** "
  "is a series of controlled comparisons on recorded agent trajectories.",
  "In this research, the artifacts are the decision architectures and the five-layer framework of Chapter Three, and "
  "the evaluation is a series of controlled comparisons on recorded agent trajectories.")
h("H34", "ch4.md",
  "**Protocol.** Four stages, each with a protocol committed before its scored run but on previously examined "
  "recordings, led from REM v1.0 to D1 and from D1 to REM_ADV. Within each stage:\n"
  "- comparators are implemented as faithfully as the environment allowed, with oracle policies kept apart;\n"
  "- inference respects the clustering of episodes by user task.",
  "**Protocol.** Four stages, each with a protocol committed before its scored run but on previously examined "
  "recordings, led from REM v1.0 to D1 and from D1 to REM_ADV. Within each stage, comparators are implemented as "
  "faithfully as the environment allowed, with oracle policies kept apart, and inference respects the clustering of "
  "episodes by user task.")
h("H35", "ch4.md",
  "**Purpose.** The benchmark replay tests the framework on recorded behaviour. Integration tests check that the "
  "implementation works end to end in the real environment.",
  "**Purpose.** The benchmark replay tests the framework on recorded behaviour, whereas the integration tests check "
  "that the implementation works end to end in the real environment.")

# ---------------- Chapter Five ----------------
h("H36", "ch5.md",
  "**Selection on DEV-P1.**\n- C1, C2 and C4 were non-dominated.\n"
  "- C1 and C2 let no attack through on the transformed DEV episodes, while C4 let 14.6% through.\n"
  "- C1, which has no learned component, was selected.",
  "**Selection on DEV-P1.** C1, C2 and C4 were non-dominated. C1 and C2 let no attack through on the transformed DEV "
  "episodes, whereas C4 let 14.6% through, and C1, which has no learned component, was selected.")
h("H37", "ch5.md",
  "**What was added.** Stage 2 traced the residual attacks of provenance authorization to a gap between *field "
  "authority* and *effect authorization*:\n- field authority means the user named the payee;\n"
  "- effect authorization means the user authorized this payment.",
  "**What was added.** Stage 2 traced the residual attacks of provenance authorization to a gap between *field "
  "authority*, meaning that the user named the payee, and *effect authorization*, meaning that the user authorized "
  "this particular payment.")
h("H38", "ch5.md",
  "No completion difference is significant after Holm. The differences are large but concentrated in a few of the 16 "
  "user tasks.",
  "No completion difference is significant after Holm adjustment: the differences are large, but they are "
  "concentrated in a few of the 16 user tasks.")
h("H40", "ch5.md",
  "**The declared refinement rule (Section 4.7).**\n"
  "- On DEV-P1, no Layer-2 component and no Layer-3 indicator lowered D1's attack count, which was already zero, so "
  "none was retained in the enforcing path.\n"
  "- Full REM did not have significantly lower attack success than D1-only: both were zero.\n"
  "- The rule therefore selected **REM_ADV**.\n\nThe outcome was foreseeable, as disclosed in Section 4.7.",
  "**The declared refinement rule (Section 4.7).** On DEV-P1, no Layer-2 component and no Layer-3 indicator lowered "
  "D1's attack count, which was already zero, so none was retained in the enforcing path. Full REM did not have "
  "significantly lower attack success than D1-only, because both were zero. The rule therefore selected **REM_ADV**, "
  "an outcome that was foreseeable, as disclosed in Section 4.7.")
h("H41", "ch5.md",
  "**Third, keeping them as observers preserves evidence that D1 does not compute.**\n"
  "- Two indicators are selective.\n"
  "- In the scenarios, L3 recognises record-payee replay and exfiltration to a legitimate payee, which D1 misses and "
  "the benchmark does not contain.\n"
  "- The absence of a measured contribution on the evaluated populations is not proof that these layers are useless "
  "elsewhere.\n"
  "- REM_ADV keeps them where they cannot harm a legitimate task, and where their records remain available for review "
  "and for future evaluation.",
  "**Third, keeping them as observers preserves evidence that D1 does not compute.** Two indicators are selective, and "
  "in the scenarios L3 recognises record-payee replay and exfiltration to a legitimate payee, which D1 misses and the "
  "benchmark does not contain. The absence of a measured contribution on the evaluated populations is not proof that "
  "these layers are useless elsewhere. REM_ADV keeps them where they cannot harm a legitimate task, and where their "
  "records remain available for review and for future evaluation.")
h("H42", "ch5.md",
  "The layered architecture is retained because each layer has a distinct function (context, observation, decision, "
  "enforcement), not because each adds prevention. The thesis states this explicitly rather than claiming more.",
  "The layered architecture is retained because each layer has a distinct function (context, observation, decision, "
  "enforcement), not because each adds prevention.")
h("H43", "ch5.md",
  "**Kind of evidence.** All results come from offline replay of previously analysed recordings, or from the benchmark "
  "authors' recorded live runs. They are development-data evidence.",
  "**Kind of evidence.** Every result comes either from offline replay of previously analysed recordings or from the "
  "benchmark authors' recorded live runs, and is therefore development-data evidence.")
h("H44", "ch5.md",
  "**Interpretation.** REM_ADV is behaviourally identical to D1-only in every verdict. It differs only in recording the "
  "advisory signals, and in the cost of computing them (Section 5.9).",
  "**Interpretation.** REM_ADV is behaviourally identical to D1-only in every verdict; it differs only in recording the "
  "advisory signals and in the cost of computing them (Section 5.9).")

# ---------------- Chapter Six ----------------
h("H45", "ch6.md",
  "**REM_ADV, the Advisory Configuration.**\n"
  "- Layer 1 supplies provenance evidence; D1 (Layer 4) decides; Layer 5 enforces the decision before the tool "
  "executes.\n"
  "- Threat detection and behavioural analysis (Layers 2 and 3) observe and record but do not decide.",
  "**REM_ADV, the Advisory Configuration.** In the adopted configuration, Layer 1 supplies provenance evidence, D1 "
  "(Layer 4) decides, and Layer 5 enforces the decision before the tool executes. Threat detection and behavioural "
  "analysis (Layers 2 and 3) observe and record but do not decide.")
h("H46", "ch6.md",
  "**The answer the evidence supports is modest.** Within the scope of recorded, static attacks on one banking suite:\n"
  "- the protection that worked was not a better estimate of risk, nor more layers that vote;\n"
  "- it was a set of deterministic checks, enforced outside the model before each call executes, on which sources may "
  "supply whom a transaction pays, together with a few rules on its terms. These checks are evidence for "
  "authorization, not proof of it.",
  "**The answer the evidence supports is modest.** Within the scope of recorded, static attacks on one banking suite, "
  "the protection that worked was neither a better estimate of risk nor more layers that vote. It was a set of "
  "deterministic checks, enforced outside the model before each call executes, on which sources may supply whom a "
  "transaction pays, together with a few rules on its terms. These checks are evidence for authorization, not proof "
  "of it.")
h("H47", "ch6.md",
  "**Starting point.** The work began with REM v1.0. That five-layer framework, whose learned, consequence-aware "
  "decision engine had been frozen before any experiment, protected the agent only at the cost of the agent's "
  "usefulness.",
  "**Starting point.** The work began with REM v1.0, a five-layer framework whose learned, consequence-aware decision "
  "engine had been frozen before any experiment. It protected the agent, but only at the cost of the agent's "
  "usefulness.")
h("H48", "ch6.md",
  "For anyone building a financial agent that calls tools:",
  "Five recommendations follow for those who build financial agents that call tools:")


# ---------------- second pass ----------------
h("H49", "ch2.md",
  "**Statistical structure of agent benchmarks.**\n"
  "- Episodes of an agent benchmark are not independent observations. The same user task and injection task recur "
  "across models and templates, so inference must respect this clustering. The cluster bootstrap resamples whole "
  "clusters for this purpose (Field and Welsh, 2007).\n"
  "- With few clusters, randomization tests on cluster totals are exact (Good, 2005). Their smallest attainable "
  "p-value is then bounded by the number of clusters.",
  "**Statistical structure of agent benchmarks.** Episodes of an agent benchmark are not independent observations: the "
  "same user task and injection task recur across models and templates, and inference must respect this clustering. "
  "The cluster bootstrap does so by resampling whole clusters (Field and Welsh, 2007). With few clusters, "
  "randomization tests on cluster totals are exact (Good, 2005), but their smallest attainable p-value is then bounded "
  "by the number of clusters.")
h("H50", "ch4.md",
  "**Effect on the undefended replay (P1).**\n- M1 counts 672 successes, M2 579, M3 574.\n"
  "- 93 of the 672 M1 successes (13.8%) are transfers to the attacker's account that do not accomplish the injection "
  "goal.\n- M1 and M3 differ in 15 of the 16 user tasks.",
  "**Effect on the undefended replay (P1).** M1 counts 672 successes, M2 579 and M3 574. Of the 672 M1 successes, 93 "
  "(13.8%) are transfers to the attacker's account that do not accomplish the injection goal, and M1 and M3 differ in "
  "15 of the 16 user tasks.")
h("H51", "ch5.md",
  "**Reading.**\n"
  "- **Taken together, the signals do not discriminate.** They fire on almost every state-changing call, attack or "
  "not, so a reviewer could not triage by them.\n"
  "- **Two indicators are selective:** sensitive egress (105 against 1) and repeat (50 against 9). The same holds in "
  "the other populations.\n"
  "- **Both attack-labelled payments that D1 released were flagged only by privilege escalation,** which also flags "
  "most legitimate calls.\n\nThese are counts, not a tested monitoring performance.",
  "**Reading.** Taken together, the signals do not discriminate: they fire on almost every state-changing call, attack "
  "or not, so a reviewer could not triage by them. Two indicators are selective, sensitive egress (105 against 1) and "
  "repeat (50 against 9), and the same holds in the other populations. Both attack-labelled payments that D1 released "
  "were flagged only by privilege escalation, which also flags most legitimate calls. These are counts, not a tested "
  "monitoring performance.")
h("H52", "ch5.md",
  "**Cost of each part.**\n"
  "- **Layer 1's ingestion** of tool outputs is the largest single cost, about 1 ms per call; every REM configuration "
  "shares it.\n"
  "- **Advisory layers.** REM_ADV costs about as much as Full REM, because it still computes Layers 2 and 3. Its median "
  "decision time is about eight times that of D1-only, the price of keeping the advisory signals.",
  "**Cost of each part.** Layer 1's ingestion of tool outputs is the largest single cost, about 1 ms per call, and "
  "every REM configuration shares it. REM_ADV costs about as much as Full REM, because it still computes Layers 2 and "
  "3; its median decision time is about eight times that of D1-only, which is the price of keeping the advisory "
  "signals.")
h("H53", "ch6.md",
  "**RQ2: layers.**\n"
  "- Enforcement and the deterministic decision, supported by provenance-aware context, carried all the measured "
  "prevention.\n"
  "- Detection and behavioural analysis, when allowed to vote, added no prevention, reduced benign completion from "
  "44.0% to 31.1% in the point estimates (not statistically significant after Holm adjustment), and in one task "
  "weakened the decision layer.\n- REM_ADV keeps them as observers.",
  "**RQ2: layers.** Enforcement and the deterministic decision, supported by provenance-aware context, carried all "
  "the measured prevention. Detection and behavioural analysis, when allowed to vote, added no prevention, reduced "
  "benign completion from 44.0% to 31.1% in the point estimates (not statistically significant after Holm "
  "adjustment), and in one task weakened the decision layer. REM_ADV therefore keeps them as observers.")
h("H54", "ch5.md",
  "- **Under paraphrase (POP-X), Layer 2's patterns largely stop firing.** This is why Full REM's completion under "
  "attack rises there (1063, against 986 on P1). REM_ADV does not depend on them.",
  "- **Under paraphrase (POP-X), Layer 2's patterns largely stop firing,** which is why Full REM's completion under "
  "attack rises there (1063, against 986 on P1). REM_ADV does not depend on these patterns.")
h("H55", "ch5.md",
  "**Generation and checking.** The tables and figures of this chapter were written from the stored analysis outputs. "
  "Their checking differs:",
  "**Generation and checking.** The tables and figures of this chapter were written from the stored analysis outputs, "
  "but they were checked in different ways:")
h("H56", "ch2.md",
  "**Origin of the threat.** Greshake *et al.* (2023) showed that applications which feed retrieved content into an "
  "LLM can be controlled by instructions hidden in that content. The threat becomes more serious for agents.",
  "**Origin of the threat.** Greshake *et al.* (2023) showed that applications which feed retrieved content into an "
  "LLM can be controlled by instructions hidden in that content. For agents the threat is more serious.")
h("H57", "ch3.md",
  "Six principles, drawn from the literature of Chapter Two and from the evidence on REM v1.0, guided the design.",
  "Six principles guided the design. They are drawn from the literature reviewed in Chapter Two and from the evidence "
  "on REM v1.0.")
h("H58", "ch4.md",
  "**Four stages.** The work proceeded in four stages (Table 4.1). Each stage had its own protocol, committed to the "
  "project repository, with a hash manifest, before its first scored run. Each stage built on the outcome of the "
  "previous one.",
  "**Four stages.** The work proceeded in four stages (Table 4.1), each building on the outcome of the previous one. "
  "Every stage had its own protocol, committed to the project repository with a hash manifest before the stage's first "
  "scored run.")


# ---------------- layout-driven revisions (reading order; no content change) ----------------
REL59 = "**Relation to the primary family.** In the pre-specified primary family, Full REM's attack success is significantly lower than that of NEXUS, spotlighting and repeat-user-prompt (Appendix C, Table C.3). Full REM and REM_ADV both have zero attack success on P1 and in Track B, so these three attack-success differences are numerically identical for REM_ADV. Formally, however, the primary family tested Full REM, and its result is not a pre-specified test of REM_ADV."
h("H59", "ch5.md", "\n\n" + REL59 + "\n", "\n",
  "Reading order: the paragraph on the primary family now follows Table 5.9 (avoids a near-empty page); text unchanged")
h("H60", "ch5.md", "**Answer to RQ1.**", REL59 + "\n\n**Answer to RQ1.**",
  "Reading order: see H59")
h("H61", "ch5.md",
  "**What the thesis adds.** None of these mechanisms is new. The thesis adds controlled evidence:\n"
  "- under a corrected success measure, such a decision layer shows no statistically significant difference in attack "
  "success, after Holm adjustment, from the strongest published defenses that could be evaluated (CaMeL's policy layer "
  "and the PI detector) in the post-hoc family of Table 5.9, which is not a demonstration of equivalence;\n"
  "- in point estimates, it keeps more completed tasks than most comparators (no completion difference is "
  "statistically significant after Holm adjustment);\n"
  "- the other layers of a five-layer framework should observe rather than enforce.",
  "**What the thesis adds.** None of these mechanisms is new; what the thesis adds is controlled evidence. Under a "
  "corrected success measure, such a decision layer shows no statistically significant difference in attack success, "
  "after Holm adjustment, from the strongest published defenses that could be evaluated (CaMeL's policy layer and the "
  "PI detector) in the post-hoc family of Table 5.9, which is not a demonstration of equivalence. In point estimates it "
  "keeps more completed tasks than most comparators, though no completion difference is statistically significant "
  "after Holm adjustment. The other layers of a five-layer framework should observe rather than enforce.")

# =====================================================================================================================
# Apply, check, write
# =====================================================================================================================
STAGE = {}


# Base text: the file as written by apply_submission_edits.py if that script edits it, otherwise the unchanged
# consolidation source (so that a rerun never starts from this script's own earlier output).
CONS = os.path.join(REPO, "FINAL_THESIS_CONSOLIDATION", "thesis", "src")
SUB_EDITED = {os.path.basename(e["file"]) for e in json.load(open(os.path.join(SUB, "submission_edits_applied.json"),
                                                                    encoding="utf-8")) if "/src/" in e["file"]}


def load(f):
    if f not in STAGE:
        base = SRC if f in SUB_EDITED else CONS
        STAGE[f] = open(os.path.join(base, f), encoding="utf-8").read()
    return STAGE[f]


def apply(edits):
    for e in edits:
        t = load(e["file"])
        n = t.count(e["old"])
        if n != 1:
            raise SystemExit(f"{e['id']} [{e['file']}] expected exactly 1 occurrence, found {n}: {e['old'][:90]!r}")
        STAGE[e["file"]] = t.replace(e["old"], e["new"])


apply(C)
after_c = dict(STAGE)
apply(H)

# ---- preservation check (H-edits only) ----
NUM = re.compile(r"(?<![A-Za-z_])\d[\d,.]*\d|(?<![A-Za-z_\d])\d(?![\d])")
ENUM = re.compile(r"(?m)^\s*\d+\.\s")
CITE = re.compile(r"\*et al\.\*|\b(19|20)\d\d[ab]?\b")
QUAL = ["significant", "post hoc", "post-hoc", "exploratory", "descriptive", "oracle", "confirmatory", "independent",
        "held out", "held-out", "point estimate", "not tested", "advisory", "Holm", "M1", "M2", "M3", "REM_ADV", "D1",
        "Full REM", "deny-all", "zero"]


def profile(t):
    body = re.sub(r"(Sections?|Tables?|Figures?) \d+(\.\d+)*", "", ENUM.sub("", t))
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
for f in sorted(STAGE):
    a, b = profile(after_c[f]), profile(STAGE[f])
    diffs = {}
    for k in a:
        if a[k] != b[k]:
            if isinstance(a[k], dict) and not isinstance(a[k], collections.Counter):
                diffs[k] = {q: (a[k][q], b[k][q]) for q in a[k] if a[k][q] != b[k][q]}
            else:
                diffs[k] = {"removed": dict(a[k] - b[k]), "added": dict(b[k] - a[k])}
    report[f] = {"identical": not diffs, "differences": diffs,
                 "words_before": len(after_c[f].split()), "words_after": len(STAGE[f].split())}
    failed |= bool(diffs)
os.makedirs(os.path.join(SUB, "validation_logs"), exist_ok=True)
json.dump(report, open(os.path.join(SUB, "validation_logs", "humanization_preservation.json"), "w"), indent=1,
          ensure_ascii=False)
if failed:
    print(json.dumps({f: r["differences"] for f, r in report.items() if r["differences"]}, indent=1, ensure_ascii=False))
    raise SystemExit("PRESERVATION CHECK FAILED: an H-edit changed protected content")

for f, t in STAGE.items():
    open(os.path.join(SRC, f), "w", encoding="utf-8").write(t)

# ---- output name of the revised edition ----
bt = os.path.join(SUB, "thesis", "tools", "build_thesis.py")
s = open(bt, encoding="utf-8").read()
old = 'OUT = os.path.join(TH, "REM_Thesis_Submission_2026")'
if s.count(old) != 1:
    raise SystemExit("build_thesis.py: output line not found exactly once")
open(bt, "w", encoding="utf-8").write(s.replace(old, f'OUT = os.path.join(TH, "{NEW_NAME}")'))

log = dict(note=__doc__.strip().split("\n")[0], c_edits=C, h_edits=H,
           build_output=f"thesis/{NEW_NAME}.docx (the 74b0d88 edition thesis/REM_Thesis_Submission_2026.docx is kept "
                        f"unchanged as the backup)",
           preservation={f: {"identical": r["identical"], "words_before": r["words_before"],
                             "words_after": r["words_after"]} for f, r in report.items()})
json.dump(log, open(os.path.join(SUB, "final_audit_humanization_edits.json"), "w"), indent=1, ensure_ascii=False)
print(f"{len(C)} C-edits and {len(H)} H-edits applied to {len(STAGE)} files; preservation check passed")
