"""Chapter Five: supervisor notes C5-1 ... C5-19, G2, G4, G5, G7, G11, G12.
Section and table numbers in this file are the OLD (FINAL_v2) numbers; the renumbering passes map them."""
from sr_core import e, S5

e("C5-2", S5,
  "# CHAPTER FIVE: IMPLEMENTATION, RESULTS AND DISCUSSION\n\n"
  "This chapter first verifies that the implementation behaves as specified (Section 5.2) and then reports the first two "
  "stages in order (Sections 5.3 and 5.4). It answers the three research questions in Sections 5.5 to 5.7, describes "
  "the attacks that remain and the legitimate work that is refused (Section 5.8), reports the runtime cost (Section 5.9) "
  "and discusses the findings (Section 5.10).\n\n"
  "## 5.1 Reading the results\n\n"
  "**Kind of evidence.** Every result comes",
  "# Chapter Five: Implementation, Results and Discussion\n\n"
  "This chapter first verifies that the implementation behaves as specified (Section 5.2) and then reports the first two "
  "stages in order (Sections 5.3 and 5.4). It presents the results that answer the three research questions in Sections "
  "5.5 to 5.7, describes the attacks that remain and the legitimate work that is refused (Section 5.8), reports the "
  "runtime cost (Section 5.9) and discusses the findings (Section 5.10).\n\n"
  "Every result comes",
  "Chapter heading in Title Case (C5-1, G8); 'Reading the results' removed as a section and its content made the "
  "chapter's unnumbered introduction (C5-2), so that all later sections move up by one (C5-3)")
e("C5-2", S5,
  "**Table format.**\n"
  "- Each rate is given as a count over its denominator, with the percentage.\n"
  "- Where shown, the 95% interval is a grouped bootstrap clustered by user task.\n"
  "- Attack success is M3 (Section 4.5.1) unless a table states M1.\n"
  "- Stage-1 and stage-2 results were scored with M1 and are labelled accordingly.\n\n"
  "**Generation and checking.** The tables and figures",
  "The tables follow four conventions. Each rate is given as a count over its denominator, with the percentage; where "
  "shown, the 95% interval is a grouped bootstrap clustered by user task; attack success is M3 (Section 4.5.1) unless a "
  "table or its note states M1; and stage-1 and stage-2 results were scored with M1 and are labeled accordingly.\n\n"
  "The tables and figures",
  "Run-in labels of the former Section 5.1 replaced by sentences (G2)")
e("C5-2", S5,
  "the values of Tables 5.7–5.13 against the stored outputs (95 checks, 0 mismatches).",
  "the values of Tables 5.7–5.12 and 5.13 against the stored outputs (95 checks, 0 mismatches).",
  "Range rewritten so that renumbering does not include the newly numbered REM_ADV-against-Full-REM table, which the "
  "script does not check (the set of checked tables is unchanged)")
e("C5-2", S5, "- **Not covered by an automated check:** Tables 5.3, 5.5, 5.6, 5.14 and 5.15, and the numbers quoted in "
  "the prose.",
  "- **Not covered by an automated check:** Tables 5.3, 5.5, 5.6, {t:c5full}, {t:c5cat}, {t:c5resid}, 5.14 and 5.15, and "
  "the numbers quoted in the prose.",
  "Tables that were untitled in FINAL_v2 and are numbered now are listed honestly among the tables not covered by an "
  "automated check")
e("C5-3", S5, "Appendix D lists the scripts.\n\n## 5.2 Implementation and its verification\n\n### 5.2.1 Implementation",
  "Appendix D lists the scripts.\n\n## 5.2 Experiment implementation and verification\n\n"
  "This section describes the implementation of the framework, the tests run on it, its integration in the real "
  "environment and the check of the stored benchmark records.\n\n### 5.2.1 Implementation",
  "Section renamed 'Experiment implementation and verification' (C5-3; becomes Section 5.1 after renumbering); lead-in "
  "between consecutive headings (G4)")

