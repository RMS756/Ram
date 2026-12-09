"""Chapter Six, appendices (template), front matter: supervisor notes C6-1 ... C6-6, G2, G5, G10, G11, A1, C4-12."""
from sr_core import e, S4, S6, APX, FRONT

e("C6-1", S6, "# CHAPTER SIX: CONCLUSIONS AND FUTURE WORK",
  "# Chapter Six: Conclusions and Future Work\n\n"
  "This chapter draws the results of the thesis together. It summarizes the research, gives the answers to the research "
  "questions, states the scope of the demonstrated effectiveness and the limitations, and sets out the contributions, "
  "practical recommendations and future work.",
  "Chapter heading in Title Case (C6-1, G8); unnumbered chapter overview (G9, G4)")
e("G10", S6, "This chapter draws the results together, states what they do and do not establish, and identifies the "
  "work they leave open.",
  "The sections below draw the results together, state what they show and what they do not show, and identify the work "
  "they leave open.", "'establish' removed (G10)")
e("G2", S6, "**Starting point.** The work began", "The work began", "Run-in label deleted (G2 option c)")
e("G2", S6, "**Four stages followed,** each with a protocol", "Four stages followed, each with a protocol",
  "Bold lead removed (G2)")
e("G2", S6, "**REM_ADV, the Advisory Configuration.** In the adopted configuration, Layer 1",
  "In the adopted configuration, REM_ADV (the Advisory Configuration), Layer 1", "Run-in label merged into the sentence (G2)")
e("G2", S6, "**RQ1: comparison.**", "**RQ1 (comparison):**", "Run-in label with a colon (G2 option a); content unchanged (C6-2)")
e("G2", S6, "**RQ2: layers.**", "**RQ2 (layers):**", "Run-in label with a colon (G2 option a); content unchanged (C6-2)")
e("G2", S6, "**RQ3: robustness.**", "**RQ3 (robustness):**", "Run-in label with a colon (G2 option a); content unchanged (C6-2)")

e("G5", S6, "**Evidence categories.** The evidence supports different kinds of statement:\n\n| Category | Examples |",
  "The evidence supports different kinds of statement. Table {t:c6cat} classifies the main findings by the kind of "
  "evidence behind them, from findings demonstrated in benchmark replay to those that remain untested.\n\n"
  "Table: Table {t:c6cat} Categories of evidence\n\n| Category | Examples |",
  "Run-in label removed (G2); table numbered, titled and introduced (G5)")
e("G2", S6, "**Requirement coverage.** All 886 software tests pass,", "All 886 software tests pass,", "Run-in label deleted")
e("G5", S6, "**Limitations that apply to every result.**\n\n| Limitation | Effect |",
  "Eight limitations apply to every result. Table {t:c6lim} states each limitation and its effect on how the results "
  "can be read.\n\nTable: Table {t:c6lim} Limitations that apply to every result\n\n| Limitation | Effect |",
  "Run-in label replaced by a sentence; table numbered, titled and introduced (G5)")
e("G11", S6,
  "**Not claimed.**\n"
  "- REM_ADV is **not** claimed to be robust to adaptive attackers.\n"
  "- It is **not** claimed to be Defense in Depth in the sense of complementary or redundant prevention.\n"
  "- It is **not** claimed to be ready for deployment.",
  "Three further limits follow from these. Robustness to adaptive attackers was not evaluated (Section 4.2). The results "
  "do not show Defense in Depth in the sense of complementary or redundant prevention (Section 5.10.3). Readiness for "
  "deployment was not evaluated.",
  "Disclaimers restated as neutral limitation statements in the limitations section (G11, rule 0.4); every limit kept")
e("G10", S6,
  "**What the evidence does and does not establish.** Seven distinctions govern how the findings of this thesis should "
  "be read:\n\n| Distinction |",
  "Seven distinctions govern how the findings of this thesis should be read. Table {t:c6dist} states how each applies "
  "in this thesis.\n\nTable: Table {t:c6dist} Distinctions that govern how the findings are read\n\n| Distinction |",
  "Run-in label with 'establish' removed (G2, G10); table numbered, titled and introduced (G5)")
e("G10", S6, "it does not establish that the user authorized the transaction (Section 3.7)",
  "it does not show that the user authorized the transaction (Section 3.7)", "'establish' removed (G10)")

e("C6-3", S6, "The contributions of this thesis are contributions of evidence; no mechanism is claimed as new.\n\n1.",
  "The thesis makes four contributions.\n\n1.",
  "Self-diminishing sentence removed (C6-3, G11); contributions stated positively in the list that follows")
e("C6-4", S6, "## 6.5 Recommendations for practice", "## 6.5 Practical recommendations", "Section renamed (C6-4)")
e("C6-5", S6, "## 6.6 Future work\n\n1. **Close the open classes,**",
  "## 6.6 Future work\n\n"
  "Several lines of work could not be completed within the time, tools and resources available to this research. A "
  "researcher continuing it could carry out the following:\n\n"
  "1. **Close the open classes,**",
  "Future work introduced as work not completed within the available time, tools and resources, which a researcher "
  "continuing the work could carry out (C6-5); items and blocked design items kept unchanged")
e("C6-6", S6,
  "\n\n## 6.7 Concluding remarks\n\n"
  "The question this thesis began with was how to protect a financial agent against instructions hidden in the data it "
  "reads.\n\n"
  "**The answer the evidence supports is modest.** Within the scope of recorded, static attacks on one banking suite, the "
  "protection that worked was neither a better estimate of risk nor more layers that vote. It was a set of deterministic "
  "checks, enforced outside the model before each call executes, on which sources may supply whom a transaction pays, "
  "together with a few rules on its terms. These checks are evidence for authorization, not proof of it.\n\n"
  "**REM_ADV**, the Advisory Configuration, organises these checks within a five-layer framework: one layer supplies the "
  "evidence, one decides, one enforces, and two leave a record that can be examined. The framework is offered with its "
  "open problems stated, as a basis for evaluation with live agents and adaptive attackers.",
  "\n\nEach of these lines of work would extend the evidence of this thesis beyond recorded, static attacks on one "
  "banking suite.",
  "Section 6.7 deleted entirely (C6-6, G11); the chapter ends with Section 6.6 and one closing sentence that adds no "
  "claim; no number is removed with it")

