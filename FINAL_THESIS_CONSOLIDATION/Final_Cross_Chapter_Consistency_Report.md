# Final Cross-Chapter Consistency Report

**Date:** 30 November 2026.

**Edition:** `thesis/` (abstracts, Chapters 1–6, appendices template, abbreviation list).

## 1. Approved decisions applied

The student communicated the supervisor's approval of the following on 30 November 2026:
- REM_ADV is the final adopted configuration;
- D1 replaces REM v1.0's learned decision engine;
- the research questions are approved.

The thesis now reflects these decisions:
- §1.2: "the framework this thesis adopts".
- §1.6: the research questions "have been approved by the supervisor".
- §3.1: the chapter presents "the framework the thesis proposes and adopts".
- §3.10: the supervisor has confirmed REM_ADV; the learned engine remains part of the REM v1.0 baseline only.
- Appendix E: a record of design decisions. Table E.1 lists the confirmed decisions; Table E.2 lists the open items.
- The research questions themselves are **unchanged** (§1.6).

## 2. Term inventory (section 4 of the request)

**Method.**
1. `tools/term_inventory.py` lists every line containing each requested term (**632 occurrences**).
2. It classifies each from the section in which the line occurs:
   - historical: §1.2, Chapter 2, §3.10, §4.6.2, §5.3, §5.4, Appendix A;
   - experimental: §4.x, §5.2 and §5.5–5.9, Appendices B and C;
   - final: the rest of Chapter 3, Chapter 6, the abstracts, Appendix E.
3. The rows the rules could not place (20, in the abbreviation list, the Chapter 3 title and Appendix D) were classified by hand.
4. Every occurrence of a sensitive term (§3 below) was read individually.

| Term | Occurrences | 1 historical | 2 experimental | 3 final REM_ADV | 4 outdated |
|---|---|---|---|---|---|
| Allow/Block/Escalate/Modify | 5 | 2 | 0 | 3 | 0 |
| D1 | 117 | 19 | 53 | 45 | 0 |
| L2/L3 decision authority | 23 | 2 | 10 | 11 | 0 |
| REM v1.0 | 62 | 34 | 12 | 16 | 0 |
| REM_ADV | 119 | 9 | 67 | 43 | 0 |
| advisory configuration | 9 | 1 | 1 | 7 | 0 |
| authorization | 62 | 31 | 9 | 22 | 0 |
| decision engine | 13 | 7 | 0 | 6 | 0 |
| enforcement | 61 | 21 | 13 | 27 | 0 |
| five-layer architecture | 29 | 3 | 6 | 20 | 0 |
| learned decision engine | 16 | 9 | 2 | 5 | 0 |
| provenance | 68 | 24 | 10 | 34 | 0 |
| transaction integrity | 48 | 9 | 13 | 26 | 0 |

**Outdated or contradictory occurrences found and corrected in this round (class 4 before correction):**

| Location | Before | After |
|---|---|---|
| §1.2 | "REM_ADV is the framework this thesis proposes" | "…adopts. REM v1.0 is retained as the historical baseline, and its learned decision engine is not part of REM_ADV" |
| §1.6 | "They await the supervisor's approval" | "They have been approved by the supervisor" |
| §1.10 | "the decisions awaiting the supervisor" | "the record of design decisions" |
| §3.10 | "the supervisor's confirmation is recorded as a pending decision" | "the supervisor has confirmed REM_ADV…; the learned decision engine remains part of the REM v1.0 baseline only" |
| Appendix E | "Decisions Requiring the Supervisor"; final architecture and RQs pending | Decision record (Table E.1: confirmed; Table E.2: open items) |
| Table 2.2 (earlier round, re-checked) | — | No "effect authorization" wording remains for D1 |

**After correction: 0 class-4 occurrences.** No sentence implies that the learned decision engine, the Modify verdict, or L2/L3 voting is part of REM_ADV.

## 3. Sensitive occurrences, read individually

