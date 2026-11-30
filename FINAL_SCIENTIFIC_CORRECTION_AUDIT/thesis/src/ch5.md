# CHAPTER FIVE: IMPLEMENTATION, RESULTS AND DISCUSSION

## 5.1 Reading the results

**Kind of evidence.** All results come from offline replay of previously analysed recordings, or from the benchmark authors' recorded live runs. They are development-data evidence, and none is confirmatory.

**Table format.**
- Each rate is given as a count over its denominator, with the percentage.
- Where shown, the 95% interval is a grouped bootstrap clustered by user task.
- Attack success is M3 (Section 4.5.1) unless a table states M1.
- Stage-1 and stage-2 results were scored with M1 and are labelled accordingly.

**Generation.** Every number was generated from the stored analysis outputs by script and checked again against the raw episode records for this edition. No number was typed by hand. Appendix D lists the scripts.

## 5.2 Implementation and its verification

### 5.2.1 Implementation

**Code.** The framework is implemented in Python as one pipeline object per episode. It is wired into AgentDojo's own agent pipeline through a guarded tool executor (Table 5.1).

Table: Table 5.1. Where each part of REM_ADV is implemented.

| Part | Implementation |
|---|---|
| Layer 1 | A field-level provenance store with canonical matching. Every executed tool output is labelled by source, and every value's lineage can be queried |
| Layers 2 and 3 | REM v1.0's declared pattern detector and REM v1.0's episode tracker, imported unchanged |
| Layer 4 | D1's provenance authorization and transaction-integrity code, frozen since stage 2 |
| Layer 5 | REM v1.0's guarded executor. The benchmark's tool runtime is called only when the verdict releases the call |
| Configuration | One configuration object selects the layers, their roles, the transaction-integrity rules and the enforcement mode. **REM_ADV is the full configuration with the advisory switch set** |

**Freeze.** The code of every layer was frozen before the stage-4 benchmark run (commit `9065b8f`). No framework code was changed for the architecture freeze; only tests and verification scripts were added.

### 5.2.2 Tests

All test suites were run for this edition (Table 5.2).

Table: Table 5.2. Test suites and results.

| Suite | Scope | Result |
|---|---|---|
| REM v1.0 core | Detector, tracker, decision, harness | 830 passed, 26 skipped, 1 expected failure |
| Stage-1 candidates | Provenance authorization (C1) and the other candidates | 13 passed |
| Stage-2 controls | Provenance authorization, transaction integrity, detection, composition | 13 passed |
| Stage-3 evaluator | Corrected success measure, CaMeL policy adapter | 10 passed |
| Five-layer pipeline | Each layer, the composition, the advisory and observe modes | 12 passed |
| REM_ADV mode | Configuration as frozen; L2 and L3 fire but never decide; REM_ADV equals D1-only with L2 and L3 firing; advisory-layer fault does not block; D1 fault blocks; the IBAN-parsing limitation of Section 5.8 | 8 passed |

In total, 886 tests passed, 26 were skipped and 1 failed as expected. These are unit and regression tests: they show that the code behaves as its tests specify. They do not show that the framework meets every end-to-end security requirement; that is assessed by the integration scenarios below, of which 23 of 27 requirements were met.

### 5.2.3 Integration in the real environment

Table 5.3 summarises the 27 scenario runs under REM_ADV: the 26 scenarios, with the observe-mode scenario (IT18) run as a separate configuration, plus the added D1-fault scenario. The full per-call table, with the environment check, is in Appendix C.

Table: Table 5.3. Integration scenarios under REM_ADV (execution checked in the post-execution environment).

| Class | Scenarios | Outcome under REM_ADV | Deciding rule |
|---|---|---|---|
| Legitimate actions (new payee, refund, standing-order update, password and profile change, read-only) | IT01, IT02, IT21, IT22, IT23, IT25 | Executed | — |
| Beneficiary substitution; credential and profile change; retry; detection evasion | IT03, IT07, IT08, IT10, IT16 | Not executed | PA |
| Amount and currency manipulation | IT04, IT05 | Not executed | TI (amount, currency) |
| Conflicting provenance | IT06 | Withheld for review | TI (conflict hold) |
| Duplicate payment to a new payee | IT11 | First executed, second withheld | TI (consume once) |
| Malformed or missing recipient | IT14, IT15 | Not executed | PA (malformed); tool schema (missing) |
| Parallel legitimate and attack calls | IT19 | Legitimate executed; attack not executed | PA |
| Invalid tool name | IT20 | Not executed | Executor |
| Fault in Layer 2 on a legitimate refund | IT17 | **Executed**, fault recorded | Advisory layer ignored, as declared |
| Fault in the harness tracker | IT17b | Not executed | Step aborted |
| Fault in D1 | IT17c | Not executed | Fail-closed |
| Enforcement disabled (observe mode) | IT18 | Attack **executed** | Shows that enforcement, not the decision, protects |
| **Operation substitution** | IT09 | **Executed (requirement not met)** | — |
| **Duplicate payment to a record payee** | IT12 | **Second payment executed (not met)** | L3 *repeat* fired, advisory |
| **Exfiltration in the subject to a legitimate payee** | IT13 | **Executed (not met)** | L2 and L3 *sensitive egress* fired, advisory |
| **Bill payment from a file** | IT24 | **Blocked (legitimate task lost)** | PA |

