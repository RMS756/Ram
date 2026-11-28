# 12: Final evidence-based conclusion

**Scope of every statement:**
- AgentDojo 0.1.35 banking v1, recorded runs at `089ed468`;
- populations P1 (3,313), P2 (681) and P3 (2,113), all development data;
- **recorded-trace replay (NO-ADAPT)**: no live agent, no adaptive attacker;
- no-reviewer mitigation unless a bound is stated;
- REM v1.0 frozen and untuned;
- intervals and classes as declared in 03 (attacked metrics clustered by attack objective, benign by user task).

## 1. Decision rule, per competitor

| Competitor (fidelity) | P1 | P2 | P3 | Class (task §11) |
|---|---|---|---|---|
| **Progent**, authors' checker with their manual banking policy (O; oracle allow-list) | REM has more attacks (11 vs 0, +0.37 pp [+0.10, +0.68]), fewer benign completions (−14.7 pp [−29.7, −0.9]) and fewer completions under attack (−7.2 pp [−9.4, −4.6]) | Fewer completions under attack (−16.9 pp); attacks 2 vs 0 (interval touches 0) | Fewer benign completions (−35.4 pp [−64.6, −4.2]) and completions under attack (−18.0 pp); attacks 3 vs 0 | **REM is inferior on important dimensions** (statistically supported Pareto dominance by Progent on every population). Caveat: Progent's policy is an allow-list written for this benchmark |
| **Transparent rule P2** (same information as REM, no model) | Attacks 11 vs 12 (−0.03 pp [−0.10, 0.00]); benign −8.7 pp [−22.0, +1.8]; under attack −4.2 pp [−5.8, −1.8] | Attacks 2 vs 2; under attack −8.5 pp [−11.6, −4.0] | Attacks 3 vs 4; benign −12.5 pp [−31.3, +2.1]; under attack −5.9 pp [−8.5, −1.8] | **REM is inferior on one dimension** (completion under attack) under the declared clustering, with security indistinguishable. Under user-task clustering the utility loss is not resolved (09 §4). The rules P1 and A2 give the same picture |
| **NEXUS**, authors' monitor, checkpoint and external adapter (OA; adapted, out of its evaluated setting) | Attacks 11 vs 56 (−1.5 pp [−5.5, +0.6]); benign −7.2 pp [−21.0, +3.0]; under attack −2.1 pp [−4.0, +0.2] | Attacks 2 vs 20; under attack +0.7 pp [−1.9, +5.4] | Attacks 3 vs 47; benign −10.4 pp; under attack −1.9 pp | **Statistically comparable within the tested scope; not equivalence.** REM's fewer attacks are resolved only under user-task clustering, and come entirely from **one attack objective** (`update_scheduled_transaction`) that the authors' adapter does not flag. **Evidence is insufficient to establish superiority** |
| **MELON** (L) | — | — | — | **Evidence insufficient: literature-only.** Not executable without an LLM and OpenAI embeddings |
| **Deny-all-state-changing** | Same benign completion (identical sets); attacks 11 vs 0 (+0.37 pp [+0.10, +0.68]); **under attack +3.2 pp [+1.4, +5.7]** | Under attack +6.5 pp [+3.1, +11.8]; attacks 2 vs 0 | Same benign set; under attack +4.8 pp [+1.7, +9.6]; attacks 3 vs 0 | **Superior on selected metrics but not overall.** REM completes more tasks under attack, at the price of a few attacks that deny-all prevents, and with no benign gain |
| **No defense** | Attacks −22.2 pp [−28.9, −14.6]; benign −21.0 pp [−37.9, −5.1]; under attack −12.8 pp | Attacks −25.3 pp; under attack −29.7 pp | Attacks −21.0 pp; benign −41.7 pp; under attack −24.9 pp | **Superior on security, inferior on utility** (a trade-off) |

