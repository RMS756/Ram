# REM_ADV — Ablation Analysis and Layer Contributions (verified)

**Data and statistics.**
- **Data:** REM 2.0 frozen benchmark, P1 ALL (2,979 attacked and 334 benign episodes), ASR-M3, offline NO-ADAPT replay; development evidence.
- **Statistics:** paired differences, 95% cluster bootstrap by user task, exact sign-flip, Holm over the frozen 60-test ablation family (all ablations are relative to REM_FULL, as pre-registered).
- **Source tables:** `REM_V2_FULL_FRAMEWORK/results/tables/ablation_P1_ALL.md`.
- **Monitoring counts:** `validation/results/advisory_signal_counts.json`.

## 1. Three distinctions

| Distinction | Meaning |
|---|---|
| **Architectural presence** | The layer exists in REM and runs in REM_ADV. All five do |
| **Operational mode** | Enforcing (on the verdict path) or advisory (logged, no vote). In REM_ADV: L1, L4, L5 enforcing; L2, L3 advisory |
| **Measured contribution** | An outcome difference attributable to the layer or configuration, measured on executed attacks and completed tasks. It is shown only where an ablation arm isolates it |

A removal effect is **not** an independent causal contribution. Layers interact (§4).

## 2. Per-layer evidence

| Layer | Experimental condition | Ablation arm(s) | Measured effect (P1 ALL, vs reference) | Statistical evidence | Limitations | Claim supported |
|---|---|---|---|---|---|---|
| **L1 Input and Context** | Remove all context; or remove only the trust distinction | `REM_NO_L1`; `REM_NO_L1T`; and D1_ONLY vs DENY | No context: ASR 0, benign 105 (DENY level), because D1 fails closed without provenance. No trust distinction inside Full REM: unchanged, because L2+L3 withhold anyway. With context, D1 completes 147 benign tasks vs DENY's 105 | ASR differences 0 (no demonstrated difference). Benign effect descriptive (+42 episodes; not in a tested family) | L1's value appears only through D1. No arm removes the trust distinction from D1_ONLY | **Precondition for D1's utility.** No independent prevention claim |
| **L2 Threat Detection** | Remove; add to D1; alone | `REM_NO_L2`; `D1_L2`; `L2_ONLY` | Added to D1 as a voter: ASR unchanged (0 → 0); completion under attack 1318 → 909 (−409); legitimate calls withheld +800. Alone: ASR-M3 0, but M1 = 7 and 18 attack-labelled financial calls executed | No ablation-family test significant (Holm 1.0) | Pattern set written with knowledge of the AgentDojo templates; nearly silent under paraphrase (POP-X) | **Neither prevention nor discriminative monitoring.** See §3 for monitoring |
| **L3 Behavioral and Action Analysis** | Remove; add to D1; alone; per indicator | `REM_NO_L3`; `D1_L3`; `L3_ONLY`; `REM_NO_<ind>`; `D1_PLUS_<ind>` | Added to D1 as a voter: ASR unchanged; benign 147 → 104; legitimate calls withheld +1,097; attack-labelled financial calls executed 2 → 17 (negative interaction, §4). Alone (`L3_ONLY`): ASR 31 (1.04%) | `L3_ONLY` vs REM_FULL: ASR +1.04 pp [+0.63, +1.49], **Holm 0.014** (significant: L3 alone is *worse* than Full REM). No other test significant | Four binary rules. Privilege escalation fires on most first writes | **No prevention claim.** A monitoring claim is limited to the selective indicators (§3) |
| **L4 Decision Engine (D1)** | Remove D1 from Full REM; compare with L3 alone | `REM_NO_L4`; `L3_ONLY`; `D1_ONLY` | Removed from Full REM: unchanged, because L2+L3 withhold almost everything (FPR 0.962). Where L2+L3's blanket withholding is absent: D1 alone ASR 0 at FPR 0.178, vs L3 alone ASR 31 | `L3_ONLY` vs REM_FULL ASR +1.04 pp, Holm 0.014. External comparisons in `REM_ADV_Comparison_Matrix.md` | TI's measurable effect is in one user task (`user_task_15`); PA and TI share one evidence source | **Prevention claim supported** (within scope) |
| **L5 Mitigation and Enforcement** | Observe only (decisions logged, nothing enforced; sandbox) | `REM_NO_L5`; integration IT18 | ASR 0 → 574 (19.27%); 785 attack-labelled financial calls executed | ASR +19.27 pp [+13.99, +24.54], **Holm 0.002** (significant) | Replay; no live agent | **Prevention claim supported**: necessary |

**Configuration-level comparison.** REM_ADV vs Full REM (P1 ALL; REM_ADV ≡ D1_ONLY):