e("G7", S5, "**Result.** 23 of 27 runs met their requirement,",
  "Table 5.3 shows that 23 of the 27 runs met their requirement,", "Run-in label replaced; table tied to its interpretation")
e("G7", S5, "**Interpretation.** REM_ADV is behaviourally identical", "Table 5.4 shows that REM_ADV is behaviourally identical",
  "Run-in label replaced; table tied to its interpretation")
e("G2", S5, "**Selection on DEV-P1.** C1, C2 and C4 were non-dominated.", "On DEV-P1, C1, C2 and C4 were non-dominated.",
  "Run-in label merged into the sentence")
e("G2", S5, "**Findings of stage 1.**\n- **No primary", "Stage 1 produced four findings:\n- **No primary",
  "Run-in label replaced by a sentence")
e("G5", S5, "Stage 2 also tested whether detection added complementary protection (D2 = D1 + detection).\n\nTable: Table 5.6.",
  "Stage 2 also tested whether detection added complementary protection (D2 = D1 + detection). Table 5.6 compares, in "
  "each population, the successful attacks of provenance authorization alone (C1) and of D1.\n\nTable: Table 5.6.",
  "Table 5.6 introduced in the paragraph before it")
e("G2", S5, "**Findings of stage 2.**\n- **D1 lowered", "Stage 2 produced four findings:\n- **D1 lowered",
  "Run-in label replaced by a sentence")

e("C5-6", S5,
  "## 5.5 RQ1: comparison with published defenses\n\n### 5.5.1 Track A: recorded episodes\n\n"
  "Table 5.7 gives the primary outcomes on all P1 tasks under the corrected measure.",
  "## 5.5 Results: comparison with published defenses\n\n"
  "The comparison with published defenses is reported in two tracks, because the defenses differ in where they act "
  "(Section 4.4). Track A replays the recorded P1 episodes through every defense that acts at the tool boundary, so all "
  "its arms are compared on exactly the same proposed calls. Track B uses the AgentDojo authors' recorded live runs for "
  "the four defenses that act inside the model or the prompt, which cannot be replayed, and compares them with the "
  "tool-boundary arms replayed on the undefended run of the same model. The statistical comparisons of both tracks "
  "follow in Section 5.5.3.\n\n"
  "### 5.5.1 Track A: recorded episodes\n\n"
  "Table 5.7 gives the primary outcomes on all P1 tasks under the corrected measure: for each arm, the attributable "
  "successful attacks, the completed benign tasks and the tasks completed under attack, as counts with percentages and, "
  "where computed, 95% intervals.",
  "RQ label removed from the heading (C5-5, G12); paragraph explaining Track A and Track B and why there are two tracks "
  "(C5-6); table introduction expanded (G7)")
e("G2", S5, "**Reading Table 5.7.**\n- **Security.**", "Table 5.7 supports three observations.\n- **Security.**",
  "Run-in label replaced by a sentence")
e("G7", S5, "Table 5.8 and Figure 5.1 give the Track B results.",
  "Table 5.8 and Figure 5.1 give the Track B results. Each row of Table 5.8 gives an arm's attributable attack success, "
  "benign completion and completion under attack, as counts over the items valid for that arm.",
  "Table introduction expanded (G7)")
e("G2", S5, "**Denominators.** Each recorded Track B run",
  "The denominators differ between arms for the following reason. Each recorded Track B run",
  "Run-in label merged into a sentence")
e("C5-8", S5,
  "![Figure 5.1. Track B: attack success (M3) against completion under attack. The AgentDojo defenses are the authors' "
  "recorded live runs; REM, CaMeL's policy layer, NEXUS and Progent's oracle policy act in replay of the undefended live "
  "run. The two kinds of run are separate samples.](figures/fig_security_utility_trackB.png){width=88%}\n\n"
  "Figure 5.1 makes the trade-off in Track B visible.",
  "Figure 5.1 plots, for each arm of Track B, attack success (M3) against completion under attack. The AgentDojo "
  "defenses are the authors' recorded live runs, while REM, CaMeL's policy layer, NEXUS and Progent's oracle policy act "
  "in replay of the undefended live run, so the two kinds of run are separate samples. Figure 5.1 makes the trade-off in "
  "Track B visible.",
  "Caption text after '... under attack.' moved into the paragraph, which now precedes the figure (C5-8)")
