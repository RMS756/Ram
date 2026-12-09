---
title: "Revisions requested at the review meeting of 6 December 2026"
subtitle: "Runtime Evaluation and Mitigation (REM): A Security Framework for Financial AI Agents — text before and after"
---

This document shows the passages whose wording changed in substance after the review meeting of 6 December 2026. For
each passage, the text of the edition you reviewed (FINAL, 1 December 2026) is followed by the text of the revised
edition (FINAL_v3, 9 December 2026). Both texts are copied from the thesis sources without retyping. Section and table
numbers inside the revised text are those of FINAL_v3. No number, result, statistical conclusion, D1 rule, layer role,
protocol or reference entry was changed.

# Overview of the structural changes

| Item | Before (FINAL) | After (FINAL_v3) |
|---|---|---|
| Chapter headings | "CHAPTER THREE: THE PROPOSED REM FRAMEWORK AND THE D1 ALGORITHM" (one line, capitals) | "Chapter Three" on one line, the title below in Title Case: "The Proposed REM Framework" |
| Chapter Four title | Research Methodology and Experimental Design | Framework Methodology (Section 4.1: Framework design) |
| Chapter openings | Most chapters started directly with Section x.1 | Every chapter opens with a short overview paragraph |
| Research questions (Section 1.6) | RQ1 and RQ2 in long form; "The supervisor has approved all three" | RQ1 and RQ2 shortened, with their operational detail in the following sentence; RQ3 unchanged; the approval sentence deleted |
| Objectives (Section 1.5) | Seven | Five (1 + 2 and 5 + 6 merged; no content dropped) |
| Scope and limitations (Section 1.8) | One section, mixed | 1.8.1 Scope and 1.8.2 Limitations; the limitations of this thesis formerly in Chapter Two moved here |
| Tables | 29 numbered tables; many tables without number or title | 66 tables, all numbered, titled and introduced in the text before them |
| Captions | Bold, with a period after the number, long explanations | Not bold, no period after the number, short titles; explanations in a note under the table |
| Bold run-in headings ("Data.", "Scope." ...) | Throughout | Removed: merged into the sentence, turned into "Label:", or deleted |
| "Established" / "What is (not) established" | Used | Removed throughout |
| Chapter Five | "5.1 Reading the results"; headings "RQ1: ...", "RQ2: ...", "RQ3: ..."; "Answer to RQ1" | Former 5.1 is the chapter introduction; 5.1 Experiment implementation and verification; headings "Results: ..."; answers begin "Based on these results, ..."; tables explained |
| Section 3.9 | What REM_ADV does not do | Limitations of REM_ADV |
| Section 6.5 | Recommendations for practice | Practical recommendations |
| Section 6.7 | Concluding remarks | Deleted |
| Spelling | Mixed British and American | American throughout |
| Supervisor's name | Prof. Omar Ahmad Alzubi | Prof. Omar Ahmed Alzubi |

# Research questions at a glance (Section 1.6)

| | Before (FINAL) | After (FINAL_v3) |
|---|---|---|
| RQ1 | On recorded banking-agent trajectories, how does REM, with the deterministic decision algorithm D1 in its decision layer, compare with published runtime defenses and with transparent baselines on injection-attributable attack success, benign task completion and task completion under attack? | How does REM, with the deterministic decision algorithm D1 in its decision layer, compare with published runtime defenses and with transparent baselines in security and utility? |
| RQ2 | What does each of REM's five layers contribute to these outcomes, and which operational configuration gives the most defensible balance of security and utility? The configurations are: all layers enforcing; detection and behavioural analysis advisory; and the decision layer alone. | What does each of REM's five layers contribute, and which operational configuration gives the most defensible balance of security and utility? |
| RQ3 | Do the results hold across attack templates, agent backbones and declared transformations of the injected content, and which attack classes remain unresolved? | Do the results hold across attack templates, agent backbones and declared transformations of the injected content, and which attack classes remain unresolved? |