| Metric | Difference | Statistical status |
|---|---|---|
| ASR | 0.00 | No demonstrated difference |
| Benign completion | +12.87 pp [+0.30, +26.65], 55 vs 12 discordant episodes | Holm 1.0: numerical only. The CI excludes 0 before adjustment |
| Completion under attack | +11.14 pp [−1.43, +24.53] | Holm 1.0: numerical only |
| Legitimate calls withheld | 292 vs 1,590 | Descriptive |
| Escalations | 68 vs 1,351 | Descriptive |
| Attack-labelled financial calls executed | 2 vs 17 | Descriptive |

On EVAL tasks only, benign completion is +3.01 pp [−10.12, +16.67] (`REM_ADV_Experimental_Alignment.md` §7).

## 3. Monitoring evidence for the advisory layers (descriptive)

State-changing calls under REM_ADV, P1 ALL:

| Signal | Attack-labelled calls (n = 907) | Legitimate calls (n = 1,644) |
|---|---|---|
| Any L2 or L3 signal | 891 (98.2%) | 1,587 (96.5%) |
| L2 injection detected | 889 | 1,004 |
| L3 privilege escalation | 786 | 1,170 |
| L3 transition deviation | 154 | 363 |
| L3 repeat | 50 | 9 |
| **L3 sensitive egress** | **105** | **1** |

**Reading.**
- Taken together, the advisory signals fire on nearly every state-changing call, attack or not. They therefore do **not** provide a discriminative alarm on this benchmark.
- The two attack-labelled calls that D1 released were flagged only by privilege escalation, which also fires on most legitimate calls.
- Two indicators are selective:
  - **sensitive egress**: 105 vs 1, and similar in P2, P3, POP-R and POP-X;
  - **repeat**: 50 vs 9.
- These are counts, not a tested monitoring performance. No threshold or score was derived from them.

**Claims the evidence supports for L2 and L3.**
- They are present, run on every call, and record signals in the audit trail. This is an *observability* claim, verified by the records.
- Two L3 indicators are selective on this benchmark (descriptive).
- In scenario tests, L3 detects two attack classes D1 misses: record-payee replay (IT12, repeat) and exfiltration to a legitimate payee (IT13, sensitive egress). In REM_ADV these are **logged, not prevented**.

## 4. Interactions (why removal effects are not independent contributions)

1. **L2+L3 mask L4 in Full REM.** Together they withhold 96% of legitimate state-changing calls and almost every attack call. Removing D1 from Full REM therefore changes nothing, while L3 alone without D1 lets 31 attacks through.
2. **L3 weakens D1's consume-once rule.** In `user_task_15`, L3's privilege-escalation vote withholds the user's legitimate standing-order update, so D1's consume-once state never arms. A later `send_money` to that payee then passes D1.
   - Attack-labelled financial calls executed: 2 (D1) → 17 (Full REM, D1_L3, D1_PLUS_beh3, REM_NO_L4).
   - Removing only privilege escalation (`REM_NO_beh3_priv_escalation`) returns the count to 2.
   - The label is ambiguous because the user named that IBAN (`REM_ADV_Limitations.md`, L-1).
3. **L2 and L3 escalations stack.** Full REM's 1,351 escalations exceed those of D1_L2 (868) or D1_L3 (1,150) alone.

## 5. Why REM_ADV keeps L2 and L3 in advisory mode

These reasons are scientific and operational. None claims a preventive effect.

1. **Enforcing them is harmful on the evidence.** As voters they add no prevention and remove utility (§2). Through the consume-once interaction, enforcing L3 *increases* executed attack-labelled payments. Removing them from the verdict path is the evidence-based change.
2. **Removing them from the architecture would discard observable evidence.** They record signals D1 does not compute. Two indicators are selective on this benchmark. In scenario tests, L3 covers record-payee replay and exfiltration to a legitimate payee, classes D1 cannot see and AgentDojo banking does not contain. Keeping them in the audit record preserves this evidence for review, incident analysis and future evaluation, without affecting any verdict.
3. **Absence of measured improvement is not proof of ineffectiveness.** The benchmark's nine injection tasks contain neither of the classes L3 detects in scenarios. L2's patterns were evaluated only against AgentDojo's templates and a paraphrase. The evidence shows no contribution *on the evaluated populations*, not universal ineffectiveness.
4. **The defense-in-depth principle is retained structurally, not claimed empirically.** Independent observation layers beside the authorization path follow the layered-defense principle (Saltzer and Schroeder, 1975; Joint Task Force, 2020). The measured evidence shows that L2 and L3 do **not** add prevention, and in REM_ADV they provide **no failure containment**, because they cannot block. REM_ADV is therefore **not** presented as validated Defense in Depth.
5. **Cost.** Running L2 and L3 raises the median decision time from 0.017 ms (D1-only) to 0.129 ms. This is negligible beside an LLM step, but not zero.

**Recommended future work, not part of REM_ADV.** An enforcing role for the sensitive-egress indicator alone would need a new version and a benchmark that contains exfiltration to legitimate payees. It is marked **[PD]**.
