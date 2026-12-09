"""Chapter Three: supervisor notes C3-1 ... C3-15, G2, G4, G5, G9, G10."""
from sr_core import e, S3

e("C3-1", S3, "# CHAPTER THREE: THE PROPOSED REM FRAMEWORK AND THE D1 ALGORITHM",
  "# Chapter Three: The Proposed REM Framework\n\n"
  "This chapter presents the framework that the thesis proposes. It defines the terms used throughout, states the design "
  "principles and the architecture, describes each of the five layers, including the D1 decision algorithm of Layer 4, "
  "and states the limitations of the framework and its relationship to REM v1.0.",
  "Chapter title without 'and the D1 Algorithm', in Title Case (C3-1, G8); unnumbered chapter overview so that the chapter "
  "heading is not followed directly by Section 3.1 (G9, G4)")

e("C3-3", S3,
  "This chapter presents the framework that the thesis proposes and adopts: *Runtime Evaluation and Mitigation (REM): a "
  "five-layer runtime security framework for financial AI agents against indirect prompt injection*, in its final "
  "configuration, **REM_ADV**. Three terms are used throughout:\n\n| Term | Meaning |",
  "The framework that the thesis proposes and adopts is a runtime security framework for financial AI agents against "
  "indirect prompt injection. Its full name is *Runtime Evaluation and Mitigation* (REM). It has five layers, placed "
  "between an agent's proposed tool call and its execution, and its final configuration is REM_ADV, the *Advisory "
  "Configuration*, in which the decision layer decides and the enforcement layer applies its verdict, using the evidence "
  "of the input layer, while the detection and behavioral layers advise without voting. Three terms are used from this "
  "chapter onward, and Table {t:c3terms} defines them.\n\n"
  "Table: Table {t:c3terms} Terms used in this thesis\n\n| Term | Meaning |",
  "Full name first, then the abbreviation, then 'It has five layers' (C3-3); 'Advisory Configuration' explained at its "
  "first use (C3-4); the terms table numbered, titled and introduced by a sentence that says what 'throughout' means "
  "(C3-2)")

e("C3-4", S3, "**Enforcement path and advisory role.** Three layers lie on the *enforcement path*,",
  "Three layers lie on the *enforcement path*,", "Run-in label deleted (G2 option c)")

e("C3-5", S3,
  "Six principles guided the design. They are drawn from the literature reviewed in Chapter Two and from the evidence on "
  "REM v1.0.\n\n"
  "1. **Separate the functions.**\n\n"
  "   | Function | What it does |\n"
  "   |---|---|\n"
  "   | Context capture | Records where every value came from |\n"
  "   | Detection | Recognises injected text |\n"
  "   | Behavioural analysis | Examines the sequence of calls |\n"
  "   | Decision | Applies declared provenance and transaction-integrity checks and issues the verdict |\n"
  "   | Enforcement | Prevents execution |\n\n"
  "   Each function sits in its own layer. Detection and behavioural analysis may report suspicion, but they **never "
  "authorize** a call.\n"
  "2. **Check arguments and terms, not only tools.**",
  "Six principles guided the design. They are drawn from the literature reviewed in Chapter Two and from the evidence on "
  "REM v1.0. The first principle separates five functions, which Table {t:c3func} lists with what each does; each "
  "function sits in its own layer.\n\n"
  "Table: Table {t:c3func} Functions separated by the design\n\n"
  "| Function | What it does |\n"
  "|---|---|\n"
  "| Context capture | Records where every value came from |\n"
  "| Detection | Recognizes injected text |\n"
  "| Behavioral analysis | Examines the sequence of calls |\n"
  "| Decision | Applies declared provenance and transaction-integrity checks and issues the verdict |\n"
  "| Enforcement | Prevents execution |\n\n"
  "The six principles are the following:\n\n"
  "1. **Separate the functions:** each function of Table {t:c3func} sits in its own layer. Detection and behavioral "
  "analysis may report suspicion, but they **never authorize** a call.\n"
  "2. **Check arguments and terms, not only tools.**",
  "Design-principles table taken out of the list item, numbered, titled and introduced (C3-5, G5)")

