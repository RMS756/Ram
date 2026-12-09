"""Chapter One: supervisor notes G4, G5, G8, G9, G10, G11, C1-2 ... C1-16."""
from sr_core import e, S1

e("G8", S1, "# CHAPTER ONE: INTRODUCTION",
  "# Chapter One: Introduction\n\n"
  "This chapter introduces the research. It describes the background of the problem and the path from REM v1.0 to "
  "REM_ADV, states the problem, the research gap, the aim and objectives and the research questions, and then sets out "
  "the contributions, the scope and limitations, the ethical considerations and the organization of the thesis.",
  "Chapter heading in Title Case (rendered on two lines by the build); unnumbered chapter overview (G9) so that the "
  "chapter heading is not followed directly by Section 1.1 (G4)")

e("G2", S1, "**Why banking raises the stakes.** Payments are hard to reverse:",
  "Banking raises the stakes, because payments are hard to reverse:",
  "Bold run-in label merged into the sentence (option b)")

e("G5", S1,
  "**Four stages, each evaluated under a protocol committed before its scored run.** The protocols guard against tuning "
  "to the scored outcome, but they do not make the evaluation independent: all four stages replay the same recordings, "
  "which earlier studies of the project had also examined (Section 1.8).\n\n| Stage | What was done | Outcome |",
  "The research then proceeded in four stages, each evaluated under a protocol committed before its scored run. Table "
  "{t:c1stages} lists what each stage did and what it produced. The protocols guard against tuning to the scored outcome, "
  "but they do not make the evaluation independent: all four stages replay the same recordings, which earlier studies of "
  "the project had also examined (Section 1.8).\n\nTable: Table {t:c1stages} Stages of the research\n\n"
  "| Stage | What was done | Outcome |",
  "Bold run-in sentence made plain (G2 option b); uncaptioned stage table numbered, titled and introduced (G5)")

e("C1-13", S1, "**REM_ADV, the Advisory Configuration.** In the final configuration, Layer 1 (input and context)",
  "The final configuration, developed in this thesis, is REM_ADV, the Advisory Configuration of REM. In it, Layer 1 "
  "(input and context)",
  "Run-in label removed (G2); REM_ADV stated plainly as the framework developed in this thesis")

e("C1-3", S1,
  "**What the literature offers.** Chapter Two shows that",
  "Chapter Two shows that",
  "Run-in label deleted (G2 option c); the sentence names its source")
e("C1-3", S1,
  "**The practical problem.** For a banking agent, controlled evidence is lacking on three points:\n"
  "- whether a layered runtime framework, whose decision layer applies deterministic provenance and transaction-integrity "
  "checks to each state-changing call, protects as well as published defenses at an acceptable cost in completed tasks;\n"
  "- which of its layers carry that protection;\n"
  "- whether detection and behavioural layers should enforce or only observe.",
  "For a banking agent, controlled evidence is therefore lacking on three questions, which this thesis addresses. First, "
  "does a layered runtime framework, whose decision layer applies deterministic provenance and transaction-integrity "
  "checks to each state-changing call, protect as well as published defenses at an acceptable cost in completed tasks? "
  "Second, which of its layers carry that protection? Third, should the detection and behavioral layers enforce, or "
  "should they only observe?",
  "The three points of the practical problem written as three questions, each ending with a question mark and "
  "introduced by a full sentence, without bullets (C1-3); run-in label removed (G2)")

e("C1-5", S1,
  "The gap is derived in detail in Chapter Two and summarised here.\n\n"
  "**What is established.** Deterministic enforcement at the tool boundary reduces static injection success on AgentDojo "
  "for many systems. Binding authority-bearing arguments to trusted sources has been described in several forms (Li "
  "*et al.*, 2026; Ma *et al.*, 2026; Wang *et al.*, 2026), exact economic terms and single-use authority have been "
  "proposed for agentic finance (Gong *et al.*, 2026), and layered defenses are common (Demirol and Aydoğan, 2026; Li, "
  "2026).\n\n"
  "**What remains limited.** Controlled evidence for a banking agent is limited on three points:\n"
  "1. how such a framework",
  "The research gap was derived from two sources. The first is the evaluation of REM v1.0 (Section 1.2), which showed "
  "that its learned risk estimate protected the agent only at the cost of its usefulness, and so left open which decision "
  "mechanism should replace it. The second is the recent literature on runtime defenses, reviewed in Chapter Two: "
  "deterministic enforcement at the tool boundary reduces static injection success on AgentDojo for many systems, binding "
  "authority-bearing arguments to trusted sources has been described in several forms (Li *et al.*, 2026; Ma *et al.*, "
  "2026; Wang *et al.*, 2026), exact economic terms and single-use authority have been proposed for agentic finance "
  "(Gong *et al.*, 2026), and layered defenses are common (Demirol and Aydoğan, 2026; Li, 2026), but these systems were "
  "evaluated on different agents, suites, attacks and success definitions. Together, the two sources leave controlled "
  "evidence for a banking agent limited on three points, labeled G1 to G3:\n"
  "1. **G1:** how such a framework",
  "Section 1.4 made self-contained: one short paragraph explaining how the gap was derived from the REM v1.0 evaluation "
  "and from the literature, without the word 'established' (C1-5, G10); the vague pointer to Chapter Two removed; the "
  "three gap points kept and labeled G1-G3 for Table 1.1")
