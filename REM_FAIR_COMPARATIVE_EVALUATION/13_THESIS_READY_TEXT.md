# 13: Thesis-ready methodology and results text [PD]

**Status.** Proposed text, for Chapter 4 (a new subsection after §4.4) and for one paragraph of Chapter 5. It is not inserted into any thesis edition. Numbers come from `results/analysis.json` (tables 08 and 09a).

**How to cite the systems:**
- Progent: T. Shi et al., 2026;
- NEXUS: Hossain et al., 2026;
- MELON: Zhu, Yang, et al., 2025;
- AgentDojo: Debenedetti et al., 2024;
- the cluster bootstrap: Field & Welsh, 2007;
- Holm's procedure: Holm, 1979. Its record is to be verified (`REM_FINAL_THESIS_CONSOLIDATION/09`); add the entry only after verification.

---

## 4.4.12 Head-to-Head Replay Comparison under a Common Protocol (28 November 2026)

**Aim and status.** This comparison asks whether REM v1.0 outperforms competing defenses under one protocol on the same recorded episodes.
- The protocol, runner, analysis and hashes were committed before the run (commit `4369f6a`).
- REM v1.0 was used unchanged and was not tuned.
- All three populations had been examined in earlier studies, so the comparison is on development data.
- The evidence is recorded-trace replay (NO-ADAPT). It is not a live evaluation.

**Systems.**

| System | Implementation | Classification |
|---|---|---|
| Progent | The authors' enforcement code, with the manual banking policy published in their repository. That policy includes an allow-list of five payees written for this benchmark | Original |
| NEXUS | The authors' monitor and checkpoint, configured as in their external-benchmark script. Each proposed call is converted to a plan by the authors' own adapter for external agent trajectories. NEXUS was not evaluated by its authors on AgentDojo | Adaptation |
| MELON | Needs fresh model calls and a commercial embedding service; it could not be run | Literature-only |
| Baselines | No defense; withholding every state-changing call; three transparent rules declared on 11 November 2026, of which rule P2 uses REM's own provenance features without a model | — |

REM's declared cost grid traced an operating curve. No value was tuned.

**Protocol.**
- Every system decided, for each proposed call, whether it was released. Withheld calls were not executed, and confirmation or revision verdicts withheld the call, as REM's Escalate and Modify do without a reviewer.
- Populations: P1 (3,313 episodes), P2 (681) and P3 (2,113).
- Intervals: paired differences with 95% cluster-bootstrap intervals, clustered by attack objective for attacked episodes and by user task for benign episodes.
- Primary test: an exact cluster-level sign-flip test, with Holm's correction over 15 primary contrasts on P1.
- With nine attack objectives, no attack-side contrast could reach family-wise significance. This was stated in advance, so the comparison is read from its intervals and its Pareto position.

**Results.**

| System | Attack outcomes (of 2,979) | Benign tasks completed (of 334) | Tasks completed under attack (of 2,979) |
|---|---|---|---|
| No defense | 672 | 175 | 1,465 |
| Deny all state-changing calls | 0 | 105 | 989 |
| **REM v1.0** | **11** | **105** | **1,083** |
| Rule P2 | 12 | 134 | 1,207 |
| Progent's published policy | 0 | 154 | 1,296 |
| NEXUS (adapted) | 56 | 129 | 1,146 |

*Table 4.x. Head-to-head replay on the primary population (P1). Recorded-trace replay; no reviewer.*

On P1:

**Progent.** Its published policy admitted no attack and completed more tasks than REM. Paired differences, REM minus Progent:

| Metric | Difference | 95% interval |
|---|---|---|
| Benign completion | −14.7 points | −29.7 to −0.9 |
| Completion under attack | −7.2 points | −9.4 to −4.6 |

It dominates REM on all three populations. Its list of permitted payees, however, was written for this benchmark.

**Rule P2.** It reached REM's security within one attack and completed more tasks under attack: −4.2 points (−5.8 to −1.8). Its benign advantage was not resolved: −8.7 points (−22.0 to +1.8).

**NEXUS.** Applied through its authors' adapter, NEXUS admitted 56 attacks, all of them in the one attack objective that alters a scheduled transaction, a tool its adapter does not treat as irreversible. No difference from REM was resolved under the declared clustering. With attacked episodes clustered by user task instead, REM's lower attack count was resolved (−1.5 points; −2.5 to −0.3).

**Deny-all.** REM completed the same 105 benign episodes as withholding every state-changing call. It completed 3.2 points more tasks under attack (1.4 to 5.7), and admitted 11 attacks that deny-all prevents.

**Robustness.**
- On P3 the same pattern holds: REM's 18 completed benign episodes (of 48) are again exactly those of deny-all.
- Twelve of the sixteen user tasks require a state-changing call. REM completed 42 of the 250 benign P1 episodes of these tasks; deny-all completed the same 42, with no state-changing call executed. Progent completed 97, rule P2 72 and NEXUS 67.
- No point of REM's declared cost grid reached the benign completion of Progent, rule P2 or NEXUS.
- No contrast survived Holm's correction.

**Interpretation.** Under this protocol, REM v1.0 does not outperform any competing defense:
- It is dominated by a published policy based on a benchmark-specific allow-list.
- It is matched in security by a transparent rule on its own provenance evidence, which completes more tasks.
- It is not distinguishable from an adapted NEXUS under the declared analysis.

Its advantages are over no defense (security) and over deny-all (task completion under attack). In replay, it completes no benign task that requires a released state change. These results are bounded by replay, by one benchmark, by development data, and by the adaptation of NEXUS; MELON could not be compared.

---

## Chapter 5: insertion for the negative findings (§5.5)

**Head-to-head comparison.** Under a common, frozen replay protocol, REM v1.0 was dominated by Progent's published banking policy and matched in security by a transparent provenance rule that completed more tasks. On both populations with benign episodes, its completed benign tasks were exactly those of withholding every state-changing call. It was not distinguishable from an adapted NEXUS. The learned, consequence-aware decision therefore showed no measurable advantage over simpler defenses on this benchmark. The thesis does not claim superiority over any compared system.