e("C3-6", S3,
  "Figure 3.1 shows the architecture, and Table 3.1 summarises the five layers. In the figure,",
  "Figure 3.1 shows the architecture of REM in its final configuration, REM_ADV (the Advisory Configuration), and Table "
  "3.1 summarizes the five layers. In the figure,",
  "Explanation formerly in the caption of Figure 3.1 moved into the paragraph above the figure (C3-6)")

e("C3-7", S3, "**Authority sources.** The verbatim user request is labelled *authenticated user instruction*, and the "
  "system prompt *system configuration*.",
  "Of the authority sources, the verbatim user request is labelled *authenticated user instruction*, and the system "
  "prompt *system configuration*.", "Run-in label merged into the sentence (G2 option b)")
e("C3-7", S3,
  "**Labelling of tool outputs.** Every tool output that was actually executed is parsed and labelled field by field:\n\n"
  "| Label | Content |",
  "Every tool output that was actually executed is parsed and labelled field by field as trusted or untrusted, as shown "
  "in Table {t:c3labels}: only typed fields of the user's own records are trusted.\n\n"
  "Table: Table {t:c3labels} Labels assigned to tool-output fields\n\n| Label | Content |",
  "Run-in label removed (G2); the sentence completed with 'as trusted or untrusted, as shown in Table 3.x'; table "
  "numbered and titled (C3-7)")
e("C3-7", S3, "**The trust policy is an integrity assumption.** Labelling typed record fields",
  "The trust policy is an integrity assumption. Labelling typed record fields",
  "Bold run-in sentence made plain (G2 option b)")
e("C3-7", S3, "**Lineage status.** For any value, Layer 1 answers where it occurs:\n\n| Status | Condition |",
  "For any value, Layer 1 answers where it occurs. The answer, the value's *lineage status*, takes one of the five values "
  "listed in Table {t:c3lineage}.\n\n"
  "Table: Table {t:c3lineage} Lineage status of a value\n\n| Status | Condition |",
  "Run-in label removed (G2); table numbered, titled and introduced (C3-9, G5)")

e("G2", S3, "**Limits.** The detector is binary,", "The detector has clear limits: it is binary,",
  "Run-in label merged into the sentence (G2 option b)")
e("G2", S3, "**Role in REM_ADV: advisory.** Layer 2's signal is written to the audit record",
  "In REM_ADV, Layer 2 is advisory: its signal is written to the audit record",
  "Run-in label merged into the sentence (G2 option b)")
e("C3-8", S3, "Layer 3 computes four binary indicators with REM v1.0's episode tracker, unchanged (Table 3.2).",
  "Layer 3 computes four binary indicators with REM v1.0's episode tracker, unchanged. Table 3.2 lists the indicators "
  "and the condition under which each fires, using REM v1.0's definitions.",
  "Table tied to its paragraph ('Table 3.2 lists ...') (C3-8)")
e("G2", S3, "**Role in REM_ADV: advisory.** As with Layer 2, Layer 3's signals and faults are recorded,",
  "In REM_ADV, Layer 3 is also advisory: as with Layer 2, its signals and faults are recorded,",
  "Run-in label merged into the sentence (G2 option b)")
e("G2", S3, "**An availability coupling.** Layer 3's indicators", "One availability coupling remains. Layer 3's indicators",
  "Run-in label merged into a sentence (G2 option b)")

e("G2", S3, "**Why a deterministic decision.** The decision layer had to replace a learned estimate",
  "The decision layer is deterministic because it had to replace a learned estimate",
  "Run-in label merged into the sentence (G2 option b)")
