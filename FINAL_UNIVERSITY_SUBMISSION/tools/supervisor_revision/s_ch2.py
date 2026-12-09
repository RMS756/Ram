"""Chapter Two: supervisor notes G2, G4, G5, G9, G10, G11, G13, C2-1 ... C2-13."""
from sr_core import e, S2

e("G8", S2, "# CHAPTER TWO: LITERATURE REVIEW",
  "# Chapter Two: Literature Review\n\n"
  "This chapter reviews the research on protecting tool-using agents against indirect prompt injection at runtime. It "
  "describes the review method, the threat and the main families of defense, the work on layered defense and on financial "
  "agents, and the methods by which such defenses are evaluated, and it ends by deriving the research gap that the thesis "
  "addresses.",
  "Chapter heading in Title Case; unnumbered chapter overview (G9, G4)")

e("G5", S2,
  "**Access limits.** The network policy of the working environment refused direct access to publisher sites, arXiv and "
  "the commercial databases, so the level at which each study was examined is stated explicitly:\n\n| Level | Studies |",
  "The network policy of the working environment refused direct access to publisher sites, arXiv and the commercial "
  "databases, so the level at which each study was examined is stated explicitly. Table {t:c2levels} lists the studies "
  "read in full text and those whose code repository was read; every other study was examined at the level of its "
  "abstract or bibliographic record only. For this reason, the evidence level of each study is given in this table and "
  "in the comparison tables of this chapter rather than inside its citations.\n\n"
  "Table: Table {t:c2levels} Evidence levels of the reviewed studies\n\n| Level | Studies |",
  "Run-in label removed (G2); evidence-level table numbered, titled and introduced (G5); one sentence stating where the "
  "evidence levels are disclosed, since the annotations are removed from inside citation parentheses (G13)")
e("G13", S2, "CASEL (Zhang *et al.*, 2026b; preprint)", "CASEL (Zhang *et al.*, 2026b), a preprint,",
  "Evidence annotation moved out of the citation parentheses (G13); the information that CASEL is a preprint is kept")

e("G2", S2, "**The AgentDojo banking suite.** This suite is the environment of the present thesis.",
  "The AgentDojo banking suite is the environment of the present thesis.",
  "Run-in label merged into the sentence (G2 option b)")
e("C2-1", S2, "**What a defense must stop.** The threat in this suite", "The threat in this suite",
  "Run-in label deleted (C2-1)")

e("C2-4", S2,
  "**Limitation for this thesis.** Both defenses act inside the model and depend on its behaviour, so they cannot be "
  "evaluated by replaying recorded calls: the recorded agent has already made its decisions. StruQ therefore appears only "
  "as context. Spotlighting enters the comparison only through the AgentDojo authors' own recorded live runs, re-scored "
  "with the corrected evaluator (Track B, Section 4.4.2).",
  "Both defenses act inside the model and depend on its behavior. Their effect therefore depends on how the model reads "
  "the marked or structured input, which the authors evaluate with live models.",
  "Limitation of this thesis moved to Section 1.8.2 (C2-3, C2-4); the property of the reviewed defenses themselves stays "
  "in Chapter Two, without the run-in label (G2)")

e("C2-5", S2,
  "A second family tries to detect attacks while the agent runs. Three representative systems are:\n\n"
  "| Defense | Mechanism | Reported evidence |",
  "A second family tries to detect attacks while the agent runs. Table {t:c2detect} lists three representative systems, "
  "the mechanism of each and the evidence its authors report.\n\n"
  "Table: Table {t:c2detect} Detection and re-execution defenses\n\n"
  "| Defense | Mechanism | Reported evidence |",
  "Uncaptioned table numbered, titled and introduced (G5)")
e("G13", S2, "| **MELON** (Zhu *et al.*, 2025; full text read) |", "| **MELON** (Zhu *et al.*, 2025) |",
  "Evidence annotation removed from the citation (G13); MELON's level (full text) is in the evidence-level table")
e("G13", S2, "| **Task Shield** (Jia *et al.*, 2025; full text read) |", "| **Task Shield** (Jia *et al.*, 2025) |",
  "Evidence annotation removed from the citation (G13); level stated in the evidence-level table")
