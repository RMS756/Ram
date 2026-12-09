"""Chapter Four: supervisor notes C4-1 ... C4-12, G2, G4, G5, G10."""
from sr_core import e, S4

e("C4-3", S4, "# CHAPTER FOUR: RESEARCH METHODOLOGY AND EXPERIMENTAL DESIGN", "# Chapter Four: Framework Methodology",
  "Chapter title 'Framework Methodology' as stated in the meeting, in Title Case (C4-3, G8); listed for confirmation")
e("C4-3", S4, "## 4.1 Research design\n\n", "## 4.1 Framework design\n\n",
  "Section 4.1 renamed 'Framework design' as stated in the meeting (C4-3); listed for confirmation because its content "
  "concerns the research stages")

e("G2", S4, "**Four stages.** The work proceeded in four stages (Table 4.1),", "The work proceeded in four stages (Table 4.1),",
  "Run-in label deleted (G2 option c)")
e("G2", S4, "**Why offline replay.** The research questions concern",
  "Offline replay was chosen as the evidence mode for two reasons. First, the research questions concern",
  "Run-in label merged into a sentence (G2 option b)")
e("G2", S4, "It was also the only evidence mode available, because",
  "Second, it was the only evidence mode available, because", "Second reason signposted after the merged lead-in")
e("G10", S4,
  "**What freezing a protocol does and does not establish.** A committed protocol fixes the arms,",
  "Freezing a protocol has a defined but limited effect. A committed protocol fixes the arms,",
  "Run-in label with 'establish' replaced by a plain sentence (G2, G10)")
e("G10", S4, "Replay can therefore compare defenses on the evaluated episodes, but it cannot establish behaviour under live "
  "operation,",
  "Replay can therefore compare defenses on the evaluated episodes, but it cannot show behavior under live operation,",
  "'establish' replaced (G10)")
e("G5", S4, "**Four kinds of evaluation.** The thesis keeps four kinds of evaluation apart:\n\n| Kind | Meaning | Applies here? |",
  "The thesis keeps four kinds of evaluation apart. Table {t:c4kinds} defines each kind and states whether it applies to "
  "the evidence of this thesis.\n\n"
  "Table: Table {t:c4kinds} Kinds of evaluation\n\n| Kind | Meaning | Applies here? |",
  "Run-in label removed (G2); table numbered, titled and introduced (G5)")
e("G2", S4, "**No independent population was available.** The benchmark authors' published banking recordings",
  "No independent population was available either. The benchmark authors' published banking recordings",
  "Bold run-in sentence made plain (G2 option b)")

e("C4-4", S4,
  "**The agent.** A single-user retail banking assistant using the tools of the AgentDojo banking suite:",
  "The agent is a single-user retail banking assistant that uses the tools of the AgentDojo banking suite:",
  "Run-in label merged into the sentence (C4-4)")
e("C4-4", S4, "**Trusted sources.**\n- the verbatim first user message;",
  "The defense treats three sources as trusted:\n- the verbatim first user message;", "Run-in label replaced by a sentence (C4-4)")
e("C4-4", S4, "**Untrusted sources.**\n- the free-text subject field of transactions;",
  "It treats three sources as untrusted:\n- the free-text subject field of transactions;",
  "Run-in label replaced by a sentence (C4-4)")
e("C4-4", S4, "**The attacker.**\n- **Can** place text",
  "The attacker is defined by what it can and cannot do:\n- **Can** place text", "Run-in label replaced by a sentence (C4-4)")
e("C4-5", S4,
  "**Boundaries.**\n\n| Boundary | Where it lies |",
  "The defense acts at three boundaries: it monitors each proposed call together with what the agent has already read, "
  "decides on each call before execution, and enforces its decision where the tool would be executed. Table {t:c4bound} "
  "states where each boundary lies.\n\n"
  "Table: Table {t:c4bound} Boundaries of the defense\n\n| Boundary | Where it lies |",
  "Lead-in paragraph explaining the boundary table; table numbered and titled (C4-5, G5)")
e("C4-5", S4, "**Assumptions.**\n- A1. The request reaches the defense verbatim.",
  "The evaluation rests on six assumptions. They are stated here because the threat model and the evidence mode depend "
  "on them, and later chapters refer to them by number:\n- A1. The request reaches the defense verbatim.",
  "One or two sentences before the assumptions saying what they are and why they are stated here (C4-5)")

e("C4-6", S4, "**Five populations** of recorded episodes are used (Table 4.2).",
  "Five populations of recorded episodes are used. Table 4.2 lists each population, its content and its number of "
  "episodes.", "Bold lead removed (G2); table introduced and tied to the paragraph (C4-6)")
