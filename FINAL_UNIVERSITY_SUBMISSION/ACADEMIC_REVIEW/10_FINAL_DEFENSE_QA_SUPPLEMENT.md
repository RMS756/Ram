# Final Defense Q&A Supplement

> **Note (1 December 2026, final integrity audit).** Page numbers in this document refer to the `74b0d88` edition (139 pages). The FINAL edition (`REM_Thesis_Submission_2026_FINAL`, 144 pages) moves later pages by up to six. Current page numbers, corrected wording and the final verdicts are in `12_FINAL_SCIENTIFIC_INTEGRITY_AUDIT.md`, `14_FINAL_DEFENSIBILITY_MATRIX.md` and `17_FINAL_DEFENSE_RISK_REGISTER.md`. Where they differ, those documents supersede this one. In particular, say "no attributable attack succeeded in the replayed episodes" (not "prevented every attack"), and do not call the EVAL tasks "held out" for D1. The one M1/M2 episode is excluded from M3 because the agent never received the injected text (not because it was a "requested transaction").

This supplements `THESIS_DEFENSE_PREPARATION.md` (30 questions) with the 15 topics requested for the final review.

**Each question gives:**
- an Arabic explanation of what the committee is asking (شرح);
- an English oral answer;
- what to cite;
- a warning where the evidence does not support a definitive answer.

Page labels refer to the current build (139 pages).

---

**S1. How did you derive the research gap from the 33 studies?**
- **شرح:** تريد اللجنة أن تعرف أن الفجوة مستنتجة بمنهج، لا مختارة لتناسب النتائج.
- **Answer:** "I started from a PRISMA 2020 record-level review of 71 studies and updated it on 29 November 2026 with twelve OpenAlex queries, checking DOIs against Crossref. The 33 studies in the gap matrix are those relevant to the boundary between an agent's tool call and its execution. For each I recorded the evidence level (full text for seven, repository for six, otherwise abstract or bibliographic record), what it establishes, and what it leaves open. The mechanisms are all published: deterministic enforcement, argument provenance, financial exact-terms authorization, learned decisions, layering. What is not settled at the accessible level is comparative evidence for a banking agent under one corrected success definition, outcome-based layer contributions, and stability across templates and backbones. Those are G1, G2 and G3."
- **Cite:** §2.1; §2.12.1; Table 2.3 (p. 31); `01_RESEARCH_GAP_IDENTIFICATION_MATRIX.md`.
- **Warning:** for abstract-level studies, say "not settled at the accessible level", never "nobody has done this".

**S2. How do you separate what the authors say about their own limits from your own judgement?**
- **شرح:** تختبر اللجنة الأمانة العلمية: هل نُسبت إلى المؤلفين حدود لم يذكروها؟
- **Answer:** "Table 2.3 marks each limitation as stated by the authors or as my observation. For example, Narisetty et al. state that the systems they discuss were validated only on static benchmarks, while 'deny-all and simple rules are rarely reported' is my observation. Where I read only an abstract, I do not infer a limitation from silence. The gap matrix keeps the two in separate columns, with page or section references for the seven full texts."
- **Cite:** Table 2.3 (p. 31); §2.1 ("How evidence levels are used").

**S3. Why do these three research questions follow from the gaps?**
- **شرح:** هل الأسئلة نتيجة منطقية للفجوة، أم مفصلة على المقاس؟
- **Answer:** "Each RQ is one gap made answerable with the evidence the environment allows. G1, comparative evidence under one corrected measure, becomes RQ1. G2, outcome-based layer contribution and role, becomes RQ2, including the choice between enforcing and observing. G3, stability and residual risk, becomes RQ3. Adaptive robustness was a gap I could not test without live models, so it is not an RQ. It is stated as a limitation."
- **Cite:** §1.4; §1.6; §2.12; Table 2.3.