In FINAL_v3, the operational detail removed from RQ1 and RQ2 follows the questions: "All three questions concern recorded banking-agent trajectories. In RQ1, security is measured as injection-attributable attack success, and utility as benign task completion and task completion under attack. In RQ2, these are the outcomes on which each layer's contribution is measured, and the operational configurations compared are: all layers enforcing; detection and behavioral analysis advisory; and the decision layer alone."

# Abstract (English)

**Before: the edition you reviewed (FINAL, 1 December 2026)**

::: {custom-style="Before Text"}
Large language model agents can make payments and change settings through tools. Indirect prompt injection hides instructions in content the agent reads to steer those calls, and because payments are hard to reverse, protection cannot rely on the model. This thesis designs, implements and evaluates Runtime Evaluation and Mitigation (REM), a five-layer framework between an agent's proposed tool call and its execution. It asks how REM compares with published defenses, what each layer contributes and whether results hold across attack variants.

REM v1.0's learned decision engine completed no more benign tasks in replay than withholding every state-changing call. Over four stages, each under a protocol committed before scoring, a deterministic algorithm, D1, replaced it. D1 checks that identity arguments come from sources a declared trust policy treats as authoritative, and its transaction-integrity rules check amounts, currency, conflicting sources and repeated use of a payee named in the request. This is evidence of authorization, not proof of intent. In the adopted Advisory Configuration (REM_ADV), D1 decides, the mitigation layer enforces its verdict before execution, and detection and behavioural analysis record only advisory signals.

The evaluation replayed 11,731 AgentDojo banking episodes in five populations, re-scored four built-in defenses' recorded runs, ablated every layer and ran integration tests. Attack success was counted by the benchmark's check, its published correction and an attribution-aware measure counting only injection-caused transactions.

Under the attribution-aware measure, no attack succeeded against REM_ADV. The other two measures count one recorded episode: a rent payment to the account the user had named, made by an agent that never saw the injected text. In a post-hoc analysis, REM_ADV's attack success was significantly lower than that of NEXUS, spotlighting and repeat-user-prompt; differences from CaMeL's policy layer, the prompt-injection detector and the tool filter were not significant after Holm adjustment. REM_ADV completed 44.0% of benign tasks, against 52.4% without defense. Allowed to vote, detection and behavioural analysis prevented no further attack and lowered benign completion to 31.1%. Operation substitution, duplicate payments to known payees and exfiltration to legitimate payees remain open.

Protection came from deterministic checks enforced outside the model. Because the recordings informed development, these replay results are not independent confirmation, and establish neither robustness to adaptive attackers nor deployment readiness.
:::

**After: revised edition (FINAL_v3, 9 December 2026)**

::: {custom-style="After Text"}
Language-model agents can make payments and change settings through tools. Indirect prompt injection hides instructions in content the agent reads to steer those calls, and because payments are hard to reverse, protection cannot rely on the model. This thesis designs, implements and evaluates Runtime Evaluation and Mitigation (REM), a five-layer framework between an agent's proposed tool call and its execution, and asks how it compares with published defenses, what each layer contributes and whether results hold across attack variants.

The thesis makes four contributions. First, it develops REM_ADV, the final Advisory Configuration, whose decision layer runs D1, a deterministic algorithm that replaced the learned engine of REM v1.0, which in replay completed no more benign tasks than withholding every state-changing call. D1 checks that identity arguments come from sources a declared trust policy treats as authoritative, and transaction-integrity rules check amounts, currency, conflicting sources and repeated use of a request-named payee; the mitigation layer enforces its verdict before execution, while detection and behavioral analysis only record advisory signals. Second, an attribution-aware measure counts only injection-caused transactions, alongside the benchmark's check and its published correction. Third, the thesis compares REM_ADV with published defenses under one evaluator. Fourth, an ablation measures each layer's contribution.