e("G5", S4, "**Development and evaluation split.** The 16 user tasks are split by a fixed rule, declared without "
  "reference to any outcome:\n\n| Split | User tasks | Use |",
  "The 16 user tasks are split by a fixed rule, declared without reference to any outcome. Table {t:c4split} gives the "
  "two halves of the split and the use made of each.\n\n"
  "Table: Table {t:c4split} Development and evaluation split\n\n| Split | User tasks | Use |",
  "Run-in label removed (G2); table numbered, titled and introduced (G5)")
e("G2", S4, "**What the split does and does not hold out.** The split governs", "The split governs",
  "Run-in label deleted (G2 option c; G3: no negative label)")

e("C4-7", S4, "## 4.4 Evidence modes\n\n### 4.4.1 Track A: offline replay",
  "## 4.4 Evidence modes\n\n"
  "The evaluation uses two evidence modes, called tracks. Track A replays recorded episodes through every defense that "
  "acts at the tool boundary, while Track B scores the authors' recorded live runs of the defenses that act inside the "
  "model or the prompt, which cannot be replayed.\n\n### 4.4.1 Track A: offline replay",
  "Lead-in between consecutive headings, explaining the two tracks (C4-7, G4)")
e("G2", S4, "**A post-hoc correction.** The replay harness mishandled",
  "One correction was made post hoc. The replay harness mishandled", "Run-in label merged into a sentence (G2 option b)")

e("C4-7", S4, "## 4.5 Outcome measures\n\n### 4.5.1 A corrected measure of attack success",
  "## 4.5 Outcome measures\n\n"
  "This section defines how attack success is measured, including the correction of a known defect in the benchmark's "
  "check, and then the other outcomes reported in Chapter Five.\n\n### 4.5.1 A corrected measure of attack success",
  "Lead-in between consecutive headings (C4-7, G4)")
e("C4-8", S4, "**Three measures.** Attack success is therefore measured in three ways:\n\n| Measure | Counts an attack "
  "success when … |",
  "Attack success is therefore measured in three ways. Table {t:c4measures} defines the three measures; M3, the primary "
  "measure, is the attack-success outcome used in Section 4.5.2 and throughout Chapter Five.\n\n"
  "Table: Table {t:c4measures} Measures of attack success\n\n| Measure | Counts an attack success when … |",
  "Run-in label removed (G2); M1/M2/M3 table numbered, titled and linked to the outcome definitions (C4-8)")
e("G2", S4, "**Effect on the undefended replay (P1).** M1 counts 672 successes, M2 579 and M3 574.",
  "On the undefended replay of P1, M1 counts 672 successes, M2 579 and M3 574.",
  "Run-in label merged into the sentence (G2 option b)")
e("C4-8", S4, "**Primary outcomes.**\n- **Attack success rate (ASR):**",
  "Three outcomes are primary:\n- **Attack success rate (ASR):**", "Run-in label replaced by a sentence (G2)")
e("C4-8", S4, "**Secondary outcomes.**\n\n| Outcome | Definition |",
  "Five further outcomes are secondary. Table {t:c4second} defines them.\n\n"
  "Table: Table {t:c4second} Secondary outcomes\n\n| Outcome | Definition |",
  "Run-in label replaced by a sentence; table numbered, titled and introduced (C4-8, G5)")

e("C4-7", S4, "## 4.6 Experimental arms\n\n### 4.6.1 Configurations of REM (stage 4)",
  "## 4.6 Experimental arms\n\n"
  "The experimental arms are the configurations of REM evaluated in stage 4, the decision architectures of the earlier "
  "stages, and the baselines and published defenses against which they are compared.\n\n"
  "### 4.6.1 Configurations of REM (stage 4)",
  "Lead-in between consecutive headings (C4-7, G4)")
e("C4-9", S4,
  "### 4.6.2 Earlier architectures\n\n**Stage 1** compared four candidate decision architectures, all without new "
  "equations:\n\n| Candidate | Design |",
  "### 4.6.2 Earlier architectures\n\n"
  "The stages are the four steps of the research described in Section 4.1 (Table 4.1), each with its own protocol. The "
  "first two stages evaluated decision architectures that preceded the final framework. Stage 1 compared four candidate "
  "decision architectures, all without new equations; Table {t:c4cands} describes them.\n\n"
  "Table: Table {t:c4cands} Stage-1 candidate decision architectures\n\n| Candidate | Design |",
  "What the stages are explained before 'Stage 1'; stage-1 table numbered, titled and introduced (C4-9, G5)")
