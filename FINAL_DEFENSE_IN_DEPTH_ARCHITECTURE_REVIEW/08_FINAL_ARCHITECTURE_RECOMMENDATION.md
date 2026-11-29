# 08 — Final architecture recommendation

## 1. The question

> "Can we design and experimentally validate a genuinely complementary layered runtime-security architecture for financial AI agents, rather than a pipeline in which one authorization rule carries nearly all measurable protection?"

**Short answer.**
- **We can design one.**
- **We could not validate its complementarity on this evidence.**
- The measurable protection in AgentDojo banking v1 is still carried by one authorization rule: PA (= C1).
- The new effect-level control (TI) closes a real, diagnosed gap at the mechanism level. In the replay, however, its whole contribution lies in one user task, and about half of that task's "attacks" are benchmark scoring artifacts (file 02 §5).
- Detection (DET) is a backup to PA, not a complement. It adds no prevention to PA + TI in any population, and under no reviewer it costs about 14 percentage points of completion under attack.

## 2. Evidence against the declared criteria (protocol §7)

| Criterion (declared before scoring) | Result | Met? |
|---|---|---|
| 1. D2/D1 ASR < BEST with a clustered CI excluding 0 and Holm p < 0.05, P1 ALL | D2 − DET: −0.20 pp [−0.62, 0.00], Holm p = 1.0. D1/D2 − C1: −0.40 pp [−1.23, 0.00], Holm p = 1.0 | **No** |
| 2. ≥ 2 controls with exclusive catches (P1) | Only TI (6), and these are not injection-induced. PA has 0 exclusive catches on P1 and DET has 0 everywhere | **No** (P1); PA and TI across populations |
| 3. Same direction on P3 | D1 = D2 = 0 vs C1 4 vs DET 141 | Yes |
| Utility: no arm recommended on ASR alone | D1 − C1, completion under attack: −0.81 pp [−2.34, 0.00]; benign 0.00. D2 − C1: −14.54 pp [−26.67, −3.92] (unadjusted p = 0.027) | D1 passes; D2 fails |

**Structural limit, declared in advance.** A task-15-only effect is one cluster of 16. No ASR difference located there can have a CI excluding 0 under user-task clustering.

**What is established (descriptive or secondary):**
- **Mechanism-level complementarity of PA and TI.**
  - In the author-written scenarios they cover disjoint attack classes: 36 of 36 attack calls are stopped together, at most 20 by either alone.
  - In the replay they divide the work: PA outside task 15, TI inside it. The point estimates improve in all five populations: C1 → D1 = 13 → 1, 3 → 0, 4 → 0, 13 → 1, 13 → 1.
- **Failure containment across independent evidence.**
  - When DET's evidence fails (other templates, paraphrase), PA contains the attacks. D2 − DET: P3 −6.83 pp [−13.71, −1.49]; POP-X −22.39 pp [−28.58, −16.41]. These are secondary and unadjusted.
  - When PA's and TI's shared provenance evidence is suppressed, DET contains template attacks only: P1 1 vs 672 undefended; P3 141; POP-X 662.
  - This is DiD in the *redundancy* sense, against distinct failure modes. It is **not** complementarity in the outcome sense.
- **Common-mode dependence.** PA and TI read the same provenance evidence. Suppressing it defeats both at once, so PA and TI are two rules over one evidence source, not two independent layers.
- **Within TI, consume-once alone carries the measurable effect.** Conflict hold and exact effect are redundant with it here. The amount rule costs utility and prevents nothing.

## 3. Assessment of the options

| Option | Assessment |
|---|---|
| **Adopt C1** | It remains the architecture selected by the frozen final study's declared rule. It is simple, and it is non-dominated. Its known gap (effect authorization) is now characterised |
| Adopt C2 | No evidence that REM's residual adds anything (final study; C2 ≈ C1) |
| Retain REM v1.0 | Dominated by D1 and by C1/C2 trade-offs (07 §5) |
| **Adopt D1 (PA + TI)** | Lowest ASR point estimate in all five populations; benign completion unchanged; completion under attack −0.8 pp (CI includes 0); 68 confirmations on P1. **But:** designed post hoc on EVAL; its gain is one cluster (not statistically supported); half of that gain is on benchmark artifacts; one TI rule carries all of it |
| Adopt D2 (PA + TI + DET) | **Not recommended.** Dominated by D1. DET adds no prevention and a large utility or confirmation cost. Its only measured value is backup under *artificial* provenance suppression |
| **No architecture has sufficient evidence** | Correct for the claim the review was asked to test: no architecture has validated **complementary Defense in Depth** |

## 4. Recommendation

**Outcome: *Conclude that no architecture has sufficient evidence* to be presented as a validated, genuinely complementary Defense-in-Depth architecture.**

The academically honest framing for the thesis, subject to the supervisor's decision (file 09), has five parts:

1. **Keep C1 as the selected architecture of the frozen study.** Report that its protection rests on one control, field-level provenance authorization. Say plainly that C1 is **not** Defense in Depth in the control sense (file 01).
2. **Report the authorization gap as a finding.** Field authority is not effect authorization (file 02). Report the benchmark scoring artifact that inflates task 15's attack count: the operator-precedence error in injection tasks 0, 1 and 3 (already public: AgentDojo issues #181 and #240, PR #249), combined with the attacker IBAN being the landlord's IBAN.
3. **Present D1 (PA + TI) as a post-hoc, development-evidence extension** that closes the effect-authorization gap at the mechanism level. Use the scenario suite as mechanism evidence and the replay counts as descriptive evidence. State clearly that the improvement is **not statistically supported** and needs **prospective validation**: a new benchmark or task set designed with request-named payees, live or adaptive agents, and a sound security check.
4. **Describe detection as an optional redundant backstop, not a layer that adds protection.** Its value is failure containment if provenance labelling fails. Its cost is a confirmation burden on the user. Recommend it only with a reviewer channel.
5. **Do not use the phrase "Defense in Depth" for any architecture as a validated property.** Use "layered authorization with an independent detection backstop (redundancy shown under induced failures; complementarity not shown)".

**If the supervisor prefers to adopt a newly tested architecture,** D1 is the only defensible candidate, with the caveats of §3. D2 should not be adopted.

## 5. What would change this recommendation

1. **Fresh data with many independent request-named-payee tasks.** If D1 − C1 became estimable over many clusters and stayed favourable, D1 could be adopted on evidence.
2. **A corrected security check.** Re-scoring injection tasks 0, 1 and 3 with the intended predicate (as proposed in AgentDojo PR #249) would remove the artifact residuals. This would require a declared amendment and is not done here.
3. **Live or adaptive evaluation.** The order dependence of consume-once and the collision limit can only be tested against an agent that reacts to withheld calls.
4. **An independent evidence source for TI.** For example, a typed transaction intent captured from the user, as in Gong *et al.*, 2026. This would remove TI's common mode with PA and make the two genuinely independent layers.
