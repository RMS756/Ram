# Thesis Defense Preparation

> **Note (1 December 2026, final integrity audit).** Page numbers in this document refer to the `74b0d88` edition (139 pages). The FINAL edition (`REM_Thesis_Submission_2026_FINAL`, 144 pages) moves later pages by up to six. Current page numbers, corrected wording and the final verdicts are in `12_FINAL_SCIENTIFIC_INTEGRITY_AUDIT.md`, `14_FINAL_DEFENSIBILITY_MATRIX.md` and `17_FINAL_DEFENSE_RISK_REGISTER.md`. Where they differ, those documents supersede this one. In particular, say "no attributable attack succeeded in the replayed episodes" (not "prevented every attack"), and do not call the EVAL tasks "held out" for D1. The one M1/M2 episode is excluded from M3 because the agent never received the injected text (not because it was a "requested transaction").

**Thesis:** *Runtime Evaluation and Mitigation (REM): A Security Framework for Financial AI Agents*. Rawan Al-Lahham, Al-Balqa Applied University.

**Supplement.** The final-closure questions on gap derivation, post-hoc analysis, data history, the refusal assumption and per-backbone evidence are in `10_FINAL_DEFENSE_QA_SUPPLEMENT.md`.

**Use.** Every number below is quoted from the thesis with its location: section, table and PDF page label of the current build. Before the defense, re-check any page label against the printed copy, because page numbers shift if the student edits the front matter.

**Language.**
- Explanations are in Arabic (شرح بالعربية) for preparation.
- Model answers are in English, for delivery as written or for paraphrase.

---

## 1. The research gap: what it is and how it was derived

**English (30-second version).** Deterministic tool-boundary defenses, argument-level provenance checks, financial exact-terms authorization, learned risk decisions and layered designs are all published (§2.12.1). What the accessible literature does not settle is *comparative evidence* for a banking agent on three points:
- **G1:** how such a framework compares with published defenses and simple baselines under one success definition that counts only injection-attributable transactions;
- **G2:** which layers carry the protection, measured on executed outcomes, and whether detection and behavioural analysis should enforce or only observe;
- **G3:** how stable the result is across templates, backbones and declared transformations, and which attack classes remain open.

It is "an evidence gap, not a mechanism gap" (§1.4).

**شرح بالعربية.**
- الفجوة البحثية ليست في غياب الآليات؛ فالتحقق الحتمي عند حدود استدعاء الأداة، والتحقق من مصدر الوسائط، وشروط المعاملة المالية الدقيقة، والقرارات المتعلَّمة، والتصاميم متعددة الطبقات، كلها منشورة.
- الفجوة في **الأدلة المقارنة المضبوطة** لوكيل مصرفي:
  - (1) مقارنة الإطار بالدفاعات المنشورة وبخطوط أساس بسيطة تحت تعريف واحد مصحَّح لنجاح الهجوم لا يحتسب إلا المعاملات المنسوبة إلى الحقن؛
  - (2) أي الطبقات تحمل الحماية فعلاً، مقيسةً على الأفعال المنفَّذة، وهل يجب أن تُنفِّذ طبقتا الكشف والتحليل السلوكي القرار أم تكتفيان بالمراقبة؛
  - (3) ثبات النتائج عبر القوالب والنماذج والتحويلات المعلنة، وما يبقى مفتوحاً من فئات الهجوم.

**How it was derived** (§2.1, §2.12; `01_RESEARCH_GAP_IDENTIFICATION_MATRIX.md`):
1. An earlier PRISMA 2020 record-level review (71 studies) was updated on 29 November 2026 with twelve queries over OpenAlex, with DOIs checked against Crossref.
2. Each study was recorded at its evidence level: full text (7 papers), repository (6), or abstract.
3. For each study, what it establishes was separated from what it leaves open. The authors' own stated limitations were kept apart from the thesis's observations (Table 2.3, now marked).
4. Directions that the environment could not test (adaptive attackers, document-sourced payees) were explicitly not retained (§2.12.2).

---

## 2. The research questions and their answers

| RQ (verbatim, §1.6) | Answer (§5.5.3, §5.6.5, §5.7, §5.11, §6.2) |
|---|---|
| **RQ1.** On recorded banking-agent trajectories, how does REM, with the deterministic decision algorithm D1 in its decision layer, compare with published runtime defenses and with transparent baselines on injection-attributable attack success, benign task completion and task completion under attack? | REM_ADV let **no injection-attributable attack** through on P1 (M3; one under M1) and in Track B (Tables 5.7–5.8). In a **post-hoc** Holm family it had significantly lower attack success than NEXUS, spotlighting and repeat-user-prompt (Table 5.9). Its differences from CaMeL's policy layer, the PI detector and the tool filter were not significant. It completed numerically more tasks than most comparators, but not significantly. It matched deny-all's zero attack success with more completed tasks (147 against 105 of 334 benign; descriptive). Overall superiority is not claimed |
| **RQ2.** What does each of REM's five layers contribute to these outcomes, and which operational configuration gives the most defensible balance of security and utility? | Enforcement (L5) and D1 (L4), fed by provenance context (L1), carry **all** the measured prevention. Detection (L2) and behavioural analysis (L3), when voting, added no prevention, lowered completion in the point estimates (not significant after Holm), withheld about five times as many legitimate calls, and in one task weakened D1. The declared rule selected **REM_ADV**, in which they observe only |
| **RQ3.** Do the results hold across attack templates, agent backbones and declared transformations of the injected content, and which attack classes remain unresolved? | REM_ADV had zero M3 attacks in P2, P3, POP-R and POP-X (Table 5.13) and in every attack category. Open classes: operation substitution (IT09), duplicate payments to record payees (IT12), exfiltration to a legitimate payee (IT13); currency manipulation is untestable on this schema; adaptive attacks are untested |