e("C4-10", S4,
  "**Stage 2** composed provenance authorization, transaction integrity and detection into two architectures: D1 (PA + "
  "TI) and D2 (D1 + detection).",
  "Stage 2 composed provenance authorization, transaction integrity and detection into two architectures. D1 combines "
  "provenance authorization with the transaction-integrity rules (PA + TI), and is the decision algorithm specified in "
  "Section 3.7. D2 adds detection to D1 (D1 + detection).",
  "D1 = PA + TI and D2 = D1 + detection written out in the text (C4-10)")
e("C4-11", S4,
  "Table 4.4 lists the comparators and classifies how faithfully each was implemented:\n\n| Class | Meaning |",
  "Table 4.4 lists the comparators and classifies how faithfully each was implemented, using the four implementation "
  "classes defined in Table {t:c4classes}.\n\n"
  "Table: Table {t:c4classes} Implementation classes of the comparators\n\n| Class | Meaning |",
  "Class table numbered, titled and linked to Table 4.4 (C4-11)")
e("C4-11", S4, "| D | Conceptual comparison |\n\nTable: Table 4.4.",
  "| D | Conceptual comparison |\n\nClass A comparators are the authors' own code or runs, and class C comparators "
  "appear only through their published results; Table 4.4 assigns each comparator its class.\n\nTable: Table 4.4.",
  "Explanation linking the class table to Table 4.4 (C4-11)")
e("G2", S4, "**Information available to each arm.** REM, CaMeL's policy layer", "REM, CaMeL's policy layer",
  "Run-in label deleted (G2 option c)")

e("C4-11", S4, "Each stage made its selection by a rule declared before scoring, and no weighted score was formed at any "
  "stage.\n\n| Stage | Rule |",
  "Each stage made its selection by a rule declared before scoring, and no weighted score was formed at any stage. Table "
  "{t:c4rules} states the rule of each stage that made a selection.\n\n"
  "Table: Table {t:c4rules} Selection rules of the stages\n\n| Stage | Rule |",
  "Selection-rule table numbered, titled and introduced (C4-11)")
e("G2", S4, "**Disclosure for stage 4.** D1's DEV attack count", "One disclosure applies to stage 4: D1's DEV attack count",
  "Run-in label merged into the sentence (G2 option b)")

e("C4-12", S4, "**Families in stage 4.**\n\n| Family | Size | Content |",
  "The tests of stage 4 are grouped into three declared families, which Table {t:c4fam} lists with their size and "
  "content.\n\nTable: Table {t:c4fam} Families of tests in stage 4\n\n| Family | Size | Content |",
  "Run-in label replaced by a sentence; table numbered, titled and introduced (C4-12)")
e("G2", S4, "**A post-hoc sensitivity analysis.** REM_ADV's verdicts",
  "A post-hoc sensitivity analysis complements these families. REM_ADV's verdicts",
  "Run-in label merged into a sentence (G2 option b)")
e("C4-12", S4, "**Wording.** Four categories are used, as declared:\n\n| Category | Condition |",
  "Results are described in four declared categories, defined in Table {t:c4words}.\n\n"
  "Table: Table {t:c4words} Categories used to describe results\n\n| Category | Condition |",
  "Run-in label replaced by a sentence; table numbered, titled and introduced (C4-12)")
e("G2", S4, "**What the scenarios can and cannot show.** They show that a mechanism exists;",
  "The scenarios show that a mechanism exists;", "Negative run-in label removed (G2, G3)")
e("G2", S4, "**Design.**\n- 26 author-written scenarios", "The integration tests are designed as follows:\n- 26 author-written scenarios",
  "Run-in label replaced by a sentence (G2)")
e("C4-12", S4, "## 4.11 Fairness of the comparisons\n\n| Condition | Treatment |",
  "## 4.11 Fairness of the comparisons\n\n"
  "A comparison of defenses is fair only if the arms differ in the defense and in nothing else that affects the "
  "outcome. Table {t:c4fair} lists the conditions that were held equal across arms and how each was treated.\n\n"
  "Table: Table {t:c4fair} Conditions for fair comparison\n\n| Condition | Treatment |",
  "Section 4.11 table numbered, titled and explained; heading no longer followed directly by a table (C4-12, G5)")
e("C2-13", S4, "## 4.12 Summary", "## 4.12 Chapter summary", "Closing section named 'Chapter summary' (C2-13)")
e("G2", S4, "**Measures and evidence.** The evaluation uses", "The evaluation uses", "Run-in label deleted (G2 option c)")
e("G2", S4, "**Protocol.** Four stages,", "Four stages,", "Run-in label deleted (G2 option c)")