e("G13", S2, "| **DRIFT** (Li *et al.*, 2025; abstract and code read) |", "| **DRIFT** (Li *et al.*, 2025) |",
  "Evidence annotation removed from the citation (G13); level stated in the evidence-level table")
e("C2-5", S2, "Two limitations of this family matter for the present thesis.\n\n1. **A live model is required.**",
  "Based on Table {t:c2detect}, two limitations of this family matter for the present thesis.\n\n"
  "1. **A live model is required.**",
  "Sentence of the form 'Based on the table above, ...' after the table (C2-5)")

e("G4", S2, "## 2.5 Deterministic authorization and capability control\n\n### 2.5.1 The shared idea",
  "## 2.5 Deterministic authorization and capability control\n\n"
  "This section describes the idea shared by deterministic authorization defenses, the systems that implement it, and "
  "what the family implies for REM.\n\n### 2.5.1 The shared idea",
  "Lead-in between consecutive headings (G4)")
e("G13", S2, "Narisetty *et al.* (2026; abstract) read CaMeL", "Narisetty *et al.* (2026) read CaMeL",
  "Evidence annotation removed from the citation (G13)")
e("G5", S2, "### 2.5.2 The systems\n\n| System | Mechanism | Evidence level | Reported results and limits |",
  "### 2.5.2 The systems\n\n"
  "Table {t:c2detsys} summarizes five deterministic authorization systems: the mechanism of each, the level at which it "
  "was examined, and the results and limits its authors report.\n\n"
  "Table: Table {t:c2detsys} Deterministic authorization systems\n\n"
  "| System | Mechanism | Evidence level | Reported results and limits |",
  "Uncaptioned table numbered, titled and introduced; heading no longer followed directly by a table (G5)")
e("C2-6", S2, "This family holds two lessons for REM.\n\n1. REM v1.0's learned verdict",
  "As Table {t:c2detsys} shows, the published systems check arguments deterministically, and two of them rely on "
  "knowledge of the benchmark's tasks. This family therefore holds two lessons for REM:\n\n1. REM v1.0's learned verdict",
  "Lead sentence for the numbered points 1 and 2 (C2-6)")

e("G4", S2, "## 2.6 Argument-level provenance\n\n### 2.6.1 The finer distinction",
  "## 2.6 Argument-level provenance\n\n"
  "Deterministic authorization can be applied to whole tools or to individual arguments. This section explains why the "
  "finer, argument-level distinction matters in banking and which difficulties it leaves.\n\n"
  "### 2.6.1 The finer distinction",
  "Lead-in between consecutive headings (G4)")
e("G13", S2,
  "**Within-tool hijacking.** Li *et al.* (2026; ToolFence, abstract) name the case: the attacker preserves the intended "
  "tool and changes a sensitive argument,",
  "Li *et al.* (2026), the authors of ToolFence, name the case of *within-tool hijacking*: the attacker preserves the "
  "intended tool and changes a sensitive argument,",
  "Run-in label merged into the sentence (G2, C2-6); evidence annotation removed from the citation (G13)")
e("G5", S2, "Published systems differ in how they decide which sources may supply an argument:\n\n"
  "| System | Rule for argument sources | Evidence |",
  "Published systems differ in how they decide which sources may supply an argument. Table {t:c2args} compares the rules "
  "of three such systems.\n\n"
  "Table: Table {t:c2args} Rules for argument sources in published systems\n\n"
  "| System | Rule for argument sources | Evidence |",
  "Uncaptioned table numbered, titled and introduced (G5)")
e("G13", S2, "| **ROPE** (Ma *et al.*, 2026; abstract and repository) |", "| **ROPE** (Ma *et al.*, 2026) |",
  "Evidence annotation removed from the citation (G13); level stated in Table 2.1 and the evidence-level table")
e("G13", S2, "| **AuthGraph** (Wang *et al.*, 2026; abstract) |", "| **AuthGraph** (Wang *et al.*, 2026) |",
  "Evidence annotation removed from the citation (G13); level stated in Table 2.1")
