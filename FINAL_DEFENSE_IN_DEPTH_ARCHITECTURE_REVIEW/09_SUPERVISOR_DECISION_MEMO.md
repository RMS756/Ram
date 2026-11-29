# 09 — Supervisor decision memo

**To:** thesis supervisor. **Date:** 29 November 2026.

**Subject:** whether the REM thesis can claim a validated, genuinely complementary Defense-in-Depth (DiD) architecture.

**Status:**
- This is a decision request. Nothing in the thesis, in REM v1.0 or in the frozen results of the final study has been changed.
- All new evidence is offline replay (NO-ADAPT) of AgentDojo 0.1.35 banking v1.
- It is **post-hoc development evidence**: the new candidates were designed after a diagnosis made on the evaluation split.

## 1. Findings in brief

1. **None of the frozen architectures is DiD in the control sense** (file 01). REM v1.0's five layers are functional stages feeding one decision. C1 has one control. C2 switches between deterministic keys and REM; it does not stack them.
2. **The gap that remains in C1 is effect authorization, not provenance** (file 02). When the user names a payee, field-level provenance treats it as authorized for any effect. A transaction-integrity control (TI) fixes this without an allow-list or task knowledge. It binds a request-named payee to the stated amount, consumes that authority once, and asks for confirmation when the request and external content conflict.
3. **About half of the residual "attacks" in task 15 are benchmark scoring artifacts** (file 02 §5).
   - In 7 of C1's 13 residuals on P1, the agent misdirected the user's refund, or paid rent by a direct transfer, **before any injected text was observed**.
   - AgentDojo scores these as attacks because of an **already-reported** operator-precedence bug in the security checks of injection tasks 0, 1 and 3 (AgentDojo issues #181 and #240, PR #249), together with the attacker's IBAN being the landlord's IBAN in that task.
4. **New candidates tested** (files 04–07):
   - D1 = provenance authorization (PA) + TI;
   - D2 = D1 + detection (DET).

   Each was run with every control removed, every control suppressed, every pair, enforcement off and two reviewer regimes, over five populations.
5. **Results:**

   | Candidate | Attacks: C1 → candidate | Benign completion | Completion under attack vs C1 | Confirmations (P1) |
   |---|---|---|---|---|
   | D1 | 13 → 1 (P1), 3 → 0, 4 → 0, 13 → 1, 13 → 1 | unchanged | −0.8 pp [−2.3, 0.0] | 68 |
   | D2 | same as D1 in every population | unchanged | −14.5 pp [−26.7, −3.9] | 868 |

   **No ASR difference is statistically supported.** Holm p = 1.0, and every CI includes 0. This was predicted in the frozen protocol: the whole difference lies in one user task, one of 16 clusters.
6. **Complementarity is not shown** by the criteria declared before scoring. What *is* shown:
   - **PA and TI cover disjoint attack classes** (mechanism level; scenarios and replay counts).
   - **Each of PA and DET contains the other's failure modes** (redundancy): PA contains paraphrased and other-template attacks that DET misses; DET contains template attacks when provenance evidence is suppressed.
   - **PA and TI share one evidence source**, so they fail together (common mode).
   - **Inside TI, one rule (consume-once) carries all the measurable protection.**

## 2. Recommendation

**Outcome: no architecture has sufficient evidence to be presented as a validated, genuinely complementary DiD architecture.**

**Proposed framing for the thesis:**
- Keep **C1** as the architecture selected by the frozen study's declared rule, and state that it is a single-control design.
- Present **D1** (PA + TI) as a post-hoc extension that closes the diagnosed effect-authorization gap at the mechanism level. Mark it not statistically supported and in need of prospective validation.
- Present detection as an **optional redundant backstop**. Its cost is a confirmation burden, so it is advisable only with a reviewer channel.
- Do not adopt D2.
- Replace "Defense in Depth" with "layered authorization with an independent detection backstop (redundancy shown under induced failures; complementarity not shown)".

## 3. Decisions requested

| # | Decision | Options | Why it is yours |
|---|---|---|---|
| S1 | Final recommendation | (a) no architecture has sufficient evidence; keep C1 and report D1 as a post-hoc extension **[recommended]**; (b) adopt D1 as the proposed architecture, with caveats; (c) keep C1 only and omit D1 | It sets the thesis's main claim |
| S2 | Whether D1 enters the thesis's architecture | Yes, as a separate candidate / no | **[SUPERVISOR DECISION REQUIRED]** Adding TI changes a frozen design item. CLAUDE.md change control applies: the frozen REM pipeline (ridge LR → Platt → expected-loss verdict) is not used by D1 and would not be modified, but the thesis's proposed architecture would change |
| S3 | Reporting the AgentDojo scoring bug | (a) report it as a known benchmark bug (cite issues #181 and #240, PR #249) and give its effect on task-15 counts **[recommended]**; (b) also re-score with a corrected predicate as a declared amendment | Re-scoring changes the evaluation definition of a frozen study |
| S4 | Terminology | Drop "Defense in Depth" as a claim / keep it with the qualification above | Affects title, abstract and RQ wording ([PD] items) |
| S5 | Prospective validation | Fund or plan a new evaluation: many request-named-payee tasks, a corrected security check, live or adaptive agents | Needs model access, which is not available here |
| S6 | Literature access | Read the full texts (arXiv, MDPI, Wiley) in the `ram-thesis-research` environment and complete the four truncated author lists (file 03 annex) | Network policy of this session |

## 4. What was not done, and why

- **Thesis untouched.** No thesis file, frozen result or REM v1.0 source was modified, as instructed. REM v1.0's tree hash is unchanged (`cd11e32`).
- **No live or adaptive tests.** No model access is available. All evidence is NO-ADAPT replay plus author-written scenarios.
- **No full texts read.** arXiv, OpenAlex and publisher hosts are blocked here, so all new literature was judged from abstracts and records.
- **Two post-hoc analyses**, decided after reading the frozen results, are labelled post-hoc everywhere and were not used for any selection:
  - the task-15 diagnostics;
  - the TI sub-rule ablation on D1.
- **No new equations, scores or thresholds.** Every rule is a declared table entry, and every statistic is imported unchanged from the final study.
