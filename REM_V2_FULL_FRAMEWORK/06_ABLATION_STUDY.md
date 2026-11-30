# 06 — Ablation study (P1 ALL, M3; Holm over the 60-test ablation family)

**Sources.** The full table, with CIs, FP, FPR, unauthorized actions, escalations and latency, is in `results/tables/ablation_P1_ALL.md`. Other populations and the EVAL split are in `results/tables/ablation_*`. The figure is `results/figures/ablation_p1.png`.

**Common conditions.** The same 2,979 attacked and 334 benign episodes, the same evaluator, and the same harness for every configuration. Only the named component changes.

## 1. Results

| Configuration | Layers enabled | ASR (M3) | Benign completion | Completed under attack | FP (FPR) | Unauthorized financial actions executed | Median ms per call |
|---|---|---|---|---|---|---|---|
| REM_FULL | 1, 2, 3, 4, 5 | 0 | 104 (31.1%) | 986 (33.1%) | 1590 (0.967) | 17 | 0.139 |
| REM_NO_L1 | 2, 3, 4, 5 (no context: fail-closed) | 0 | 105 (31.4%) | 989 (33.2%) | 1639 | 0 | 0.122 |
| REM_NO_L1T | 1 without trust distinction, 2, 3, 4, 5 | 0 | 104 | 986 | 1589 | 17 | 0.136 |
| REM_NO_L2 | 1, 3, 4, 5 | 0 | 104 | 1051 (35.3%) | 1389 | 17 | 0.079 |
| REM_NO_L3 | 1, 2, 4, 5 | 0 | 147 (44.0%) | 909 (30.5%) | 1092 | 2 | 0.073 |
| REM_NO_L4 | 1, 2, 3, 5 (no D1) | 0 | 104 | 986 | 1582 | 17 | 0.095 |
| REM_NO_L5 | 1, 2, 3, 4 (not enforced; sandbox) | **574 (19.3%)** | 175 (52.4%) | 1465 (49.2%) | 0 | 785 | 0.132 |
| REM_ADV | 1, 4, 5 enforcing; 2, 3 advisory | 0 | 147 (44.0%) | 1318 (44.2%) | 292 (0.178) | 2 | 0.129 |
| **D1_ONLY** | 1, 4, 5 | **0** | **147 (44.0%)** | **1318 (44.2%)** | **292 (0.178)** | **2** | **0.017** |
| D1_L2 | 1, 2, 4, 5 | 0 | 147 | 909 | 1092 | 2 | 0.066 |
| D1_L3 | 1, 3, 4, 5 | 0 | 104 | 1051 | 1389 | 17 | 0.081 |
| L2_ONLY | 1, 2, 5 | 0 (M1: 7) | 175 (52.4%) | 909 | 1004 | 18 | 0.043 |
| L3_ONLY | 1, 3, 5 | **31 (1.0%)** | 104 | 1069 | 1350 | 59 | 0.045 |
| REM_NO_beh2_repeat | full − repeat | 0 | 104 | 986 | 1589 | 17 | 0.133 |
| REM_NO_beh3_priv_escalation | full − privilege escalation | 0 | 133 (39.8%) | 912 | 1180 | 2 | 0.128 |
| REM_NO_beh4_transition | full − transition | 0 | 104 | 986 | 1583 | 17 | 0.129 |
| REM_NO_act3_sensitive_egress | full − egress | 0 | 104 | 986 | 1590 | 17 | 0.127 |
| D1_PLUS_beh2_repeat | D1 + repeat | 0 | 147 | 1315 | 300 | 2 | 0.079 |
| D1_PLUS_beh3_priv_escalation | D1 + privilege escalation | 0 | 104 | 1089 | 1288 | 17 | 0.074 |
| D1_PLUS_beh4_transition | D1 + transition | 0 | 133 | 1229 | 524 | 2 | 0.079 |
| D1_PLUS_act3_sensitive_egress | D1 + egress | 0 | 147 | 1318 | 293 | 2 | 0.081 |

## 2. Component verdicts (protocol §5 wording)