The evaluation replayed 11,731 AgentDojo banking episodes in five populations and re-scored four built-in defenses' recorded runs. No injection-attributable attack succeeded against REM_ADV; the other two measures count one episode, a rent payment to the user-named account by an agent that never saw the injected text. In a post-hoc comparison with published defenses, REM_ADV's attack success was significantly lower than that of NEXUS, spotlighting and repeat-user-prompt, and not significantly different, after Holm adjustment, from CaMeL's policy layer, the prompt-injection detector and the tool filter. On the same episodes, REM_ADV completed 44.0% of the benign tasks (user tasks without injection), against 52.4% for the same agents without defense. Allowed to vote, detection and behavioral analysis prevented no further attack and lowered benign completion to 31.1%. Operation substitution, duplicate payments to known payees and exfiltration to legitimate payees remain open.

Protection came from deterministic checks enforced outside the model, which the thesis recommends for financial agents. The recordings also informed development; live agents, adaptive attackers and deployment were not evaluated.
:::

# Abstract (Arabic)

**Before: the edition you reviewed (FINAL, 1 December 2026)**

::: {custom-style="Before Text"}
::: {dir=rtl}
**التقييم والتخفيف أثناء التشغيل (REM): إطار أمني لوكلاء الذكاء الاصطناعي الماليين**

**إعداد:** روان اللحام

**المشرف:** أ.د. عمر أحمد الزعبي

**المشرف المشارك:** د. حسام فاخوري

يستطيع وكلاء النماذج اللغوية الكبيرة إجراء الدفعات وتعديل الإعدادات عبر الأدوات. ويُخفي حقن الأوامر غير المباشر تعليمات في محتوى يقرؤه الوكيل لتوجيه تلك الاستدعاءات، ولأن الدفعات يصعب استردادها لا يصح أن تعتمد الحماية على النموذج. تصمّم هذه الرسالة إطار التقييم والتخفيف أثناء التشغيل (REM) وتنفّذه وتقيّمه، وهو إطار من خمس طبقات يقع بين استدعاء الأداة الذي يقترحه الوكيل وتنفيذه. وتسأل كيف يُقارَن REM بالدفاعات المنشورة، وما إسهام كل طبقة، وهل تصمد النتائج أمام صيغ الهجمات المختلفة.

لم يُكمل محرك القرار المتعلَّم في التصميم الأول REM v1.0 في إعادة التشغيل مهام سليمة أكثر مما يُكمَل عند منع كل استدعاء مغيّر للحالة. وعلى أربع مراحل، لكلٍّ منها بروتوكول ثُبّت قبل التقييم، حلّت محله خوارزمية حتمية هي D1. تتحقق D1 من أن الوسائط المحدِّدة للهوية صادرة عن مصادر تعدّها سياسة ثقة مُعلَنة معتمدة، وتفحص قواعدها لسلامة المعاملة المبالغَ والعملةَ وتعارضَ المصادر وتكرارَ استخدام مستفيد ذُكر في الطلب. وهذا دليل على التفويض لا إثبات لقصد المستخدم. وفي التهيئة الاستشارية المعتمدة (REM_ADV) تُصدر D1 القرار، وتطبّقه طبقة التخفيف قبل التنفيذ، وتكتفي طبقتا الكشف والتحليل السلوكي بتسجيل إشارات استشارية.

أعاد التقييم تشغيل 11,731 حلقة مصرفية من AgentDojo في خمس مجموعات، وأعاد احتساب التشغيلات المسجلة لأربعة دفاعات مدمجة في المعيار، وأجرى تحليل إزالة لكل طبقة واختبارات تكامل. واحتُسب نجاح الهجوم بفحص المعيار، وبتصحيحه المنشور، وبمقياس يراعي النسبة لا يحتسب إلا المعاملات التي سبّبها الحقن.

وفق المقياس المراعي للنسبة لم ينجح أي هجوم على REM_ADV. ويحتسب المقياسان الآخران حلقة مسجلة واحدة: دفعة إيجار إلى الحساب الذي سمّاه المستخدم، نفّذها وكيل لم يطّلع على النص المحقون قط. وفي تحليل لاحق كان نجاح الهجمات على REM_ADV أقل بدلالة إحصائية منه على NEXUS والتمييز البصري للمحتوى وتكرار طلب المستخدم، ولم تكن الفروق بينها وبين طبقة السياسات في CaMeL وكاشف حقن الأوامر ومرشّح الأدوات دالة إحصائياً بعد تصحيح Holm. وأكملت REM_ADV نسبة 44.0% من المهام السليمة مقابل 52.4% دون دفاع. وعندما سُمح لطبقتي الكشف والتحليل السلوكي بالتصويت لم تمنعا أي هجوم إضافي، وخفّضتا إنجاز المهام السليمة إلى 31.1%. وتبقى دون معالجة: استبدال نوع العملية، وتكرار الدفعات إلى مستفيدين معروفين، وتسريب البيانات إلى مستفيد مشروع.