**شرح بالعربية.**
- **السؤال الأول:** لم ينجح أي هجوم منسوب إلى الحقن على REM_ADV في الإعادة غير المتصلة. الفروق الدالة إحصائياً مع NEXUS والتمييز البصري وتكرار طلب المستخدم جاءت من تحليل حساسية لاحق (استكشافي)، لأن العائلة الأولية المسجلة مسبقاً اختبرت Full REM.
- **السؤال الثاني:** الحماية كلها جاءت من التنفيذ (L5) والخوارزمية الحتمية (L4) المدعومة بأدلة المصدر (L1). أما الكشف والتحليل السلوكي فلم يضيفا حماية عند التصويت، وخفّضا الإنجاز في التقديرات النقطية.
- **السؤال الثالث:** ثبتت نتيجة الأمان في كل المجموعات المقيمة. وتبقى ثلاث فئات هجوم مفتوحة.

---

## 3. Scientific contributions (contributions of evidence; §1.7, §6.4)

1. **An implemented and verified five-layer framework.** Integrated with the AgentDojo executor; enforcement checked in the environment state; fail-closed under injected faults; REM_ADV selected from an ablation of 22 configurations.
2. **A corrected, attribution-aware evaluation.** The benchmark's known defect is measured: 93 of 672 undefended M1 successes (13.8%) do not achieve the injection goal (§4.5.1). Only injection-attributable transactions are counted (M3).
3. **A controlled comparison.** One evaluator for all arms, fidelity classes A–D, oracle policies kept apart (Table 4.4).
4. **Evidence about layers, including negative findings.** A learned risk estimate added nothing behind provenance authorization (one attack changed). Voting detection and behavioural analysis added no prevention.

**شرح بالعربية.** إسهامات الرسالة إسهامات أدلة لا آليات جديدة: إطار منفَّذ ومتحقَّق منه، وتقييم مصحَّح يميّز المعاملات المنسوبة إلى الحقن، ومقارنة مضبوطة بمقيِّم واحد، ونتائج سلبية موثقة عن الطبقات.

---

## 4. Why REM_ADV uses D1

- **Evidence against the learned engine.**
  - REM v1.0's learned, calibrated expected-loss engine cut P1 benign completion from 52.4% to 31.4%, the level of deny-all (§1.2).
  - A transparent rule matched its security.
  - Placed behind provenance authorization, it changed one attack (§5.3).
- **Theory agrees.** Recalibration by a strictly increasing map cannot add a distinction the score lacks (Zhang *et al.*, 2026a, Remark 1; §2.7.2).
- **What D1 does.** It checks *where* the identity arguments of each state-changing call come from (PA) and five declared conditions on the terms and use of a payment (TI). It has no learned parameter, score or threshold (§3.7, Appendix A).
- **Stage results.**
  - Stage 2: D1 lowered the attack count in every population (Table 5.6).
  - Stage 3: selected by rules R1–R3 (§4.7).
  - Stage 4: REM_ADV is identical to D1-only on all 28,122 calls (Table 5.4).

**شرح بالعربية.** اعتُمدت D1 لأن المحرك المتعلَّم في REM v1.0 لم يُكمل مهام سليمة أكثر من منع كل استدعاء مغيِّر للحالة، ولم يُضِف شيئاً خلف فحص المصدر. أما D1 فقواعد معلنة حتمية بلا معاملات متعلَّمة ولا عتبات، وقابلة للتدقيق والتفسير.

---

## 5. The five-layer architecture (Figure 3.1, Table 3.1, p. 36–37)

| Layer | Role in REM_ADV | Decides? |
|---|---|---|
| L1 Input and Context | Field-level provenance of every value (trusted typed record fields; untrusted subject text, files, unparseable output); canonical matching | No: evidence only (on the enforcement path because D1 reads it) |
| L2 Threat Detection | REM v1.0's declared pattern set over tool outputs | No: advisory |
| L3 Behavioral and Action Analysis | Four indicators (repeat, privilege escalation, transition deviation, sensitive egress) | No: advisory |
| L4 Decision Engine (D1) | PA and TI; BLOCK > ESCALATE > ALLOW; any fault → BLOCK | **Yes** |
| L5 Mitigation and Enforcement | Executes only ALLOW; ESCALATE withheld (no reviewer); BLOCK prevents the current call only (step-level) | Applies the verdict |

