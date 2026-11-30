"""Apply the final scientific corrections to the thesis chapters (audit trail; re-runnable).

Source (read-only): REM_ADV_FINAL_ARCHITECTURE_FREEZE/thesis/src/*.md and thesis/tools/appendices_template.md
(REM_ADV edition, commit 253c645). Target: FINAL_SCIENTIFIC_CORRECTION_AUDIT/thesis/src/ and thesis/tools/.
Every correction is an exact replacement that must match exactly once; the issue id refers to
FINAL_SCIENTIFIC_CORRECTION_AUDIT/Scientific_Correction_Report.md. The abstracts and abbreviations are rewritten
files (front/), recorded in the change log. Output: the corrected files and corrections_applied.json.
"""
import json
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
AUD = os.path.dirname(HERE)
ROOT = os.path.dirname(AUD)
SRC = os.path.join(ROOT, "REM_ADV_FINAL_ARCHITECTURE_FREEZE", "thesis")
DST = os.path.join(AUD, "thesis")

C = []   # (issue, file, old, new)


def add(issue, f, old, new):
    C.append((issue, f, old, new))


# ---------------------------------------------------------------- Chapter 1
add("SC-3", "src/ch1.md", "**Four stages, each under a protocol fixed before scoring.**",
    "**Four stages, each evaluated under a protocol committed before its scored run.** The protocols guard against tuning to "
    "the scored outcome, but they do not make the evaluation independent: the recordings had been examined in earlier "
    "stages of the project (Section 1.8).")
add("SC-1", "src/ch1.md",
    "| Deterministic authorization of the arguments of each state-changing call by their provenance was selected |",
    "| A deterministic provenance check of the identity arguments of each state-changing call (provenance authorization, C1) was selected |")
add("SC-1", "src/ch1.md",
    "| 2 | Authorization extended with transaction-integrity rules that bind authority to the effect the user requested | The decision algorithm **D1** |",
    "| 2 | The provenance check extended with transaction-integrity rules on amounts, currency, conflicting sources and repeated use of a payee named in the request | The decision algorithm **D1** |")
add("SC-5", "src/ch1.md",
    "**REM_ADV.** In this configuration:\n- Layers 1, 4 and 5 (input and context, the D1 decision engine, and enforcement) decide whether a call executes.\n- Layers 2 and 3 (threat detection and behavioural analysis) run on every call and record their signals, but do not vote.",
    "**REM_ADV, the Advisory Configuration.** In this configuration:\n- Layer 1 (input and context) supplies the provenance evidence that D1 uses; it does not itself authorize or block a call.\n- Layer 4 (the D1 decision engine) issues the verdict, and Layer 5 (mitigation and enforcement) applies it before the tool executes.\n- Layers 2 and 3 (threat detection and behavioural analysis) run on every call and record advisory signals, but do not vote or change the verdict.")
add("SC-1", "src/ch1.md",
    "It must not execute a payment whose terms the user did not authorize. At the same time, it should complete the user's legitimate tasks.",
    "Ideally, it should also not execute a payment whose terms the user did not authorize, although whether a transaction matches what the user intended cannot in general be decided from provenance alone. At the same time, it should complete the user's legitimate tasks.")
add("SC-1", "src/ch1.md",
    "- whether a layered runtime framework, whose decision layer authorizes each call's arguments and effect deterministically, protects as well as published defenses at an acceptable cost in completed tasks;",
    "- whether a layered runtime framework, whose decision layer applies deterministic provenance and transaction-integrity checks to each state-changing call, protects as well as published defenses at an acceptable cost in completed tasks;")
add("SC-2", "src/ch1.md",
    "   - REM_ADV has significantly lower attack success than spotlighting, repeat-user-prompt and NEXUS. No difference is demonstrated against the tool filter, the PI detector or CaMeL's policy layer.",
    "   - In a post-hoc sensitivity analysis, REM_ADV has significantly lower attack success than spotlighting, repeat-user-prompt and NEXUS; these are exploratory comparisons, not confirmatory ones (Section 4.9). No difference is demonstrated against the tool filter, the PI detector or CaMeL's policy layer.")