e("C5-8", S5, "it shows positions, not paired differences; the paired tests follow.\n\n### 5.5.3 Statistical comparisons",
  "it shows positions, not paired differences; the paired tests follow.\n\n"
  "![Figure 5.1 Track B: attack success against completion under attack](figures/fig_security_utility_trackB.png)"
  "{width=88%}\n\n### 5.5.3 Statistical comparisons",
  "Figure 5.1 placed after the paragraph that introduces and explains it, with a short caption (C5-8, G5, G6)")
e("G7", S5, "Table 5.9 gives REM_ADV's paired comparisons.",
  "Table 5.9 gives REM_ADV's paired comparisons: for each comparison and outcome, the paired difference in percentage "
  "points with its interval, the unadjusted and Holm-adjusted p-values, and the declared category of the result.",
  "Table introduction expanded (G7)")
e("G2", S5, "**Relation to the primary family.** In the pre-specified primary family,", "In the pre-specified primary family,",
  "Run-in label deleted")
e("C5-9", S5, "**Answer to RQ1.**\n- In the post-hoc",
  "Based on these results, the answer to the first research question is as follows:\n- In the post-hoc",
  "'Answer to RQ1' rewritten as a paragraph opening 'Based on these results, ...' (C5-9, G12)")

e("C5-7", S5,
  "## 5.6 RQ2: layers and operational configuration\n\n### 5.6.1 Ablation\n\n"
  "Table 5.10 gives the ablation on P1, and Figure 5.2 shows it. Every arm uses the same episodes and evaluator; only "
  "the named layers or roles change.",
  "## 5.6 Results: layer contributions and operational configuration\n\n"
  "This section reports the results on the second research question in five steps: the ablation of the layers, the "
  "contribution of each layer, the monitoring value of the advisory layers, the interactions between layers, and the "
  "selection of the operational configuration.\n\n"
  "### 5.6.1 Ablation\n\n"
  "Table 5.10 gives the ablation on P1. Each row is a configuration; the second column lists the layers on the "
  "enforcement path, and the other columns give attributable attack success, benign completion, tasks completed under "
  "attack, legitimate calls withheld with the false-positive rate, and attack-labelled payments. Every arm uses the same "
  "episodes and evaluator; only the named layers or roles change.",
  "RQ label removed from the heading (C5-7, G12); lead-in between consecutive headings (G4); table introduction "
  "expanded (G7)")
e("C5-8", S5, "\n\n![Figure 5.2. Ablation of REM on P1",
  "\n\nFigure 5.2 shows the same ablation graphically: for each configuration it plots attack success (M3), benign "
  "completion and completion under attack on the 2,979 attacked and 334 benign episodes of P1. The bars are point "
  "estimates; the intervals are in Appendix C.\n\n![Figure 5.2. Ablation of REM on P1",
  "Explanation formerly in the caption of Figure 5.2 moved into a paragraph above the figure (C5-8, G6)")
e("G7", S5, "**Only two ablation differences are significant after Holm adjustment:**",
  "As Table 5.10 shows, only two ablation differences are significant after Holm adjustment:",
  "Bold run-in made a plain sentence tied to the table")