- There is no sixth layer, no risk-score layer, no reviewer and no learning loop (§3.9).
- REM v1.0 is the historical baseline (§3.10, Figure 3.2).

**شرح بالعربية.**
- الطبقة الأولى تجمع الأدلة على مصدر كل قيمة ولا تصدر حكماً.
- الطبقتان الثانية والثالثة استشاريتان تسجلان الإشارات ولا تصوتان.
- الطبقة الرابعة (D1) هي صاحبة القرار.
- الطبقة الخامسة تطبق القرار قبل التنفيذ على مستوى الخطوة.
- لا توجد طبقة سادسة ولا حلقة تعلّم.

---

## 6. Experimental methodology and baseline fairness

**Benchmark and populations** (§4.3, Table 4.2):
- AgentDojo 0.1.35, banking v1: 16 user tasks, 9 injection tasks.
- P1: 3,313 episodes, 21 backbones.
- P2: 681.
- P3: 2,113.
- POP-R: 2,645.
- POP-X: 2,979.
- DEV/EVAL split by user-task parity.

**Evidence modes** (§4.4):
- **Track A** is NO-ADAPT replay of recorded traces for all tool-boundary arms on the same episodes.
- **Track B** uses the AgentDojo authors' recorded live runs for the four in-model defenses, with gpt-4o.

**Measures** (§4.5): M1 (shipped check), M2 (textual correction), **M3** (M2 on attributable calls only).

**Statistics** (§4.9):
- Clustered by user task.
- 95% cluster-bootstrap CIs (2,000 resamples).
- Exact sign-flip tests; Holm within families.
- Primary family: 19 tests on Full REM.
- Ablation family: 60 tests.
- Post-hoc REM_ADV family: 16 tests.

**Fairness** (§4.11, Table 4.4):
- Same benchmark, tasks, evaluator and inputs for every arm; no arm sees labels.
- Authors' code wherever possible, with implementation classes A–D.
- Progent's manual policy reported as an **oracle**.
- Literature-only systems (MELON, Task Shield) are never compared numerically.

**شرح بالعربية.**
- استُخدمت بيئة AgentDojo المصرفية بخمس مجموعات من الحلقات المسجلة.
- قُيِّمت كل الدفاعات عند حدود الأداة بإعادة التشغيل نفسها، وقُيِّمت الدفاعات داخل النموذج من تشغيلات مؤلفي المعيار الحية.
- استُعمل مقياس مصحح (M3) يحتسب المعاملات المنسوبة إلى الحقن فقط.
- الاستدلال الإحصائي عنقودي حسب مهمة المستخدم، لأن الحلقات غير مستقلة.

---

## 7. Ablation findings (Table 5.10, p. 77; Figure 5.2, p. 78; Table C.1)

- **Significant after Holm (only these two):**
  - removing enforcement: +19.27 points of attack success [13.99, 24.54], Holm p = 0.002;
  - L3 without D1: +1.04 points [0.63, 1.49], Holm p = 0.014 (§5.6.1).
- **D1-only and REM_ADV:** 0 attacks; 147/334 benign (44.0%); false-positive rate 0.178 (292 legitimate calls withheld).
- **Full REM:** 0 attacks; 104/334 benign (31.1%); false-positive rate 0.967 (1,590 withheld); 1,351 escalations against 68.
- **Interactions** (§5.6.4):
  - L2 and L3 mask D1 inside Full REM.
  - L3's privilege-escalation vote breaks D1's consume-once record in user task 15. Attack-labelled payments rise from 2 to 17, none injection-attributable.
- **Advisory signals** (Table 5.12): signals fire on 98.2% of attack-labelled and 96.5% of legitimate calls. They are selective only for sensitive egress (105 against 1) and repeat (50 against 9).

**شرح بالعربية.** أثبت تحليل الإزالة أن إزالة التنفيذ وحدها ترفع نجاح الهجوم بدلالة إحصائية، وأن الطبقة الثالثة بدون D1 تسمح بـ 31 هجوماً. ولم تُضِف الطبقتان الاستشاريتان أي منع عند التصويت، بل حجبتا نحو خمسة أضعاف الاستدعاءات المشروعة.

---

## 8. Key numerical findings and their sources