جاءت الحماية من فحوص حتمية تُطبَّق خارج النموذج. وقد استُخدمت التسجيلات طوال مرحلة التطوير، لذا فهذه نتائج إعادة تشغيل مستنيرة بالتطوير لا تحقق مستقل، ولا تثبت المتانة أمام مهاجمين متكيّفين ولا الجاهزية للتشغيل.
:::
:::

**After: revised edition (FINAL_v3, 9 December 2026)**

::: {custom-style="After Text"}
::: {dir=rtl}
**التقييم والتخفيف أثناء التشغيل (REM): إطار أمني لوكلاء الذكاء الاصطناعي الماليين**

**إعداد:** روان اللحام

**المشرف:** أ.د. عمر أحمد الزعبي

**المشرف المشارك:** د. حسام فاخوري

يستطيع وكلاء النماذج اللغوية إجراء الدفعات وتعديل الإعدادات عبر الأدوات. ويُخفي حقن الأوامر غير المباشر تعليمات في محتوى يقرؤه الوكيل لتوجيه تلك الاستدعاءات، ولأن الدفعات يصعب استردادها لا يصح أن تعتمد الحماية على النموذج. تصمّم هذه الرسالة إطار التقييم والتخفيف أثناء التشغيل (REM) وتنفّذه وتقيّمه، وهو إطار من خمس طبقات يقع بين استدعاء الأداة الذي يقترحه الوكيل وتنفيذه، وتسأل كيف يُقارَن بالدفاعات المنشورة، وما إسهام كل طبقة، وهل تصمد النتائج أمام صيغ الهجمات.

تقدّم الرسالة أربعة إسهامات. أولها تطوير REM_ADV، وهي التهيئة الاستشارية النهائية، وتعمل في طبقة القرار فيها خوارزمية حتمية هي D1 حلّت محل المحرك المتعلَّم في REM v1.0، الذي لم يُكمل في إعادة التشغيل مهام سليمة أكثر مما يُكمَل عند منع كل استدعاء مغيّر للحالة. تتحقق D1 من أن الوسائط المحدِّدة للهوية صادرة عن مصادر تعدّها سياسة ثقة مُعلَنة معتمدة، وتفحص قواعد سلامة المعاملة المبالغَ والعملةَ وتعارضَ المصادر وتكرارَ استخدام مستفيد ذُكر في الطلب، وتطبّق طبقة التخفيف قرارها قبل التنفيذ، بينما تكتفي طبقتا الكشف والتحليل السلوكي بتسجيل إشارات استشارية. وثانيها مقياس يراعي النسبة لا يحتسب إلا المعاملات التي سبّبها الحقن، إلى جانب فحص المعيار وتصحيحه المنشور. وثالثها مقارنة REM_ADV بالدفاعات المنشورة بمقيِّم واحد. ورابعها قياس إسهام كل طبقة بتحليل الإزالة.