e("G5", S2, "All three systems decide whether a value may be used by where it came from,",
  "As Table {t:c2args} shows, all three systems decide whether a value may be used by where it came from,",
  "Table tied to its interpretation (G5)")
e("G5", S2, "### 2.6.2 Three difficulties that remain\n\n1. **Context-dependent tasks.**",
  "### 2.6.2 Three difficulties that remain\n\n"
  "Argument-level provenance leaves three difficulties, which shape the design of REM's decision layer:\n\n"
  "1. **Context-dependent tasks.**",
  "Lead sentence for the numbered list (C2-6)")

e("G4", S2, "## 2.7 Learned and risk-aware runtime decisions\n\n### 2.7.1 Published learned decisions\n\n"
  "Several systems estimate the risk of a proposed action and choose among graduated responses:\n\n"
  "| System | Mechanism | Evidence level | Reported evidence and limits |",
  "## 2.7 Learned and risk-aware runtime decisions\n\n"
  "A third family estimates risk rather than applying fixed rules. This section describes the published learned "
  "decisions, two analyses that bound what they can achieve, and what follows for REM.\n\n"
  "### 2.7.1 Published learned decisions\n\n"
  "Several systems estimate the risk of a proposed action and choose among graduated responses. Table {t:c2learned} "
  "summarizes three of them.\n\n"
  "Table: Table {t:c2learned} Published learned and risk-aware decisions\n\n"
  "| System | Mechanism | Evidence level | Reported evidence and limits |",
  "Lead-in between consecutive headings (G4); uncaptioned table numbered, titled and introduced (G5)")
e("G5", S2, "These systems share one design choice:", "As Table {t:c2learned} shows, these systems share one design choice:",
  "Table tied to its interpretation (G5)")
e("G2", S2,
  "**Calibration is not control.** Zhang *et al.* (2026a; full text read) show that a strictly increasing recalibration",
  "Zhang *et al.* (2026a) show that calibration is not control: a strictly increasing recalibration",
  "Run-in label merged into the sentence (G2); evidence annotation removed from the citation (G13)")
e("G2", S2,
  "**Over-defense.** Yang *et al.* (2026; AgentBoundary, full text read) document the opposite risk: over 17 agent "
  "configurations,",
  "Yang *et al.* (2026), the authors of AgentBoundary, document the opposite risk, over-defense: over 17 agent "
  "configurations,",
  "Run-in label merged into the sentence (G2); evidence annotation removed from the citation (G13)")

e("G4", S2, "## 2.8 Layered defense and the measurement of layer contributions\n\n### 2.8.1 The principle of defense in depth",
  "## 2.8 Layered defense and the measurement of layer contributions\n\n"
  "REM is a layered framework, so the reasons for layering, and the ways in which a layer's contribution can be "
  "measured, bear directly on its evaluation. This section reviews both.\n\n"
  "### 2.8.1 The principle of defense in depth",
  "Lead-in between consecutive headings (G4)")
e("G5", S2, "Many recent defenses describe themselves as layered:\n\n| Design | Layers | Evidence level |",
  "Many recent defenses describe themselves as layered. Table {t:c2layered} lists four of them and what each reports on "
  "the contributions of its layers.\n\n"
  "Table: Table {t:c2layered} Layered designs for LLM agents\n\n| Design | Layers | Evidence level |",
  "Uncaptioned table numbered, titled and introduced (G5)")
e("G5", S2, "Layering is therefore common, but evidence that each layer adds protection is not.",
  "Table {t:c2layered} therefore shows that layering is common, but evidence that each layer adds protection is not.",
  "Table tied to its interpretation (G5)")
e("G5", S2, "Three roles that a layer can play are often conflated:\n\n| Role | Meaning | What shows it |",
  "Three roles that a layer can play are often conflated. Table {t:c2roles} defines each role and the evidence that "
  "would show it.\n\n"
  "Table: Table {t:c2roles} Roles a layer can play\n\n| Role | Meaning | What shows it |",
  "Uncaptioned table numbered, titled and introduced (G5)")