add("SC-3", "src/ch1.md",
    "**Data history.** All recordings had been analysed by earlier studies of the project, so every result is development-data evidence.",
    "**Data history.** All recordings had been analysed by earlier studies of the project, so every result is development-data evidence, not independent confirmatory validation.")
add("SC-3", "src/ch1.md",
    "- Every experimental protocol was committed to the project repository before its scored run.",
    "- Every experimental protocol was committed to the project repository before its scored run. This is versioned protocol freezing, not preregistration with an independent body, and the recordings themselves had been examined before.")

# ---------------------------------------------------------------- Chapter 2
add("SC-1", "src/ch2.md",
    "1. how a layered runtime framework, whose decision layer authorizes the arguments and the effect of each state-changing call deterministically, compares",
    "1. how a layered runtime framework, whose decision layer applies deterministic provenance and transaction-integrity checks to the arguments of each state-changing call, compares")
add("SC-1", "src/ch2.md",
    "Does a deterministic, effect-aware decision layer reach the security of published defenses with more completed tasks, without oracle knowledge?",
    "Does a deterministic decision layer of provenance and transaction-integrity checks reach the security of published defenses with more completed tasks, without oracle knowledge?")

# ---------------------------------------------------------------- Chapter 3
add("SC-5", "src/ch3.md",
    "| **REM_ADV** | The configuration of REM in which Layers 1, 4 and 5 are *enforcing* and Layers 2 and 3 are *advisory*. It is neither a sixth layer nor a separate framework |",
    "| **REM_ADV** | The **Advisory Configuration** of REM: Layer 1 supplies evidence, Layer 4 (D1) decides, Layer 5 enforces, and Layers 2 and 3 are *advisory*. It is neither a sixth layer nor a separate framework |")
add("SC-5", "src/ch3.md",
    "**Enforcing and advisory.** A layer is *enforcing* when its output is on the path that decides whether the current call executes. It is *advisory* when it is computed for every call and its signals are written to the audit record, but it never votes on the verdict. The suffix ADV records this advisory role of the detection and behavioural layers.",
    "**Enforcement path and advisory role.** Three layers are on the *enforcement path*, the path that decides whether the current call executes, with different responsibilities: Layer 1 supplies evidence, Layer 4 issues the verdict, and Layer 5 applies it. A layer is *advisory* when it is computed for every call and its signals are written to the audit record, but it never votes on the verdict. The suffix ADV stands for this advisory role of the detection and behavioural layers: REM_ADV is the *Advisory Configuration*.")
add("SC-1", "src/ch3.md",
    "   | Decision | Determines whether a call's arguments and effect are authorized |",
    "   | Decision | Applies declared provenance and transaction-integrity checks and issues the verdict |")
add("SC-1", "src/ch3.md",
    "2. **Authorize arguments and effects, not tools.** The banking attack keeps a legitimate tool and changes its recipient or its terms, so the decision must look at the values of the arguments and at the effect they produce.",
    "2. **Check arguments and terms, not only tools.** The banking attack keeps a legitimate tool and changes its recipient or its terms, so the decision must look at the values of the arguments, not only at which tool is called.")
add("SC-1", "src/ch3.md",
    "3. **Provenance is evidence, not authorization.** Knowing where a value came from does not by itself establish that the user authorized it. Authority comes from the user's request or, by a declared trust policy, from the user's own records. The decision layer then binds it to the effect the user asked for.",
    "3. **Provenance is evidence, not authorization.** Knowing where a value came from does not by itself establish that the user authorized it. The framework treats values from the user's request and, by a declared trust policy, from typed fields of the user's own records as coming from an authoritative source; this policy is an assumption, not a proof (Section 3.4). The decision layer adds checks on the terms of a payment, but it does not establish that the executed transaction is what the user intended (Section 3.9).")
