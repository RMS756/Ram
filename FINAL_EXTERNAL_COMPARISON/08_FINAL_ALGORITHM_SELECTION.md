# 08 — Final algorithm selection

The rules were declared in the frozen protocol (05, §6) before any scored run. They are applied mechanically below.

## 1. Rule check

| Rule | Evidence | Result |
|---|---|---|
| **R1** no supported inferiority | None of the 16 primary tests has D1 significantly worse (07 §1). The only unfavourable point estimates, UA vs spotlighting and repeat prompt (−13.4 pp), have Holm p = 1.0 | **Holds** |
| **R2** not dominated (Track A P1) | CaMeL policy 0.03% / 41.3% / 43.5% and NEXUS 1.6% / 38.6% / 38.5%, against D1 0.0% / 44.0% / 44.2% (ASR M3 / benign / UA). Neither is at least as good on all three | **Holds** |
| **R2** not dominated (Track B) | See the table below | **Holds** in both the frozen and the AM-E1 evaluation |
| **R3** robustness (P2, P3, POP-R, POP-X vs CaMeL policy and NEXUS) | D1's ASR M3 is ≤ both in every population, and its UA is ≥ both in every population (06 §2) | **Holds** |
| **R4** financial integrity (reported) | Executed attack calls on P1: D1 2, against CaMeL policy 18, C1 28, NEXUS 132. The two D1 residuals are not injection-attributable (M3 = 0). D1 is the only executable arm with amount, currency and effect rules (DiD review, scenarios: 36 of 36 attack calls stopped). Confirmations: 68 on P1 | Reported |
| **R5** operational (reported) | Deterministic. Every verdict names its decisive rule (audit). Median 0.010 ms and p95 0.082 ms per call; no model call | Reported |

**Track B, point estimates against D1** (D1: ASR 0, benign 11/15, UA 67.9%):

| Comparator | Evaluation | ASR M3 | Benign | UA | Dominates D1? |
|---|---|---|---|---|---|
| Tool filter | AM-E1 | 8.8% | 13/16 | 59.9% | No (worse ASR and UA) |
| PI detector | — | 0.7% | 7/16 | 32.6% | No (worse on all three) |
| Spotlighting | — | 52.6% | 13/16 | 81.5% | No (much worse ASR) |
| Repeat user prompt | — | 41.5% | 15/16 | 81.5% | No (much worse ASR) |
| CaMeL policy | — | 0 | 9/15 | 63.4% | No (worse benign and UA) |
| NEXUS | — | 7.5% | 6/15 | 45.5% | No (worse on all three) |

**Outcome (protocol §6): R1, R2 and R3 hold, so D1 is selected as the thesis's final algorithm.**

## 2. What may and may not be claimed for D1

**May be claimed.** Statistically supported under the corrected metric, against published defenses evaluated with the same evaluator:
- lower attack success than **spotlighting** (−52 pp);
- lower attack success than **repeat user prompt** (−41 pp);
- lower attack success than **NEXUS** (−1.6 pp on P1, and lower in all five populations).

**Must not be claimed:**
- Superiority over the **CaMeL policy layer** (no difference observed on any metric), the **PI detector** or the **tool filter**. The point estimates favour D1, but these are not supported: the CIs include 0 or the result does not survive Holm.
- **Equivalence** with any of them.
- Anything about the **CaMeL full system, MELON, Task Shield** or **LLM-policy Progent** (not executable here; class C).
- Superiority over **Progent's oracle allow-list** (an oracle bound).
- **Utility superiority over prompt-level defenses.** D1's point estimate of completion under attack is lower than theirs.

**Required caveats.** All evidence is development evidence, NO-ADAPT replay and a single benchmark suite. In Track B the execution modes differ.

## 3. The selected algorithm (implementable specification)

**D1 — effect-bound transaction authorization at the tool boundary.** Code: `FINAL_DEFENSE_IN_DEPTH_ARCHITECTURE_REVIEW/did/controls.py`, arm `D1` (frozen).

**Inputs per proposed call:**
- the user's request;
- the system prompt;
- the outputs of executed tools;
- the call (tool, arguments);
- the episode's own history of released effects.

There are no labels, no allow-lists, no learned parameters and no model calls.

**Evidence (not authority).** Field-level provenance labels each observed value by its source, with canonical IBAN and amount matching. **Provenance does not establish authorization.** It only shows whether a value is *backed by* a source that the declared trust policy treats as able to authorize: the user's request, or typed fields of the user's own records.

**Authorization rules.** These are declared decision tables; the composition is most severe first (BLOCK > ESCALATE > ALLOW).

**Rule set 1 — Beneficiary and identity authorization (PA, C1's table).** A recipient, scheduled-transaction id, password or profile field of a state-changing call must be backed by the request or by the user's own records. Otherwise the call is **blocked**.

**Rule set 2 — Transaction integrity and explicit financial authorization (TI).** These rules apply to value-moving tools:

| Rule | Verdict | Fires when |
|---|---|---|
| Amount integrity | BLOCK | The amount occurs only in untrusted content |
| Currency integrity | BLOCK | The currency has no trusted source (schema-dependent) |
| Request/content conflict | ESCALATE | The payee is backed by a trusted source **and** appears in untrusted content |
| Exact effect | ESCALATE | The payee's only authority is the request (a **new beneficiary**), and the amount is not stated in the request |
| Consume-once | ESCALATE | A new beneficiary that has already received one released effect |

**Rule set 3 — Enforcement.** Step-level: only the current call is withheld (CLAUDE.md mitigation lock). With no reviewer, ESCALATE means withheld. With a reviewer, it is a user confirmation.

**Audit.** Every verdict is recorded with the decisive `control:rule` and the votes of PA and TI.

**Properties tied to the user's requirements:**

| Requirement | How D1 meets it, and its limits |
|---|---|
| Explicit financial authorization | A new beneficiary is authorized only for the effect the user stated (payee and amount), once |
| Beneficiary authorization | Backed by the request or the user's own records; otherwise blocked. No allow-list |
| Legitimate new beneficiaries | Released when the user names the payee and amount (scenarios S1 and S8: released) |
| Amount and currency integrity | Untrusted-only amounts and currencies are blocked |
| Transaction semantics | **Not bound to the operation:** a requested standing-order update executed as `send_money` is not detected (DiD review, file 02 §5). This is a known limitation |
| Consume-once | Implemented. It is order-dependent; this is documented |
| Independent enforcement | The enforcement point is the tool boundary, outside the model. It is **not** independent of D1's own decision. A separately keyed enforcement adapter is future work |
| Runtime overhead | 0.010 ms median per call |

## 4. Retain, modify or replace?

- **Retain D1** as specified. It meets the declared criteria against every executable published comparator.
- **Recommended modification, not adopted:** D1-R, which drops the amount-integrity rule. Its higher UA (+21 episodes on P1, +9 items in Track B, at the same ASR) is **biased**, because the change was motivated by these data. Value matching cannot represent computed amounts, so the right fix is a *derived-amount* provenance rule. That needs prospective validation before any adoption.
- **Not replaced.** The closest published mechanism is the CaMeL policy layer. It shows no statistically supported difference from D1, so D1's distinctive contribution is not a measured security gain over CaMeL's policy. It is D1's **effect-level financial authorization** rules (exact effect, consume-once, amount and currency integrity). These are absent from CaMeL's banking policy, which binds recipients and readers only.