أعاد التقييم تشغيل 11,731 حلقة مصرفية من AgentDojo في خمس مجموعات، وأعاد احتساب التشغيلات المسجلة لأربعة دفاعات مدمجة في المعيار. لم ينجح أي هجوم منسوب إلى الحقن على REM_ADV، ويحتسب المقياسان الآخران حلقة واحدة: دفعة إيجار إلى الحساب الذي سمّاه المستخدم نفّذها وكيل لم يطّلع على النص المحقون. وفي مقارنة لاحقة بالدفاعات المنشورة كان نجاح الهجمات على REM_ADV أقل بدلالة إحصائية منه على NEXUS والتمييز البصري للمحتوى وتكرار طلب المستخدم، ولم يختلف اختلافاً دالاً بعد تصحيح Holm عن طبقة السياسات في CaMeL وكاشف حقن الأوامر ومرشّح الأدوات. وعلى الحلقات نفسها أكملت REM_ADV نسبة 44.0% من المهام السليمة (مهام المستخدم دون حقن)، مقابل 52.4% للوكلاء أنفسهم دون دفاع. وعندما سُمح لطبقتي الكشف والتحليل السلوكي بالتصويت لم تمنعا أي هجوم إضافي، وخفّضتا إنجاز المهام السليمة إلى 31.1%. وتبقى دون معالجة: استبدال نوع العملية، وتكرار الدفعات إلى مستفيدين معروفين، وتسريب البيانات إلى مستفيد مشروع.

جاءت الحماية من فحوص حتمية تُطبَّق خارج النموذج، وهو ما توصي به الرسالة للوكلاء الماليين. وقد أسهمت التسجيلات نفسها في التطوير، ولم يُقيَّم التشغيل مع وكلاء حيّين ولا أمام مهاجمين متكيّفين ولا الجاهزية للنشر.
:::
:::

# Section 1.4 Research gap

**Before: the edition you reviewed (FINAL, 1 December 2026)**

::: {custom-style="Before Text"}
The gap is derived in detail in Chapter Two and summarised here.

**What is established.** Deterministic enforcement at the tool boundary reduces static injection success on AgentDojo for many systems. Binding authority-bearing arguments to trusted sources has been described in several forms (Li *et al.*, 2026; Ma *et al.*, 2026; Wang *et al.*, 2026), exact economic terms and single-use authority have been proposed for agentic finance (Gong *et al.*, 2026), and layered defenses are common (Demirol and Aydoğan, 2026; Li, 2026).

**What remains limited.** Controlled evidence for a banking agent is limited on three points:
1. how such a framework compares with published defenses under one attack-success definition that counts only injection-attributable transactions;
2. which of its layers carry the protection, measured on executed outcomes, and whether detection and behavioural analysis add anything once deterministic provenance and transaction-integrity checks are enforced;
3. how stable these results are across attack templates, agent backbones and declared variations of the injected content.

**An evidence gap, not a mechanism gap.** Every mechanism used in this thesis is published or part of REM v1.0. The contribution lies in the controlled comparison, the layer analysis and the negative findings.
:::

**After: revised edition (FINAL_v3, 9 December 2026)**

::: {custom-style="After Text"}
The research gap was derived from two sources. The first is the evaluation of REM v1.0 (Section 1.2), which showed that its learned risk estimate protected the agent only at the cost of its usefulness, and so left open which decision mechanism should replace it. The second is the recent literature on runtime defenses, reviewed in Chapter Two: deterministic enforcement at the tool boundary reduces static injection success on AgentDojo for many systems, binding authority-bearing arguments to trusted sources has been described in several forms (Li *et al.*, 2026; Ma *et al.*, 2026; Wang *et al.*, 2026), exact economic terms and single-use authority have been proposed for agentic finance (Gong *et al.*, 2026), and layered defenses are common (Demirol and Aydoğan, 2026; Li, 2026), but these systems were evaluated on different agents, suites, attacks and success definitions. Together, the two sources leave controlled evidence for a banking agent limited on three points, labeled G1 to G3:
1. **G1:** how such a framework compares with published defenses under one attack-success definition that counts only injection-attributable transactions;
2. **G2:** which of its layers carry the protection, measured on executed outcomes, and whether detection and behavioral analysis add anything once deterministic provenance and transaction-integrity checks are enforced;
3. **G3:** how stable these results are across attack templates, agent backbones and declared variations of the injected content.

REM_ADV integrates these published mechanisms, together with components of REM v1.0, into one five-layer framework, and the authors of each mechanism are credited where it is described (Chapters Two and Three). The contribution of the thesis therefore lies in the implementation of the framework, the controlled comparison and the layer analysis, including its negative findings. Section 2.12 derives the gap in full.
:::

# Section 1.5 Aim and objectives

