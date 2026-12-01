# Post-hoc Analysis, Data-Inspection History and Replay-Assumption Audit

> **Note (1 December 2026, final integrity audit).** Page numbers in this document refer to the `74b0d88` edition (139 pages). The FINAL edition (`REM_Thesis_Submission_2026_FINAL`, 144 pages) moves later pages by up to six. Current page numbers, corrected wording and the final verdicts are in `12_FINAL_SCIENTIFIC_INTEGRITY_AUDIT.md`, `14_FINAL_DEFENSIBILITY_MATRIX.md` and `17_FINAL_DEFENSE_RISK_REGISTER.md`. Where they differ, those documents supersede this one. In particular, say "no attributable attack succeeded in the replayed episodes" (not "prevented every attack"), and do not call the EVAL tasks "held out" for D1. The one M1/M2 episode is excluded from M3 because the agent never received the injected text (not because it was a "requested transaction").

**Baseline:** commit `9c7c2f3`. **Date:** 1 December 2026.

**Evidence used:** git history of `RMS756/Ram`, the frozen protocols, run metadata and the thesis sources.

**How to read the dates.** Dates are commit timestamps (UTC). A commit timestamp shows when a file entered the repository. It does not prove that no work happened earlier outside the repository, and this audit does not claim more than the timestamps show.

---

## Part 1: Statistical families and post-hoc disclosure (Priority B)

### 1.1 The analysis families

| Family | Defined | Content | Status |
|---|---|---|---|
| Stage-1 primary | Protocol `2773f2c` (29 Nov 2026 10:27), before stage-1 results (`77310ff`, 10:38) | C1–C4 against REM v1.0 and baselines (M1) | Pre-specified |
| Stage-4 primary (19 tests, Holm) | Protocol `9065b8f` (30 Nov 2026 13:37), before the scored run (`e91d411`, 13:59) | **Full REM** against D1-only, CaMeL policy and NEXUS (P1, three outcomes each); against the four AgentDojo defenses and CaMeL policy (Track B, two outcomes each) | Pre-specified **for Full REM** (on development data; *erratum 1 Dec 2026: earlier wording "confirmatory" withdrawn, see 12 §9*) |
| Stage-4 ablation (60 tests, Holm) | Same protocol | Each ablation configuration against Full REM on P1 | Pre-specified |
| Stage-4 secondary (unadjusted) | Same protocol | All other comparisons, including D1-only against the comparators | Pre-specified, unadjusted |
| **Post-hoc REM_ADV family (16 tests, Holm)** | `REM_ADV_FINAL_ARCHITECTURE_FREEZE/validation/holm_sensitivity_rem_adv.py`, commit `1effba4` (30 Nov 2026 15:05), **after** the stage-4 results | The 16 D1-only tests that mirror the primary family's external comparisons. REM_ADV ≡ D1-only call by call (Table 5.4) | **Post hoc**, exploratory |
| Per-backbone breakdown (this round) | `tools/per_backbone_analysis.py`, after all results | Counts per backbone | Descriptive only, no test |

### 1.2 Every statement of statistical significance in the thesis

Checked:
- all chapters;
- both abstracts;
- Tables 5.9, 5.10, 5.11 and C.1–C.3;
- the §5.6.5 table, §5.10 and §5.11;
- §6.2 and §6.4.

| Location | Statement | Family named? | Correct family? | Result |
|---|---|---|---|---|
| Abstract (EN, AR) | "In a post-hoc sensitivity analysis, its attack success was significantly lower than NEXUS, spotlighting and repeat-user-prompt" | Yes | Yes (post hoc) | Correct; not presented as confirmatory |
| §1.7 (3) | Same, "These comparisons are exploratory: the pre-specified primary family tested Full REM" | Yes | Yes | Correct |
| §4.9 | Defines all families and the post-hoc analysis; "not a pre-specified test of REM_ADV" | Yes | Yes | Correct |
| Table 5.9 and §5.5.3 | "Significant (post hoc)"; "post-hoc Holm over 16 tests"; relation to the primary family explained | Yes | Yes | Correct |
| §5.6.1 | "Only two ablation differences are significant after Holm" | Yes (Table 5.10 caption: 60-test family) | Yes | Correct |
| Table 5.11 | "(significant)" for L3-without-D1 and L5 removal | **No (before)** | Ablation family | **Edit B5:** "(significant in the pre-specified ablation family)" |
| §5.6.5 table | REM_ADV against Full REM, benign +12.87 [+0.30, +26.65], "Holm p = 1.0: numerical only" | **No (before)**; interval excludes zero while the test does not reject | Primary family, via D1-only (Table C.3) | **Edit B5:** family named; interval-versus-test discrepancy explained |
| §5.10.4 | "no statistically significant difference … from … CaMeL's policy layer and the PI detector" | **No (before)** | Post-hoc family | **Edit B5:** "in the post-hoc family of Table 5.9" |
| §5.11; §6.2; §6.4 | Post-hoc status stated with every REM_ADV significance claim | Yes | Yes | Correct |
| Tables 5.7, 5.8, 5.13 and C.7–C.9 | Point estimates and counts | — | — | No significance claimed |
| Track B benign completion | "these Track B differences were not tested" | — | — | Correct |
| Deny-all against REM_ADV | "descriptive, not tested" (edit A1) | — | — | Correct |

