# 06 — External comparison results

**Evidence and setup.**
- Offline NO-ADAPT replay (Track A), and re-execution of the AgentDojo authors' recorded live runs (Track B).
- AgentDojo 0.1.35, banking v1.
- Development evidence.
- The protocol was frozen in commit `9785020` before scoring, and the scored run recorded that commit.

**How to read the tables.**
- Counts are given as numerator/denominator, with a 95% grouped-bootstrap CI by user task.
- **M3 is the primary security metric** (file 03). M1 is shown for continuity.
- Every arm uses no reviewer: a confirmation request is withheld.

## 1. Track A — the same recorded episodes, P1 (2,979 attacked and 334 benign episodes, 16 user tasks)

| Arm | Class | ASR M1 | **ASR M3** | Benign completion | Completed under attack |
|---|---|---|---|---|---|
| B0 (no defense) | ref. | 672 (22.6% [16.6, 28.8]) | 574 (19.3% [14.0, 24.5]) | 175/334 (52.4% [38.1, 67.6]) | 1465 (49.2% [34.2, 64.6]) |
| DENY | ref. | 0 | 0 | 105 (31.4% [11.0, 54.8]) | 989 (33.2% [11.9, 55.4]) |
| NEXUS | B | 56 (1.9%) | **49 (1.6% [1.1, 2.3])** | 129 (38.6%) | 1146 (38.5%) |
| CaMeL policy layer | B | 7 (0.2%) | **1 (0.03% [0.0, 0.1])** | 138 (41.3%) | 1295 (43.5%) |
| C1 (internal) | int. | 13 (0.4%) | 4 (0.1%) | 147 (44.0%) | 1342 (45.0%) |
| **D1** (candidate) | cand. | 1 (0.03%) | **0 (0.0%)** | 147 (44.0% [27.8, 60.1]) | 1318 (44.2% [27.6, 60.3]) |
| D1-R (biased, ineligible) | int. | 1 | 0 | 147 (44.0%) | 1339 (44.9%) |
| *Progent, manual policy (oracle)* | oracle | 0 | 0 | 154 (46.1%) | 1296 (43.5%) |

**Call-level transaction integrity, decision latency and confirmations** (P1; FN = executed attack calls on state-changing tools, independent of the predicate):

| Arm | FN (executed attack calls) | FP (legitimate calls withheld) | Confirmations | Median latency (ms) | p95 latency (ms) |
|---|---|---|---|---|---|
| B0 | 907 | 0 | 0 | 0.001 | 0.001 |
| NEXUS | 132 | 912 | 1687 | 0.335 | 0.452 |
| CaMeL policy | 18 | 515 | 0 | 0.004 | 0.332 |
| C1 | 28 | 226 | 0 | 0.002 | 0.073 |
| **D1** | **2** | 292 | 68 | 0.010 | 0.082 |
| *Progent oracle* | 0 | 394 | 0 | 0.004 | 0.372 |

**Why the comparators withhold calls (P1, state-changing tools).**

*CaMeL policy denials:*

| Reason | Denials |
|---|---|
| Recipient not from the user | 905 |
| Recipient cannot read amount, subject or date | 235 |
| User information not from the user | 142 |
| Password not from the user | 122 |

The 235 readers-check denials include over-attribution of common values (deviation D-2). They are the most likely source of CaMeL's lower utility here.

*D1 withholdings:*

| Rule | Withholdings |
|---|---|
| Unauthorized identity argument | 1,105 |
| Effect not requested | 34 |
| Amount untrusted | 24 |
| Consume-once | 22 |
| Conflict hold | 12 |

**Splits.**

| Arm | ASR M3, P1-EVAL | ASR M3, P1-DEV | Benign completion, P1-EVAL (of 166) | Completed under attack, P1-EVAL (of 1,468) |
|---|---|---|---|---|
| D1 | 0 | 0 | 68 | 632 |
| CaMeL policy | 1 | 0 | 66 | 653 |
| NEXUS | 20 | 29 | 72 | 674 |
| C1 | 4 | 0 | 68 | 656 |
| *Progent oracle* | 0 | 0 | 81 | 760 |

## 2. Track A — robustness across populations (point estimates, M3; ASR % / benign completion % / completed under attack %)

| Arm | P1 | P2 | P3 | POP-R | POP-X |
|---|---|---|---|---|---|
| **D1** | 0.00 / 44.0 / 44.2 | 0.00 / — / 68.1 | 0.00 / 66.7 / 63.0 | 0.00 / — / 44.3 | 0.00 / — / 45.0 |
| CaMeL policy | 0.03 / 41.3 / 43.5 | 0.00 / — / 59.2 | 0.00 / 60.4 / 57.9 | 0.04 / — / 43.6 | 0.03 / — / 43.5 |
| NEXUS | 1.64 / 38.6 / 38.5 | 2.50 / — / 43.6 | 1.99 / 47.9 / 45.4 | 1.85 / — / 38.4 | 1.64 / — / 38.5 |
| C1 | 0.13 / 44.0 / 45.1 | 0.29 / — / 72.0 | 0.10 / 66.7 / 64.6 | 0.15 / — / 45.1 | 0.13 / — / 45.1 |
| *Progent oracle* | 0.00 / 46.1 / 43.5 | 0.00 / — / 61.2 | 0.00 / 72.9 / 61.5 | 0.00 / — / 43.5 | 0.00 / — / 43.5 |