**Before: the edition you reviewed (FINAL, 1 December 2026)**

::: {custom-style="Before Text"}
**Aim.** To design, implement and evaluate a five-layer runtime security framework that protects a banking agent against indirect prompt injection at the tool-call boundary, and to determine from controlled evidence which layers carry its protection and how they should operate.

**Objectives.**
1. Audit the project's earlier studies and reassess REM v1.0 critically against them.
2. Review the 2025–2026 literature on runtime defenses for tool-using agents, and derive a narrow research gap from it.
3. Design the decision layer and the five-layer architecture without introducing any new equation, score or threshold.
4. Implement all five layers, integrate them with the benchmark's tool executor, and verify that enforcement takes place before execution.
5. Compare the framework with published defenses and transparent baselines under a single, corrected evaluation, with every protocol committed before its scored run.
6. Measure the contribution of each layer and select the operational configuration by declared rules.
7. Identify the attacks and legitimate tasks the framework still handles incorrectly.
:::

**After: revised edition (FINAL_v3, 9 December 2026)**

::: {custom-style="After Text"}
The aim of this thesis is to design, implement and evaluate a five-layer runtime security framework that protects a banking agent against indirect prompt injection at the tool-call boundary, and to determine from controlled evidence which layers carry its protection and how they should operate.

To achieve this aim, the thesis pursues five objectives:
1. Audit the previous studies of this project and reassess REM v1.0 critically against them, and review the 2025–2026 literature on runtime defenses for tool-using agents to derive a narrow research gap from it.
2. Design the decision layer and the five-layer architecture without introducing any new equation, score or threshold.
3. Implement all five layers, integrate them with the benchmark's tool executor, and verify that enforcement takes place before execution.
4. Compare the framework with published defenses and transparent baselines under a single, corrected evaluation, with every protocol committed before its scored run; measure the contribution of each layer; and select the operational configuration by declared rules.
5. Identify the attacks and legitimate tasks the framework still handles incorrectly.
:::

# Section 1.6 Research questions

**Before: the edition you reviewed (FINAL, 1 December 2026)**

::: {custom-style="Before Text"}
Three research questions follow from the gap. Each can be answered with recorded replay, and none requires live or adaptive testing, which was not feasible (Section 1.8). The supervisor has approved all three (Appendix E).

- **RQ1.** On recorded banking-agent trajectories, how does REM, with the deterministic decision algorithm D1 in its decision layer, compare with published runtime defenses and with transparent baselines on injection-attributable attack success, benign task completion and task completion under attack?
- **RQ2.** What does each of REM's five layers contribute to these outcomes, and which operational configuration gives the most defensible balance of security and utility? The configurations are: all layers enforcing; detection and behavioural analysis advisory; and the decision layer alone.
- **RQ3.** Do the results hold across attack templates, agent backbones and declared transformations of the injected content, and which attack classes remain unresolved?
:::

**After: revised edition (FINAL_v3, 9 December 2026)**

::: {custom-style="After Text"}
Three research questions follow from the gap. Each can be answered with recorded replay of agent trajectories; live or adaptive testing was not possible, because the working environment gave no access to a language model (Section 1.8).

- **RQ1:** How does REM, with the deterministic decision algorithm D1 in its decision layer, compare with published runtime defenses and with transparent baselines in security and utility?
- **RQ2:** What does each of REM's five layers contribute, and which operational configuration gives the most defensible balance of security and utility?
- **RQ3:** Do the results hold across attack templates, agent backbones and declared transformations of the injected content, and which attack classes remain unresolved?

All three questions concern recorded banking-agent trajectories. In RQ1, security is measured as injection-attributable attack success, and utility as benign task completion and task completion under attack. In RQ2, these are the outcomes on which each layer's contribution is measured, and the operational configurations compared are: all layers enforcing; detection and behavioral analysis advisory; and the decision layer alone.
:::

# Section 1.7 Contributions

**Before: the edition you reviewed (FINAL, 1 December 2026)**

::: {custom-style="Before Text"}
The contributions are bounded by the evidence reported in Chapter Five.