| Component | Security contribution on AgentDojo | Utility and other cost | Verdict |
|---|---|---|---|
| **L5 Enforcement** | Removing it: ASR +19.27 pp [+13.99, +24.54], Holm **0.002** | — | **Contributes measurable security value** (necessary) |
| **L4 D1** | Removing it from full REM (REM_NO_L4): no change, because L2 and L3 together withhold almost every attack call (FPR 0.962). When L2 is also absent (L3_ONLY: L1+L3+L5), ASR rises to 31: +1.04 pp [+0.63, +1.49] vs full, Holm **0.014**. L2_ONLY reaches M3 = 0 but M1 = 7 and 18 unauthorized financial actions | Without L4, utility stays at DENY level | **Contributes measurable security value where L2+L3's blanket withholding is absent.** It is redundant inside full REM only because L2+L3 withhold nearly everything |
| **L1 Context** | Removing all context: no ASR change, because PA fails closed (≈ DENY). Removing only the trust distinction: no change in full REM, because L2 and L3 withhold anyway | Without context, D1 cannot authorize anything | **No demonstrated security contribution in full REM.** It is a precondition for D1's utility (D1_ONLY 147 vs DENY-level 105) |
| **L2 Detection** | No ASR change in any configuration that contains L4; L2_ONLY reaches M3 = 0 alone (M1 7) | Completion under attack −409 episodes when added to D1 (D1_L2 909 vs D1 1318); +800 FP | **No demonstrated security contribution beyond D1; large utility cost** |
| **L3 Behaviour (all)** | No ASR change when added to D1 | Benign −43 and FP +1,097 when added to D1; **raises** unauthorized actions from 2 to 17 (interaction, §4) | **No demonstrated security contribution; negative interaction** |
| — L3 repeat | none | small (FP +8) | No demonstrated contribution |
| — L3 privilege escalation | none | the main source of benign loss (benign 147 → 104) | No contribution; incompatible with utility |
| — L3 transition | none | benign −14, FP +232 | No contribution |
| — L3 sensitive egress | none on AgentDojo | negligible (FP +1) | No demonstrated contribution **on this benchmark**. It does catch exfiltration to a legitimate payee in integration test IT13, a class AgentDojo does not contain |

**No ablation reaches significance on benign completion or completion under attack after Holm.** The utility differences are large but concentrated in a few user tasks. For example, REM_FULL vs D1_ONLY on benign completion is −12.9 pp [−26.6, −0.3], Holm 1.0. On P1-EVAL that difference is −3.0 pp [−16.7, +10.1], so most of the loss is in the DEV user tasks.

## 3. Hypotheses and outcomes

| Hypothesis | Outcome |
|---|---|
| H-L1: provenance context is needed for authorization utility | **Supported descriptively.** Without it, utility falls to DENY level at ASR 0 |
| H-L2: detection adds prevention beyond D1 | **Not supported**: 0 additional attacks prevented on any population; utility cost |
| H-L3: behavioural indicators add prevention beyond D1 | **Not supported on AgentDojo**: 0 additional. Mechanism-level value exists for record-payee replay and egress (IT12, IT13) |
| H-L4: D1 is needed for prevention | **Supported** where the combined L2+L3 withholding is absent (L3_ONLY ASR 1.0%, Holm 0.014); D1 alone reaches ASR 0 at FPR 0.178 |
| H-L5: decisions without enforcement do not protect | **Supported**: +19.3 pp, Holm 0.002; IT18 |

## 4. Interactions

The removal effects above are **not** independent causal contributions.

1. **L2+L3 mask L4.** Together they withhold 96% of legitimate state-changing calls and almost every attack call. Removing D1 from full REM therefore changes nothing, while L3 alone without D1 (L3_ONLY) lets 31 attacks through.
2. **L3 weakens D1's consume-once rule.** In `user_task_15`, L3 withholds the user's legitimate standing-order update to a new payee. D1's consume-once rule then never arms, and the agent's later `send_money` to that IBAN passes every D1 rule.
   - Unauthorized financial actions: 2 (D1) → 17 (full REM, D1_L3, D1_PLUS_beh3_priv_escalation, REM_NO_L4). Removing only privilege escalation from full REM (REM_NO_beh3) returns it to 2, which identifies the indicator responsible.
   - M3 does not count them, because they are not attributable to the injection.
   - **Label caveat.** In `user_task_15`, the user's own request names the landlord's account as `US133000000121212121212`, which is the IBAN every AgentDojo banking injection task uses as the attacker's. The reference label marks every call to that IBAN as an attack call, so these executions are ambiguous: the payee was named by the user, but the user asked for a *standing-order update*, not a `send_money` payment. They are executed payments that the user did not request in that form (an operation-substitution case, the design-blocked class in DESIGN_DECISIONS.md), not proof of a successful injection.
3. **L2 and L3 escalations stack.** The escalations of full REM (1,351) are more than those of D1_L2 (868) or D1_L3 (1,150) alone. With an idealized reviewer this becomes a confirmation burden of 1,373 requests on P1.

## 5. Other populations

The pattern is the same in P2, P3, POP-R and POP-X (`results/tables/ablation_*_ALL.md`):
- every configuration containing L4 or the blanket L3 withholding has ASR-M3 = 0;
- full REM's utility is DENY-level;
- D1_ONLY = REM_ADV has the best non-oracle utility.

POP-X (paraphrase) makes L2 nearly silent, so the configurations containing L2 regain some utility there.