e("C1-5", S1, "\n2. which of its layers carry the protection, measured on executed outcomes,",
  "\n2. **G2:** which of its layers carry the protection, measured on executed outcomes,",
  "Gap point labeled G2 (used by Table 1.1)")
e("C1-5", S1, "\n3. how stable these results are across attack templates, agent backbones and declared variations of the "
  "injected content.\n\n"
  "**An evidence gap, not a mechanism gap.** Every mechanism used in this thesis is published or part of REM v1.0. The "
  "contribution lies in the controlled comparison, the layer analysis and the negative findings.",
  "\n3. **G3:** how stable these results are across attack templates, agent backbones and declared variations of the "
  "injected content.\n\n"
  "REM_ADV integrates these published mechanisms, together with components of REM v1.0, into one five-layer framework, "
  "and the authors of each mechanism are credited where it is described (Chapters Two and Three). The contribution of "
  "the thesis therefore lies in the implementation of the framework, the controlled comparison and the layer analysis, "
  "including its negative findings. Section 2.12 derives the gap in full.",
  "Gap point labeled G3; 'An evidence gap, not a mechanism gap' replaced by a neutral, accurate statement of what is "
  "integrated and where the contribution lies, with attribution kept (G11)")

e("C1-7", S1,
  "**Aim.** To design, implement and evaluate a five-layer runtime security framework that protects a banking agent "
  "against indirect prompt injection at the tool-call boundary, and to determine from controlled evidence which layers "
  "carry its protection and how they should operate.\n\n"
  "**Objectives.**\n"
  "1. Audit the project's earlier studies and reassess REM v1.0 critically against them.\n"
  "2. Review the 2025–2026 literature on runtime defenses for tool-using agents, and derive a narrow research gap from it.\n"
  "3. Design the decision layer and the five-layer architecture without introducing any new equation, score or threshold.\n"
  "4. Implement all five layers, integrate them with the benchmark's tool executor, and verify that enforcement takes "
  "place before execution.\n"
  "5. Compare the framework with published defenses and transparent baselines under a single, corrected evaluation, with "
  "every protocol committed before its scored run.\n"
  "6. Measure the contribution of each layer and select the operational configuration by declared rules.\n"
  "7. Identify the attacks and legitimate tasks the framework still handles incorrectly.",
  "The aim of this thesis is to design, implement and evaluate a five-layer runtime security framework that protects a "
  "banking agent against indirect prompt injection at the tool-call boundary, and to determine from controlled evidence "
  "which layers carry its protection and how they should operate.\n\n"
  "To achieve this aim, the thesis pursues five objectives:\n"
  "1. Audit the previous studies of this project and reassess REM v1.0 critically against them, and review the "
  "2025–2026 literature on runtime defenses for tool-using agents to derive a narrow research gap from it.\n"
  "2. Design the decision layer and the five-layer architecture without introducing any new equation, score or threshold.\n"
  "3. Implement all five layers, integrate them with the benchmark's tool executor, and verify that enforcement takes "
  "place before execution.\n"
  "4. Compare the framework with published defenses and transparent baselines under a single, corrected evaluation, with "
  "every protocol committed before its scored run; measure the contribution of each layer; and select the operational "
  "configuration by declared rules.\n"
  "5. Identify the attacks and legitimate tasks the framework still handles incorrectly.",
  "Seven objectives merged into five without dropping content: 1+2 and 5+6 merged; objective 1 begins 'Audit the "
  "previous studies' (C1-7, C1-8); run-in labels Aim/Objectives replaced by sentences (G2)")