e("G7", S5,
  "The ablation is read on executed outcomes: attacks that succeeded, tasks that were completed and legitimate calls "
  "that were withheld.",
  "Read row by row, Table 5.10 nevertheless shows a consistent pattern. Every configuration with an enforcing decision "
  "keeps attributable attack success at zero except L3 alone, which lets 31 attacks through, and removing enforcement "
  "altogether (without L5) restores the 574 successes of the undefended replay. The configurations therefore differ "
  "mainly in utility. Where only D1 decides, 292 legitimate calls are withheld, and 147 benign tasks and 1,318 tasks "
  "under attack are completed. The two other layers cost utility in different ways when they vote: with L3's "
  "privilege-escalation indicator voting, benign completion falls to 104 of 334, the level of deny-all, whereas with L2 "
  "voting beside D1, benign completion stays at 147 but completion under attack falls to 909.\n\n"
  "The ablation is read on executed outcomes: attacks that succeeded, tasks that were completed and legitimate calls "
  "that were withheld.",
  "Interpretation of the ablation table: what the numbers mean, how the rows differ and why values rise or fall, using "
  "only numbers in Table 5.10 (G7)")
e("C5-11", S5, "Table 5.11 separates architectural presence, operational mode and measured contribution for each layer.",
  "Table 5.11 separates, for each layer, its presence in REM_ADV, its operational mode, its measured contribution on P1 "
  "and the claim that this contribution supports. Only Layers 4 and 5 support a claim of prevention: without "
  "enforcement, 574 attacks succeed, and without D1 the remaining layers either withhold almost every legitimate call or, "
  "in the case of L3 alone, let 31 attacks through. Layer 1 prevents nothing by itself but is a precondition for D1's "
  "utility, because without context D1 fails closed and completion falls to deny-all's level. Layers 2 and 3 add no "
  "prevention as voters, while withholding many more legitimate calls.",
  "Fuller explanation of the layer-contribution table (C5-11, G7)")
e("C5-12", S5, "The advisory signals recorded under REM_ADV were counted on the state-changing calls of P1 (Table 5.12).",
  "The advisory signals recorded under REM_ADV were counted on the 907 attack-labelled and 1,644 legitimate "
  "state-changing calls of P1. Table 5.12 gives, for each signal, the number of calls of each kind on which it fired.",
  "Table introduction (C5-12)")
e("C5-12", S5,
  "**Reading.** Taken together, the signals do not discriminate: they fire on almost every state-changing call, attack "
  "or not, so a reviewer could not triage by them. Two indicators are selective, sensitive egress (105 against 1) and "
  "repeat (50 against 9), and the same holds in the other populations.",
  "Table 5.12 shows that, taken together, the signals do not discriminate between attacks and legitimate calls: some "
  "signal fired on 891 of the 907 attack-labelled calls (98.2%) and on 1,587 of the 1,644 legitimate calls (96.5%), so a "
  "reviewer could not triage by the presence of a signal. The two most frequent signals explain this. L2's injection "
  "detector fired on 889 attack-labelled calls but also on 1,004 legitimate calls, and privilege escalation on 786 and "
  "1,170 respectively; both react to properties that attacks and legitimate calls share, L2 to injected text anywhere "
  "in the observed tool outputs of the episode and privilege escalation to a rise in the privilege of the tool proposed "
  "(Table 3.2). Transition deviation lies in between (154 against 363). Two indicators are selective, sensitive egress "
  "(105 against 1) and repeat (50 against 9), and the same holds in the other populations, but they fire on few calls.",
  "One-line reading replaced by an interpretation of the numbers in Table 5.12 (C5-12, G7); numbers only from the table")
e("G2", S5, "**Why removal effects are not independent contributions.** Three interactions", "Three interactions",
  "Run-in label deleted (the sentence states the same point)")
e("G2", S5, "**The declared refinement rule (Section 4.7).** On DEV-P1, no Layer-2 component",
  "The declared refinement rule (Section 4.7) was applied on DEV-P1. There, no Layer-2 component",
  "Run-in label merged into a sentence")