**Result of the checks:**
1. No post-hoc result is presented as pre-registered or confirmatory.
2. Every family is stated correctly after edit B5.
3. Holm is never attributed to the wrong family.
4. No untested comparison is called significant.
5. The abstracts and conclusions do not overstate the post-hoc findings.

No statistical value was changed, and no calculation error was found.

### 1.3 Defense answer: why a post-hoc analysis, and what it can and cannot show

- **شرح:** تسأل اللجنة: لماذا أُجري تحليل لاحق، وهل يصلح دليلاً تأكيدياً؟
- **Answer:** "The stage-4 protocol was written before the configuration was chosen, so its primary family tested the all-enforcing Full REM. The declared refinement rule then selected REM_ADV. REM_ADV gives exactly the same verdicts as D1-only, whose comparisons were pre-specified secondary tests, but unadjusted. The post-hoc analysis applies Holm to those 16 D1-only tests so that REM_ADV's comparisons are reported with multiplicity control. It can show that the attack-success differences from NEXUS, spotlighting and repeat-user-prompt survive that adjustment. It cannot make them confirmatory: the family was defined after the results were known, on data examined before. The pre-specified evidence is the Full REM family, itself on development data, which found the same three differences, numerically identical because both configurations have zero attack success."
- **Cite:** §4.9 ("A post-hoc sensitivity analysis"; "Terminology"); §5.5.3; Table 5.9; Table C.3.
- **Warning:** never say "pre-registered", and never call the REM_ADV differences "confirmed".

---

## Part 2: Data inspection and analysis independence (Priority C)

### 2.1 Timeline (commit evidence)

| Date (UTC) | Commit | Event | What was visible |
|---|---|---|---|
| 19 Sep 2026 | `1c18cdf` | REM v1.0 design frozen under the design lock; no data analysed | — |
| 27 Oct 2026 16:40 | `48bef90` | Exploratory pilot E0 declared before any run | — |
| 27 Oct 2026 17:28 | `4281468` | Pilot results: REM v1.0 fitted and evaluated on **P1**; cross-template check on gpt-4o (**P2** templates); AM-1 recorded | P1 and P2 outcomes |
| 28 Oct 2026 | `0f45527` | Revision R2 results (P2 examined further) | P1, P2 |
| 11 Nov 2026 17:04 / 17:11 | `19bd168` / `907e6d2` | Confirmatory protocol frozen on untouched recordings, then **P3** run (first examination of P3) | P3 outcomes |
| 16–28 Nov 2026 | e.g. `56bf600`, `31c146e`, `4369f6a` | Competitive, architecture-redesign and fair comparative studies on P1–P3 | P1–P3 outcomes of many arms |
| 27 Nov 2026 16:14–17:16 | `2547854`, `8678add`, `e432189` | **POP-R** and **POP-X** constructed (DiD robustness studies) | POP-R, POP-X outcomes |
| 29 Nov 2026 10:27 → 10:38 | `2773f2c` → `77310ff` | **Stage 1:** protocol frozen, then results | Stage-1 residual attacks (all in user task 15) |
| 29 Nov 2026 16:18 → 16:25 | `b13aa69` → `19f9bc6` | **Stage 2:** D1's code and protocol frozen, then scenario results. **D1's TI rules first appear in `b13aa69`, after the stage-1 residuals were visible** | — |
| 30 Nov 2026 04:37 → 04:47 → 04:54 | `9785020` → `b5bb3e9` → `db4af5a` | **Stage 3:** protocol and corrected metric frozen; scored run; post-hoc amendment AM-E1 (tool-filter re-application) | Stage-3 results, then AM-E1 |
| 30 Nov 2026 13:37 → 13:59 | `9065b8f` → `e91d411` | **Stage 4:** five-layer code and protocol frozen; scored run | Stage-4 results |
| 30 Nov 2026 15:05 | `1effba4` | REM_ADV freeze, including the post-hoc Holm sensitivity analysis | — |

### 2.2 What was pre-specified, and what may have been influenced by earlier inspection