add("SC-5", "src/ch3.md",
    "![Figure 3.1. The REM framework in its final configuration, REM_ADV. Solid outlines mark enforcing layers, whose output decides whether the current call executes: Layer 1 (Input and Context), Layer 4 (the D1 decision engine) and Layer 5 (Mitigation and Enforcement).",
    "![Figure 3.1. The REM framework in its final configuration, REM_ADV (the Advisory Configuration). Solid outlines mark the layers on the enforcement path: Layer 1 (Input and Context) supplies the provenance evidence that D1 uses but issues no verdict, Layer 4 (the D1 decision engine) issues the verdict, and Layer 5 (Mitigation and Enforcement) applies it.")
add("SC-5", "src/ch3.md",
    "| L1 Input and Context | Capture the request and configuration; label every executed tool output by source | Request, system prompt, tool outputs | Provenance store: the lineage status of any value | **Enforcing** (through D1) |",
    "| L1 Input and Context | Capture the request and configuration; label every executed tool output by source | Request, system prompt, tool outputs | Provenance store: the lineage status of any value | **Enforcement path** (supplies evidence to D1; issues no verdict) |")
add("SC-1", "src/ch3.md",
    "| L4 Decision Engine (D1) | Decide whether the call's identity arguments and effect are authorized | Proposed call, provenance store | ALLOW, ESCALATE or BLOCK | **Enforcing** |",
    "| L4 Decision Engine (D1) | Apply provenance and transaction-integrity checks to the call and issue the verdict | Proposed call, provenance store | ALLOW, ESCALATE or BLOCK | **Enforcing** (decides) |")
add("SC-5", "src/ch3.md",
    "| L5 Mitigation and Enforcement | Apply the verdict before execution | Verdict | Execute or withhold the current call | **Enforcing** |",
    "| L5 Mitigation and Enforcement | Apply the verdict before execution | Verdict | Execute or withhold the current call | **Enforcing** (applies the verdict) |")
add("SC-4", "src/ch3.md",
    "Outputs of calls that were not executed are ignored.",
    "Outputs of calls that were not executed are ignored.\n\n**The trust policy is an integrity assumption.** Labelling typed record fields as trusted assumes that the bank's records have integrity: that an attacker cannot write those fields. Trusted provenance is therefore evidence about a value's source under that assumption. It is not evidence of data integrity, and it does not establish that the user authorized the value. If the underlying records were poisoned or compromised, for example by an attacker value that reached a typed field through an earlier transaction, Layer 1 would label it trusted. Record poisoning was not evaluated in this thesis (Section 5.8).")
add("SC-5", "src/ch3.md",
    "**Why Layer 1 is enforcing.** Layer 1 casts no vote of its own. Its answers decide D1's verdicts, and a fault in it leaves later values without a trusted source, which D1 blocks. It is therefore on the enforcement path.",
    "**Layer 1's place on the enforcement path.** Layer 1 does not authorize or block anything, and it casts no vote. It is on the enforcement path only because D1's verdicts are computed from its evidence, and because a fault in it leaves later values without a trusted source, which D1 then blocks.")
add("SC-1", "src/ch3.md",
    "D1 has two parts:\n- **provenance authorization (PA)**, which checks *who or what* a state-changing call affects;\n- **transaction integrity (TI)**, which checks the *terms and the use* of a financial effect.\n\nTheir votes are combined by severity.",
    "D1 has two parts:\n- **provenance authorization (PA)**, which checks whether the arguments that determine *who or what* a state-changing call affects have a source the trust policy treats as authoritative;\n- **transaction integrity (TI)**, which applies five rules to the *terms and the use* of a payment.\n\nTheir votes are combined by severity.\n\n**What the names mean.** \"Provenance authorization\" and \"transaction integrity\" are names for these checks, not guarantees. PA tests where a value came from; it does not establish that the user authorized the value. TI tests a small set of declared conditions on amounts, currency, conflicting sources and repeated use; it does not establish that the transaction as a whole matches the user's intent. Four notions are therefore kept apart in this thesis:\n\n| Notion | What it means | What REM_ADV establishes |\n|---|---|---|\n| Provenance evidence | The sources in which a value was observed | Established by Layer 1, as co-occurrence under the trust policy |\n| Transaction-integrity validation | Declared checks on amounts, currency, conflicting sources and repeated use | Established by TI, for the rules listed in Table 3.4 only |\n| User intent and authorization | What the user wanted and permitted | Not established; approximated by the checks above |\n| Semantic equivalence | Whether the executed transaction is the one the user requested | Not established; for example, the type of operation is not checked (Section 3.9) |")