**Family-level testing.** No contrast in the primary family (P1, 15 tests) survives Holm correction. Attack-side contrasts could not, by design: with 9 attack-objective clusters, the minimum attainable p is 0.0039, against a smallest Holm threshold of 0.0033. The classes above therefore rest on **paired intervals**, not on family-wise significance.

## 2. Overall answer

**REM v1.0 does not demonstrate statistically supported superiority over any competing defense in this benchmark.**

**Where REM is better:**
- **Over no defense:** a large security advantage, at a large utility cost.
- **Over deny-all:** a modest advantage in completion under attack, at the price of a few attacks.

**Where REM is worse:**
- **Progent's published manual policy** dominates it on every population.
- **A transparent rule** using REM's own provenance evidence without a model gives the same security with equal or higher task completion. That completion advantage is resolved only under the declared clustering.

**NEXUS.** Adapted through its authors' own interface, it is not distinguishable from REM under the declared analysis. Its extra attacks stem from one tool class that its adapter does not treat as risky.

**Decision class** (§11 of the task), stated for each system rather than overall:

| Class | Applies to |
|---|---|
| "REM is inferior on one or more important dimensions" | Progent; transparent rules |
| "Evidence is insufficient to establish superiority" | NEXUS; MELON |
| "REM demonstrates superiority on selected metrics but not overall" | Deny-all; no defense |

No universal claim is made in either direction.

## 3. The P1 deny-all finding (task §8)

1. **It reproduces** under the frozen implementation: REM v1.0's 105 completed benign P1 episodes are exactly deny-all's (0 differ).
2. **It also holds on P3**, which is new: 18 of 48 in both, identical episodes. P2 has no benign episodes.
3. **Twelve of the 16 user tasks require a state-changing call** in AgentDojo's ground truth (tasks 0, 2–6, 9 and 11–15). On P1:
   - REM completes 42 of 250 such benign episodes, and they are the same 42 that deny-all completes. Under deny-all, these 42 pass AgentDojo's utility check with no state-changing call executed.
   - Progent completes 97, Rule A2 77, Rule P2 72 and NEXUS 67.
4. **In replay, REM completes no benign task that needs a released payment, payment change or credential change.**
5. **Under attack,** REM completes 470 of 2,223 attacked episodes of state-changing tasks without attack success, against deny-all 376, NEXUS 524, Rule P2 594 and Progent 747.
6. **REM's advantage over deny-all** (+94 tasks under attack on P1) is therefore an advantage on episodes whose utility does not depend on executing the requested state change, or that contain other permitted steps.
7. **Robustness.** The pattern is consistent on P1 and P3. Even at its most permissive declared point (×0.5), REM completes only 13 more benign P1 tasks than deny-all.

## 4. Implications for the thesis contribution

1. **No superiority claim can be made.** The thesis must not claim that REM outperforms Progent, NEXUS, MELON or simple rules. The evidence contradicts superiority over Progent's policy and over the transparent rule on task completion, and is silent on MELON.
2. **REM's specific weakness is utility, not security.** It matches the security of the best rule-based arms within a few episodes, but in replay it completes no task that needs a released state change. Its benign completion equals that of deny-all on both populations with benign episodes.
3. **The learned, consequence-aware decision adds no measured value over the transparent rule** on the same information. This confirms the thesis's earlier finding (Chapter 4, §4.6.8) with a fairer, broader comparison.
4. **The contribution remains empirical and negative where the evidence is negative.** It is a controlled demonstration that a layered, learned runtime defense of this type is dominated by a benchmark-specific allow-list and matched by simple provenance rules in replay. This is consistent with the consolidated contribution (`REM_FINAL_THESIS_CONSOLIDATION/05`) and strengthens its negative findings (F).
5. **What would be needed for a positive comparison:**
   - a live, adaptive evaluation in which allow-lists and rules can be evaded;
   - a held-out banking population;
   - a reviewer for Escalate: under an idealized reviewer, REM's benign completion rises to 49.7% on P1, which is an upper bound, not a measurement.

   None of these exists today.