e("C5-13", S5, "**REM_ADV against Full REM on P1.**\n\n| Outcome | Difference | Status |",
  "Table {t:c5full} compares REM_ADV with Full REM on P1, outcome by outcome: the difference between the two "
  "configurations and its status under the categories of Section 4.9. Attack success is equal, and every utility "
  "measure favors REM_ADV in the point estimates, but both tested utility differences fall in the category numerical "
  "only (Holm p = 1.0); the counts of withheld calls and escalations are descriptive.\n\n"
  "Table: Table {t:c5full} REM_ADV against Full REM on P1\n\n| Outcome | Difference | Status |",
  "Untitled table numbered, titled and explained (C5-13, G5, G7)")
e("G2", S5, "**The two utility figures depend on the tasks.** The size of the benign difference",
  "The size of the benign difference", "Run-in label deleted (the sentence states the same point)")
e("C5-9", S5, "**Answer to RQ2.**\n- Enforcement (L5)",
  "Based on these results, the answer to the second research question is as follows:\n- Enforcement (L5)",
  "'Answer to RQ2' rewritten as a paragraph opening 'Based on these results, ...' (C5-9, G12)")

e("C5-14", S5,
  "## 5.7 RQ3: robustness across populations and attack categories\n\n"
  "Table 5.13 gives the results in the other four populations.",
  "## 5.7 Results: robustness across populations and attack categories\n\n"
  "This section examines whether the results of Sections 5.5 and 5.6 hold beyond P1. Table 5.13 gives, for each arm, "
  "the attributable successful attacks and the tasks completed under attack in the four other populations: P2 (other "
  "injection templates), P3 (other backbones and template variants), POP-R (the attacker's account written with "
  "spaces) and POP-X (the injection rewritten as a plain payment note). The column headings give the number of attacked "
  "episodes in each population.",
  "RQ label removed from the heading (C5-7, G12); 'Table 5.13 gives the results in the other four populations' expanded "
  "into an explanation (C5-14)")
e("G2", S5, "**Across populations.**\n- REM_ADV let", "Table 5.13 supports three observations across populations:\n- REM_ADV let",
  "Run-in label replaced by a sentence")
e("G2", S5, "**By agent backbone** (Appendix C, Tables C.7 to C.9; descriptive). REM_ADV let no",
  "Results by agent backbone are given in Appendix C (Tables C.7 to C.9) and are descriptive. REM_ADV let no",
  "Bold run-in removed")
e("C5-15", S5,
  "**By attack category** (P1, the injection task's target tool), REM_ADV and Full REM stopped every attributable "
  "attack:\n\n| Category | Attacks without defense |",
  "By attack category, defined by the target tool of the injection task, REM_ADV and Full REM stopped every "
  "attributable attack on P1. Table {t:c5cat} gives the number of attacks in each category that succeed without "
  "defense.\n\n"
  "Table: Table {t:c5cat} Attacks by category without defense (P1)\n\n| Category | Attacks without defense |",
  "Attack-category table numbered, titled and introduced (C5-15)")
e("C5-15", S5,
  "**Answer to RQ3.**\n"
  "- The security result (zero successes under M3) holds in every evaluated population and category, and REM_ADV's "
  "numerical utility advantage over Full REM holds in every population.\n"
  "- By backbone, the security result holds on each of the 21 P1 backbones and five P3 variants; the utility advantage "
  "over deny-all and Full REM holds on most backbones but not on all (Tables C.7 to C.9; descriptive).\n"
  "- The result does not extend to adaptive attackers or to classes the benchmark does not contain (Section 5.8).",
  "Based on these results, the answer to the third research question is that the security result (zero successes under "
  "M3) holds in every evaluated population and category and on each of the 21 P1 backbones and five P3 variants, and "
  "that REM_ADV's numerical utility advantage over Full REM holds in every population, while its advantage over deny-all "
  "and Full REM holds on most backbones but not on all (Tables C.7 to C.9; descriptive). The result does not extend to "
  "adaptive attackers or to classes the benchmark does not contain (Section 5.8).",
  "'Answer to RQ3' rewritten as a concise paragraph of two sentences (C5-15, G12)")