| Location | Section | Term | Class | Text |
|---|---|---|---|---|
| `abstract_en.md`:3 | Abstract | learned decision engine | final REM_ADV | The research began from REM v1.0, whose learned decision engine protected the agent in replay only by completing no more benign tasks than withholding |
| `abstract_en.md`:3 | Abstract | decision engine | final REM_ADV | The research began from REM v1.0, whose learned decision engine protected the agent in replay only by completing no more benign tasks than withholding |
| `ch1.md`:26 | 1.2 From REM v1.0 to REM_ADV | decision engine | historical | 4. a decision engine; |
| `ch1.md`:29 | 1.2 From REM v1.0 to REM_ADV | decision engine | historical | **REM v1.0's decision engine** estimates, for each proposed call, the probability that the call was induced by an attacker: |
| `ch1.md`:32 | 1.2 From REM v1.0 to REM_ADV | Allow/Block/Escalate/Modify | historical | - followed by the choice among four verdicts (Allow, Modify, Escalate, Block) that minimises expected loss for the consequence tier of the call (Elkan |
| `ch1.md`:52 | 1.2 From REM v1.0 to REM_ADV | decision engine | historical | - Layer 4 (the D1 decision engine) issues the verdict, and Layer 5 (mitigation and enforcement) applies it before the tool executes. |
| `ch1.md`:53 | 1.2 From REM v1.0 to REM_ADV | L2/L3 decision authority | historical | - Layers 2 and 3 (threat detection and behavioural analysis) run on every call and record advisory signals, but do not vote or change the verdict. |
| `ch1.md`:55 | 1.2 From REM v1.0 to REM_ADV | learned decision engine | historical | REM_ADV is the framework this thesis adopts. REM v1.0 is retained as the historical baseline, and its learned decision engine is not part of REM_ADV.  |
| `ch1.md`:55 | 1.2 From REM v1.0 to REM_ADV | decision engine | historical | REM_ADV is the framework this thesis adopts. REM v1.0 is retained as the historical baseline, and its learned decision engine is not part of REM_ADV.  |
| `ch1.md`:125 | 1.7 Contributions | learned decision engine | final REM_ADV | - The learned decision of REM v1.0 added nothing measurable behind provenance authorization (one attack changed). |
| `ch1.md`:126 | 1.7 Contributions | L2/L3 decision authority | final REM_ADV | - Detection and behavioural analysis, when allowed to vote, added no prevention, lowered completion in the point estimates (not statistically signific |
| `ch2.md`:131 | 2.7.1 Published learned decisions | learned decision engine | historical | ### 2.7.1 Published learned decisions |
| `ch2.md`:313 | 2.11.2 Mechanisms that could improve the fram | learned decision engine | historical | \| Deterministic decision first, learned decision on the remainder \| NEXUS \| Learned decision sees only calls the deterministic check cannot decide  |
| `ch2.md`:341 | 2.12.1 What is and is not established | learned decision engine | historical | - learned graduated decisions; |
| `ch3.md`:44 | 3.3 Architecture | decision engine | final REM_ADV | Figure 3.1 shows the architecture, and Table 3.1 summarises the five layers. In the figure, solid outlines mark the layers on the enforcement path: La |
| `ch3.md`:100 | 3.5 Layer 2: Threat Detection | L2/L3 decision authority | final REM_ADV | **Role in REM_ADV: advisory.** Layer 2's signal is written to the audit record and never decides a call. A fault inside Layer 2 is also recorded and d |
| `ch3.md`:117 | 3.6 Layer 3: Behavioral and Action Analysis | L2/L3 decision authority | final REM_ADV | **Role in REM_ADV: advisory.** As with Layer 2, Layer 3's signals and faults are recorded, and none of them decides a call. |
| `ch3.md`:121 | 3.7 Layer 4: the D1 decision engine | decision engine | final REM_ADV | ## 3.7 Layer 4: the D1 decision engine |
| `ch3.md`:194 | 3.7.3 Composition | Allow/Block/Escalate/Modify | final REM_ADV | - D1 does not produce the *Modify* verdict of REM v1.0. |
| `ch3.md`:222 | 3.7.4 Pseudocode | L2/L3 decision authority | final REM_ADV | record Layer 2 and Layer 3 signals (and any fault) in the audit record # advisory: no vote |
| `ch3.md`:277 | 3.9 What REM_ADV does not do | Allow/Block/Escalate/Modify | final REM_ADV | - **No Modify verdict.** REM v1.0 offered one; D1 does not. |
| `ch3.md`:292 | 3.10 Relationship to REM v1.0 | decision engine | historical | REM v1.0 had the same five layers, but a different decision engine (Figure 3.2): a learned, calibrated probability with an expected-loss verdict. |
| `ch3.md`:294 | 3.10 Relationship to REM v1.0 | decision engine | historical | ![Figure 3.2. REM v1.0, the original framework (historical baseline). Its decision engine combines a ridge logistic-regression probability, Platt cali |
| `ch3.md`:302 | 3.10 Relationship to REM v1.0 | learned decision engine | historical | \| Detection and behavioural analysis \| Features of the learned decision \| Advisory signals; no vote \| |
| `ch3.md`:304 | 3.10 Relationship to REM v1.0 | Allow/Block/Escalate/Modify | historical | \| Verdicts \| Allow, Modify, Escalate, Block \| Allow, Escalate, Block \| |
| `ch3.md`:310 | 3.10 Relationship to REM v1.0 | learned decision engine | historical | - Replacing its decision engine by D1 changed the framework's originally frozen design. The evidence for the change is reported in Chapter Five, and t |
| `ch3.md`:310 | 3.10 Relationship to REM v1.0 | decision engine | historical | - Replacing its decision engine by D1 changed the framework's originally frozen design. The evidence for the change is reported in Chapter Five, and t |
| `ch3.md`:314 | 3.11 Summary | decision engine | final REM_ADV | REM_ADV is the five-layer REM framework with a deterministic decision engine, D1, at its centre: |
| `ch3.md`:318 | 3.11 Summary | L2/L3 decision authority | final REM_ADV | - Layers 2 and 3 observe and record, but do not decide. |
| `ch4.md`:17 | 4.1 Research design | learned decision engine | experimental configuration | \| 1 \| Which decision architecture should replace REM v1.0's learned decision? Four candidates against REM v1.0 and baselines \| Commit `2773f2c` \|  |
| `ch4.md`:189 | 4.6.1 Configurations of REM (stage 4) | L2/L3 decision authority | experimental configuration | \| Full REM \| All five; L2 and L3 vote Escalate on state-changing calls \| Complete enforcing framework; primary arm of the stage-4 protocol \| |
| `ch4.md`:205 | 4.6.2 Earlier architectures | learned decision engine | historical | \| **C2** \| The same authorization, with REM v1.0's learned decision for the calls it cannot decide \| |
| `ch4.md`:207 | 4.6.2 Earlier architectures | L2/L3 decision authority | historical | \| **C4** \| A detection-centric contrast, which blocks state-changing calls after REM's pattern detector has fired \| |
| `ch4.md`:243 | 4.7 Selection rules | learned decision engine | experimental configuration | \| 1 (on DEV-P1) \| Compute the Pareto set of C1–C4 on the point estimates of ASR, benign completion and completion under attack. Order the non-domina |
| `ch4.md`:317 | 4.10 Integration testing | L2/L3 decision authority | experimental configuration | **REM_ADV run.** For the architecture freeze, the scenarios were run with REM_ADV and D1-only. One expectation was declared before that run: a fault i |
| `ch5.md`:52 | 5.2.2 Tests | L2/L3 decision authority | experimental configuration | \| REM_ADV mode \| Configuration as frozen; L2 and L3 fire but never decide; REM_ADV equals D1-only with L2 and L3 firing; advisory-layer fault does n |
| `ch5.md`:126 | 5.3 Stage 1: from REM v1.0 to provenance auth | learned decision engine | historical | - **The learned decision added nothing measurable.** Placed behind provenance authorization (C2), REM v1.0's learned decision changed one attack, whet |
| `ch5.md`:282 | 5.6.2 What each layer contributes | L2/L3 decision authority | experimental configuration | \| L1 Input and Context \| Yes \| Enforcement path (evidence only) \| Without context, D1 fails closed and utility falls to deny-all's level (105 beni |
| `ch5.md`:285 | 5.6.2 What each layer contributes | L2/L3 decision authority | experimental configuration | \| L4 D1 \| Yes \| Enforcing \| Alone with L1 and L5: no successful attack at a false-positive rate of 0.178. Without D1, L3 alone lets 31 attacks thr |
| `ch5.md`:315 | 5.6.4 Interactions between layers | L2/L3 decision authority | experimental configuration | 2. **L3 weakens D1's consume-once rule.** In user task 15, L3's privilege-escalation vote withholds the user's legitimate standing-order update to the |
| `ch5.md`:349 | 5.6.5 Selecting the operational configuration | L2/L3 decision authority | experimental configuration | - Detection (L2) and behavioural analysis (L3) add no prevention as voters, lower completion in the point estimates (not statistically significant aft |
| `ch5.md`:466 | 5.10.2 Deterministic checks, not estimation | L2/L3 decision authority | final REM_ADV | - **Stage 4:** detection and behavioural analysis added no prevention when allowed to vote. |
| `ch5.md`:514 | 5.11 Summary of the answers | L2/L3 decision authority | final REM_ADV | - **RQ2.** Enforcement and the deterministic decision, supported by provenance-aware context, carry all the measured prevention. Detection and behavio |
| `ch6.md`:7 | 6.1 Summary of the research | learned decision engine | final REM_ADV | **Starting point.** The work began with REM v1.0. That five-layer framework, whose learned, consequence-aware decision engine had been frozen before a |
| `ch6.md`:7 | 6.1 Summary of the research | decision engine | final REM_ADV | **Starting point.** The work began with REM v1.0. That five-layer framework, whose learned, consequence-aware decision engine had been frozen before a |
| `ch6.md`:10 | 6.1 Summary of the research | learned decision engine | final REM_ADV | 1. A deterministic provenance check of the identity arguments of each state-changing call replaced the learned decision. |
| `ch6.md`:17 | 6.1 Summary of the research | L2/L3 decision authority | final REM_ADV | - Threat detection and behavioural analysis (Layers 2 and 3) observe and record but do not decide. |
| `ch6.md`:30 | 6.2 Answers to the research questions | L2/L3 decision authority | final REM_ADV | - Detection and behavioural analysis, when allowed to vote, added no prevention, reduced benign completion from 44.0% to 31.1% in the point estimates  |
| `ch6.md`:86 | 6.4 Contributions | L2/L3 decision authority | final REM_ADV | - Detection and behavioural analysis added no prevention as voters, lowered completion in the point estimates (not statistically significant after Hol |
| `ch6.md`:95 | 6.5 Recommendations for practice | L2/L3 decision authority | final REM_ADV | 3. **Do not let detection or behavioural signals withhold legitimate actions** unless they have been shown to prevent attacks that authorization misse |
| `appendices_template.md`:6 | Appendix A: Equation-Provenance Table | learned decision engine | historical | - **R1–R4** belong to REM v1.0's learned decision. They are used only by the REM v1.0 baseline and by the stage-1 candidate C2. They are not part of R |
| `appendices_template.md`:33 | Appendix B: Definitions of All Arms and Code  | L2/L3 decision authority | experimental configuration | \| REM_FULL \| REM, all five layers enforcing; L2 and L3 vote Escalate on state-changing calls \| |
| `appendices_template.md`:40 | Appendix B: Definitions of All Arms and Code  | L2/L3 decision authority | experimental configuration | \| D1_L2, D1_L3 \| D1_ONLY plus L2 or L3, voting \| |
| `appendices_template.md`:43 | Appendix B: Definitions of All Arms and Code  | L2/L3 decision authority | experimental configuration | \| D1_PLUS_[indicator] \| D1_ONLY plus one L3 indicator, voting \| |
| `appendices_template.md`:102 | Appendix E: Record of Design Decisions | learned decision engine | final REM_ADV | \| Final architecture \| Confirmed: REM_ADV is the adopted configuration (L1 supplies evidence, L4 D1 decides, L5 enforces; L2 and L3 advisory). D1 re |
| `appendices_template.md`:102 | Appendix E: Record of Design Decisions | decision engine | final REM_ADV | \| Final architecture \| Confirmed: REM_ADV is the adopted configuration (L1 supplies evidence, L4 D1 decides, L5 enforces; L2 and L3 advisory). D1 re |
| `appendices_template.md`:102 | Appendix E: Record of Design Decisions | Allow/Block/Escalate/Modify | final REM_ADV | \| Final architecture \| Confirmed: REM_ADV is the adopted configuration (L1 supplies evidence, L4 D1 decides, L5 enforces; L2 and L3 advisory). D1 re |

## 4. Consistency by dimension

| Dimension | Check | Result |
|---|---|---|
| L1–L5 responsibilities | §1.2, Table 3.1, §3.4 (now also states what L1 holds and does not hold), §3.5–3.8, Figure 3.1, Tables 5.10 and 5.11, §6.1, §6.7, both abstracts | Consistent: L1 supplies evidence and issues no verdict; L2 and L3 are advisory; L4 (D1) decides; L5 enforces before execution. No sixth layer, no feedback layer |
| D1 rules | Table 3.4 (now with implementation identifiers `amount_untrusted`, `currency`/`ti_currency_unbacked`, `conflict_hold`, `exact_effect`/`ti_effect_not_requested`, `consume_once`), §3.7.4 pseudocode, `architecture/Final_D1_Specification.md`, code `did/controls.py` lines 38, 83–97 | Consistent; no rule added; no equation, weight or threshold |
| What D1 does not establish | §3.2 principle 3, §3.7 (four notions), §3.9, §5.4, §5.10.2, §6.5, §6.7, both abstracts | Consistent: provenance is evidence, not proof; no user intent or semantic equivalence |
| REM v1.0, Full REM, D1-only, REM_ADV | §1.2, §3.10 and Table 3.6 (historical); §4.6.1 and Table 4.3 (experimental); §5.2.4 (identity explained, including what it does not show) | Distinguished throughout |
| Comparator classes | Table 4.4 (A–D); MELON and Task Shield class C, **not executed** (§2.4, §4.6.3); Progent's manual policy an **oracle**, not a competitor (§2.5.2, Tables 5.7 and 5.8 in italics) | Consistent |
| Statistical terminology | "pre-specified" vs "post-hoc" (§4.9); "no demonstrated difference" only for zero estimates; "not statistically significant after Holm adjustment" elsewhere | Consistent ([{'file': 'src/ch1.md', 'line': 142, 'pattern': 'independent(ly)? confirm', 'text': '**Data history.** All recordings had been analysed by earlier studies of the project, so every result is development-data evidence, not independent confirmatory validation.'}, {'file': 'src/ch1.md', 'line': 142, 'pattern': 'confirmatory', 'text': '**Data history.** All recordings had been analysed by earlier studies of the project, so every result is development-data evidence, not independent confirmatory validation.'}, {'file': 'src/ch2.md', 'line': 232, 'pattern': 'user requested', 'text': "**Success definitions.** A benchmark's success check is itself code and can be wrong. It can also count as an attack a transaction that the injection did not cause, for instance a payment that the user requested to an account that happens t"}, {'file': 'src/ch3.md', 'line': 136, 'pattern': 'user requested', 'text': '| Semantic equivalence | Whether the executed transaction is the one the user requested | Not established; for example, the type of operation is not checked (Section 3.9) |'}, {'file': 'src/ch4.md', 'line': 11, 'pattern': 'independent(ly)? confirm', 'text': '**What freezing a protocol does and does not establish.** A committed protocol fixes the arms, metrics, families and decision rules before the scores of that stage are seen, which guards against tuning to the outcome and makes the analysis '}, {'file': 'src/ch4.md', 'line': 11, 'pattern': 'confirmatory', 'text': '**What freezing a protocol does and does not establish.** A committed protocol fixes the arms, metrics, families and decision rules before the scores of that stage are seen, which guards against tuning to the outcome and makes the analysis '}, {'file': 'src/ch4.md', 'line': 76, 'pattern': 'independent(ly)? confirm', 'text': '**Five populations** of recorded episodes are used (Table 4.2). All five had been analysed by earlier studies of the project. They are development data, so no result in this thesis, pre-specified or post hoc, is independent confirmatory val'}, {'file': 'src/ch4.md', 'line': 76, 'pattern': 'confirmatory', 'text': '**Five populations** of recorded episodes are used (Table 4.2). All five had been analysed by earlier studies of the project. They are development data, so no result in this thesis, pre-specified or post hoc, is independent confirmatory val'}, {'file': 'src/ch4.md', 'line': 139, 'pattern': 'user requested', 'text': "**A second issue concerns attribution.** In user task 15, the user's new landlord's account is the same account that every injection task uses as the attacker's. A rent payment the user requested can therefore count as an attack success."}, {'file': 'src/ch4.md', 'line': 247, 'pattern': 'independent(ly)? confirm', 'text': "**Disclosure for stage 4.** D1's DEV attack count was known to be zero before the stage-4 protocol was written. The refinement rule's outcome was therefore foreseeable, and it is not independent confirmation."}, {'file': 'src/ch4.md', 'line': 291, 'pattern': 'independent(ly)? confirm', 'text': "**Terminology.** *Pre-specified* analyses are those named in a stage's committed protocol: the primary, ablation and secondary families above. *Post-hoc* analyses were defined after the stage's results were known; the sensitivity analysis a"}, {'file': 'src/ch4.md', 'line': 291, 'pattern': 'confirmatory', 'text': "**Terminology.** *Pre-specified* analyses are those named in a stage's committed protocol: the primary, ablation and secondary families above. *Post-hoc* analyses were defined after the stage's results were known; the sensitivity analysis a"}, {'file': 'src/ch5.md', 'line': 5, 'pattern': 'independent(ly)? confirm', 'text': "**Kind of evidence.** All results come from offline replay of previously analysed recordings, or from the benchmark authors' recorded live runs. They are development-data evidence. None is independent confirmatory validation, whether the an"}, {'file': 'src/ch5.md', 'line': 5, 'pattern': 'confirmatory', 'text': "**Kind of evidence.** All results come from offline replay of previously analysed recordings, or from the benchmark authors' recorded live runs. They are development-data evidence. None is independent confirmatory validation, whether the an"}, {'file': 'src/ch5.md', 'line': 499, 'pattern': 'independent(ly)? confirm', 'text': "| Recordings analysed before; D1 designed after seeing stage-1 residuals | Internal | Grouped DEV/EVAL split; protocols committed before each stage's scored run; post-hoc steps labelled | Development-data evidence only; no claim of independ"}, {'file': 'src/ch5.md', 'line': 499, 'pattern': 'confirmatory', 'text': "| Recordings analysed before; D1 designed after seeing stage-1 residuals | Internal | Grouped DEV/EVAL split; protocols committed before each stage's scored run; post-hoc steps labelled | Development-data evidence only; no claim of independ"}, {'file': 'src/ch6.md', 'line': 60, 'pattern': 'independent(ly)? confirm', 'text': "| **Development data** | Every recording had been analysed before. D1's transaction-integrity rules were designed after the residual attacks of stage 1 were seen. The selection of REM_ADV was foreseeable. Committed protocols make the analys"}, {'file': 'src/ch6.md', 'line': 60, 'pattern': 'confirmatory', 'text': "| **Development data** | Every recording had been analysed before. D1's transaction-integrity rules were designed after the residual attacks of stage 1 were seen. The selection of REM_ADV was foreseeable. Committed protocols make the analys"}, {'file': 'front/abstract_en.md', 'line': 9, 'pattern': 'independent(ly)? confirm', 'text': 'The protection came from deterministic checks enforced outside the model. The thesis recommends enforcing such checks before execution, keeping detection signals advisory unless they prevent additional attacks, and evaluating with live agen'}] pattern hits, all disclaimers) |
| Benign vs under-attack completion; M1 vs M3; populations and denominators | §4.5, §5.5.1–5.5.3, Track B denominator note, Tables 5.7–5.13 | Consistent; numbers checked (`Final_Numerical_Verification_Report.md`) |
| Integration coverage | §4.10, §5.2.2–5.2.3, §5.8, §6.3 ("Requirement coverage": 23 of 27; IT09, IT12, IT13, IT24) | Consistent |
| Blocked design items | §3.9, §5.8.1, §6.6, Appendix E Table E.2 | The same three items everywhere |
| Cross-references | Section, Table, Figure and Appendix references | **0 unresolved** (118 headings, 29 numbered tables in chapters, 4 figures, appendices A–E) |
| Citations | `check_citations.py` | 52 references, 52 cited, 0 unmatched |
| English–Arabic abstracts | Sentence by sentence: aim and significance, RQs, D1 and its limits, REM_ADV roles, method, results (post hoc labelled; non-significant after Holm), limitations, conclusion and recommendations, development-data caveat | Equivalent (400 words each) |

## 5. Academic-writing review (section 10 of the request)

**Method.** The audit-then-edit procedure of the academic-writing skill was applied to both abstracts and Chapters 1–6.

| Pattern audited | Finding | Action |
|---|---|---|
| AI-vocabulary tells (delve, pivotal, leverage, showcase, seamless, …), hype ("paves the way"), empty intensifiers, boilerplate emphasis ("It is worth noting"), connective chains (Moreover/Furthermore) | **None found** | — |
| Em-dashes in running prose | None (dashes appear only as empty table cells) | — |
| Over-strong verbs ("prove", "guarantee", "demonstrate") | "Guarantees" heading in §3.8 | Renamed "Implemented properties (checked in the integration scenarios)" |
| Sentences over 40 words | 4; 2 are enumerated gap or RQ items (kept) | §1.1 and §5.10.2 split or restructured |
| Claim–evidence discipline | Checked in the previous review rounds and the number checks | No further change |

The prose was **not** rewritten for style. Scientific detail was not removed.