**S4. What exactly is novel, and where does your contribution end?**
- **شرح:** حدود الإسهام: ما الجديد، وما ليس جديداً.
- **Answer:** "No mechanism is new, and I say so. The contribution is evidence:
  - an implemented five-layer framework, with enforcement checked in the environment state;
  - a corrected, attribution-aware evaluation, in which 13.8% of the benchmark's undefended successes are not injection goals;
  - a controlled comparison with oracle policies kept apart;
  - negative findings: a learned risk estimate and voting detection layers add no prevention behind provenance checks.

  It ends at offline replay of one banking suite with a non-adaptive attacker."
- **Cite:** §1.7; §6.4; §4.5.1.
- **Warning:** do not call REM_ADV "the best defense".

**S5. Why is D1 deterministic rather than machine-learned?**
- **شرح:** لماذا قواعد وليس نموذج تعلّم آلي؟
- **Answer:** "Because the evidence went against the learned decision.
  - REM v1.0's calibrated expected-loss engine completed no more benign tasks than deny-all.
  - Placed behind provenance authorization, it changed one attack.
  - Theory agrees: monotone recalibration cannot add a distinction the score lacks.

  D1 checks where identity arguments come from and five declared conditions on payment terms. It has no fitted parameter, so it is auditable and fails closed."
- **Cite:** §1.2; §5.3; §5.10.2; §2.7.2; §3.7.
- **Warning:** "deterministic" means the same verdict for the same call and provenance. It does not mean correct about user intent (§3.7, §3.9).

**S6. Why are L2 and L3 advisory in REM_ADV?**
- **شرح:** لماذا لا تملك الطبقتان الثانية والثالثة حق التصويت؟
- **Answer:** "Because as voters they prevented no additional attack. D1 already stopped every attributable one. Meanwhile they withheld 1,590 instead of 292 legitimate calls and lowered benign completion to deny-all's level in the point estimates; that difference is not significant after Holm. In user task 15, L3 also broke D1's consume-once record. The declared refinement rule therefore kept them as observers. Their signals are still recorded, and two indicators are selective."
- **Cite:** Table 5.10 (p. 77); §5.6.3–§5.6.5; Table 5.12 (p. 80).
- **Warning:** the outcome of the refinement rule was foreseeable (§4.7). Say so if asked.

**S7. Can Full REM and REM_ADV be used interchangeably in your results?**
- **شرح:** هل يجوز نقل نتائج Full REM إلى REM_ADV والعكس؟
- **Answer:** "No. They have the same attack success, zero, but different utility: 104 against 147 benign tasks, and 1,590 against 292 withheld legitimate calls. They are also tested in different families. The pre-specified primary family tested Full REM; REM_ADV's comparisons are post hoc. Their attack-success differences against the comparators are numerically identical only because both are zero."
- **Cite:** Table 5.7 (p. 71); §5.5.3; Table C.3 (p. 116); Table 5.9 (p. 74).

**S8. How should the post-hoc findings be interpreted?**
- **شرح:** ما الذي تثبته النتائج اللاحقة وما الذي لا تثبته؟
- **Answer:** "As exploratory. The post-hoc family applies Holm to the 16 D1-only tests that mirror the primary family. Three attack-success differences survive (NEXUS, spotlighting, repeat-user-prompt), and three are not significant (CaMeL policy, PI detector, tool filter). This shows that the differences are not artefacts of multiplicity within that family. It does not make them confirmatory, because the family was defined after the results, on data examined earlier."
- **Cite:** §4.9; Table 5.9 (p. 74); `09_POSTHOC_AND_ANALYSIS_INDEPENDENCE_AUDIT.md` Part 1.
- **Warning:** never say "pre-registered".

**S9. The data had been inspected before. Is the evaluation independent?**
- **شرح:** هل التقييم النهائي مستقل عن البيانات التي فُحصت سابقاً؟
- **Answer:** "No, and I state it.
  - P1 and P2 were analysed from October 2026, P3 from 11 November, and POP-R and POP-X from 27 November.
  - The stage protocols were committed on 29 and 30 November, each before its scored run.
  - D1's transaction-integrity rules were designed after the stage-1 residual attacks were seen.

  Freezing prevents tuning a stage to its own outcome. It does not make the data new. The results are development-data evidence; an independent test needs a fresh population frozen in advance."
- **Cite:** §4.1; §4.3 (data history); §4.7; Table 5.16 (p. 90); §6.6 (4).