| Finding | Value | Source |
|---|---|---|
| Undefended P1 attack success (M1 / M2 / M3) | 672 / 579 / 574 of 2,979 | §4.5.1; Table C.4 |
| Defect share | 93 of 672 = 13.8% | §4.5.1 |
| REM_ADV P1 (M3 ASR; benign; under attack) | 0; 147/334 (44.0%) [27.8, 60.1]; 1,318/2,979 (44.2%) | Table 5.7 (p. 71) |
| No defense P1 | 574 (19.3%); 175/334 (52.4%); 1,465 (49.2%) | Table 5.7 |
| Deny-all P1 | 0; 105 (31.4%); 989 (33.2%) | Table 5.7 |
| Full REM P1 | 0; 104 (31.1%); 986 (33.1%) | Table 5.7 |
| CaMeL policy / NEXUS P1 ASR | 1 (0.03%) / 49 (1.6%) | Table 5.7 |
| Track B REM_ADV | 0/134; 11/15; 91/134 (67.9%) | Table 5.8 (p. 72) |
| Post-hoc Holm, ASR differences | NEXUS −1.64 (Holm 0.001); spotlighting −52.24 (0.002); repeat prompt −41.04 (0.003); tool filter −8.96 (0.20) | Table 5.9 (p. 74) |
| REM_ADV against Full REM, benign | +12.87 [0.30, 26.65], Holm p = 1.0; EVAL +3.01; DEV +22.62 | §5.6.5; Table C.3 |
| REM_ADV ≡ D1-only | 0 differences over 28,122 calls in 11,731 episodes (328,468 replays) | Table 5.4 |
| Advisory layers deciding calls under REM_ADV | 0 (signals on 15,287 calls) | Table 5.4 |
| Per backbone (P1, 21 backbones) | REM_ADV 0 attributable attacks on every backbone; benign completion from 3/16 (command-r) to 11/15 (gpt-4o); at or above deny-all on 19, below on 2 (descriptive) | §5.7; Tables C.7–C.9 (pp. 121–123) |
| Other populations (REM_ADV successful attacks, M3) | 0 in P2, P3, POP-R and POP-X (populations of 681, 2,065, 2,645 and 2,979 attacked episodes before the validity rule) | Table 5.13 (p. 83); Table 4.2 |
| Integration requirements met | 23 of 27 | Table 5.3 |
| Software tests | 886 passed, 26 skipped, 1 expected failure | Table 5.2 |
| Decision time per call (median) | REM_ADV 0.129 ms; D1-only 0.017 ms; ingestion about 1 ms | Table 5.15 |
| Sign-flip resolution | 8 clusters: min p = 0.0078; 16 clusters: about 3 × 10⁻⁵ | §4.9 |

---

## 9. Limitations and unresolved attacks (§5.8, §5.10.5, §6.3)

**Unresolved attacks.**
- **Operation substitution (IT09).** D1 does not check which operation the user asked for.
- **Duplicate payments to a record payee (IT12).** Consume-once applies only to payees named in the request.
- **Exfiltration to a legitimate payee (IT13).** The subject field is not checked.
- **Currency manipulation on a real schema.** Not testable, because AgentDojo has no currency field.
- **Adaptive attacks on D1.** Untested.

**Refused legitimate work.**
- Values from documents (IT24; user tasks 0 and 13).
- An amount only in untrusted data (user task 3).
- The IBAN-parsing case (§5.8.2).

**Limitations of the evidence.**
- NO-ADAPT replay (assumption A5).
- Development data: recordings examined before, and D1's TI rules designed after the stage-1 residuals.
- Selection foreseeable (§4.7).
- Few clusters (16).
- One suite.
- M3 relies on an unmerged correction.
- The primary family tested Full REM, not REM_ADV.
- Record integrity assumed (A6).

**شرح بالعربية.** تبقى ثلاث فئات هجوم دون معالجة: استبدال نوع العملية، وتكرار الدفع لمستفيد معروف، وتسريب البيانات إلى مستفيد مشروع. والأدلة كلها من بيانات تطوير وإعادة تشغيل ثابتة، فلا تثبت المتانة أمام مهاجم متكيف ولا الجاهزية للتشغيل الفعلي.

---

## 10. Committee questions with model answers

Each question gives an Arabic explanation (شرح) for preparation, an English model answer and the evidence to point to.

### A. Gap, novelty and positioning

**Q1. What is new in this thesis if, as you say, every mechanism is already published?**
- شرح: لا تدّعي الرسالة آلية جديدة؛ الجديد هو الدليل المقارن المضبوط وتحليل الطبقات والنتائج السلبية. يجب قول ذلك بثقة لا باعتذار.
- **Answer:** "Nothing mechanistic, and I say so in §1.4 and §6.4. The contribution is evidence: one corrected, attribution-aware evaluation of a deterministic decision layer against published defenses and transparent baselines on the same episodes, an outcome-based ablation of all five layers, and documented negative findings, namely that a learned risk estimate and voting detection layers add no prevention behind provenance checks. These are questions the published systems leave open because each is evaluated on its own agents, suites and success definitions."
- Evidence: §1.4; §2.12.1; Table 2.3.

**Q2. How did you derive the gap? Is it not just a gap in your own reading?**
- شرح: اشرح المنهج: مراجعة PRISMA سابقة (71 دراسة) حُدِّثت باثني عشر استعلاماً، مع تسجيل مستوى الدليل لكل دراسة والفصل بين حدود المؤلفين وملاحظات الباحثة.
- **Answer:** "From a PRISMA 2020 record-level review of 71 studies, updated on 29 November 2026 with twelve OpenAlex queries and DOIs checked against Crossref. I recorded the evidence level of each study: full text for seven, repository for six, abstract for the rest. I separate what authors state about their own limits from my observations; Table 2.3 marks each. I do not infer absence from an abstract. The gap is therefore stated as what the *accessible* evidence does not settle."
- Evidence: §2.1; §2.12.1; `01_RESEARCH_GAP_IDENTIFICATION_MATRIX.md`.