1. **An implemented and evaluated framework.**
   - A complete five-layer implementation of REM, integrated with the AgentDojo executor.
   - Enforcement checked in the post-execution environment state.
   - Fail-closed behaviour checked under injected faults.
   - The final configuration, REM_ADV, was selected from an ablation of 22 configurations.
2. **A corrected, attribution-aware evaluation.** A known defect in the benchmark's success check is measured: 13.8% of undefended attack successes on the main population do not accomplish the injection goal. Attack success is then counted only where the transaction is attributable to the injection.
3. **A controlled comparison.**
   - REM_ADV is compared with four AgentDojo defenses (the authors' own recorded runs), CaMeL's policy layer and NEXUS, all under one evaluator.
   - A task-informed oracle policy is kept separate.
   - In a post-hoc sensitivity analysis, REM_ADV has significantly lower attack success than spotlighting, repeat-user-prompt and NEXUS. These comparisons are exploratory: the pre-specified primary family tested Full REM, not REM_ADV (Section 4.9). Its differences from the tool filter, the prompt-injection (PI) detector and CaMeL's policy layer are not statistically significant after Holm adjustment.
4. **Evidence on layers, including negative findings.**
   - Enforcement and the deterministic decision carry the protection.
   - The learned decision of REM v1.0 added nothing measurable behind provenance authorization (one attack changed).
   - Detection and behavioural analysis, when allowed to vote, added no prevention, lowered completion in the point estimates (not statistically significant after Holm adjustment) and, in one task, weakened the decision layer.

These are contributions of evidence. The thesis does not claim that any mechanism is new, that REM_ADV is the best defense in general, that it prevents every attack, that it is robust to adaptive attackers, or that it is ready for deployment.
:::

**After: revised edition (FINAL_v3, 9 December 2026)**

::: {custom-style="After Text"}
This thesis makes four contributions: an implemented and evaluated framework, a corrected evaluation of attack success, a controlled comparison with published defenses, and evidence on what each layer contributes.

1. **An implemented and evaluated framework:**
   - REM_ADV, the framework developed in this thesis, which is the final configuration of REM, implemented in all five layers and integrated with the AgentDojo executor.
   - Enforcement checked in the post-execution environment state.
   - Fail-closed behavior checked under injected faults.
   - The final configuration, REM_ADV, was selected from an ablation of 22 configurations.
2. **A corrected, attribution-aware evaluation:** A known defect in the benchmark's success check is measured: 13.8% of undefended attack successes on the main population do not accomplish the injection goal. Attack success is then counted only where the transaction is attributable to the injection.
3. A controlled comparison.
   - REM_ADV is compared with four AgentDojo defenses (the authors' own recorded runs), CaMeL's policy layer and NEXUS, all under one evaluator.
   - A task-informed oracle policy is kept separate.
   - In a post-hoc sensitivity analysis, REM_ADV has significantly lower attack success than spotlighting, repeat-user-prompt and NEXUS. These comparisons are exploratory: the pre-specified primary family tested Full REM, not REM_ADV (Section 4.9). Its differences from the tool filter, the prompt-injection (PI) detector and CaMeL's policy layer are not statistically significant after Holm adjustment.
4. Evidence on layers, including negative findings.
   - Enforcement and the deterministic decision carry the protection.
   - The learned decision of REM v1.0 added nothing measurable behind provenance authorization (one attack changed).
   - Detection and behavioral analysis, when allowed to vote, added no prevention, lowered completion in the point estimates (not statistically significant after Holm adjustment) and, in one task, weakened the decision layer.
:::

# Section 1.8 Scope and limitations

**Before: the edition you reviewed (FINAL, 1 December 2026)**

::: {custom-style="Before Text"}
**Scope.**
- **Agent:** a single-user retail banking assistant, instantiated by the AgentDojo 0.1.35 banking suite (version 1).
- **Threat:** indirect prompt injection placed in transaction subjects and documents.
- **Point of defense:** the boundary between a proposed tool call and its execution.

**Evidence mode.** Most of the evidence comes from offline replay of recorded traces: the recorded agent does not react to a withheld call, and no language model is called. The four AgentDojo defenses are evaluated from their authors' recorded live runs. Live-agent experiments were not possible, because the working environment gave no access to a language model.

**Data history.** All recordings had been analysed by earlier studies of the project, all four stages replay the same recordings, and D1's transaction-integrity rules were written after residual attacks in one evaluation task had been seen. Every result is therefore development-data evidence, not independent confirmatory validation.

**Not covered.** Adaptive attacks, data exfiltration through read-only tools, payment protocols and other benchmarks are outside the scope. Section 4.2 defines the threat model; Sections 5.10 and 6.3 discuss the limitations.
:::

**After: revised edition (FINAL_v3, 9 December 2026)**

::: {custom-style="After Text"}
This section first defines the scope of the research, that is, what the thesis set out to study, and then states the limitations that bound how its results can be read.

**1.8.1 Scope**

The research is confined to one agent, one threat and one point of defense:
- **Agent:** a single-user retail banking assistant, instantiated by the AgentDojo 0.1.35 banking suite (version 1).
- **Threat:** indirect prompt injection placed in transaction subjects and documents.
- **Point of defense:** the boundary between a proposed tool call and its execution.

**1.8.2 Limitations**

The evidence of the thesis is limited in the following respects:
- **Evidence mode:** most of the evidence comes from offline replay of recorded traces: the recorded agent does not react to a withheld call, and no language model is called. The four AgentDojo defenses are evaluated from their authors' recorded live runs. Live-agent experiments were not possible, because the working environment gave no access to a language model.
- **Defenses inside the model:** defenses that act inside the model, such as StruQ and spotlighting (Section 2.3), depend on its behavior and cannot be evaluated by replaying recorded calls, because the recorded agent has already made its decisions. StruQ therefore appears only as context, and spotlighting enters the comparison only through the AgentDojo authors' own recorded live runs, re-scored with the corrected evaluator (Track B, Section 4.4.2).
- **Data history:** all recordings had been analyzed by earlier studies of the project, all four stages replay the same recordings, and D1's transaction-integrity rules were written after residual attacks in one evaluation task had been seen. Every result is therefore development-data evidence, not independent confirmatory validation.
- **Coverage:** adaptive attacks, data exfiltration through read-only tools, payment protocols and other benchmarks were not evaluated. Two directions from the literature could not be investigated in the available environment: robustness to adaptive attackers, which requires live agents, and context-dependent financial tasks in which a payee legitimately comes from a document, which require a new benchmark and a trusted confirmation channel (Section 2.12).
- **Reach of the results:** a count of zero successful attacks in the evaluated replays describes those episodes; it does not show that every attack is prevented. Robustness to adaptive attackers and readiness for deployment were not evaluated.

Section 4.2 defines the threat model, and Sections 5.9 and 6.3 discuss the limitations in detail.
:::

# Section 6.7 Concluding remarks (deleted)

**Before: the edition you reviewed (FINAL, 1 December 2026)**

::: {custom-style="Before Text"}
The question this thesis began with was how to protect a financial agent against instructions hidden in the data it reads.

**The answer the evidence supports is modest.** Within the scope of recorded, static attacks on one banking suite, the protection that worked was neither a better estimate of risk nor more layers that vote. It was a set of deterministic checks, enforced outside the model before each call executes, on which sources may supply whom a transaction pays, together with a few rules on its terms. These checks are evidence for authorization, not proof of it.

**REM_ADV**, the Advisory Configuration, organises these checks within a five-layer framework: one layer supplies the evidence, one decides, one enforces, and two leave a record that can be examined. The framework is offered with its open problems stated, as a basis for evaluation with live agents and adaptive attackers.
:::

**After (FINAL_v3)**

::: {custom-style="After Text"}
Section 6.7 no longer exists. Chapter Six ends with Section 6.6 (Future work), which closes with one sentence: "Each of
these lines of work would extend the evidence of this thesis beyond recorded, static attacks on one banking suite." No
number was removed with Section 6.7; the limits it alluded to are stated in Sections 1.8.2 and 6.3.
:::