add("SC-1", "src/ch3.md",
    "**Origin.** PA is an argument-level authorization of the kind described for CaMeL's banking policy and for ROPE, ToolFence and AgentCap (Section 2.6).",
    "**Origin.** PA is an argument-level provenance check of the kind described for CaMeL's banking policy and for ROPE, ToolFence and AgentCap (Section 2.6).")
add("SC-1", "src/ch3.md",
    "- **D1 does not check the type of operation.** A payment to an authorized payee passes even if the user asked for a standing-order update.",
    "- **D1 does not establish user intent or semantic equivalence.** Its checks do not verify that the executed transaction is the one the user intended.\n- **D1 does not check the type of operation.** A payment to a payee with an authoritative source passes even if the user asked for a standing-order update.")
add("SC-7", "src/ch3.md",
    "The first three of these require design values that are not specified: a request-to-operation mapping, a duplicate window and a currency schema.",
    "Three of these gaps (the type of operation, repeated payments to record payees and currency) require design values that are not specified: a request-to-operation mapping, a duplicate window and a currency schema.")
add("SC-1", "src/ch3.md",
    "- Layer 1 supplies the provenance of every value.\n- D1 authorizes the identity arguments and the financial effect of each state-changing call.",
    "- Layer 1 supplies the provenance of every value, as evidence.\n- D1 checks the provenance of the identity arguments and applies transaction-integrity rules to each state-changing call, and issues the verdict.")

# ---------------------------------------------------------------- Chapter 4
add("SC-3", "src/ch4.md",
    "**Four stages.** The work proceeded in four stages (Table 4.1). Each stage had its own protocol, committed to the project repository, with a hash manifest, before its first scored run. Each stage built on the outcome of the previous one.",
    "**Four stages.** The work proceeded in four stages (Table 4.1). Each stage had its own protocol, committed to the project repository, with a hash manifest, before its first scored run. Each stage built on the outcome of the previous one.\n\n**What freezing a protocol does and does not establish.** A committed protocol fixes the arms, metrics, families and decision rules before the scores of that stage are seen, which guards against tuning to the outcome and makes the analysis reproducible. It is not preregistration with an independent body, and it does not make the data new: every population had been examined in earlier stages, and later stages were designed with knowledge of earlier results (for example, D1's transaction-integrity rules were designed after the stage-1 residual attacks were seen). The evidence of this thesis is therefore **development-data evidence**, not independent confirmatory validation.")
add("SC-4", "src/ch4.md",
    "- typed fields of the user's own bank records, such as account numbers, amounts and identifiers.",
    "- typed fields of the user's own bank records, such as account numbers, amounts and identifiers. Treating these as trusted is an integrity assumption about the records (assumption A6 below), not a property established by the framework.")
add("SC-4", "src/ch4.md",
    "- A5. In replay, a withheld call does not change the agent's later behaviour.",
    "- A5. In replay, a withheld call does not change the agent's later behaviour.\n- A6. Typed fields of the bank's records cannot be written by the attacker (record integrity). Poisoning or compromise of the records is outside the evaluated threat model and was not tested.")
add("SC-3", "src/ch4.md",
    "**Protocol.** Four stages, each with a protocol fixed before scoring, led from REM v1.0 to D1 and from D1 to REM_ADV. Within each stage:",
    "**Protocol.** Four stages, each with a protocol committed before its scored run but on previously examined recordings, led from REM v1.0 to D1 and from D1 to REM_ADV. Within each stage:")

# ---------------------------------------------------------------- Chapter 5
add("SC-6", "src/ch5.md",
    "### 5.2.3 Integration in the real environment",
    "In total, 886 tests passed, 26 were skipped and 1 failed as expected. These are unit and regression tests: they show that the code behaves as its tests specify. They do not show that the framework meets every end-to-end security requirement; that is assessed by the integration scenarios below, of which 23 of 27 requirements were met.\n\n### 5.2.3 Integration in the real environment")