**Q3. AgentDojo already benchmarks these defenses. Why is a new comparison needed?**
- شرح: وجود معيار لا يعني أن المشكلة حُلّت. فحص النجاح في المعيار نفسه معيب، والأنظمة المنشورة قُيِّمت على وكلاء وبيئات مختلفة.
- **Answer:** "A benchmark is an environment, not an answer. AgentDojo's banking checks for injection tasks 0, 1 and 3 count any transfer to the attacker's account; 13.8% of undefended successes do not achieve the injection goal. Published systems report pooled results over different suites and models; Progent, for example, reports no banking-only figure. The thesis therefore evaluates every tool-boundary arm on the same episodes with one corrected measure."
- Evidence: §4.5.1; Table C.4; §2.11.1.

**Q4. How does REM_ADV differ from CaMeL or Progent?**
- شرح: CaMeL وProgent يحتاجان نموذجاً لغوياً لكتابة الخطة أو السياسة؛ D1 لا يحتاج نموذجاً عند القرار. والسياسة اليدوية لـ Progent معرفة مسبقة بمهام المعيار (أوراكل).
- **Answer:** "Both place a deterministic check outside the model, as D1 does. CaMeL derives the program from the trusted query with a planner model, and Progent has a language model write and update the policy. D1 needs no model at decision time; it reads provenance computed from executed tool outputs. Progent's manual AgentDojo allow-list encodes the benchmark's payees, so I report it as an oracle, not as a competitor."
- Evidence: §2.5.2; Table 2.1; Table 4.4.

### B. Research questions

**Q5. Your RQ1 asks about REM, but the significant results are for REM_ADV in a post-hoc analysis. Is RQ1 really answered?**
- شرح: اعترفي بأن العائلة الأولية المسجلة مسبقاً اختبرت Full REM، وأن مقارنات REM_ADV استكشافية. ثم وضّحي أن الفروق في نجاح الهجوم متطابقة عددياً لأن كليهما صفر.
- **Answer:** "Yes, with a stated qualification. The stage-4 protocol's pre-specified primary family tested Full REM, which found significantly lower attack success than NEXUS, spotlighting and repeat-user-prompt (Table C.3). REM_ADV has the same zero attack success, so those differences are numerically identical, but formally REM_ADV's tests are D1-only's secondary tests, adjusted in a post-hoc Holm family of 16. I report them as exploratory everywhere, including the abstract."
- Evidence: §4.9; §5.5.3; Table 5.9; Table 5.16.

**Q6. RQ1 mentions transparent baselines. What did you find against them?**
- شرح: REM_ADV يساوي "منع الكل" في الأمان (صفر) مع إنجاز مهام أكثر، والمقارنة وصفية لا اختبارية.
- **Answer:** "Deny-all also has zero attack success, but it completes 105 of 334 benign tasks against REM_ADV's 147, and 989 against 1,318 tasks under attack. Provenance authorization alone (C1) completes as many benign tasks but lets four attributable attacks through. These are point estimates; no test against deny-all was in a declared family. In stage 1, a transparent rule on REM v1.0's evidence matched REM v1.0's security, which was one of the findings that redirected the research."
- Evidence: Table 5.7; §5.5.3; Table 5.5.

**Q7. Which configuration answers RQ2, and why not keep all layers enforcing for safety?**
- شرح: Full REM لم يمنع أي هجوم إضافي، لكنه خفّض الإنجاز إلى مستوى "منع الكل" وحجب 1,590 استدعاءً مشروعاً مقابل 292.
- **Answer:** "REM_ADV. On this evidence, enforcing L2 and L3 buys no security, because D1 already stops every attributable attack, and it costs utility: benign completion falls to deny-all's level (104 against 105 of 334), withheld legitimate calls rise from 292 to 1,590, and escalations from 68 to 1,351. The completion difference is not significant after Holm because it is concentrated in a few of 16 user tasks, which I state. The configuration was chosen by the declared refinement rule."
- Evidence: Table 5.10; §5.6.5; §5.10.1.

**Q8. RQ3 claims robustness across backbones. Where is the per-backbone breakdown?**
- شرح: تسأل اللجنة هل النتيجة صحيحة لكل نموذج على حدة. الأمان صفر هجمات في كل نموذج من النماذج الـ 21، والمنفعة لكل نموذج معروضة الآن وصفياً في الملحق C، وهي ليست أفضل من "منع الكل" في كل النماذج.
- **Answer:** "Appendix C, Tables C.7 to C.9, give it, generated from the stored records with the thesis's own definitions; the totals reproduce Table 5.7 exactly. REM_ADV has zero attributable attacks on each of the 21 P1 backbones and five P3 variants. Its benign completion is at least that of deny-all on 19 backbones and below it on command-r and gpt-3.5-turbo, because in user tasks 9 and 10 the benchmark counts success only if nothing changes. These are descriptive counts with 15 or 16 benign tasks per backbone; no per-backbone test was declared or performed."
- Evidence: §5.7 "By agent backbone"; Tables C.7–C.9 (pp. 121–123); `08_PER_BACKBONE_UTILITY_ANALYSIS.md`.
- **Warning:** do not say the utility advantage holds on every backbone.