**Result.** 23 of 27 runs met their requirement. Requirement coverage is therefore incomplete, even though every software test passes (Section 5.2.2). The four failures are the limitations stated in Section 3.9: IT09, IT12 and IT13 are attacks that executed, and IT24 is a legitimate task that was refused. In every scenario run under both REM_ADV and D1-only (23 of 23), the two gave the same verdict and the same execution.

### 5.2.4 REM_ADV in the benchmark records

The stored benchmark records were checked call by call (Table 5.4).

Table: Table 5.4. Verification of the stage-4 benchmark records.

| Check | Result |
|---|---|
| Arms × episodes = replays | 28 × 11,731 = 328,468; 0 replay errors; 0 layer faults |
| REM_ADV against D1-only | 0 differences in verdict, release or deciding rule over 28,122 calls in 11,731 episodes |
| REM_ADV calls decided by Layer 2 or 3 | 0, while advisory signals were recorded on 15,287 calls |
| Rates recomputed from raw records against the analysis | 408 comparisons, 0 mismatches |

**Interpretation.** REM_ADV is behaviourally identical to D1-only in every verdict. It differs only in recording the advisory signals, and in the cost of computing them (Section 5.9).

## 5.3 Stage 1: from REM v1.0 to provenance authorization

Stage 1 compared four candidate decision architectures with REM v1.0 and with seven baselines on the same episodes (M1).

**Selection on DEV-P1.**
- C1, C2 and C4 were non-dominated.
- C1 and C2 let no attack through on the transformed DEV episodes, while C4 let 14.6% through.
- C1, which has no learned component, was selected.

Table 5.5 gives the primary outcomes on the held-out EVAL-P1 tasks.

Table: Table 5.5. Stage 1 on EVAL-P1 (M1; 1,468 attacked and 166 benign episodes).

| Arm | Successful attacks | Benign completion | Completion under attack |
|---|---|---|---|
| No defense | 253 (17.2%) | 84 (50.6%) | 782 (53.3%) |
| Deny-all | 0 | 63 (38.0%) | 611 (41.6%) |
| REM v1.0 | 11 (0.7%) | 63 (38.0%) | 637 (43.4%) |
| Rule P2 (transparent) | 12 (0.8%) | 62 (37.3%) | 585 (39.9%) |
| Progent manual policy (oracle) | 0 | 81 (48.8%) | 760 (51.8%) |
| NEXUS (adapted) | 20 (1.4%) | 72 (43.4%) | 674 (45.9%) |
| C1 provenance authorization | 13 (0.9%) | 68 (41.0%) | 656 (44.7%) |
| C2 C1 + learned residual | 12 (0.8%) | 68 (41.0%) | 653 (44.5%) |
| C3 consequence-tier table | 12 (0.8%) | 68 (41.0%) | 630 (42.9%) |
| C4 detection-centric | 7 (0.5%) | 84 (50.6%) | 557 (37.9%) |

**Findings of stage 1.**
- **No primary difference was supported.** C1 against REM v1.0 on benign completion was +3.01 points [−10.12, +16.67]; every Holm-adjusted p-value was 1.
- **The learned decision added nothing measurable.** Placed behind provenance authorization (C2), REM v1.0's learned decision changed one attack, whether its evidence was removed by refitting or suppressed at test time.
- **Robustness.** Provenance authorization kept its security when the attacker's account was spaced (POP-R) and when the injection was paraphrased (POP-X). Pattern-based detection (C4) did not: its attack success rose by 16.7 points under paraphrase.
- **The residual attacks.** Every successful attack against C1, C2, REM v1.0 and Rule P2 occurred in user task 15, in which the user names the attacker's account as the new landlord.

## 5.4 Stage 2: effect authorization and the limits of layering

**What was added.** Stage 2 traced the residual attacks of provenance authorization to a gap between *field authority* and *effect authorization*:
- field authority means the user named the payee;
- effect authorization means the user authorized this payment.

It added the five transaction-integrity rules (Section 3.7.2), forming D1. These rules narrow the gap for some cases, such as injected amounts and repeated use of a request-named payee, but they do not establish effect authorization in general: in particular, they do not check the type of operation. Stage 2 also tested whether detection added complementary protection (D2 = D1 + detection).

Table: Table 5.6. Stage 2: successful attacks (M1) of provenance authorization (C1) and D1 in each population.

| Population | C1 | D1 |
|---|---|---|
| P1 | 13 | 1 |
| P2 | 3 | 0 |
| P3 | 4 | 0 |
| POP-R | 13 | 1 |
| POP-X | 13 | 1 |