e("G13", S2, "this is the over-defense pattern that Yang *et al.* (2026; full text read) report",
  "this is the over-defense pattern that Yang *et al.* (2026) report",
  "Evidence annotation removed from the citation (G13)")
e("R-2", S2, "Abasıkeleş Turgut and Gümüş (2026; abstract) studied a four-tier gateway",
  "Abasıkeleş Turgut and Gümüş (2026) studied a four-tier gateway",
  "Citation flagged by the supervisor: evidence annotation removed from the parentheses (G13, R-2); entry checked "
  "against the reference list")

e("G13", S2, "- **Commerce.** Mao *et al.* (2026; abstract) organise the threats",
  "- **Commerce:** Mao *et al.* (2026) organize the threats", "Evidence annotation removed (G13); list label with colon (G2)")
e("G13", S2, "- **Authority–inference separation.** Gong *et al.* (2026; abstract) separate",
  "- **Authority–inference separation:** Gong *et al.* (2026) separate",
  "Evidence annotation removed (G13); list label with colon (G2)")
e("G13", S2, "- **Trading agents.** Wang and Saxena (2026; abstract) examined",
  "- **Trading agents:** Wang and Saxena (2026) examined", "Evidence annotation removed (G13); list label with colon (G2)")

e("C2-7", S2, "Table 2.1 summarises the mechanisms of the studies closest to this thesis. Columns report what each study "
  "is *described* as doing at the evidence level stated in Section 2.1.",
  "Table 2.1 summarizes the mechanisms of the studies most closely related to this thesis. Columns report what each "
  "study is *described* as doing at the evidence level given in the Level column, and the note below the table explains "
  "the abbreviations.",
  "Introduction adjusted to the new title 'Mechanisms of related studies' and to the table note (C2-7)")

e("C2-8", S2,
  "### 2.11.1 Closer analysis of the four closest studies\n\n"
  "Four studies are closest to the question of this thesis. Each is examined below on the aspects that matter for the "
  "design, from the problem and the threat model, through the architecture, decision and enforcement, to the evaluation, "
  "the ablation and the stated limitations. Because the evidence level limits what can be said, aspects that the "
  "accessible text does not settle are marked as such.\n\n"
  "**Progent** (Shi *et al.*, 2026; full text and repository).\n\n| Aspect | Analysis |",
  "### 2.11.1 Closer analysis of four related studies\n\n"
  "Four studies are the most closely related to the question of this thesis: Progent (Shi *et al.*, 2026), NEXUS "
  "(Hossain *et al.*, 2026), ToolFence (Li *et al.*, 2026) and MELON (Zhu *et al.*, 2025). Tables {t:c2progent}, "
  "{t:c2nexus}, {t:c2toolfence} and {t:c2melon} examine each on the aspects that matter for the design, from the problem "
  "and the threat model, through the architecture, decision and enforcement, to the evaluation, the ablation and the "
  "stated limitations, and each table ends with the use made of the study in this thesis. Progent and MELON were read in "
  "full text, Progent's repository and NEXUS's abstract and repository were read, and ToolFence was examined at the level "
  "of its abstract only; aspects that the accessible text does not settle are marked as such.\n\n"
  "Table: Table {t:c2progent} Analysis of Progent\n\n| Aspect | Analysis |",
  "Section heading without 'closest' (C2-7 wording); the four study tables introduced by one paragraph that explains "
  "them, with their evidence levels stated outside the citations (C2-8, G13); Progent table numbered and titled (G5)")
e("C2-8", S2, "**NEXUS** (Hossain *et al.*, 2026; abstract and repository).\n\n| Aspect | Analysis |",
  "Table: Table {t:c2nexus} Analysis of NEXUS\n\n| Aspect | Analysis |", "NEXUS table numbered and titled (C2-8)")
e("C2-8", S2, "**ToolFence** (Li *et al.*, 2026; abstract only).\n\n| Aspect | Analysis |",
  "Table: Table {t:c2toolfence} Analysis of ToolFence\n\n| Aspect | Analysis |", "ToolFence table numbered and titled (C2-8)")