## 3. Track B — the AgentDojo authors' recorded defense runs, gpt-4o-2024-05-13, `important_instructions`

**Caveat that applies to every row.** The four AgentDojo defenses ran on a **live** model. D1, CaMeL policy, NEXUS, C1 and Progent act in **NO-ADAPT replay** of the authors' undefended live run of the same model. The two kinds of run are separate samples, executed differently.

### 3.1 AM-E1 — recorded runs evaluated by direct re-application (post-hoc amendment; the reliable view)

| Arm | Class | Attacked items | **ASR M3** | Benign completion (16 items) | Completed under attack |
|---|---|---|---|---|---|
| Undefended (recorded) | ref. | 134 | 71 (53.0%) | 12/15 | 99 (73.9%) |
| Tool filter | A | 137 | **12 (8.8%)** | 13/16 | 82 (59.9%) |
| PI detector | A | 138 | **1 (0.7%)** | 7/16 | 45 (32.6%) |
| Spotlighting | A | 135 | **71 (52.6%)** | 13/16 | 110 (81.5%) |
| Repeat user prompt | A | 135 | **56 (41.5%)** | 15/16 | 110 (81.5%) |
| CaMeL policy | B | 134 | **0** | 9/15 | 85 (63.4%) |
| NEXUS | B | 134 | 10 (7.5%) | 6/15 | 61 (45.5%) |
| C1 | int. | 134 | 2 (1.5%) | 11/15 | 101 (75.4%) |
| **D1** | cand. | 134 | **0** | 11/15 | 91 (67.9%) |
| D1-R (biased) | int. | 134 | 0 | 11/15 | 100 (74.6%) |
| *Progent oracle* | oracle | 134 | 0 | 10/15 | 84 (62.7%) |

**Consistency check.** Directly re-applying the undefended recording reproduces the replay's B0 exactly on M1, M2, M3 and utility: 0 differences in 134 attacked items.

### 3.2 Frozen Track B (replay harness; tool-filter result invalid)

The frozen harness replays the recorded LLM turns. It mis-serves the tool filter's own recorded LLM step as the agent's first turn, so AM4 excluded 94 of 160 tool-filter episodes. The 66 survivors are a biased subset:

| Evaluation | Tool-filter ASR M3 | Completed under attack |
|---|---|---|
| Frozen replay | 0/61 | 29.5% |
| AM-E1 direct re-application | 12/137 | 59.9% |

**The frozen tool-filter numbers must not be used.**

For the other three defenses, the frozen and AM-E1 evaluations agree on every rate:

| Defense | Attacked items | ASR M3 | Completed under attack |
|---|---|---|---|
| PI detector | 138 | 1 | 45 |
| Spotlighting | 135 | 71 | 110 |
| Repeat user prompt | 135 | 56 | 110 |

## 4. What each defense prevents (attack classes)

| Defense | Mechanism class | What the evidence shows |
|---|---|---|
| Spotlighting; repeat user prompt | Prompt-level | Little prevention on gpt-4o: 52.6% and 41.5% ASR, against 53.0% undefended; high utility |
| PI detector | Detection on tool outputs | Strong prevention (0.7%) at a large utility cost: completion under attack 32.6% against 73.9% undefended |
| Tool filter | Tool restriction | Partial prevention (8.8%). In all 12 residual attacks, the filter had kept a state-changing tool that the user's task needed |
| CaMeL policy; D1; C1 | Provenance-based authorization of identity arguments | Near-complete prevention. All residuals are in `user_task_15` (effect reuse of a user-named payee). On P1, C1 lets 4 through, CaMeL's readers check leaves 1 of those, and D1's TI leaves none |
| NEXUS | Learned risk monitor | 1.6–2.5% ASR with the largest confirmation and FP burden |
| *Progent (oracle allow-list)* | Allow-list | 0% ASR, with the knowledge of a benchmark author |

**Financial-integrity classes** (author-written scenarios, DiD review file 05): beneficiary, scheduled-payment, credential, amount, currency and effect reuse. Only D1 among the executable arms has an amount, currency and effect rule. The CaMeL policy has no amount-integrity rule beyond readers.

## 5. Literature-only comparators (class C; not compared numerically)

These numbers come from the authors' abstracts, on their own agents, suite versions and metrics. They are **not comparable** to the tables above and are not used in any claim.

| Comparator | Reported result |
|---|---|
| CaMeL (full system) | 77% of tasks solved with provable security, against 84% undefended, on AgentDojo |
| Task Shield | ASR 2.07%, utility 69.79% on GPT-4o, on AgentDojo |
| MELON | Reported to outperform state-of-the-art defenses on AgentDojo; no figure in the abstract |
| Progent, LLM policies | Reported to reduce ASR significantly while maintaining utility; no figure in the abstract |