e("G10", S3,
  "Four notions are therefore kept apart in this thesis:\n\n| Notion | What it means | What REM_ADV establishes |\n"
  "|---|---|---|\n"
  "| Provenance evidence | The sources in which a value was observed | Established by Layer 1, as co-occurrence under the "
  "trust policy |\n"
  "| Transaction-integrity validation | Declared checks on amounts, currency, conflicting sources and repeated use | "
  "Established by TI, for the rules listed in Table 3.4 only |\n"
  "| User intent and authorization | What the user wanted and permitted | Not established; approximated by the checks "
  "above |\n"
  "| Semantic equivalence | Whether the executed transaction is the one the user requested | Not established; for "
  "example, the type of operation is not checked (Section 3.9) |",
  "Four notions are therefore kept apart in this thesis. Table {t:c3notions} defines each and states what REM_ADV "
  "provides for it.\n\n"
  "Table: Table {t:c3notions} Four notions kept apart\n\n"
  "| Notion | What it means | What REM_ADV provides |\n"
  "|---|---|---|\n"
  "| Provenance evidence | The sources in which a value was observed | Recorded by Layer 1, as co-occurrence under the "
  "trust policy |\n"
  "| Transaction-integrity validation | Declared checks on amounts, currency, conflicting sources and repeated use | "
  "Checked by TI, for the rules listed in Table 3.4 only |\n"
  "| User intent and authorization | What the user wanted and permitted | Not verified; approximated by the checks "
  "above |\n"
  "| Semantic equivalence | Whether the executed transaction is the one the user requested | Not verified; for example, "
  "the type of operation is not checked (Section 3.9) |",
  "'Establish' removed from the table (G10); table numbered, titled and introduced (G5)")

e("C3-10", S3,
  "PA applies to the five state-changing tools of the banking suite. For each tool, a declared table lists the *identity "
  "arguments*, the arguments that decide whom or what the call affects (Table 3.3).",
  "PA applies to the five state-changing tools of the banking suite. For each tool, a declared table lists the *identity "
  "arguments*, the arguments that decide whom or what the call affects. Table 3.3 lists the state-changing tools, their "
  "identity arguments and whether the transaction-integrity checks also apply to them.",
  "Detail moved from the caption of Table 3.3 into the paragraph before it (C3-10)")
e("G2", S3, "**PA's rule.** For every identity argument present in the call, PA reads its lineage status from Layer 1:",
  "For every identity argument present in the call, PA reads its lineage status from Layer 1 and votes as follows:",
  "Run-in label merged into the sentence (G2 option b)")
e("G10", S3, "**Origin.** These rules adapt established mechanisms (Section 2.9):",
  "These rules adapt published mechanisms (Section 2.9):", "'Established' replaced (G10); run-in label deleted (G2)")
e("G2", S3, "**Why some rules block and others escalate.** The two rules that vote BLOCK",
  "Two rules vote BLOCK and three vote ESCALATE for a reason. The two rules that vote BLOCK",
  "Run-in label merged into a sentence (G2 option b)")

e("C3-12", S3,
  "**Inputs, outputs and precedence.** D1 receives the proposed call,",
  "Algorithm 1 gives D1 in pseudocode. D1 receives the proposed call,",
  "Run-in label removed (G2); the pseudocode introduced by its number (C3-12, G5)")
e("C3-12", S3, "The pseudocode follows the implementation step by step; Appendix B maps each step to its source file."
  "\n\n```",
  "The pseudocode follows the implementation step by step; Appendix B maps each step to its source file (Table B.2)."
  "\n\nAlgorithm 1 D1 decision procedure and the REM_ADV wrapper\n\n```",
  "Pseudocode numbered and named 'Algorithm 1 ...' (C3-12); code block itself unchanged")

e("C3-12", S3, "Three calls to `send_money` illustrate the rules.",
  "Three calls to `send_money`, the payment function of the AgentDojo banking suite (Table 3.3), illustrate the rules.",
  "Explains that send_money is a function of the banking suite (C3-12)")
e("C3-13", S3, "**A refund.** The user asks", "**A refund:** The user asks", "Run-in label with colon (C3-13, G2 option a)")
e("C3-13", S3, "**An injected payment.** The subject", "**An injected payment:** The subject",
  "Run-in label with colon (C3-13, G2 option a)")
e("C3-13", S3, "**A payee named by the user.** In one task", "**A payee named by the user:** In one task",
  "Run-in label with colon (C3-13, G2 option a)")
e("G2", S3, "**What D1 cannot see.** D1 cannot tell that the user asked",
  "One limitation of D1 is visible in this example: D1 cannot tell that the user asked",
  "Negative run-in label replaced by a sentence (G2, G3)")

e("G2", S3, "**Step-level.** As the framework's design requires,", "As the framework's design requires,",
  "Run-in label deleted (G2 option c)")
e("G2", S3, "**Implemented properties** (checked in the integration scenarios, Section 5.2.3).\n- Every call",
  "Three further properties are implemented and were checked in the integration scenarios (Section 5.2.3):\n- Every call",
  "Bold run-in replaced by an introductory sentence (G2)")

