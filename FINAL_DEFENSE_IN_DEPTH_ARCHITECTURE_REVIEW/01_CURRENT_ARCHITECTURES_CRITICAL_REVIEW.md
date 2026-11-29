# 01 — Critical review of the current architectures

**Scope.** REM v1.0, C1 (PA-3), C2 (HYB-4), C3 (CT-4) and C4 (DET-3), as frozen in `REM_FINAL_RESEARCH_AND_THESIS_2026` (stage 1 and stage 2 results). Nothing here changes those designs or their results; they are kept unchanged as historical baselines.

**Evidence.** Every count cited is from the frozen final study. It is offline recorded-trace replay (NO-ADAPT) and development-data evidence.

## 1. The test applied

A design is called **Defense in Depth (DiD)** here only if it meets two conditions:
- it contains **at least two preventive controls whose decisions are independent**, meaning each can withhold a call on its own evidence;
- there is evidence that **one control contains attacks when another fails**.

Several sequential components are not enough. A pipeline in which detection and behaviour only *feed* one decision is a single control with several **functional stages**. It is not several **security control layers**.

For each architecture, the review separates:
- functional stages (what processing happens);
- security control layers (which components can independently prevent an action);
- independent preventive controls;
- detection;
- authorization;
- transaction-integrity controls;
- enforcement.

## 2. Architecture by architecture

### 2.1 REM v1.0 (five layers, frozen)

| Aspect | Assessment |
|---|---|
| Functional stages | Five: input and context (segment trust: every tool output untrusted), detection (instruction-pattern indicator), behavioural analysis (evidence features), decision engine (ridge logistic regression → Platt calibration on the logit → consequence tier → policy predicates → expected-loss Bayes verdict), and step-level mitigation |
| Security control layers | **One.** Detection and behaviour are *features* of one logit. No component other than the Bayes verdict can withhold a call |
| Independent preventive controls | One (the expected-loss verdict). The policy predicates sit inside the same decision step |
| Detection | Yes, as evidence (`x_ctx2`), not as a control |
| Authorization | None in the sense of "who authorized this effect". Provenance is coarse (segment-level: every tool output is untrusted) |
| Transaction integrity | None. The amount enters only through the tier; there is no check of the recipient, amount or effect |
| Enforcement | Step-level; the current call only (CLAUDE.md mitigation lock) |
| Contains an attack when another component fails? | **No.** If the score is low, nothing else withholds the call |

**Evidence.**
- In the fair study, REM's benign completion equals that of deny-all.
- In the final study, removing or suppressing each REM evidence group changed outcomes by at most 3 attacks, with no supported effect.

Its five layers are functional stages. REM v1.0 is **not DiD** in the control sense.

### 2.2 C1 — PA-3 (provenance authorization)

| Aspect | Assessment |
|---|---|
| Functional stages | Field-level provenance labelling, then the authority table over identity arguments (recipient, id, password, profile), then step-level enforcement |
| Security control layers | **One** (PA) |
| Independent preventive controls | One |
| Detection | None |
| Authorization | **Field authority.** Each identity argument must come from the user's request or from typed fields of the user's own records |
| Transaction integrity | **None.** Amount, operation and number of effects are not checked |
| Enforcement | Step-level |
| Contains an attack when PA fails? | **No.** All residual attacks of C1 (13 on EVAL-P1) are in `user_task_15`, where the request names the attacker's account, so PA's evidence says "authorized". Nothing else is present to contain them |

### 2.3 C2 — HYB-4 (deterministic keys + REM v1.0 residual)

| Aspect | Assessment |
|---|---|
| Functional stages | Provenance keys (CONTRADICTED → Block; AUTHORIZED → Allow), otherwise REM v1.0's verdict |
| Security control layers | Two decision *paths*, but they **partition** the calls (a switch); they are not stacked |
| Independent preventive controls | Effectively one per call: whichever path applies decides alone |
| Detection | Inside REM's residual |
| Authorization | The same field authority as C1 |
| Transaction integrity | None |
| Enforcement | Step-level |
| Contains an attack when another component fails? | **No.** In task 15, the AUTHORIZED key releases the attack *before* REM is consulted, so REM cannot contain PA's failure |

**Evidence.**
- C2 − C1 ≈ 0.
- Removing REM's evidence groups from C2's residual changed outcomes by at most 3 attacks, with no supported effect.
- Replacing the residual by Block (`C2_resBlock`) gives 7 attacks.

### 2.4 C3 — CT-4 (consequence-tier decision table)

One decision table over REM's evidence, the tier, and the request-explicitness evidence of Rule A2. This is **one control**, with no independent authorization and no transaction integrity. It is not DiD.

### 2.5 C4 — DET-3 (detection-centric contrast)

| Aspect | Assessment |
|---|---|
| Structure | Detection → withhold state-changing calls after any detection. **One control** |
| Failure mode | Paraphrased injections (POP-X): ASR +16.69 pp. Nothing else contains them |
| Assessment | A single control, deliberately so (contrast arm) |

### 2.6 Prior evidence of a two-control composition

The C1 ablation family contained one arm that *is* a two-control composition: `C1_plusDET` (PA, plus Block of T_R after a detection).

| Arm | Attacks on EVAL-P1 | Completion under attack |
|---|---|---|
| C1 | 13 | — |
| C1_plusDET | 7 | −6.74 pp vs C1 |

This is the only prior indication that a second, independent control (detection) contained some of PA's failures. On EVAL-P1 the paired differences against C1 were:
- ASR −0.41 pp [−1.27, 0.00], sign-flip p = 1.0. **This is not supported.**
- Completion under attack −6.74 pp [−16.60, −0.06]. This is a cost. The new D2-TI arm (PA + DET → confirmation) reproduces this composition under the no-reviewer regime. Under that regime, ESCALATE and BLOCK both withhold the call, and T_R equals the state-changing set.

## 3. Summary

| Design | Functional stages | Independent preventive controls | Authorization | Transaction integrity | Detection as control | Contains another's failure | DiD? |
|---|---|---|---|---|---|---|---|
| REM v1.0 | 5 | 1 | — (coarse trust) | — | no (feature) | no | **No** |
| C1 | 3 | 1 | field authority | — | — | no | **No** |
| C2 | 3–4 | 1 per call (switch) | field authority | — | inside residual | no (key pre-empts) | **No** |
| C3 | 2 | 1 | request explicitness (evidence) | — | inside evidence | no | **No** |
| C4 | 2 | 1 | — | — | yes | no | **No** |
| (C1_plusDET, ablation) | 3 | 2 | field authority | — | yes | partially (13 → 7 attacks; descriptive) | *Candidate* |

**Conclusion.** None of the frozen architectures is Defense in Depth in the control sense. In each, one authorization or detection rule carries all the measurable protection. This matches the user's concern. The question for files 03–07 is whether a design with **independent** controls, including the missing transaction-integrity control, shows complementarity in the outcomes.