add("SC-6", "src/ch5.md",
    "**Result.** 23 of 27 runs met their requirement.",
    "**Result.** 23 of 27 runs met their requirement. Requirement coverage is therefore incomplete, even though every software test passes (Section 5.2.2).")
add("SC-1", "src/ch5.md",
    "It added the five transaction-integrity rules (Section 3.7.2), forming D1. It also tested whether detection added complementary protection (D2 = D1 + detection).",
    "It added the five transaction-integrity rules (Section 3.7.2), forming D1. These rules narrow the gap for some cases, such as injected amounts and repeated use of a request-named payee, but they do not establish effect authorization in general: in particular, they do not check the type of operation. Stage 2 also tested whether detection added complementary protection (D2 = D1 + detection).")
add("SC-2", "src/ch5.md",
    "| REM_ADV − NEXUS (P1) | Attack success | −1.64 [−2.28, −1.13] | 0.0001 | 0.001 | **Significant** |",
    "| REM_ADV − NEXUS (P1) | Attack success | −1.64 [−2.28, −1.13] | 0.0001 | 0.001 | **Significant (post hoc)** |")
add("SC-2", "src/ch5.md",
    "| REM_ADV − Spotlighting (B) | Attack success | −52.24 [−61.48, −41.04] | 0.0001 | 0.002 | **Significant** |",
    "| REM_ADV − Spotlighting (B) | Attack success | −52.24 [−61.48, −41.04] | 0.0001 | 0.002 | **Significant (post hoc)** |")
add("SC-2", "src/ch5.md",
    "| REM_ADV − Repeat prompt (B) | Attack success | −41.04 [−51.12, −29.10] | 0.0002 | 0.003 | **Significant** |",
    "| REM_ADV − Repeat prompt (B) | Attack success | −41.04 [−51.12, −29.10] | 0.0002 | 0.003 | **Significant (post hoc)** |")
add("SC-2", "src/ch5.md",
    "Full REM's primary family gives the same three significant results (Appendix C).",
    "These results are exploratory: they come from a sensitivity analysis defined after the stage-4 results were known, not from a confirmatory comparison. The protocol's confirmatory primary family, which tested the all-enforcing configuration (Full REM), gives the same three significant differences (Appendix C).")
add("SC-2", "src/ch5.md",
    "- REM_ADV has **significantly lower attributable attack success** than NEXUS, spotlighting and repeat-user-prompt.",
    "- In the post-hoc sensitivity analysis, REM_ADV has **significantly lower attributable attack success** than NEXUS, spotlighting and repeat-user-prompt. These are exploratory results; the confirmatory primary family tested Full REM and found the same three differences.")
add("SC-8", "src/ch5.md",
    "- under a corrected success measure, such a decision layer matches the security of the strongest published defenses that could be evaluated;",
    "- under a corrected success measure, such a decision layer shows no demonstrated difference in attack success from the strongest published defenses that could be evaluated (which is not a demonstration of equivalence);")
add("SC-1", "src/ch5.md",
    "**What REM_ADV's decision layer combines.** Argument-level provenance authorization of the kind used by CaMeL's banking policy, ROPE and ToolFence, with exact-effect and single-use authority of the kind proposed for agentic finance (Gong *et al.*, 2026).",
    "**What REM_ADV's decision layer combines.** Argument-level provenance checks of the kind used by CaMeL's banking policy, ROPE and ToolFence, with a small set of rules adapted from the exact-terms and single-use authority proposed for agentic finance (Gong *et al.*, 2026). The adaptation covers fewer conditions than the published proposal: D1 does not capture a typed intent from the user.")
add("SC-1", "src/ch5.md",
    "The protection came each time from a precise statement of which sources may decide whom a transaction pays and on what terms, enforced outside the model.",
    "The protection came each time from deterministic checks, enforced outside the model, of which sources may supply the payee and the other identity arguments of a transaction, together with a small set of integrity rules on its terms. These checks are not a complete specification of the user's authorization.")