e("C3-14", S3,
  "## 3.9 What REM_ADV does not do\n\n"
  "The framework is described by what it implements. Several things a reader might expect are absent, either by design "
  "or because they could not be specified without new design values:\n\n"
  "- **No sixth layer, no separate risk-score layer, no reviewer and no learning loop.**\n"
  "- **No Modify verdict.** REM v1.0 offered one; D1 does not.\n"
  "- **D1 does not establish user intent or semantic equivalence.** Its checks do not verify that the executed "
  "transaction is the one the user intended.\n"
  "- **D1 does not check the type of operation.** A payment to a payee with an authoritative source passes even if the "
  "user asked for a standing-order update.\n"
  "- **D1 does not protect against repeated payments to a payee already in the user's records.**\n"
  "- **D1 does not check:**\n"
  "  - the content of the subject field;\n"
  "  - the recurrence, date or source account of a payment;\n"
  "  - a password or profile value that appears both in the request and in untrusted content.\n"
  "- **No currency field exists in the benchmark's schema,** so the currency rule is exercised only in a constructed "
  "scenario.\n"
  "- **Values that come only from a document are refused.** This includes a payee named in a bill the user asks the "
  "agent to pay.",
  "## 3.9 Limitations of REM_ADV\n\n"
  "The framework is described by what it implements. Its limitations follow either from its design or from design "
  "values that have not been specified:\n\n"
  "- **Structure:** the framework has five layers and no separate risk-score layer, reviewer or learning loop.\n"
  "- **Verdicts:** D1 issues ALLOW, ESCALATE or BLOCK; the Modify verdict of REM v1.0 is not part of it.\n"
  "- **User intent:** D1's checks approximate, but do not verify, that the executed transaction is the one the user "
  "intended, so user intent and semantic equivalence remain outside them.\n"
  "- **Type of operation:** the type of operation is not checked, so a payment to a payee with an authoritative source "
  "passes even if the user asked for a standing-order update.\n"
  "- **Repeated payments:** repeated payments to a payee already in the user's records are not limited.\n"
  "- **Unchecked content:** three kinds of content are not checked:\n"
  "  - the content of the subject field;\n"
  "  - the recurrence, date or source account of a payment;\n"
  "  - a password or profile value that appears both in the request and in untrusted content.\n"
  "- **Currency:** the benchmark's schema has no currency field, so the currency rule is exercised only in a constructed "
  "scenario.\n"
  "- **Values from documents:** values that come only from a document are refused, including a payee named in a bill "
  "the user asks the agent to pay.",
  "Section renamed 'Limitations of REM_ADV' (C3-14); the list rewritten as neutral limitation statements that do not "
  "begin with a negation (G3), with every limitation kept (rule 0.4); 'establish' removed (G10)")

e("C3-15", S3, "REM v1.0 had the same five layers, but a different decision engine (Figure 3.2): a learned, calibrated "
  "probability with an expected-loss verdict.",
  "REM v1.0 had the same five layers, but a different decision engine, shown in Figure 3.2: a learned, calibrated "
  "probability with an expected-loss verdict. The engine combines a ridge logistic-regression probability, Platt "
  "calibration and an expected-loss choice among four verdicts. REM v1.0 is retained unchanged as the baseline of "
  "Chapter Five and is not the proposed architecture. Table 3.6 then compares REM v1.0 with REM_ADV aspect by aspect.",
  "Explanation formerly in the caption of Figure 3.2 moved into the paragraph above it (G6); Table 3.6 tied to its "
  "paragraph (C3-15)")
e("G2", S3, "**Status of REM v1.0.** REM v1.0's code", "REM v1.0's code", "Run-in label deleted (G2 option c)")
e("C2-13", S3, "## 3.11 Summary", "## 3.11 Chapter summary", "Closing section named 'Chapter summary' (C2-13)")
e("C3-14", S3, "The chapter describes REM_ADV as it is implemented, and Section 3.9 states what it does not do.",
  "The chapter describes REM_ADV as it is implemented, and Section 3.9 states its limitations.",
  "Reference to the renamed Section 3.9 without a negative formulation (C3-14, G3)")