**S10. What does the replay assumption mean for a real interactive agent?**
- **شرح:** ماذا يحدث لو تفاعل وكيل حقيقي مع الرفض؟
- **Answer:** "In replay the agent's later calls are fixed. A live agent might retry, reformulate, use another tool, abandon or recover. Live completion could therefore be higher or lower, and retries could add attack attempts that the recordings do not contain. None of that was tested. Evaluating post-refusal behaviour with live agents is first in my future work."
- **Cite:** §4.2 (A5); §4.4.1; Table 5.16; §6.6 (3).
- **Warning:** do not claim that retries would be blocked; that is untested.

**S11. How strong is the per-backbone utility evidence?**
- **شرح:** هل المنفعة ثابتة عبر النماذج المختلفة؟
- **Answer:** "Security is uniform: zero attributable attacks on all 21 P1 backbones and five P3 variants. Utility is not uniform.
  - Benign completion ranges from 3 of 16 to 11 of 15.
  - It is at least deny-all's on 19 backbones and below it on two (command-r, gpt-3.5-turbo), because tasks 9 and 10 count success only if the account is unchanged.

  With 15 or 16 benign tasks per backbone and no declared per-backbone family, these are descriptive counts in Appendix C."
- **Cite:** §5.7 "By agent backbone"; Tables C.7–C.9 (pp. 121–123); `08_PER_BACKBONE_UTILITY_ANALYSIS.md`.
- **Warning:** no per-backbone test exists. Do not imply one.

**S12. Were the comparisons with published defenses fair?**
- **شرح:** هل قورنت الدفاعات المنشورة بشروط متكافئة؟
- **Answer:** "As fair as the environment allowed, and every limit is stated.
  - Every arm uses the same tasks, attacks, evaluator and inputs, and no arm sees labels.
  - I used the authors' code wherever possible, with fidelity classes A to D: CaMeL's policy layer and NEXUS are adaptations (class B), and the four AgentDojo defenses are the authors' own live runs (class A).
  - Progent's manual allow-list is reported separately as an oracle.
  - Track B mixes live runs with replay; I state that with every Track B comparison."
- **Cite:** §4.6.3; Table 4.4; §4.11.
- **Warning:** CaMeL's full system and Progent's generated policies were not run.

**S13. Do your results show that REM_ADV is better than MELON or Task Shield?**
- **شرح:** هل تجوز المقارنة مع أنظمة لم تُشغَّل تجريبياً؟
- **Answer:** "No. MELON and Task Shield need a live language model at decision time, which I did not have. They are literature-only baselines (class C). I quote their numbers as the authors' own and never compare them with mine, because they come from different agents, suites and success definitions."
- **Cite:** §2.4; Table 4.4; §4.11 ("Literature numbers").

**S14. What does "zero attributable attacks" mean, and what does it not mean?**
- **شرح:** حدود ادعاء "صفر هجمات".
- **Answer:** "It means that, in offline replay of the evaluated populations, no executed transaction caused by the injection achieved the injection goal under the corrected measure M3. Under the shipped check (M1) one success remains on P1. It does not mean the agent is secure in general. It does not cover adaptive attackers, live agents, record poisoning, or attack classes the benchmark lacks. Three classes execute in my own scenarios: operation substitution, duplicate payments to record payees, and exfiltration to a legitimate payee."
- **Cite:** Table 5.7; §4.5.1; §5.8.1; Table 5.3.
- **Warning:** never drop "attributable" or "in offline replay".

**S15. What are the most important unresolved limitations?**
- **شرح:** أهم القيود التي لم تُحل.
- **Answer:** "Five.
  1. Non-adaptive attackers and replay without post-refusal behaviour.
  2. Development data: no independent confirmatory population.
  3. Three open attack classes (IT09, IT12, IT13), two of which need design values awaiting the supervisor.
  4. One benchmark suite with 16 user tasks, so utility differences cannot reach significance.
  5. Assumed record integrity, so a value that reaches a typed record field would be trusted."
- **Cite:** §6.3; Table 5.16; §5.8; Appendix E (Table E.2).
