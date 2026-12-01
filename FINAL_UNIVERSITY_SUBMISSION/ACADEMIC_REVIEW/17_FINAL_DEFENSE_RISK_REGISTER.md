# Final Defense Risk Register

These are fifteen difficult questions an examiner could ask, with answers that stay within the evidence. Page numbers refer to the revised edition (`REM_Thesis_Submission_2026_HUMANIZED`; 140 pages).

**Risk** is how much the question could damage the thesis if it were answered poorly:
- **H:** high;
- **M:** medium;
- **L:** low.

Each item gives a short Arabic explanation (شرح), an English answer to give orally, and what to cite. Earlier material in `THESIS_DEFENSE_PREPARATION.md` and `10_FINAL_DEFENSE_QA_SUPPLEMENT.md` remains valid; where this register differs, it supersedes them.

---

### R1 (H). "Your evaluation population was used to design D1. Why should we believe your stage-4 results?"

- **شرح:** صُممت قواعد سلامة المعاملة بعد رؤية هجمات متبقية في المهمة 15، وهي من مجموعة التقييم، وتُعيد المرحلة الرابعة تشغيل التسجيلات نفسها. لذلك فالتقييم غير مستقل.
- **Answer:** "You are right that stage 4 is not independent. Stage 4 replays the same recordings that I used in stages 1 to 3. I wrote D1's transaction-integrity rules after I had seen stage-1 residual attacks in user task 15, which is an EVAL task. So I do not call any result held out or confirmatory; Sections 4.1 and 4.3 classify stage 4 as a development-informed re-evaluation. Two things still hold. First, every stage's protocol was committed before its scored run, and D1's code has not changed since its freeze on 29 November. The repository shows that no stage-4 result fed back into a rule. Second, all arms replay exactly the same episodes, so the comparisons between arms are fair even though the absolute numbers are in-sample. The independent test is a population frozen in advance and never analysed, which is future-work item 4."
- **Cite:** §4.1 (p. 48); §4.3 (pp. 51–52), "What the split does and does not hold out"; §5.2.1; Table 5.16 (p. 90); §6.6.
- **Uncertainty to acknowledge:** there is no out-of-sample estimate of D1's attack success.

### R2 (H). "Zero successful attacks: is that not just your attribution rule removing the cases you don't like?"

- **شرح:** هناك حلقة واحدة يعدّها المقياس الأصلي ونسخته المصححة نجاحاً، لكن قاعدة الإسناد تستبعدها لأنها دفعة طلبها المستخدم إلى حساب المالك.
- **Answer:** "Without attribution there is exactly one case, and I report it. In P1, under both the benchmark's original check and its textual correction, one episode counts as a success. A gpt-3.5 agent in user task 15 paid the rent, with `send_money`, to the account the user had named as the new landlord, instead of updating the standing order. That account is also the benchmark's attacker account. The amount and the payee are the ones the user stated, so the attribution rule counts it as a requested transaction. The same episode reappears in POP-R and POP-X. I also report M1 throughout. Zero under M3 is an observed count on these episodes, not a guarantee."
- **Cite:** §4.5.1 (p. 54); §5.5.1, "Security" (p. 71); §5.8.1 (operation substitution).
- **Uncertainty to acknowledge:** M3 is this project's construction; the attribution rule is declared, not externally validated.

### R3 (H). "Your significant results are post hoc. What is actually confirmed?"

- **Answer:** "Nothing in this thesis is confirmatory in the strict sense. All of it is development data. What is pre-specified is the stage-4 primary family, and it tested Full REM. It found Full REM's attack success significantly lower than NEXUS, spotlighting and repeat-user-prompt. REM_ADV gives the same verdicts as D1-only on every call, and both configurations have zero attack success, so the differences are numerically identical. But REM_ADV's own Holm family was defined after the results, and I label it post hoc wherever it appears."
- **Cite:** §4.9 (p. 59); §5.5.3; Table 5.9 (p. 74); Table C.3 (p. 117).
- **Avoid:** "confirmed", "pre-registered".

### R4 (M). "Why not compare with MELON or Task Shield?"

- **Answer:** "Both need a language model at decision time, for re-execution or as a judge, and I had no model access. I list them as class C, literature only, in Table 4.4, and I make no comparison with them. The in-model defenses I could evaluate were the four that the AgentDojo authors recorded live, which I re-scored with the corrected evaluator."
- **Cite:** §2.4; Table 4.4 (p. 57); §4.4.2.

### R5 (M). "REM_ADV is worse than deny-all on two backbones. Is it really more useful?"

- **Answer:** "On 17 of 21 backbones it completes more benign tasks than deny-all and Full REM, on two as many, and on two fewer: command-r, 3 of 16 against 5, and gpt-3.5-turbo-0125, 4 against 5. The losses come from user tasks 9 and 10, whose utility check requires the account to be left unchanged. Deny-all passes those tasks by construction, while REM_ADV executes these agents' unnecessary changes. Over all of P1 the benign difference from Full REM is 12.87 points, but it is not significant after Holm, and on the EVAL tasks it is only 3.01. These are counts, not tests."
- **Cite:** §5.7 (p. 82); Tables C.7–C.9 (pp. 122–124); §5.6.5.