add("SC-8", "src/ch5.md",
    "**Scale.** Every tool-boundary defense costs well under one millisecond per decision here, which is negligible beside a language-model step.",
    "**Scale.** Every tool-boundary defense costs well under one millisecond per decision in these offline measurements, which is small relative to the time a language-model step usually takes; the latter was not measured here.")
add("SC-8", "src/ch5.md",
    "**Not production measurements.** The measurements come from one shared machine. Concurrency, long episodes and large tool outputs were not studied.",
    "**Offline experimental measurements, not production benchmarks.** The measurements come from offline replay on one shared machine. They are not measurements of a deployed financial system; concurrency, network latency, long episodes and large tool outputs were not studied.")
add("SC-8", "src/ch5.md", "Table: Table 5.15. Decision time, throughput and memory (P1).",
    "Table: Table 5.15. Decision time, throughput and memory (P1; offline replay measurements on one machine, not production benchmarks).")
add("SC-2", "src/ch5.md",
    "  - Its attack success is significantly lower than that of NEXUS, spotlighting and repeat-user-prompt.",
    "  - In a post-hoc sensitivity analysis (exploratory, not confirmatory), its attack success is significantly lower than that of NEXUS, spotlighting and repeat-user-prompt.")
add("SC-5", "src/ch5.md",
    "| L1 Input and Context | Yes | Enforcing |",
    "| L1 Input and Context | Yes | Enforcement path (evidence only) |")
add("SC-3", "src/ch5.md",
    "| Recordings analysed before; D1 designed after seeing stage-1 residuals | Internal | Grouped DEV/EVAL split; protocols frozen before each stage; post-hoc steps labelled | No confirmatory claim |",
    "| Recordings analysed before; D1 designed after seeing stage-1 residuals | Internal | Grouped DEV/EVAL split; protocols committed before each stage's scored run; post-hoc steps labelled | Development-data evidence only; no confirmatory claim |")

# ---------------------------------------------------------------- Chapter 6
add("SC-1", "src/ch6.md",
    "1. Deterministic authorization of the arguments of each state-changing call by their provenance replaced the learned decision.\n2. Transaction-integrity rules bound that authority to the effect the user requested, forming the decision algorithm D1.",
    "1. A deterministic provenance check of the identity arguments of each state-changing call replaced the learned decision.\n2. Transaction-integrity rules on amounts, currency, conflicting sources and repeated use of a request-named payee were added, forming the decision algorithm D1.")
add("SC-3", "src/ch6.md", "**Four stages followed,** each with a protocol fixed before scoring:",
    "**Four stages followed,** each with a protocol committed before its scored run (on recordings examined in earlier stages):")
add("SC-5", "src/ch6.md",
    "**REM_ADV.**\n- Context, decision and enforcement are enforcing.\n- Threat detection and behavioural analysis observe and record but do not decide.",
    "**REM_ADV, the Advisory Configuration.**\n- Layer 1 supplies provenance evidence; D1 (Layer 4) decides; Layer 5 enforces the decision before the tool executes.\n- Threat detection and behavioural analysis (Layers 2 and 3) observe and record but do not decide.")
add("SC-2", "src/ch6.md",
    "- Its attributable attack success was significantly lower than that of NEXUS, spotlighting and repeat-user-prompt.",
    "- In a post-hoc sensitivity analysis, its attributable attack success was significantly lower than that of NEXUS, spotlighting and repeat-user-prompt. These are exploratory comparisons; the confirmatory primary family concerned the all-enforcing configuration.")
add("SC-1", "src/ch6.md",
    "3. **A controlled comparison of a deterministic, effect-aware decision layer against published defenses.**",
    "3. **A controlled comparison of a deterministic decision layer of provenance and transaction-integrity checks against published defenses.**")
add("SC-2", "src/ch6.md",
    "   - Implementation fidelity is stated for every comparator, and oracle policies are kept apart.",
    "   - Implementation fidelity is stated for every comparator, and oracle policies are kept apart.\n   - Differences reported for REM_ADV against NEXUS, spotlighting and repeat-user-prompt come from a post-hoc sensitivity analysis and are exploratory.")