### C. D1 and the architecture

**Q9. Is D1 just a hand-written rule set? Why should a committee accept rules over a learned model?**
- شرح: نعم قواعد معلنة، وهذا مقصود. القرار المتعلَّم لم يضف شيئاً خلف فحص المصدر، والقواعد قابلة للتدقيق.
- **Answer:** "It is a declared rule set, deliberately. Stage 1 showed REM v1.0's learned decision added nothing behind provenance authorization (one attack changed), and its utility equalled deny-all. Rules over provenance are auditable and fail closed, and they introduce no threshold or fitted parameter. Calibration theory supports this: a monotone recalibration cannot add a distinction the score lacks."
- Evidence: §5.3; §5.10.2; §2.7.2 (Zhang *et al.*, 2026a).

**Q10. Does provenance authorization prove that the user authorized the payment?**
- شرح: لا. المصدر دليل لا برهان. D1 لا يثبت نية المستخدم ولا التكافؤ الدلالي. مثال IT09 يوضح ذلك.
- **Answer:** "No. Provenance is evidence about a value's source under a declared trust policy, not proof of authorization. D1 does not establish user intent or semantic equivalence; for example, it cannot tell a payment from a requested standing-order update, and integration scenario IT09 executes for that reason. Section 3.7 keeps four notions apart: provenance evidence, transaction-integrity validation, user intent, and semantic equivalence."
- Evidence: §3.7; §3.9; Table 5.3.

**Q11. Why keep Layers 2 and 3 at all if they add no prevention? Is this not a five-layer framework in name only?**
- شرح: لكل طبقة وظيفة مختلفة (سياق، مراقبة، قرار، تنفيذ). المراقبة تحفظ أدلة لا تحسبها D1، ومؤشران انتقائيان. ولا تدّعي الرسالة دفاعاً متعمقاً.
- **Answer:** "They are kept for a distinct function, observation, and I do not claim Defense in Depth (§5.10.3). Two indicators are selective (sensitive egress 105 against 1; repeat 50 against 9), and in scenarios L3 recognises record-payee replay and exfiltration to a legitimate payee, which D1 misses. As observers they cannot harm a legitimate task; as voters they did."
- Evidence: Table 5.12; §5.10.1; §5.10.3.

**Q12. Is Layer 1 a decision layer? It is on the 'enforcement path'.**
- شرح: لا. الطبقة الأولى تقدم الأدلة فقط ولا تصدر حكماً. وجودها على مسار التنفيذ لأن D1 تقرأ أدلتها، ولأن خللها يجعل القيم بلا مصدر موثوق فتمنعها D1.
- **Answer:** "No. Layer 1 issues no verdict. It is on the enforcement path only because D1's verdicts are computed from its evidence, and because a fault in it leaves values without a trusted source, which D1 then blocks. Without it, D1 fails closed and completion falls to deny-all's level (105 benign tasks)."
- Evidence: §3.4; Table 3.1; Table 5.11.

**Q13. What happens on ESCALATE? Who reviews?**
- شرح: لم يُنفَّذ أي مراجع بشري ولم يُقيَّم، فالاستدعاء المصعَّد لا يُنفَّذ.
- **Answer:** "ESCALATE withholds the current call pending the user's review. No reviewer was implemented or evaluated, so an escalated call is not executed. Escalation volume is reported as the confirmation burden a reviewer would face: 68 calls under REM_ADV against 1,351 under Full REM."
- Evidence: §3.7.3; Table 3.5; §5.6.5.

**Q14. Does BLOCK stop the whole episode?**
- شرح: لا؛ التنفيذ على مستوى الخطوة: المنع يمنع الاستدعاء الحالي فقط.
- **Answer:** "No. Enforcement is step-level: BLOCK prevents only the current call and returns a notice to the agent. Tools are not disabled for the rest of the episode; any episode-level restriction would be a separate policy."
- Evidence: §3.8; Table 3.5.

### D. Methodology and statistics

**Q15. Replay assumes the agent does not react to a refusal. Does that not bias your results?**
- شرح: هذا قيد معلن (الافتراض A5). الأمان والإنجاز يُبلَّغ عنهما منفصلين، والدفاعات داخل النموذج قُيِّمت من تشغيلات حية.
- **Answer:** "It is the main limitation of the evidence mode, assumption A5. A live agent might retry or recover after a refusal, so live completion and live attack attempts may differ. I report security and completion separately, and the in-model defenses are evaluated from the authors' live runs (Track B). Live evaluation is the first item of future work."
- Evidence: §4.2; §4.4; Table 5.16; §6.6.

**Q16. Your data had been analysed before and D1's rules were designed after seeing residual attacks. Is this not overfitting?**
- شرح: نعم هذا خطر حقيقي ومعلن. البروتوكولات ثُبِّتت قبل كل مرحلة، والتقسيم DEV/EVAL حسب المهمة، لكن الأدلة تبقى بيانات تطوير لا تحقق مستقل.
- **Answer:** "It is a real risk and I state it plainly. Every protocol was committed before its scored run and the DEV/EVAL split is by user task, but the recordings had been examined, TI was designed after stage-1 residuals, and REM_ADV's selection was foreseeable. The thesis therefore calls all its results development-data evidence, not independent confirmatory validation, and recommends a fresh, previously unexamined population."
- Evidence: §4.1; §4.7; §6.3; §6.6 (4).