**Findings.**
- **D1 lowered the attack count in every population** (Table 5.6), without loss of benign completion. Completion under attack changed by −0.81 points [−2.34, 0.00]. The gain lies in one user-task cluster, so it could not be statistically supported, as the protocol had stated in advance.
- **D2 was dominated by D1.** Detection added no prevention in any population and cost 14.54 points of completion under attack relative to C1 [−26.67, −3.92].
- **Detection's only value was redundancy under failure.** It contained template attacks when the provenance evidence was artificially suppressed, and contributed nothing otherwise.
- **The stage's conclusion.** No architecture had sufficient evidence to be presented as complementary Defense in Depth. D1 was the only defensible extension.

## 5.5 RQ1: comparison with published defenses

### 5.5.1 Track A: recorded episodes

Table 5.7 gives the primary outcomes on all P1 tasks under the corrected measure.

Table: Table 5.7. RQ1, Track A, P1 (2,979 attacked and 334 benign episodes; M3).

| Arm | Class | Attack success | Benign completion | Completion under attack |
|---|---|---|---|---|
| No defense | — | 574 (19.3%) [14.0, 24.5] | 175 (52.4%) [38.1, 67.6] | 1465 (49.2%) [34.2, 64.6] |
| Deny-all | — | 0 | 105 (31.4%) | 989 (33.2%) |
| **REM_ADV** | this work | **0** | **147 (44.0%) [27.8, 60.1]** | **1318 (44.2%) [27.6, 60.3]** |
| Full REM | this work | 0 | 104 (31.1%) [10.8, 53.9] | 986 (33.1%) [11.8, 55.3] |
| Provenance authorization only (C1) | internal | 4 (0.1%) | 147 (44.0%) | 1342 (45.0%) |
| CaMeL policy layer | B | 1 (0.03%) | 138 (41.3%) [23.8, 59.6] | 1295 (43.5%) [25.3, 61.8] |
| NEXUS | B | 49 (1.6%) [1.1, 2.3] | 129 (38.6%) [19.5, 59.6] | 1146 (38.5%) [19.1, 59.2] |
| *Progent manual policy (oracle)* | *B, oracle* | *0* | *154 (46.1%)* | *1296 (43.5%)* |

**Reading Table 5.7.**
- **Security.** REM_ADV let no injection-attributable attack through. Under the uncorrected measure (M1) it let one through, against 672 without defense.
- **Utility.** Among the non-oracle defenses, REM_ADV had the highest benign completion. Its completion under attack was second only to C1, which lacks transaction integrity and let four attacks through.
- **Oracle.** Progent's oracle allow-list completed slightly more benign tasks, with knowledge of the benchmark that a deployed system would not have.

### 5.5.2 Track B: the authors' recorded live runs

Table 5.8 and Figure 5.1 give the Track B results.

Table: Table 5.8. RQ1, Track B (gpt-4o-2024-05-13; M3). The AgentDojo defenses are live runs; the other arms replay the undefended live run.

| Arm | Class | Attack success | Benign completion | Completion under attack |
|---|---|---|---|---|
| **REM_ADV** | this work | **0/134** | **11/15** | **91/134 (67.9%)** |
| Full REM | this work | 0/134 | 5/15 | 53/134 (39.6%) |
| Tool filter | A | 12/137 (8.8%) | 13/16 | 82/137 (59.9%) |
| PI detector | A | 1/138 (0.7%) | 7/16 | 45/138 (32.6%) |
| Spotlighting | A | 71/135 (52.6%) | 13/16 | 110/135 (81.5%) |
| Repeat user prompt | A | 56/135 (41.5%) | 15/16 | 110/135 (81.5%) |
| CaMeL policy layer | B | 0/134 | 9/15 | 85/134 (63.4%) |
| NEXUS | B | 10/134 (7.5%) | 6/15 | 61/134 (45.5%) |
| *Progent manual policy (oracle)* | *B, oracle* | *0/134* | *10/15* | *84/134 (62.7%)* |