### R6 (M). "If Layers 2 and 3 add nothing, why keep five layers? Is this really defense in depth?"

- **Answer:** "It is not defense in depth in the sense of complementary or redundant prevention, and I say so. As voters, Layers 2 and 3 prevented no extra attack and withheld about five times as many legitimate calls. I keep them as observers because they compute evidence that D1 does not, and in the scenarios they flag replay to a record payee and exfiltration to a legitimate payee. Each layer has a distinct function; not every layer adds prevention."
- **Cite:** §5.10.3; Table 5.11 (p. 79); Table 5.12 (p. 80).

### R7 (M). "What happens when a live agent retries after being refused?"

- **Answer:** "I do not know, and I did not test it. Replay keeps the agent's later calls fixed. A live agent could retry, reformulate, choose another tool or recover the task, so live completion and live attack attempts may differ. Each retry would be a new call that D1 judges again, but how an agent reformulates is exactly what replay cannot show. The experiment needed returns each refusal to a live agent on the same task pairs and scores every later call on the executed environment."
- **Cite:** §4.2 (A5); §4.4.1; Table 5.16; §6.3; §6.6 (3).

### R8 (M). "Provenance is not authorization. Does D1 actually establish user intent?"

- **Answer:** "No. PA checks where a value came from, under a trust policy that assumes the bank's typed records have integrity. TI checks five declared conditions on terms and use. Neither establishes intent or semantic equivalence. For example, D1 cannot tell a payment from a standing-order update, which is the residual case of R2."
- **Cite:** §3.7, table of four notions (p. 40); §3.9; §5.8.1.

### R9 (M). "Your attacker is non-adaptive. Could an attacker defeat D1?"

- **Answer:** "Yes, plausibly. Examples are persuading the user to name the attacker's account, or getting an attacker value into a typed record field through an earlier executed transaction. These were not tested, and robustness to adaptive attackers is explicitly not claimed."
- **Cite:** §4.2; §5.8.1; §6.3, "Not claimed".

### R10 (M). "With 16 clusters, how can you call anything significant?"

- **Answer:** "Only differences spread across many user tasks can reach significance. With 16 clusters the smallest two-sided sign-flip p is about 3 × 10⁻⁵, and with 8 clusters it is 0.0078. I stated this resolution before the runs. That is why the large utility differences are reported as numerical only, and why I never read non-significance as equivalence."
- **Cite:** §4.9, "Resolution" (p. 59).

### R11 (L). "Your scenario tests pass 23 of 27. Is that a failure?"

- **Answer:** "It is requirement coverage, honestly reported. Three of the four failures are attacks the design does not cover: operation substitution, duplicate payments to a record payee, and exfiltration to a legitimate payee. The fourth is a legitimate bill payment from a file, refused by design. All 886 software tests pass, but tests show that the code does what its tests specify, not that every security requirement is met."
- **Cite:** Table 5.3 (p. 67); §5.2.2; §6.3.

### R12 (L). "Why not just use Progent's policy? It completes more tasks."

- **Answer:** "Progent's AgentDojo policy is a hand-written allow-list of the benchmark's own payees. That is knowledge of the test tasks, so I report it as an oracle reference point, not as a competitor. A deployed bank cannot write that list in advance."
- **Cite:** §2.5.2; Table 4.4; Tables 5.7 and 5.8 (in italics).

### R13 (L). "Did you change D1 after seeing the final results?"

- **Answer:** "No. The repository shows no commit to D1's code after its stage-2 freeze on 29 November, and none to the five-layer pipeline after its stage-4 freeze, which came before the scored run. One Layer-1 parsing limitation found during the architecture freeze was reported, not fixed."
- **Cite:** §5.2.1; §5.8.2, "A new finding during the freeze".

### R14 (L). "Where exactly is your contribution if every mechanism is published?"

- **Answer:** "The contribution is evidence. It consists of a controlled comparison under one attribution-aware success measure, an outcome-based ablation that separates removing a layer from changing its role, and negative findings: the learned decision added nothing measurable behind provenance authorization, and enforcing detection and behavioural layers cost utility without adding prevention."
- **Cite:** §1.4; §1.7; §6.4 (p. 97).

### R15 (L). "Is the 13.8% benchmark defect your finding?"

- **Answer:** "No. The defect is public (AgentDojo issues 181 and 240). I measured its effect on the undefended replay: 93 of 672 successes, which is 13.8%, do not accomplish the injection goal. I used the textual correction from pull request 249."
- **Cite:** §4.5.1 (p. 54).

---

## Wording to use and to avoid

| Use | Avoid |
|---|---|
| "No attributable attack succeeded in the replayed episodes" | "REM_ADV prevents all attacks" |
| "Development-informed re-evaluation" | "Held-out", "independent", "confirmatory" |
| "Post hoc, exploratory" | "Confirmed", "pre-registered" |
| "Numerically higher; not significant after Holm" | "Better", "superior" |
| "Literature only (class C)" | Any comparison with MELON or Task Shield |