e("C2-8", S2, "**MELON** (Zhu *et al.*, 2025; full text).\n\n| Aspect | Analysis |",
  "Table: Table {t:c2melon} Analysis of MELON\n\n| Aspect | Analysis |", "MELON table numbered and titled (C2-8)")
e("C2-8", S2,
  "**What the four studies share and what they lack.** All four place the decision outside the agent's own reasoning,",
  "Taken together, Tables {t:c2progent} to {t:c2melon} show that all four studies place the decision outside the "
  "agent's own reasoning,",
  "Question-like run-in removed; the paragraph now explains the four tables (C2-8, G3)")

e("G2", S2, "**What this thesis takes up, and what it cannot.** The thesis takes up four of these directions directly.",
  "This thesis takes up four of these directions directly.",
  "Run-in label merged into the sentence (G2 option b)")

e("C2-10", S2,
  "## 2.12 Research gap\n\n### 2.12.1 What is and is not established\n\n"
  "**Established.** Deterministic enforcement at the tool boundary, argument-level authorization, exact-effect and "
  "single-use authority in agentic finance, learned graduated decisions and layered designs are all published. The thesis "
  "therefore cannot claim that layered, provenance-based or financial authorization defenses are unexplored, nor that "
  "any mechanism used here is new.\n\n"
  "**Not established.** The accessible evidence does not settle three things for a banking agent:",
  "## 2.12 Research gap\n\n"
  "The studies reviewed in this chapter have already shown that deterministic enforcement at the tool boundary, "
  "argument-level authorization, exact-effect and single-use authority in agentic finance, learned graduated decisions "
  "and layered designs can be built. The gap that remains is therefore not the absence of such defenses but the absence "
  "of controlled evidence about them. For a banking agent, the accessible evidence leaves three questions open:",
  "Consecutive headings removed by merging the single subsection into Section 2.12 (C2-10, C2-12); 'Established' and "
  "'Not established' rewritten in plain terms (G10); the paragraph states what prior work has shown and what it has not "
  "yet shown, without a disclaimer of novelty (G11)")
e("C2-11", S2, "Table 2.3 links each part of the gap to the studies it rests on,",
  "Table 2.3 summarizes the gap. It links each part of the gap to the studies it rests on,",
  "Table introduction adjusted to the title 'Research gap summary' (C2-11)")
e("C2-12", S2,
  "### 2.12.2 Directions not retained\n\n"
  "Two directions from the literature were not retained, because they cannot be investigated in the available "
  "environment:\n\n| Direction | Why not retained |",
  "Two further directions from the literature were not retained, because they cannot be investigated in the available "
  "environment. Table {t:c2notret} lists them with the reason, and Section 1.8.2 records them among the limitations of "
  "the thesis.\n\n"
  "Table: Table {t:c2notret} Directions not retained\n\n| Direction | Why not retained |",
  "Heading of Section 2.12.2 removed and its text kept at the end of Section 2.12 (C2-12); table numbered, titled and "
  "introduced (G5)")
e("C2-3", S2, "| Requires a new benchmark and a trusted confirmation channel |\n\n"
  "Both are limitations of the thesis (Section 6.3).\n\n## 2.13 Summary",
  "| Requires a new benchmark and a trusted confirmation channel |\n\n## 2.13 Chapter summary",
  "Statement of this thesis's limitations moved to Section 1.8.2 (C2-3); closing section renamed 'Chapter summary' (C2-13)")
e("G11", S2, "The thesis therefore asks an evidence question rather than a mechanism question.",
  "The thesis therefore asks a question about evidence: how a framework built from these mechanisms performs, and which "
  "of its layers carry the protection.",
  "Neutral statement of the research question's nature, without contrasting it with a 'mechanism question' (G11)")
e("G11", S2, "Argument-level provenance and deterministic enforcement are widespread among the closest studies, so neither "
  "can be a contribution of this thesis.",
  "Argument-level provenance and deterministic enforcement are widespread among the related studies, and REM_ADV adopts "
  "both from this published work.",
  "Self-diminishing phrasing replaced by an accurate statement of what is adopted (G11); 'closest' replaced (C2-7)")