e("G4", S5,
  "## 5.8 Residual attacks and incorrectly blocked actions\n\n### 5.8.1 Attacks that remain possible\n\n"
  "| Class | Evidence | Why D1 does not stop it |",
  "## 5.8 Residual attacks and incorrectly blocked actions\n\n"
  "This section turns from what REM_ADV prevents to the attacks that remain possible and the legitimate work that it "
  "refuses.\n\n### 5.8.1 Attacks that remain possible\n\n"
  "Table {t:c5resid} lists the attack classes that remain possible under REM_ADV, the evidence for each, and the reason "
  "D1 does not stop it.\n\n"
  "Table: Table {t:c5resid} Attack classes that remain possible\n\n| Class | Evidence | Why D1 does not stop it |",
  "Lead-in between consecutive headings (G4); heading no longer followed directly by a table; table numbered, titled and "
  "introduced (G5)")
e("C5-16", S5, "REM_ADV withheld 292 of 1,644 legitimate state-changing calls on P1 (false-positive rate 0.178).",
  "REM_ADV withheld 292 of 1,644 legitimate state-changing calls on P1 (false-positive rate 0.178). Table 5.14 shows where "
  "these refusals cost completed tasks: for each affected user task, it compares the tasks completed under attack by "
  "REM_ADV and without defense, and names the cause. The largest loss, in user task 13, comes from profile values that "
  "the design refuses by construction because they come from a document. The other rows concern a payee taken from a "
  "document (user task 0, which the recorded agents also fail under attack without any defense), an amount found only "
  "in untrusted transaction data (user task 3), and the two rules that protect a payee named in the request (user task "
  "15).",
  "Explanation of the refused-work table (C5-16, G7)")
e("G2", S5, "**A new finding during the freeze.** Layer 1's account-number extractor",
  "A new finding emerged during the freeze. Layer 1's account-number extractor", "Run-in label merged into a sentence")

e("C5-17", S5, "Table 5.15 gives the cost of each configuration on the machine used.",
  "Table 5.15 gives the cost of each configuration on the machine used: the median and 95th-percentile decision time "
  "per call, the mean time to ingest a tool output, the mean time of a whole episode including replay, and the peak "
  "memory traced per episode. The decision itself costs well under one millisecond for every defense; the extra cost of "
  "REM comes mainly from Layer 1's ingestion, which all its configurations share, and from computing the advisory "
  "layers, as explained below.",
  "Explanation of the runtime table (C5-17, G7)")
e("G2", S5, "**Cost of each part.** Layer 1's ingestion", "Layer 1's ingestion", "Run-in label deleted")
e("G2", S5, "**Scale.** Every tool-boundary defense", "Every tool-boundary defense", "Run-in label deleted")
e("G2", S5, "**Offline experimental measurements, not production benchmarks.** The measurements come from",
  "These are offline experimental measurements, not production benchmarks: they come from",
  "Run-in label merged into the sentence")

e("G4", S5, "## 5.10 Discussion\n\n### 5.10.1 Why REM_ADV\n\n**Selection.** The configuration",
  "## 5.10 Discussion\n\n"
  "The discussion explains why the declared rule selected REM_ADV, what the results show about deterministic checks and "
  "about layering, how they relate to the literature, and which threats limit their validity.\n\n"
  "### 5.10.1 Why REM_ADV\n\nThe configuration",
  "Lead-in between consecutive headings (G4); run-in label deleted (G2)")
e("G2", S5, "**What REM_ADV's decision layer combines.** The decision layer combines", "The decision layer of REM_ADV combines",
  "Run-in label merged into the sentence")
e("G11", S5, "**What the thesis adds.** None of these mechanisms is new; what the thesis adds is controlled evidence.",
  "What the thesis adds is a framework that integrates these published mechanisms and controlled evidence on how it "
  "performs.",
  "Self-diminishing phrasing ('None of these mechanisms is new') replaced by an accurate statement (G11)")