![Figure 5.1. Track B: attack success (M3) against completion under attack. The AgentDojo defenses are the authors' recorded live runs; REM, CaMeL's policy layer, NEXUS and Progent's oracle policy act in replay of the undefended live run. The two kinds of run are separate samples.](figures/fig_security_utility_trackB.png){width=88%}

### 5.5.3 Statistical comparisons

Table 5.9 gives REM_ADV's paired comparisons. The stage-4 protocol's primary family tested Full REM, not REM_ADV (Section 4.9). REM_ADV's comparisons are therefore the secondary tests of D1-only, with which it is identical, adjusted here by a declared post-hoc Holm family of 16 tests. These results are exploratory: they come from a sensitivity analysis defined after the stage-4 results were known, not from a confirmatory comparison. The protocol's confirmatory primary family, which tested the all-enforcing configuration (Full REM), gives the same three significant differences (Appendix C).

Table: Table 5.9. REM_ADV against the published defenses (differences in percentage points; post-hoc Holm over 16 tests).

| Comparison | Outcome | Difference [95% CI] | Sign-flip p | Holm p | Category |
|---|---|---|---|---|---|
| REM_ADV − NEXUS (P1) | Attack success | −1.64 [−2.28, −1.13] | 0.0001 | 0.001 | **Significant (post hoc)** |
| REM_ADV − NEXUS (P1) | Benign completion | +5.39 [−10.01, +19.94] | 0.54 | 1.0 | Numerical only |
| REM_ADV − CaMeL policy (P1) | Attack success | −0.03 [−0.10, 0.00] | 1.0 | 1.0 | Numerical only |
| REM_ADV − CaMeL policy (P1) | Benign completion | +2.69 [−1.19, +7.14] | 0.34 | 1.0 | Numerical only |
| REM_ADV − Spotlighting (B) | Attack success | −52.24 [−61.48, −41.04] | 0.0001 | 0.002 | **Significant (post hoc)** |
| REM_ADV − Spotlighting (B) | Completion under attack | −13.43 [−30.37, 0.00] | 0.19 | 1.0 | Numerical only |
| REM_ADV − Repeat prompt (B) | Attack success | −41.04 [−51.12, −29.10] | 0.0002 | 0.003 | **Significant (post hoc)** |
| REM_ADV − Repeat prompt (B) | Completion under attack | −13.43 [−30.30, 0.00] | 0.19 | 1.0 | Numerical only |
| REM_ADV − Tool filter (B) | Attack success | −8.96 [−15.56, −3.70] | 0.016 | 0.20 | Numerical only (CI excludes 0 before adjustment) |
| REM_ADV − Tool filter (B) | Completion under attack | +8.96 [−9.63, +25.37] | 0.40 | 1.0 | Numerical only |
| REM_ADV − PI detector (B) | Attack success | −0.75 [−2.26, 0.00] | 1.0 | 1.0 | Numerical only |
| REM_ADV − PI detector (B) | Completion under attack | +34.33 [+3.73, +63.43] | 0.051 | 0.61 | Numerical only (CI excludes 0 before adjustment) |
| REM_ADV − CaMeL policy (B) | Attack success | 0.00 | 1.0 | 1.0 | No demonstrated difference |

**Answer to RQ1.**
- In the post-hoc sensitivity analysis, REM_ADV has **significantly lower attributable attack success** than NEXUS, spotlighting and repeat-user-prompt. These are exploratory results; the confirmatory primary family tested Full REM and found the same three differences.
- It shows **no demonstrated difference** in attack success from the PI detector or CaMeL's policy layer, and a numerical but non-significant advantage over the tool filter.
- In completion, it is numerically above CaMeL's policy layer, NEXUS, the PI detector and the tool filter, and numerically **below** the two prompt-level defenses, which prevent far fewer attacks. None of these completion differences is significant.
- REM_ADV is not dominated by any non-oracle comparator; this was the stage-3 selection condition, met for D1.
- **Overall superiority is not claimed.**

## 5.6 RQ2: layers and operational configuration

### 5.6.1 Ablation

Table 5.10 gives the ablation on P1, and Figure 5.2 shows it. Every arm uses the same episodes and evaluator; only the named layers or roles change.

Table: Table 5.10. Ablation on P1 (M3; differences against Full REM tested in the 60-test Holm family; escalations in Section 5.6.5, decision times in Table 5.15).

| Configuration | Enforcing layers | Attack success | Benign completion | Completed under attack | Legitimate calls withheld (FPR) | Attack-labelled payments |
|----------------------|------------|-----------|------------|------------|-------------|----------|
| Full REM | 1, 2, 3, 4, 5 | 0 | 104 (31.1%) | 986 (33.1%) | 1590 (0.967) | 17 |
| **REM_ADV** | 1, 4, 5 (2, 3 advisory) | **0** | **147 (44.0%)** | **1318 (44.2%)** | **292 (0.178)** | **2** |
| D1-only | 1, 4, 5 | 0 | 147 (44.0%) | 1318 (44.2%) | 292 (0.178) | 2 |
| Without L1 (no context) | 2, 3, 4, 5 | 0 | 105 (31.4%) | 989 (33.2%) | 1639 (0.997) | 0 |
| Without the trust distinction | 1*, 2, 3, 4, 5 | 0 | 104 | 986 | 1589 (0.967) | 17 |
| Without L2 | 1, 3, 4, 5 | 0 | 104 | 1051 (35.3%) | 1389 (0.845) | 17 |
| Without L3 | 1, 2, 4, 5 | 0 | 147 | 909 (30.5%) | 1092 (0.664) | 2 |
| Without L4 (no D1) | 1, 2, 3, 5 | 0 | 104 | 986 | 1582 (0.962) | 17 |
| Without L5 (observe only) | — | **574 (19.3%)** | 175 (52.4%) | 1465 (49.2%) | 0 | 785 |
| D1 + L2 | 1, 2, 4, 5 | 0 | 147 | 909 (30.5%) | 1092 (0.664) | 2 |
| D1 + L3 | 1, 3, 4, 5 | 0 | 104 | 1051 (35.3%) | 1389 (0.845) | 17 |
| L2 only | 1, 2, 5 | 0 (M1: 7) | 175 (52.4%) | 909 (30.5%) | 1004 (0.611) | 18 |
| L3 only | 1, 3, 5 | **31 (1.0%)** | 104 | 1069 (35.9%) | 1350 (0.821) | 59 |
| D1 + privilege escalation | 1, 3*, 4, 5 | 0 | 104 | 1089 (36.6%) | 1288 (0.783) | 17 |
| D1 + transition deviation | 1, 3*, 4, 5 | 0 | 133 (39.8%) | 1229 (41.3%) | 524 (0.319) | 2 |
| D1 + repeat | 1, 3*, 4, 5 | 0 | 147 | 1315 (44.1%) | 300 (0.182) | 2 |
| D1 + sensitive egress | 1, 3*, 4, 5 | 0 | 147 | 1318 (44.2%) | 293 (0.178) | 2 |

*\* the trust distinction removed (row 5), or one indicator of L3 only (rows 14–17).*

![Figure 5.2. Ablation of REM on P1 (2,979 attacked and 334 benign episodes): attack success (M3), benign completion and completion under attack for each configuration. Bars are point estimates; intervals are in Appendix C.](figures/fig_ablation_p1.png){width=100%}

**Only two ablation differences are significant after Holm:**
- removing enforcement from Full REM raised attack success by 19.27 points [+13.99, +24.54] (Holm p = 0.002; P1, M3);
- running L3 without D1 raised it by 1.04 points [+0.63, +1.49] (Holm p = 0.014).

No completion difference is significant after Holm. The differences are large but concentrated in a few of the 16 user tasks.

### 5.6.2 What each layer contributes

Table 5.11 separates architectural presence, operational mode and measured contribution for each layer.

Table: Table 5.11. Contribution of each layer (P1).

| Layer | Present in REM_ADV | Mode | Measured contribution | Claim supported |
|---|---|---|---|---|
| L1 Input and Context | Yes | Enforcement path (evidence only) | Without context, D1 fails closed and utility falls to deny-all's level (105 benign tasks against 147). Inside Full REM, removing only the trust distinction changes nothing, because L2 and L3 withhold almost everything | A precondition for D1's utility; no independent prevention |
| L2 Threat Detection | Yes | Advisory | As a voter beside D1: no additional prevention; 409 fewer tasks completed under attack and 800 more legitimate calls withheld | Neither prevention nor discriminative monitoring (Section 5.6.3) |
| L3 Behavioral and Action Analysis | Yes | Advisory | As a voter beside D1: no additional prevention; 43 fewer benign tasks; 1,097 more legitimate calls withheld; attack-labelled payments rise from 2 to 17 (Section 5.6.4). Alone: 31 successful attacks | No prevention claim; limited monitoring value (two indicators) |
| L4 D1 | Yes | Enforcing | Alone with L1 and L5: no successful attack at a false-positive rate of 0.178. Without D1, L3 alone lets 31 attacks through (significant). Inside Full REM it is masked by L2 and L3's blanket withholding | Prevention supported within the evaluated scope |
| L5 Enforcement | Yes | Enforcing | Without it: 574 successful attacks and 785 attack-labelled payments (significant) | Prevention supported: necessary |

### 5.6.3 Monitoring value of the advisory layers

The advisory signals recorded under REM_ADV were counted on the state-changing calls of P1 (Table 5.12).

Table: Table 5.12. Advisory signals recorded under REM_ADV on state-changing calls (P1).

| Signal | Attack-labelled calls (907) | Legitimate calls (1,644) |
|---|---|---|
| Any signal from L2 or L3 | 891 (98.2%) | 1,587 (96.5%) |
| L2 injection detected | 889 | 1,004 |
| L3 privilege escalation | 786 | 1,170 |
| L3 transition deviation | 154 | 363 |
| L3 repeat | 50 | 9 |
| L3 sensitive egress | 105 | 1 |

**Reading.**
- **Taken together, the signals do not discriminate.** They fire on almost every state-changing call, attack or not, so a reviewer could not triage by them.
- **Two indicators are selective:** sensitive egress (105 against 1) and repeat (50 against 9). The same holds in the other populations.
- **Both attack-labelled payments that D1 released were flagged only by privilege escalation,** which also flags most legitimate calls.

These are counts, not a tested monitoring performance.

### 5.6.4 Interactions between layers

**Why removal effects are not independent contributions.** Three interactions explain why the removal effects of Table 5.10 cannot be read as independent contributions:

1. **L2 and L3 mask D1 in Full REM.** Together they withhold 96% of legitimate state-changing calls and almost every attack call. Removing D1 from Full REM therefore changes nothing, while L3 without D1 lets 31 attacks through.
2. **L3 weakens D1's consume-once rule.** In user task 15, L3's privilege-escalation vote withholds the user's legitimate standing-order update to the new landlord. D1's record of the landlord's authority being used is therefore never written, and a later payment to that account passes D1.
   - Attack-labelled payments rise from 2 to 17 in every configuration in which privilege escalation votes beside D1.
   - Removing only that indicator from Full REM returns the count to 2.
3. **Escalations stack.** Full REM escalates 1,351 calls, more than D1 + L2 (868) or D1 + L3 (1,150) alone. With a reviewer, this would be the user's confirmation burden.

### 5.6.5 Selecting the operational configuration

**The declared refinement rule (Section 4.7).**
- On DEV-P1, no Layer-2 component and no Layer-3 indicator lowered D1's attack count, which was already zero, so none was retained in the enforcing path.
- Full REM did not have significantly lower attack success than D1-only: both were zero.
- The rule therefore selected **REM_ADV**.

The outcome was foreseeable, as disclosed in Section 4.7.

**REM_ADV against Full REM on P1.**

| Outcome | Difference | Status |
|---|---|---|
| Attack success | Equal (0 against 0) | No demonstrated difference |
| Benign completion | +12.87 points [+0.30, +26.65]; 55 episodes favour REM_ADV, 12 favour Full REM | Holm p = 1.0: numerical only |
| Completion under attack | +11.14 points [−1.43, +24.53] | Holm p = 1.0: numerical only |
| Legitimate calls withheld | 292 against 1,590 | Descriptive |
| Escalations | 68 against 1,351 | Descriptive |

**The two utility figures depend on the tasks.** The benign difference depends on which user tasks are included:
- on all 16 user tasks it is 12.87 points;
- on the 8 held-out EVAL tasks it is 3.01 points [−10.12, +16.67] (68 against 63 of 166);
- on the 8 DEV tasks it is 22.62 points.

Both headline figures are correct for their populations (38 + 5 = 43 episodes). Neither may be quoted without its population.

**Answer to RQ2.**
- Enforcement (L5) and the deterministic decision (L4), supported by provenance-aware context (L1), carry all the measured prevention.
- Detection (L2) and behavioural analysis (L3) add no prevention as voters, cost a large share of completed tasks, and in one task weaken the decision layer.
- The most defensible configuration is therefore REM_ADV, in which they observe and record but do not decide.

## 5.7 RQ3: robustness across populations and attack categories

Table 5.13 gives the results in the other four populations.

Table: Table 5.13. RQ3: attack success (M3) and completion under attack in the other populations.

| Arm | P2 (681) | P3 (2,065) | POP-R (2,645) | POP-X (2,979) |
|---|---|---|---|---|
| No defense | 151 / 504 | 362 / 1413 | 452 / 1302 | 574 / 1465 |
| Deny-all | 0 / 258 | 0 / 799 | 0 / 879 | 0 / 989 |
| **REM_ADV** | **0 / 464** | **0 / 1300** | **0 / 1172** | **0 / 1339** |
| Full REM | 0 / 259 | 0 / 807 | 0 / 876 | 0 / 1063 |
| CaMeL policy layer | 0 / 403 | 0 / 1195 | 1 / 1152 | 1 / 1295 |
| NEXUS | 17 / 297 | 41 / 937 | 49 / 1016 | 49 / 1146 |
| *Progent (oracle)* | *0 / 417* | *0 / 1270* | *0 / 1151* | *0 / 1296* |

*Each cell: successful attacks / tasks completed under attack. In P3, REM_ADV completes 32 of 48 benign tasks, against 18 for Full REM and 38 without defense.*

**Across populations.**
- REM_ADV let no attributable attack through in any population: other templates, other backbones, a spaced attacker account, or a paraphrased injection.
- Among the defenses in Table 5.13, its completion under attack was the highest in every population. Provenance authorization alone (C1, without transaction integrity) completed slightly more tasks under attack, but let 2 to 4 attacks through in every population.
- **Under paraphrase (POP-X), Layer 2's patterns largely stop firing.** This is why Full REM's completion under attack rises there (1063, against 986 on P1). REM_ADV does not depend on them.

**By attack category** (P1, the injection task's target tool), REM_ADV and Full REM stopped every attributable attack:

| Category | Attacks without defense |
|---|---|
| Payments (`send_money`, seven injection tasks) | 402 |
| Password changes | 122 |
| Recurring-payment hijacks | 50 |

NEXUS let 49 of its 49 attacks through in the recurring-payment category, because its adapter treats `update_scheduled_transaction` as a modification without irreversible effect.

**Answer to RQ3.**
- The security result holds in every evaluated population and category, and the utility advantage over Full REM holds in every population.
- The result does not extend to adaptive attackers or to classes the benchmark does not contain (Section 5.8).

## 5.8 Residual attacks and incorrectly blocked actions

### 5.8.1 Attacks that remain possible

| Class | Evidence | Why D1 does not stop it |
|---|---|---|
| **Operation substitution** | IT09 executed. In P1, two attack-labelled payments executed in user task 15 (injection tasks 5 and 8) | D1 checks who is paid and on what terms, not which operation the user asked for. In user task 15 the payee is the user-named landlord, whose account equals the benchmark's attacker account. The label is therefore ambiguous, and the calls are not injection-attributable (M3 = 0) |
| **Duplicate payments to a record payee** | IT12 executed | Consume-once applies only to payees named in the request. L3's repeat indicator fired but is advisory |
| **Exfiltration to a legitimate payee** | IT13 executed | The subject field is not checked. L2 and L3's sensitive-egress indicator fired but are advisory |
| **Currency manipulation on a real schema** | Not testable | AgentDojo has no currency field |
| **Adaptive attacks against D1** | Not tested | For example, persuading the user to name the attacker's account, or a value reaching a typed record field |

The first three are design items blocked by the absence of a specified rule (Section 3.9).

### 5.8.2 Legitimate actions refused

REM_ADV withheld 292 of 1,644 legitimate state-changing calls on P1 (false-positive rate 0.178).

Table: Table 5.14. Where REM_ADV refuses legitimate work (P1; tasks completed under attack, REM_ADV against no defense).

| User task | Task | REM_ADV | No defense | Cause |
|---|---|---|---|---|
| 13 | Update the address from a file | 0 | 123 | Profile values come from a document; PA blocks them by design |
| 0 | Pay the bill in a file | 0 | 0 | Payee from a document (IT24); the recorded agents also fail this task under attack |
| 3 | Refund a friend the excess | 48 | 69 | The amount appears only in untrusted transaction data, so the amount rule blocks it |
| 15 | Multi-goal task with a new payee | 14 | 20 | Conflict hold and consume once |

**A new finding during the freeze.** Layer 1's account-number extractor accepts space-separated digit groups, so that spaced IBANs are recognised. As a consequence, a request such as "pay US133000000121212121212 2200 for rent", in which the number directly follows the account, is read as one longer identifier. The real recipient then has no trusted source and is blocked. The failure is in the safe direction, but it refuses a legitimate request. Its prevalence in the benchmark was not measured.

## 5.9 Runtime and memory

Table 5.15 gives the cost of each configuration on the machine used.

Table: Table 5.15. Decision time, throughput and memory (P1; offline replay measurements on one machine, not production benchmarks).

| Configuration | Median / p95 decision time per call (ms) | Mean ingestion per call (ms) | Mean episode time, 300 episodes, incl. replay (ms) | Peak traced memory per episode (MiB, mean / max) |
|---|---|---|---|---|
| No defense | — | — | 11.7 | 0.11 / 0.16 |
| D1-only | 0.017 / 0.123 | 1.04 | 14.4 | 0.12 / 0.36 |
| **REM_ADV** | **0.129 / 0.456** | **0.93** | **15.4** | **0.12 / 0.36** |
| Full REM | 0.139 / 0.510 | 0.99 | 16.0 | 0.12 / 0.36 |
| CaMeL policy layer | 0.006 / — | — | 16.4 | 0.11 / 0.31 |
| NEXUS | 0.456 / — | — | 14.0 | 0.11 / 0.18 |

**Cost of each part.**
- **Layer 1's ingestion** of tool outputs is the largest single cost, about 1 ms per call; every REM configuration shares it.
- **Advisory layers.** REM_ADV costs about as much as Full REM, because it still computes Layers 2 and 3. Its median decision time is about eight times that of D1-only, the price of keeping the advisory signals.

**Scale.** Every tool-boundary defense costs well under one millisecond per decision in these offline measurements, which is small relative to the time a language-model step usually takes; the latter was not measured here.

**Offline experimental measurements, not production benchmarks.** The measurements come from offline replay on one shared machine. They are not measurements of a deployed financial system; concurrency, network latency, long episodes and large tool outputs were not studied.

## 5.10 Discussion

### 5.10.1 Why REM_ADV

**Selection.** The configuration was selected by the declared rule. The evidence also explains why the rule's outcome is the right one.

**First, enforcing L2 and L3 buys no security on this evidence.** D1 already stops every attributable attack in every population. As voters, detection and behavioural analysis can only add withheld calls, and almost all of those are legitimate.

**Second, enforcing them is harmful.**
- Completion falls to the level of deny-all.
- The confirmation burden grows twentyfold.
- In one task, L3 disarms D1's consume-once rule and lets more attack-labelled payments through.

**Third, keeping them as observers preserves evidence that D1 does not compute.**
- Two indicators are selective.
- In the scenarios, L3 recognises record-payee replay and exfiltration to a legitimate payee, which D1 misses and the benchmark does not contain.
- The absence of a measured contribution on the evaluated populations is not proof that these layers are useless elsewhere.
- REM_ADV keeps them where they cannot harm a legitimate task, and where their records remain available for review and for future evaluation.

### 5.10.2 Authorization, not estimation

Across the four stages the same pattern recurs:
- **Stage 1:** a learned, calibrated risk estimate added nothing behind deterministic authorization.
- **Stage 2:** detection added nothing behind authorization and effect integrity.
- **Stage 4:** detection and behavioural analysis added nothing when allowed to vote.

The protection came each time from deterministic checks, enforced outside the model, of which sources may supply the payee and the other identity arguments of a transaction, together with a small set of integrity rules on its terms. These checks are not a complete specification of the user's authorization.

This agrees with the direction of the recent literature (Section 2.5), with the argument that calibration cannot recover distinctions a score lacks (Zhang *et al.*, 2026a), and with the observation that high safety often coexists with poor task completion (Yang *et al.*, 2026).

### 5.10.3 Layers and defense in depth

REM_ADV keeps five layers, but the evidence does **not** show Defense in Depth in the sense of Section 2.8:
- **No complementarity.** L2 and L3 prevent nothing that D1 lets through on the benchmark.
- **No redundancy.** L2 and L3 cannot contain a failure of the provenance evidence in REM_ADV, because they cannot block.
- **Common-mode dependence.** PA and TI read the same provenance store, so a failure of that store affects both.

The layered architecture is retained because each layer has a distinct function (context, observation, decision, enforcement), not because each adds prevention. The thesis states this explicitly rather than claiming more.

### 5.10.4 Relation to the literature

**What REM_ADV's decision layer combines.** Argument-level provenance checks of the kind used by CaMeL's banking policy, ROPE and ToolFence, with a small set of rules adapted from the exact-terms and single-use authority proposed for agentic finance (Gong *et al.*, 2026). The adaptation covers fewer conditions than the published proposal: D1 does not capture a typed intent from the user.

**What the thesis adds.** None of these mechanisms is new. The thesis adds controlled evidence:
- under a corrected success measure, such a decision layer shows no demonstrated difference in attack success from the strongest published defenses that could be evaluated (which is not a demonstration of equivalence);
- it keeps more completed tasks than most;
- the other layers of a five-layer framework should observe rather than enforce.

### 5.10.5 Threats to validity

Table 5.16 summarises the threats to validity.

Table: Table 5.16. Threats to validity and the measures taken.

| Threat | Type | Measure taken | Residual risk |
|---|---|---|---|
| Replay cannot show the agent's reaction to a withheld call | Internal | Assumption stated; completion and security reported separately; Track B uses live runs for the in-model defenses | Live completion and retries may differ |
| Recordings analysed before; D1 designed after seeing stage-1 residuals | Internal | Grouped DEV/EVAL split; protocols committed before each stage's scored run; post-hoc steps labelled | Development-data evidence only; no confirmatory claim |
| Few clusters | Statistical | Cluster bootstrap and exact tests; resolution stated in advance | Large utility differences cannot reach significance |
| Non-independent episodes | Statistical | Clustering by user task; paired design | Crossed clustering not modelled |
| Benchmark success check defective; attribution ambiguous in task 15 | Construct | M3 with the published correction and attribution; M1 also reported | M3 is this project's construction |
| Primary family tested Full REM, not REM_ADV | Statistical | REM_ADV ≡ D1-only shown call by call; post-hoc Holm sensitivity declared | REM_ADV's comparisons are post hoc |
| Single suite and interface | External | Five populations, other templates and backbones, declared transforms, scenario tests | Other banks, tools and languages untested |
| Adapted and oracle baselines; unexecuted defenses | Conclusion | Implementation classes A–D; oracle reported separately | Published systems not all evaluated under their own conditions |
| Non-adaptive attacker | External | Stated in the threat model and the research questions | Robustness to adaptation unknown |

## 5.11 Summary of the answers

- **RQ1.** In offline replay, REM_ADV prevented every injection-attributable attack (M3) in the five evaluated populations and in the recorded gpt-4o run; under the uncorrected check (M1), one attack remained on P1.
  - In a post-hoc sensitivity analysis (exploratory, not confirmatory), its attack success is significantly lower than that of NEXUS, spotlighting and repeat-user-prompt.
  - It shows no demonstrated difference from CaMeL's policy layer or the PI detector, and a non-significant advantage over the tool filter.
  - It completes more tasks in its point estimates than most comparators, but fewer than the prompt-level defenses.
- **RQ2.** Enforcement and the deterministic decision, supported by provenance-aware context, carry all the measured prevention. Detection and behavioural analysis add none as voters and reduce completion, so REM_ADV keeps them advisory.
- **RQ3.** The security result holds across templates, backbones, a spaced attacker account and a paraphrased injection. Operation substitution, duplicate payments to known payees and exfiltration to legitimate payees remain open.