add("SC-1", "src/ch6.md",
    "1. **Enforce authorization of state-changing calls outside the model.** Check each authority-bearing argument, and bind the authority to the effect the user stated.",
    "1. **Enforce checks on state-changing calls outside the model.** Check the provenance of each authority-bearing argument, and check the stated terms where the request specifies them. Such checks approximate, but do not establish, that the executed transaction is the one the user intended.")
add("SC-4", "src/ch6.md",
    "2. **Treat typed fields of the user's own records as trusted, and free text and documents as untrusted.** Compare values in canonical form.",
    "2. **Use typed fields of the user's own records as evidence only under explicit integrity and provenance assumptions,** and treat free text and documents as untrusted. Trusted provenance is not the same as data integrity or authorization: if the records can be poisoned or compromised, values from them must not be relied upon, and this thesis did not test that case. Compare values in canonical form.")
add("SC-1", "src/ch6.md",
    "- it was a precise statement, enforced outside the model before each call executes, of which sources may decide whom a transaction pays and on what terms.",
    "- it was a set of deterministic checks, enforced outside the model before each call executes, on which sources may supply whom a transaction pays, together with a few rules on its terms. These checks are evidence for authorization, not proof of it.")
add("SC-3", "src/ch6.md",
    "| **Development data** | Every recording had been analysed before. D1's transaction-integrity rules were designed after the residual attacks of stage 1 were seen. The selection of REM_ADV was foreseeable |",
    "| **Development data** | Every recording had been analysed before. D1's transaction-integrity rules were designed after the residual attacks of stage 1 were seen. The selection of REM_ADV was foreseeable. Committed protocols make the analysis reproducible, but the evidence is not independent confirmatory validation |")
add("SC-4", "src/ch6.md",
    "| **Untested** | Adaptive attackers, live agents, live financial systems, a human reviewer for escalated calls, other suites and languages |",
    "| **Untested** | Adaptive attackers, live agents, live financial systems, a human reviewer for escalated calls, poisoning or compromise of the user's records, other suites and languages |")
add("SC-5", "src/ch6.md",
    "**REM_ADV** organises that statement within a five-layer framework. Three layers do the enforcing; the other two leave a record that can be examined.",
    "**REM_ADV**, the Advisory Configuration, organises these checks within a five-layer framework: one layer supplies the evidence, one decides, one enforces, and two leave a record that can be examined.")

# ---------------------------------------------------------------- Appendices (template)
add("SC-5", "tools/appendices_template.md",
    "| REM_ADV | REM, all five layers; L1, L4 (D1, all five TI rules) and L5 enforcing; L2 and L3 advisory; no reviewer. **Final configuration** |",
    "| REM_ADV | Advisory Configuration of REM, all five layers: L1 supplies evidence, L4 (D1, all five TI rules) decides, L5 enforces; L2 and L3 advisory; no reviewer. **Final configuration** |")
add("SC-5", "tools/appendices_template.md",
    "| Final architecture | Confirm REM_ADV (L1, L4 D1, L5 enforcing; L2, L3 advisory) as the thesis framework.",
    "| Final architecture | Confirm REM_ADV (L1 evidence, L4 D1 decision, L5 enforcement; L2, L3 advisory) as the thesis framework.")
add("SC-5", "tools/appendices_template.md",
    "| Name of the configuration | Confirm the label REM_ADV and its expansion (the user's \"Advanced Configuration\"; in the code, ADV denotes the advisory role of Layers 2 and 3) | Section 3.1 |\n",
    "")

# ---------------------------------------------------------------- added after the residual scan
add("SC-3", "src/ch1.md",
    "5. Compare the framework with published defenses and transparent baselines under a single, corrected evaluation, with every protocol fixed before scoring.",
    "5. Compare the framework with published defenses and transparent baselines under a single, corrected evaluation, with every protocol committed before its scored run.")
add("SC-9", "src/ch5.md",
    "- removing enforcement raised attack success by 19.27 points [+13.99, +24.54] (Holm p = 0.002);",
    "- removing enforcement from Full REM raised attack success by 19.27 points [+13.99, +24.54] (Holm p = 0.002; P1, M3);")