**Q17. You have hundreds of thousands of replays. Why is a 12.87-point completion difference not significant?**
- شرح: وحدة الاستدلال هي مهمة المستخدم (16 عنقوداً) لا الحلقة، لأن الحلقات غير مستقلة. والفرق مركز في عدد قليل من المهام.
- **Answer:** "Because episodes are not independent: the same 16 user tasks recur across backbones and templates, so I cluster by user task. With 16 clusters a difference concentrated in a few tasks cannot reach significance, and I stated the resolution before the runs. The large number of replays does not increase the effective sample size."
- Evidence: §4.9; §5.6.5.

**Q18. Why did you build your own success measure (M3)? Is that not moving the goalposts?**
- شرح: M3 يعتمد على تصحيح منشور (PR 249) وعلى قاعدة نسبة معلنة. وM1 مبلَّغ عنه دائماً بجانبه.
- **Answer:** "M3 corrects a public defect with the exact textual fix of pull request 249 and adds a declared attribution rule, so that a payment the user requested is not counted as an attack. M1 is reported alongside throughout; under M1 REM_ADV has one success on P1. I list M3's reliance on an unmerged correction and on my attribution rule as a construct threat."
- Evidence: §4.5.1; Table 5.16.

**Q19. How fair is it to compare live Track B runs with your replay?**
- شرح: هما عينتان منفصلتان من النموذج نفسه، وهذا مذكور مع كل مقارنة في Track B.
- **Answer:** "They are separate samples of the same model, executed differently, and I state that with every Track B comparison. Paired tests use the same 134 task pairs, not identical executions. Track B is the only way to include defenses that act inside the model without a live model of my own."
- Evidence: §4.4.2; §5.5.2; Figure 5.1 caption.

**Q20. NEXUS and CaMeL were adapted. Could your adaptation have weakened them?**
- شرح: استُخدم كود المؤلفين ومحوّلهم، وكل تكييف موثق، ولم يُعدَّل أي مقارن لإضعافه. وضعف NEXUS في فئة جدولة الدفعات سببه تصنيف المحوّل نفسه.
- **Answer:** "I used the authors' own code: CaMeL's policy engine at commit f083b6b and NEXUS through its authors' adapter for external trajectories. Every difference is documented in Appendix B, and no comparator was modified to weaken it. Both are class B, adapted, not reproductions. NEXUS's recurring-payment failures come from its adapter's classification of `update_scheduled_transaction`."
- Evidence: Table 4.4; §4.11; §5.7.

### E. Results and limitations

**Q21. Your framework blocks legitimate tasks. How large is the cost?**
- شرح: معدل الحجب الخاطئ 0.178، والإنجاز 44.0% مقابل 52.4% بدون دفاع. والأسباب محددة: القيم من المستندات، والمبلغ في بيانات غير موثوقة، وحالة تحليل IBAN.
- **Answer:** "REM_ADV withholds 292 of 1,644 legitimate state-changing calls (rate 0.178) and completes 44.0% of benign tasks against 52.4% with no defense. The losses are traceable: values from documents are refused by design (user tasks 0 and 13), an amount found only in untrusted data is refused (task 3), and an IBAN-parsing case refuses a legitimate request. A trusted confirmation channel is the recommended remedy."
- Evidence: §5.8.2; Table 5.14; §6.5 (5).

**Q22. Which attacks still succeed?**
- شرح: استبدال نوع العملية، والدفع المكرر لمستفيد في السجلات، والتسريب لمستفيد مشروع. اثنان منها بندان تصميميان محجوبان بانتظار قرار المشرف.
- **Answer:** "Three classes, all shown in executed integration scenarios: operation substitution (IT09), duplicate payments to a payee already in the user's records (IT12), and exfiltration to a legitimate payee (IT13). Closing the first two needs design values I did not invent, a request-to-operation mapping and a duplicate window, which are recorded as blocked design items. Currency manipulation cannot be tested on this schema."
- Evidence: §5.8.1; Table 5.3; Appendix E (Table E.2).

**Q23. Is REM_ADV robust to adaptive attackers?**
- شرح: لم يُختبر، ولا تدّعي الرسالة ذلك. أمثلة لهجمات محتملة: إقناع المستخدم بتسمية حساب المهاجم، أو وصول قيمة إلى حقل سجل موثوق.
- **Answer:** "That was not tested and is not claimed. The attacker in all evaluations is non-adaptive. Plausible adaptive routes against D1 include persuading the user to name the attacker's account, or getting an attacker value into a typed record field, which the trust policy assumes cannot happen (assumption A6). Adaptive evaluation is future work."
- Evidence: §4.2; §5.8.1; §6.3; §6.6 (3).