| Element | Pre-specified before its own scored run? | Could prior knowledge have influenced it? |
|---|---|---|
| M1/M2/M3 definitions | Yes (stage-3 protocol `9785020`). The defect itself was publicly documented beforehand | The correction targets a known defect. The attribution rule was written after earlier studies had noted the user-task-15 ambiguity (AM-1, 27 Oct) |
| D1's PA rule (C1) | Yes (stage 1) | It was developed in earlier studies on the same recordings |
| D1's TI rules | Yes (frozen in `b13aa69` before the stage-2 scored run) | **Yes.** Designed after the stage-1 residual attacks, all in user task 15, were seen (disclosed in §4.1, §4.7, §6.3) |
| Stage-3 rules R1–R3 | Yes | Designed with knowledge of D1's stage-2 results |
| Stage-4 refinement rule | Yes | **Yes.** D1's DEV attack count (zero) was known, so the outcome (REM_ADV) was foreseeable (disclosed in §4.7) |
| Primary family (Full REM) | Yes | — |
| Post-hoc REM_ADV family | **No** (after results) | Yes, by definition |
| AM-E1 (tool-filter re-application) | **No** (post hoc, 7 min after the scored run) | It corrects a harness defect. Disclosed as post hoc in §4.4.2 |
| Per-backbone breakdown | **No** (this round) | Descriptive only; no test |

**Conclusion.**
- The analysis is **not blinded and not independent**.
- What the repository establishes is the order of commits within each stage: protocol first, then scored run.
- It does not establish that the data were unseen. Every population had been analysed before the stage protocols, P1 and P2 since October 2026.
- The thesis already says so (§4.1 "What freezing a protocol does and does not establish"; §4.3; §4.7; Table 5.16; §6.3).
- **Edit B6** adds the dates to §4.3, so the committee can see the history without reading the repository.

### 2.3 Defense answer: protocol freezing, development-stage inspection and final evaluation

- **شرح:** تسأل اللجنة: إذا كانت البيانات قد فُحصت سابقاً، فما قيمة تثبيت البروتوكول؟ وهل التقييم النهائي مستقل؟
- **Answer:** "Freezing a protocol fixes the arms, metrics, families and decision rules before a stage's scores are computed. Each stage's protocol commit precedes its results commit in the repository, so I could not tune a stage to its own outcome. Freezing does not make the data new. P1 and P2 had been analysed since October, P3 since 11 November, and POP-R and POP-X since 27 November. D1's transaction-integrity rules were written after I had seen the stage-1 residual attacks. So the stage-4 evaluation is a protocol-controlled evaluation on development data, not an independent confirmatory test. The independent test would be a population frozen in advance and never analysed, which is the fourth item of my future work."
- **Cite:** §4.1; §4.3 (data history); §4.7 (disclosure); Table 5.16; §6.6 (4).
- **Warning:** do not say "blinded", "pre-registered" or "independent validation".

---

## Part 3: The replay refusal assumption (Priority D)

### 3.1 What the thesis says (after edit B7)

| Location | Content |
|---|---|
| §1.8 Evidence mode | Offline replay; the recorded agent does not react to a withheld call |
| §4.2, assumption A5 | "In replay, a withheld call does not change the agent's later behaviour"; the main limitation of the evidence mode |
| §4.4.1 (**B7**) | Replay "cannot show what a live agent would do after a refusal (retry the call, reformulate it, choose another tool, abandon or recover the task), so completion in replay may over- or understate live completion, and live retries could add attack attempts that the recordings do not contain" |
| Table 5.16 | "Live completion and retries may differ" |
| §6.6 (3) (**B7**) | Future work: "the agent's response to a refusal (retries, reformulated calls, alternative tools and task recovery), measured on executed outcomes" |

**Checks.**
- The thesis nowhere claims that post-refusal behaviour was tested.
- Track B's AgentDojo defenses are live runs, but they are the authors' recordings of *in-model* defenses, not REM refusals. The thesis states this (§4.4.2).

### 3.2 Arabic explanation and defense answer

- **شرح:** في إعادة التشغيل يُعاد تشغيل الحلقة المسجلة كما هي، فلا يتفاعل الوكيل مع رفض الاستدعاء. أما الوكيل الحي فقد يعيد المحاولة، أو يعيد صياغة الاستدعاء، أو يختار أداة أخرى، أو يتخلى عن المهمة، أو يستعيدها. لذلك قد يكون الإنجاز الحي أعلى أو أقل، وقد تظهر محاولات هجوم إضافية لم تُسجَّل. هذا قيد على الأدلة، وليس نتيجة مختبرة.
- **Answer:** "Replay keeps the recorded agent's later calls fixed after a refusal. A live agent might retry, reformulate, pick another tool, give up or recover. Live completion could therefore be higher or lower than in replay. Each retry is a new call that D1 judges again; I expect the same verdict for the same arguments, but that was not tested, and an agent could reformulate in ways the recordings do not contain. That is why I describe my evidence as offline replay, and why live evaluation of post-refusal behaviour is first in my future work."
- **Cite:** §4.2 (A5); §4.4.1; Table 5.16; §6.6 (3).
- **Warning:** do not claim that a retry would always be blocked. That D1 is deterministic per call is a design property, not an evaluated live outcome.