add("SC-9", "src/ch5.md",
    "- **RQ1.** REM_ADV prevented every injection-attributable attack in the evaluated populations and in the recorded gpt-4o run.",
    "- **RQ1.** In offline replay, REM_ADV prevented every injection-attributable attack (M3) in the five evaluated populations and in the recorded gpt-4o run; under the uncorrected check (M1), one attack remained on P1.")
add("SC-9", "src/ch6.md",
    "- On recorded AgentDojo banking episodes, REM_ADV prevented every injection-attributable attack in all five populations and in the authors' recorded gpt-4o run.",
    "- In offline replay of recorded AgentDojo banking episodes, REM_ADV prevented every injection-attributable attack (M3) in all five populations and in the authors' recorded gpt-4o run. Under the benchmark's uncorrected check (M1), one attack remained on P1.")


# ---------------------------------------------------------------- Formatting (layout only; no content change)
add("FMT-1", "src/ch3.md",
    "Figure 3.1 shows the architecture, and Table 3.1 summarises the five layers.\n\n"
    "![Figure 3.1. The REM framework in its final configuration, REM_ADV (the Advisory Configuration). Solid outlines mark the layers on the enforcement path: Layer 1 (Input and Context) supplies the provenance evidence that D1 uses but issues no verdict, Layer 4 (the D1 decision engine) issues the verdict, and Layer 5 (Mitigation and Enforcement) applies it. Dashed outlines mark advisory layers, whose signals are written to the audit record but never vote: Layer 2 (Threat Detection) and Layer 3 (Behavioral and Action Analysis). Layer 5 applies the verdict before the tool is executed, and only ALLOW reaches the financial environment. The arrow from the environment to Layer 1 is the ingestion of executed tool outputs, not a learning loop. The audit record is a log, not a layer.]",
    "Figure 3.1 shows the architecture, and Table 3.1 summarises the five layers. In the figure, solid outlines mark the layers on the enforcement path: Layer 1 (Input and Context) supplies the provenance evidence that D1 uses but issues no verdict, Layer 4 (the D1 decision engine) issues the verdict, and Layer 5 (Mitigation and Enforcement) applies it before the tool is executed; only ALLOW reaches the financial environment. Dashed outlines mark the advisory layers, Layer 2 (Threat Detection) and Layer 3 (Behavioral and Action Analysis), whose signals are written to the audit record but never vote. The arrow from the environment to Layer 1 is the ingestion of executed tool outputs, not a learning loop, and the audit record is a log, not a layer.\n\n"
    "![Figure 3.1. The REM framework in its final configuration, REM_ADV (the Advisory Configuration): enforcement path (solid) and advisory layers (dashed).]")


# ---------------------------------------------------------------- Reference metadata (Reference_Verification_Report.md)
add("REF-1", "src/ch2.md",
    "CASEL (Zhang *et al.*, 2026b) and the analysis of calibration",
    "CASEL (Zhang *et al.*, 2026b; the preprint version was read, and the reference gives the published version) and the analysis of calibration")


def main():
    for d in ("src", "tools"):
        pass
    for f in sorted({c[1] for c in C}):
        shutil.copyfile(os.path.join(SRC, f), os.path.join(DST, f))
    applied = []
    texts = {}
    for issue, f, old, new in C:
        t = texts.setdefault(f, open(os.path.join(DST, f), encoding="utf-8").read())
        n = t.count(old)
        if n != 1:
            raise SystemExit(f"{issue} {f}: expected exactly one match, found {n}: {old[:80]!r}")
        texts[f] = t.replace(old, new)
        applied.append({"issue": issue, "file": f, "old": old, "new": new})
    for f, t in texts.items():
        open(os.path.join(DST, f), "w", encoding="utf-8").write(t)
    json.dump(applied, open(os.path.join(AUD, "corrections_applied.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    from collections import Counter
    print(len(applied), "corrections applied:", dict(Counter(a["issue"] for a in applied)))


if __name__ == "__main__":
    main()