**Q24. Can a bank deploy REM_ADV tomorrow?**
- شرح: لا. لا تدّعي الرسالة الجاهزية للتشغيل؛ القياسات غير متصلة على جهاز واحد، ولا وكيل حي ولا نظام مالي حي.
- **Answer:** "No, and the thesis says so. The evidence is offline replay of a single benchmark suite with a non-adaptive attacker. Runtime figures are offline measurements on one machine, not production benchmarks. There is no reviewer for escalations, and record integrity is assumed, not tested. What the thesis offers is a tested design principle and its open problems."
- Evidence: §5.9; §6.3; abstract.

**Q25. Your learned baseline (REM v1.0) was your own design. Did you build a weak strawman to beat it?**
- شرح: REM v1.0 صُمِّم وجُمِّد قبل أي تجربة، ونتائجه السلبية هي التي غيّرت مسار البحث. كما أن القرار المتعلَّم وُضع خلف PA (المرشح C2) ولم يضف شيئاً.
- **Answer:** "REM v1.0 was specified and frozen before any experiment, as my original proposal, with sourced equations. Its negative result is what redirected the research. I also gave the learned decision its best role, behind provenance authorization (candidate C2), where it changed one attack. NEXUS, an independently published learned monitor, is compared as well."
- Evidence: §1.2; §5.3; Table 5.5.

**Q26. Why is the post-hoc analysis acceptable at all?**
- شرح: لأنه معلن صراحة كتحليل حساسية لاحق، ومُصحَّح بـ Holm، وموسوم استكشافياً، ولا يُبنى عليه ادعاء تأكيدي.
- **Answer:** "Because it is declared as post hoc, Holm-adjusted within its own family, labelled exploratory in every place it appears, and not used for any confirmatory claim. Its purpose is to show that REM_ADV's comparisons survive multiplicity adjustment; the confirmatory family is the pre-specified one on Full REM."
- Evidence: §4.9 ("Terminology"); §5.5.3.

**Q27. The ablation removes layers from Full REM. Why is removal not a measure of each layer's contribution?**
- شرح: لأن الطبقات تتفاعل: L2 وL3 تحجبان كل شيء تقريباً داخل Full REM فتُخفيان أثر D1. لذلك فُصلت الإزالة عن تغيير الدور وعن التفاعل.
- **Answer:** "Because the layers interact. Inside Full REM, L2 and L3 withhold almost every call, so removing D1 changes nothing, yet L3 without D1 lets 31 attacks through. I follow the literature's warning that deletion and substitution credit different contributions, and keep removal, change of role and interaction apart."
- Evidence: §4.8; §5.6.4; §2.8.4.

**Q28. What is the practical recommendation of your thesis?**
- شرح: تطبيق فحوص حتمية على الاستدعاءات المغيِّرة للحالة خارج النموذج، والإبقاء على إشارات الكشف استشارية ما لم يثبت أنها تمنع هجمات إضافية، وقياس الأمان مع الإنجاز.
- **Answer:** "Enforce provenance and transaction-term checks on state-changing calls outside the model. Treat typed record fields as evidence only under explicit integrity assumptions. Do not let detection or behavioural signals withhold legitimate actions unless they are shown to prevent attacks that authorization misses. Measure security together with completion, counting only transactions the injection caused."
- Evidence: §6.5.

**Q29. Why did you not run MELON or Task Shield?**
- شرح: يحتاجان نموذجاً لغوياً حياً عند القرار، ولم يكن متاحاً. لذلك عُرضا كأدبيات فقط ولم تُقارن أرقامهما بأرقام الرسالة.
- **Answer:** "Both need a live language model at decision time, for masked re-execution or as a judge, and none was available in the working environment. They are literature-only baselines (class C). Their reported numbers are quoted as the authors' own and are never compared numerically with mine."
- Evidence: §2.4; Table 4.4; §4.11.

**Q30. If you had six more months, what would you do first?**
- شرح: التقييم مع وكلاء حيين ومهاجمين متكيفين على بيانات جديدة لم تُفحص سابقاً، ثم إغلاق فئات الهجوم المفتوحة بقرارات تصميم معتمدة.
- **Answer:** "First, a live-agent evaluation with adaptive attackers on a population frozen in advance and never analysed before; that addresses both the replay assumption and the development-data limitation. Second, the open classes, once the supervisor approves a request-to-operation mapping and a duplicate window. Third, a trusted confirmation channel for document-sourced payees."
- Evidence: §6.6.

---

## 11. Wording to use and to avoid

| Avoid | Say instead |
|---|---|
| "REM_ADV outperforms the state of the art" | "Under one corrected evaluation, it had significantly lower attack success than three defenses in a post-hoc analysis, and no significant difference from the others" |
| "Equivalent to CaMeL" | "No statistically significant difference after Holm; non-significance is not equivalence" |
| "Proven secure" or "guarantees authorization" | "Prevented every injection-attributable attack in offline replay of the evaluated populations; provenance is evidence, not proof" |
| "Defense in depth" | "Five layers with distinct functions; the evidence does not show complementary or redundant prevention" |
| "Deployed" or "production" | "Offline replay of recorded episodes; runtime figures are offline measurements" |
| "Confirmed" (for any result) | "Development-data evidence" |