e("C1-10", S1,
  "Three research questions follow from the gap. Each can be answered with recorded replay, and none requires live or "
  "adaptive testing, which was not feasible (Section 1.8). The supervisor has approved all three (Appendix E).\n\n"
  "- **RQ1.** On recorded banking-agent trajectories, how does REM, with the deterministic decision algorithm D1 in its "
  "decision layer, compare with published runtime defenses and with transparent baselines on injection-attributable "
  "attack success, benign task completion and task completion under attack?\n"
  "- **RQ2.** What does each of REM's five layers contribute to these outcomes, and which operational configuration "
  "gives the most defensible balance of security and utility? The configurations are: all layers enforcing; detection "
  "and behavioural analysis advisory; and the decision layer alone.\n"
  "- **RQ3.** Do the results",
  "Three research questions follow from the gap. Each can be answered with recorded replay of agent trajectories; live "
  "or adaptive testing was not possible, because the working environment gave no access to a language model (Section "
  "1.8).\n\n"
  "- **RQ1:** How does REM, with the deterministic decision algorithm D1 in its decision layer, compare with published "
  "runtime defenses and with transparent baselines in security and utility?\n"
  "- **RQ2:** What does each of REM's five layers contribute, and which operational configuration gives the most "
  "defensible balance of security and utility?\n"
  "- **RQ3:** Do the results",
  "Sentence 'The supervisor has approved all three (Appendix E)' deleted (C1-9); replay statement kept with the reason "
  "live or adaptive testing was not possible; RQ1 and RQ2 shortened (C1-10) with their operational detail moved to the "
  "sentence that follows the questions; RQ3 unchanged")
e("C1-10", S1,
  "and which attack classes remain unresolved?\n\n",
  "and which attack classes remain unresolved?\n\n"
  "All three questions concern recorded banking-agent trajectories. In RQ1, security is measured as injection-attributable "
  "attack success, and utility as benign task completion and task completion under attack. In RQ2, these are the "
  "outcomes on which each layer's contribution is measured, and the operational configurations compared are: all layers "
  "enforcing; detection and behavioral analysis advisory; and the decision layer alone.\n\n",
  "Operational detail of RQ1 and RQ2 (the three outcome measures and the three configurations) kept, immediately after "
  "the questions, so nothing is lost (C1-10)")

e("C1-11", S1,
  "The contributions are bounded by the evidence reported in Chapter Five.\n\n"
  "1. **An implemented and evaluated framework.**\n"
  "   - A complete five-layer implementation of REM, integrated with the AgentDojo executor.",
  "This thesis makes four contributions: an implemented and evaluated framework, a corrected evaluation of attack "
  "success, a controlled comparison with published defenses, and evidence on what each layer contributes.\n\n"
  "1. **An implemented and evaluated framework:**\n"
  "   - REM_ADV, the framework developed in this thesis, which is the final configuration of REM, implemented in all "
  "five layers and integrated with the AgentDojo executor.",
  "Opening sentence tying the contributions to a chapter deleted; one-line introduction of the four contributions "
  "(C1-11); first mention of REM_ADV states that it is the framework developed in this thesis (C1-13)")
e("C1-12", S1,
  "\n\nThese are contributions of evidence. The thesis does not claim that any mechanism is new, that REM_ADV is the best "
  "defense in general, that it prevents every attack, that it is robust to adaptive attackers, or that it is ready for "
  "deployment.", "",
  "Self-diminishing closing paragraph of Section 1.7 removed (G11); the real limitations it contained are stated "
  "neutrally in Section 1.8.2")