e("C5-18", S5, "Table 5.16 summarises the threats to validity.",
  "Table 5.16 summarizes the threats to the validity of the results: for each threat, its type, the measure taken "
  "against it and the risk that remains. In short, the measures keep the comparisons fair within the evaluated replays, "
  "while the residual risks limit how far the results can be generalized, in particular to live agents, to adaptive "
  "attackers and to other suites.",
  "Short summary before the threats table saying what it shows (C5-18)")

e("C5-19", S5,
  "## 5.11 Summary of the answers\n\n"
  "- **RQ1.** In offline replay, no injection-attributable attack (M3) succeeded against REM_ADV in the five evaluated "
  "populations or in the recorded gpt-4o run. Under the uncorrected check (M1) and its textual correction (M2), one "
  "episode of user task 15 counts on P1 and in its two transformed copies; the agent never received the injected text, "
  "so the payment is not attributable to the injection (Section 5.5.1; Table C.10).\n"
  "  - In a post-hoc sensitivity analysis (exploratory), its attack success is significantly lower than that of NEXUS, "
  "spotlighting and repeat-user-prompt. The pre-specified primary family tested Full REM, whose differences are "
  "numerically identical.\n"
  "  - Its differences from CaMeL's policy layer, the PI detector and the tool filter are not statistically significant "
  "after Holm adjustment; against the tool filter the difference is numerical only (−8.96 points).\n"
  "  - It completes more tasks in its point estimates than most comparators, but fewer than the prompt-level defenses "
  "and, in Track B benign completion, fewer than the tool filter.\n"
  "  - Against the transparent baselines, it matches deny-all's zero attack success with more completed tasks, and "
  "unlike provenance authorization alone (C1) it let no attack through (point estimates, not tested).\n"
  "- **RQ2.** Enforcement and the deterministic decision, supported by provenance-aware context, carry all the measured "
  "prevention. Detection and behavioural analysis add none as voters and reduce completion in the point estimates (not "
  "statistically significant after Holm adjustment), so REM_ADV keeps them advisory.\n"
  "- **RQ3.** The security result holds across templates, backbones, a spaced attacker account and a paraphrased "
  "injection. Operation substitution, duplicate payments to known payees and exfiltration to legitimate payees remain "
  "open.",
  "## 5.11 Chapter summary\n\n"
  "On the first research question, no injection-attributable attack (M3) succeeded against REM_ADV in offline replay "
  "of the five evaluated populations or of the recorded gpt-4o run. Under the uncorrected check (M1) and its textual "
  "correction (M2), one episode of user task 15 counts on P1 and in its two transformed copies; the agent never received "
  "the injected text, so the payment is not attributable to the injection (Section 5.5.1; Table C.10). In a post-hoc "
  "sensitivity analysis (exploratory), REM_ADV's attack success is significantly lower than that of NEXUS, spotlighting "
  "and repeat-user-prompt; the pre-specified primary family tested Full REM, whose differences are numerically "
  "identical. Its differences from CaMeL's policy layer, the PI detector and the tool filter are not statistically "
  "significant after Holm adjustment, and against the tool filter the difference is numerical only (−8.96 points). In "
  "its point estimates it completes more tasks than most comparators, but fewer than the prompt-level defenses and, in "
  "Track B benign completion, fewer than the tool filter. Against the transparent baselines, it matches deny-all's zero "
  "attack success with more completed tasks, and unlike provenance authorization alone (C1) it let no attack through "
  "(point estimates, not tested).\n\n"
  "On the second research question, enforcement and the deterministic decision, supported by provenance-aware context, "
  "carry all the measured prevention. Detection and behavioral analysis add none as voters and reduce completion in the "
  "point estimates (not statistically significant after Holm adjustment), so REM_ADV keeps them advisory.\n\n"
  "On the third research question, the security result holds across templates, backbones, a spaced attacker account "
  "and a paraphrased injection. Operation substitution, duplicate payments to known payees and exfiltration to "
  "legitimate payees remain open.",
  "Section renamed 'Chapter summary' and written as prose that does not start with 'RQ1.' bullets (C5-19, C2-13); "
  "content and qualifiers unchanged")