# ---------------------------------------------------------------------------------------------------- Chapter Four
e("C4-12", S4, "**Methods.**\n- **Intervals:**", "The following methods are used:\n- **Intervals:**",
  "Run-in label replaced by a sentence (G2)")

# ---------------------------------------------------------------------------------------------------- appendices
e("C3-12", APX, "Table: Table B.2. Code map: each step of the pseudocode of Section 3.7.4 and its implementation.",
  "Table: Table B.2. Code map: each step of Algorithm 1 and its implementation.",
  "The code map refers to the pseudocode by its number, Algorithm 1 (C3-12)")
e("G2", APX, "**Stage-1 and stage-2 arms.**\n- *Stage 1:*", "The arms of stages 1 and 2 were the following:\n- *Stage 1:*",
  "Run-in label replaced by a sentence (G2)")
e("G2", APX, "**Track B** adds the AgentDojo authors'", "Track B adds the AgentDojo authors'", "Bold lead removed (G2)")
e("A-E", APX,
  "| Title | The approved title is kept | — |",
  "| Title | The approved title is kept | — |\n"
  "| Revision of 6 December 2026 | Requested by the supervisor at the review meeting of 6 December 2026 (meeting "
  "recording, transcribed automatically and confirmed by the student on 9 December 2026): editorial and structural "
  "revision of the whole thesis, including shorter wording of RQ1 and RQ2 with unchanged meaning and scope, five "
  "objectives formed by merging the former seven, and the title of Chapter Three without \"and the D1 Algorithm\" | "
  "Sections 1.5 and 1.6; Chapter Three |",
  "Dated entry recording the 6 December 2026 revision decisions factually (Appendices section of the instructions)")

# ---------------------------------------------------------------------------------------------------- front matter
e("A1", FRONT, "Prof. Omar Ahmad Alzubi", "Prof. Omar Ahmed Alzubi",
  "Supervisor's name spelled Ahmed, as given in the instructions (A1); used for the cover, the committee page, the "
  "declaration and the English abstract header", count=2)

# ---------------------------------------------------------------------------------------------------- G10 sweep
from sr_core import S2, S3, S5  # noqa: E402
e("G10", S2, "They differ in how the trusted source is established:", "They differ in how the trusted source is determined:",
  "'established' replaced by a precise verb (G10)")
e("G10", S3, "Knowing where a value came from does not by itself establish that the user authorized it.",
  "Knowing where a value came from does not by itself show that the user authorized it.", "'establish' replaced (G10)")
e("G10", S3, "The decision layer adds checks on the terms of a payment, but it does not establish that the executed "
  "transaction is what the user intended",
  "The decision layer adds checks on the terms of a payment, but it does not verify that the executed transaction is "
  "what the user intended", "'establish' replaced (G10)")
e("G10", S3, "PA tests where a value came from; it does not establish that the user authorized the value.",
  "PA tests where a value came from; it does not show that the user authorized the value.", "'establish' replaced (G10)")
e("G10", S3, "conflicting sources and repeated use; it does not establish that the transaction as a whole matches the "
  "user's intent.",
  "conflicting sources and repeated use; it does not verify that the transaction as a whole matches the user's intent.",
  "'establish' replaced (G10)")
e("G10", S4, "not a property established by the framework.", "not a property that the framework verifies.",
  "'established' replaced (G10)")
e("G10", S5, "but they do not establish effect authorization in general:",
  "but they do not guarantee effect authorization in general:", "'establish' replaced (G10)")
e("G10", S6, "Such checks approximate, but do not establish, that the executed transaction is the one the user intended.",
  "Such checks approximate, but do not prove, that the executed transaction is the one the user intended.",
  "'establish' replaced (G10)")

# ---------------------------------------------------------------------------------------------------- G5 in the appendices
e("G5", APX, "## Appendix B: Definitions of All Arms and Code Map\n\nTable: Table B.1.",
  "## Appendix B: Definitions of All Arms and Code Map\n\n"
  "Table B.1 defines every arm of the stage-4 evaluation, and Table B.2 maps each step of Algorithm 1 to its source "
  "file.\n\nTable: Table B.1.",
  "Appendix tables introduced in the text before them (G5)")
e("G5", APX, "## Appendix C: Additional Results\n\n<<APPENDIX_C>>",
  "## Appendix C: Additional Results\n\n"
  "This appendix gives the results that support Chapter Five. Tables C.1 to C.6 give the stage-4 ablation with its "
  "intervals on all P1 tasks and on the EVAL tasks, the primary family of the stage-4 protocol, the effect of the "
  "corrected success measure on the undefended replay, the integration scenarios under REM_ADV and the stage-1 "
  "selection data. Tables C.7 to C.10 then give the results by agent backbone and the three attack-success measures "
  "for REM_ADV.\n\n<<APPENDIX_C>>",
  "Generated appendix tables introduced in the text before them (G5)")
e("G5", APX, "## Appendix E: Record of Design Decisions\n\nTable: Table E.1.",
  "## Appendix E: Record of Design Decisions\n\n"
  "Table E.1 records the decisions confirmed by the supervisor, and Table E.2 the items that remain open.\n\n"
  "Table: Table E.1.",
  "Appendix tables introduced in the text before them (G5)")