e("C1-14", S1,
  "## 1.8 Scope and limitations\n\n"
  "**Scope.**\n"
  "- **Agent:** a single-user retail banking assistant, instantiated by the AgentDojo 0.1.35 banking suite (version 1).\n"
  "- **Threat:** indirect prompt injection placed in transaction subjects and documents.\n"
  "- **Point of defense:** the boundary between a proposed tool call and its execution.\n\n"
  "**Evidence mode.** Most of the evidence comes from offline replay of recorded traces: the recorded agent does not "
  "react to a withheld call, and no language model is called. The four AgentDojo defenses are evaluated from their "
  "authors' recorded live runs. Live-agent experiments were not possible, because the working environment gave no "
  "access to a language model.\n\n"
  "**Data history.** All recordings had been analysed by earlier studies of the project, all four stages replay the same "
  "recordings, and D1's transaction-integrity rules were written after residual attacks in one evaluation task had been "
  "seen. Every result is therefore development-data evidence, not independent confirmatory validation.\n\n"
  "**Not covered.** Adaptive attacks, data exfiltration through read-only tools, payment protocols and other benchmarks "
  "are outside the scope. Section 4.2 defines the threat model; Sections 5.10 and 6.3 discuss the limitations.",
  "## 1.8 Scope and limitations\n\n"
  "This section first defines the scope of the research, that is, what the thesis set out to study, and then states the "
  "limitations that bound how its results can be read.\n\n"
  "### 1.8.1 Scope\n\n"
  "The research is confined to one agent, one threat and one point of defense:\n"
  "- **Agent:** a single-user retail banking assistant, instantiated by the AgentDojo 0.1.35 banking suite (version 1).\n"
  "- **Threat:** indirect prompt injection placed in transaction subjects and documents.\n"
  "- **Point of defense:** the boundary between a proposed tool call and its execution.\n\n"
  "### 1.8.2 Limitations\n\n"
  "The evidence of the thesis is limited in the following respects:\n"
  "- **Evidence mode:** most of the evidence comes from offline replay of recorded traces: the recorded agent does not "
  "react to a withheld call, and no language model is called. The four AgentDojo defenses are evaluated from their "
  "authors' recorded live runs. Live-agent experiments were not possible, because the working environment gave no "
  "access to a language model.\n"
  "- **Defenses inside the model:** defenses that act inside the model, such as StruQ and spotlighting (Section 2.3), "
  "depend on its behavior and cannot be evaluated by replaying recorded calls, because the recorded agent has already "
  "made its decisions. StruQ therefore appears only as context, and spotlighting enters the comparison only through the "
  "AgentDojo authors' own recorded live runs, re-scored with the corrected evaluator (Track B, Section 4.4.2).\n"
  "- **Data history:** all recordings had been analysed by earlier studies of the project, all four stages replay the "
  "same recordings, and D1's transaction-integrity rules were written after residual attacks in one evaluation task had "
  "been seen. Every result is therefore development-data evidence, not independent confirmatory validation.\n"
  "- **Coverage:** adaptive attacks, data exfiltration through read-only tools, payment protocols and other benchmarks "
  "were not evaluated. Two directions from the literature could not be investigated in the available environment: "
  "robustness to adaptive attackers, which requires live agents, and context-dependent financial tasks in which a payee "
  "legitimately comes from a document, which require a new benchmark and a trusted confirmation channel (Section 2.12).\n"
  "- **Reach of the results:** a count of zero successful attacks in the evaluated replays describes those episodes; it "
  "does not show that every attack is prevented. Robustness to adaptive attackers and readiness for deployment were not "
  "evaluated.\n\n"
  "Section 4.2 defines the threat model, and Sections 5.10 and 6.3 discuss the limitations in detail.",
  "Scope and limitations separated into 1.8.1 and 1.8.2 with a lead-in so that no two headings follow each other (C1-14, "
  "G4); evidence mode, data history and 'not covered' classed as limitations; the limitations of this thesis formerly "
  "stated in Sections 2.3 and 2.12.2 moved here (C2-3, C2-4); the limits formerly in the closing paragraph of Section "
  "1.7 restated neutrally (G11, rule 0.4)")

e("C1-15", S1,
  "**Data.** The thesis uses public benchmark recordings",
  "The thesis uses public benchmark recordings",
  "Run-in label deleted (G2 option c)")
e("C1-15", S1,
  "**Code.** Code written by other authors was imported unchanged;",
  "Code written by other authors was imported unchanged;",
  "Run-in label deleted (G2 option c)")
e("C1-15", S1, "**Integrity.**\n- Every experimental protocol",
  "Research integrity was protected in three ways:\n- Every experimental protocol",
  "Run-in label replaced by a sentence that introduces the three integrity points (C1-15)")

e("C1-16", S1,
  "## 1.10 Organisation of the thesis\n\n| Chapter | Content |",
  "## 1.10 Organization of the thesis\n\n"
  "The thesis has six chapters. Table {t:c1org} summarizes what Chapters Two to Six contain.\n\n"
  "Table: Table {t:c1org} Organization of the thesis\n\n| Chapter | Content |",
  "Section renamed in American spelling and section-heading case (C1-16); its table numbered, titled and introduced (G5)")
