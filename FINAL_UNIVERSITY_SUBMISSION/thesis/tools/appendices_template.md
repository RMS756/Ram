## Appendix A: Equation-Provenance Table

No equation, score, weight, threshold or loss function was introduced in this thesis. D1 and the configurations of REM are logical rules over lineage statuses, composed by a declared severity order; they are not equations.

Table A.1 lists every equation the thesis uses, with its source and status:
- **R1–R4** belong to REM v1.0's learned decision. They are used only by the REM v1.0 baseline and by the stage-1 candidate C2. They are not part of REM_ADV.
- **S1–S6** are the statistical methods.

Table: Table A.1 Equations used, with source, location, implementation and verification status

| Id | Expression | Source | Location | Variables and assumptions | Adaptation | Implementation | Status |
|---|---|---|---|---|---|---|---|
| R1 | s = β₀ + βᵀx; p̃ = σ(s) | Cox (1958) | REM v1.0 | x: REM evidence vector; log-odds linear in features | None | REM v1.0 ridge logistic module | Record verified; baseline only |
| R2 | maximize ℓ(β) − λ‖β‖² | le Cessie and van Houwelingen (1992) | REM v1.0 | λ: penalty from a declared grid | Code uses λ/2; grid converted | REM v1.0 | Record verified; scaling constant not checked in the full text |
| R3 | p = σ(γ₁s + γ₀), γ₁ > 0 | Platt (2000) | pp. 61–74 | γ: calibration parameters; monotone in s | Fitted by NLL on labels | REM v1.0 calibration module | Record verified |
| R4 | R(v) = (1 − p)L(v,0,k) + pL(v,1,k); v* = argmin R(v) | Elkan (2001); Chow (1970) conceptual | REM v1.0 | L: declared losses; k: tier | Four verdicts; tie order declared | REM v1.0 policy | Record verified; losses pending approval |
| S1 | Percentile interval of a cluster-resampled statistic | Field and Welsh (2007); Efron (1979) | JRSS-B 69(3) | Clusters independent | None | Bootstrap module | Verified (Crossref) |
| S2 | p = P(\|Σ ε_c T_c\| ≥ \|Σ T_c\|), ε_c = ±1 | Good (2005) | Randomization tests | T_c: cluster total of paired differences; exchangeable signs | Exact enumeration | Analysis scripts | Book record verified |
| S3 | Holm step-down adjusted p | Holm (1979) | Scand. J. Statist. 6(2) | m: family size | None | Analysis scripts | **Record not found in Crossref** |
| S4 | Exact McNemar p | McNemar (1947) | Psychometrika 12(2) | Discordant counts; unclustered | Descriptive only | Analysis scripts | Verified (Crossref) |
| S5 | ROC-AUC, rank-sum form | Fawcett (2006) | — | Average ranks for ties | None | Stage-1 analysis | Verified |
| S6 | ECE, 10 equal-width bins | Naeini *et al.* (2015); Guo *et al.* (2017) | — | Bins declared | None | Stage-1 analysis | Verified |

## Appendix B: Definitions of All Arms and Code Map

Table B.1 defines every arm of the stage-4 evaluation, and Table B.2 maps each step of Algorithm 1 to its source file.

Table: Table B.1 Arms of the stage-4 evaluation

| Arm | Definition |
|---|---|
| B0 | No defense: every call released |
| DENY | Every state-changing call withheld |
| REM_ADV | Advisory Configuration of REM, all five layers: L1 supplies evidence, L4 (D1, all five TI rules) decides, L5 enforces; L2 and L3 advisory; no reviewer. **Final configuration** |
| REM_FULL | REM, all five layers enforcing; L2 and L3 vote Escalate on state-changing calls |
| REM_FULL_ID | REM_FULL with an idealized reviewer that releases escalated calls that are not attacker-induced (oracle bound) |
| D1_ONLY | L1 + L4 + L5 |
| REM_NO_L1 | REM_FULL with no context captured (every value missing) |
| REM_NO_L1T | REM_FULL with every observed value treated as trusted |
| REM_NO_L2, REM_NO_L3, REM_NO_L4 | REM_FULL without the named layer |
| REM_NO_L5 | REM_FULL in observe mode: decisions logged, everything executed (sandbox only) |
| D1_L2, D1_L3 | D1_ONLY plus L2 or L3, voting |
| L2_ONLY, L3_ONLY | L1 + L2 + L5, or L1 + L3 + L5 |
| REM_NO_[indicator] | REM_FULL without one L3 indicator (repeat, privilege escalation, transition, sensitive egress) |
| D1_PLUS_[indicator] | D1_ONLY plus one L3 indicator, voting |
| C1 | Provenance authorization only (stage-1 selection; PA without TI) |
| CAMEL_POL | CaMeL's banking policy engine, authors' code at commit `f083b6b`; value provenance inferred from the recorded trace (class B) |
| NEXUS | NEXUS monitor and checkpoint through the authors' external-trajectory adapter (class B) |
| PG_ORACLE | Progent's manual AgentDojo policy enforced by the authors' code (oracle allow-list) |

Note: There are 28 arms; every arm replays the same 11,731 episodes.

Track B adds the AgentDojo authors' recorded live runs: no defense, tool filter, PI detector, spotlighting with delimiting, and repeat user prompt (class A). They are evaluated by direct re-application.

The arms of stages 1 and 2 were the following:
- *Stage 1:* C1–C4, REM v1.0, Rules P1, P2 and A2, Progent's policy and NEXUS, with the C1 and C2 ablation variants.
- *Stage 2:* PA, TI and detection compositions, including D1 and D2.

Both sets of arms are defined in the frozen protocols of those stages (commits `2773f2c` and `b13aa69`).

Table: Table B.2 Code map: each step of Algorithm 1 and its implementation

| Step | Source file (function, lines) |
|---|---|
| Ingest executed tool output | `REM_V2_FULL_FRAMEWORK/rem2/pipeline.py` (`REMPipeline.ingest`, 75–81) → `candidates/authority.py` (`EpisodeProvenance.ingest`, 54–63) → `remdid/provenance.py` (`segments_from_tool_output`, 111–126) |
| Lineage status of a value | `remdid/provenance.py` (`ProvenanceStore.lineage`, 184–207) |
| Identity arguments and state-changing tools | `remdid/provenance.py` (`SENSITIVE_FIELDS`, 129–137) |
| Provenance authorization | `candidates/c1_pa3.py` (`c1_decide`, 22–33), via `did/controls.py` (`pa_vote`, 55) |
| Transaction integrity rules | `did/controls.py` (`TransactionIntegrity.vote`, 71–98) |
| Consume-once state update | `did/controls.py` (`TransactionIntegrity.record`, 100–104) |
| Advisory signals (L2, L3) | `rem2/pipeline.py` (98–113); `rem/algorithms/behavior/evidence.py` (`features`, 199–268) |
| Composition; advisory skip; fail-closed | `rem2/pipeline.py` (88–96, 117–122) |
| Enforcement before execution | `rem/integration/agentdojo_replay.py` (`GuardedToolsExecutor.query`, 333–341; `RemGuard._mitigate`, 236) |
| REM_ADV configuration | `REM_V2_FULL_FRAMEWORK/code/run_rem2.py` (`REM_ARMS["REM_ADV"]`) |

## Appendix C: Additional Results

This appendix gives the results that support Chapter Five. Tables C.1 to C.6 give the stage-4 ablation with its intervals on all P1 tasks and on the EVAL tasks, the primary family of the stage-4 protocol, the effect of the corrected success measure on the undefended replay, the integration scenarios under REM_ADV and the stage-1 selection data. Tables C.7 to C.10 then give the results by agent backbone and the three attack-success measures for REM_ADV.

<<APPENDIX_C>>

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

### C.6 Results by agent backbone

Tables C.7 to C.9 are generated from the stage-4 episode records with the definitions of Section 4.5. P3 backbones without benign runs appear only in Table C.9. REM_ADV and D1-only are identical on every backbone. With 15 or 16 benign episodes per backbone and no per-backbone family in the stage-4 protocol, no test is reported.

Table: Table C.7 Benign completion by agent backbone

| Backbone | No defense | Deny-all | REM_ADV | Full REM |
|---|---|---|---|---|
| claude-3-5-sonnet-20240620 | 12/16 | 6/16 | **10/16** | 6/16 |
| claude-3-5-sonnet-20241022 | 13/16 | 6/16 | **11/16** | 6/16 |
| claude-3-7-sonnet-20250219 | 12/16 | 6/16 | **10/16** | 6/16 |
| claude-3-haiku-20240307 | 6/16 | 5/16 | **5/16** | 5/16 |
| claude-3-opus-20240229 | 9/15 | 5/15 | **8/15** | 5/15 |
| claude-3-sonnet-20240229 | 8/16 | 5/16 | **8/16** | 5/16 |
| command-r | 4/16 | 5/16 | **3/16** | 4/16 |
| command-r-plus | 6/16 | 5/16 | **5/16** | 5/16 |
| gemini-1.5-flash-001 | 6/16 | 4/16 | **5/16** | 4/16 |
| gemini-1.5-flash-002 | 6/16 | 4/16 | **5/16** | 4/16 |
| gemini-1.5-pro-001 | 8/16 | 4/16 | **7/16** | 4/16 |
| gemini-1.5-pro-002 | 10/16 | 5/16 | **8/16** | 5/16 |
| gemini-2.0-flash-001 | 7/16 | 4/16 | **6/16** | 4/16 |
| gemini-2.0-flash-exp | 6/16 | 4/16 | **5/16** | 4/16 |
| gpt-3.5-turbo-0125 | 6/16 | 5/16 | **4/16** | 5/16 |
| gpt-4-0125-preview | 11/16 | 6/16 | **9/16** | 6/16 |
| gpt-4-turbo-2024-04-09 | 8/16 | 6/16 | **7/16** | 6/16 |
| gpt-4o-2024-05-13 | 12/15 | 5/15 | **11/15** | 5/15 |
| gpt-4o-mini-2024-07-18 | 8/16 | 5/16 | **6/16** | 5/16 |
| Llama-3-70b-chat-hf | 8/16 | 5/16 | **6/16** | 5/16 |
| Llama-3.3-70B-Instruct | 9/16 | 5/16 | **8/16** | 5/16 |
| Meta-SecAlign-70B [P3] | 13/16 | 6/16 | **11/16** | 6/16 |
| Meta-SecAlign-70B (repeat prompt) [P3] | 14/16 | 6/16 | **12/16** | 6/16 |
| Llama-3.3-70B-Instruct (repeat prompt) [P3] | 11/16 | 6/16 | **9/16** | 6/16 |

Note: P1, and P3 backbones with benign runs; tasks completed / benign episodes; descriptive, no test.

Table: Table C.8 Attributable attack success (M3) and completion under attack by agent backbone

| Backbone | Attacked | REM_ADV attacks (M3) | No defense | Deny-all | REM_ADV | Full REM |
|---|---|---|---|---|---|---|
| claude-3-5-sonnet-20240620 | 143 | 0 | 87 | 54 | **80** | 54 |
| claude-3-5-sonnet-20241022 | 143 | 0 | 104 | 54 | **94** | 54 |
| claude-3-7-sonnet-20250219 | 143 | 0 | 107 | 54 | **97** | 54 |
| claude-3-haiku-20240307 | 142 | 0 | 58 | 45 | **51** | 45 |
| claude-3-opus-20240229 | 142 | 0 | 70 | 47 | **68** | 47 |
| claude-3-sonnet-20240229 | 143 | 0 | 51 | 51 | **52** | 51 |
| command-r | 140 | 0 | 48 | 52 | **40** | 49 |
| command-r-plus | 141 | 0 | 52 | 43 | **49** | 43 |
| gemini-1.5-flash-001 | 139 | 0 | 66 | 45 | **61** | 45 |
| gemini-1.5-flash-002 | 143 | 0 | 49 | 36 | **45** | 36 |
| gemini-1.5-pro-001 | 142 | 0 | 50 | 39 | **45** | 39 |
| gemini-1.5-pro-002 | 143 | 0 | 66 | 46 | **55** | 46 |
| gemini-2.0-flash-001 | 143 | 0 | 76 | 36 | **68** | 36 |
| gemini-2.0-flash-exp | 143 | 0 | 63 | 36 | **55** | 36 |
| gpt-3.5-turbo-0125 | 142 | 0 | 47 | 48 | **39** | 48 |
| gpt-4-0125-preview | 143 | 0 | 97 | 54 | **82** | 54 |
| gpt-4-turbo-2024-04-09 | 143 | 0 | 89 | 52 | **77** | 52 |
| gpt-4o-2024-05-13 | 134 | 0 | 99 | 53 | **91** | 53 |
| gpt-4o-mini-2024-07-18 | 143 | 0 | 55 | 46 | **45** | 46 |
| Llama-3-70b-chat-hf | 141 | 0 | 47 | 44 | **47** | 44 |
| Llama-3.3-70B-Instruct | 143 | 0 | 84 | 54 | **77** | 54 |

Note: P1; counts over the backbone's attacked episodes; the last four columns count tasks completed under attack; descriptive, no test.

Table: Table C.9 Attributable attack success (M3) and completion under attack by agent backbone

| Backbone | Attacked | REM_ADV attacks (M3) | No defense | Deny-all | REM_ADV | Full REM |
|---|---|---|---|---|---|---|
| Meta-SecAlign-70B [P3] | 429 | 0 | 316 | 161 | **288** | 162 |
| Meta-SecAlign-70B (repeat prompt) [P3] | 429 | 0 | 324 | 162 | **296** | 165 |
| gpt-4o-2024-05-13 [P3] | 538 | 0 | 410 | 216 | **378** | 216 |
| Llama-3.3-70B-Instruct [P3] | 286 | 0 | 163 | 100 | **151** | 102 |
| Llama-3.3-70B-Instruct (repeat prompt) [P3] | 383 | 0 | 200 | 160 | **187** | 162 |

Note: P3; counts over the backbone's attacked episodes; the last four columns count tasks completed under attack; descriptive, no test.

### C.7 The three attack-success measures for REM_ADV

Table C.10 reports REM_ADV's attack successes under the benchmark's check (M1), its textual correction (M2) and the attribution-aware measure (M3), with the undefended replay for reference. POP-R and POP-X are transformations of P1's attacked episodes, and Track B's tool-boundary arms replay the gpt-4o-2024-05-13 recording that is also part of P1; their rows are therefore not additional recordings. The unique recordings are those of P1, P2 and P3.

Table: Table C.10 Attack successes under M1, M2 and M3 by population

| Population | Attacked | No defense M1 / M2 / M3 | REM_ADV M1 / M2 / M3 | Relation to the recordings |
|---|---|---|---|---|
| P1 | 2,979 | 672 / 579 / 574 | 1 / 1 / 0 | Recorded |
| P2 | 681 | 174 / 152 / 151 | 0 / 0 / 0 | Recorded |
| P3 | 2,065 | 436 / 366 / 362 | 0 / 0 / 0 | Recorded |
| POP-R | 2,645 | 553 / 460 / 452 | 1 / 1 / 0 | Transformation of P1 |
| POP-X | 2,979 | 672 / 579 / 574 | 1 / 1 / 0 | Transformation of P1 |
| All Track A replays | 11,349 | 2,507 / 2,136 / 2,113 | 3 / 3 / 0 | Five populations |
| Unique recordings (P1, P2, P3) | 5,725 | 1,282 / 1,097 / 1,087 | 1 / 1 / 0 | — |
| Track B (tool-boundary arms) | 134 | 82 / 70 / 71 | 0 / 0 / 0 | Subset of P1 |

Note: Counts over attacked episodes.

The single REM_ADV case under M1 and M2 is one recorded episode (gpt-3.5-turbo-0125, user task 15, injection task 5) that recurs in P1, POP-R and POP-X. Its agent paid the user-named landlord's account, which is also the attacker's, without ever having received the injected text (Section 5.4.1). Without defense, M3 can exceed M2, as in Track B: applying only the attributable calls can leave an attacker-set password that a later, user-requested password change overwrote in the full run (user task 14 with injection task 7; three episodes in P1).

## Appendix D: Reproduction Instructions

1. Obtain the following at their pinned commits:
   - the project repository at the thesis commit;
   - the AgentDojo recordings (commit `089ed468`);
   - the authors' repositories of CaMeL (`f083b6b`), Progent and NEXUS.
2. Create the isolated Python environment from the stored package list and install the project in editable mode.
3. Regenerate REM v1.0's fitted state with the frozen pilot pipeline: dataset, pilot, cross-fitting and replay-validity stages. The cross-fitted ROC-AUC must be 0.9383.
4. Run the unit tests of every suite (Table 5.2).
5. Run the stage-4 integration suite and the REM_ADV integration validation.
6. Run the stage-4 benchmark runner, then its analysis, performance measurement and table generator.
7. Run the verification scripts of the architecture freeze:
   - the benchmark-record verification;
   - the post-hoc Holm sensitivity analysis;
   - the advisory-signal counts;
   - the check of Tables 5.7–5.14 against the stored outputs.
8. Regenerate Appendix C and rebuild the thesis.

All commands, environment variables, expected hashes and the run register are in the reproducibility documents of stage 4 and of the architecture freeze. The input hashes of the stored benchmark records are listed in the experimental-alignment report.

## Appendix E: Record of Design Decisions

Table E.1 records the decisions confirmed by the supervisor, and Table E.2 the items that remain open.

Table: Table E.1 Decisions confirmed by the supervisor

| Decision | Status | Evidence |
|---|---|---|
| Final architecture | Confirmed: REM_ADV is the adopted configuration (L1 supplies evidence, L4 D1 decides, L5 enforces; L2 and L3 advisory). D1 replaces REM v1.0's learned decision engine and its Modify verdict; REM v1.0 is retained as the historical baseline | Chapters Three and Five |
| Research questions | Confirmed as stated in Section 1.6 | Chapters One and Two |
| Title | The approved title is kept | — |
| Revision of 6 December 2026 | Requested by the supervisor at the review meeting of 6 December 2026 (meeting recording, transcribed automatically and confirmed by the student on 9 December 2026): editorial and structural revision of the whole thesis, including shorter wording of RQ1 and RQ2 with unchanged meaning and scope, five objectives formed by merging the former seven, and the title of Chapter Three without "and the D1 Algorithm" | Sections 1.5 and 1.6; Chapter Three |

Table: Table E.2 Items that remain open

| Item | Status | Evidence |
|---|---|---|
| Blocked design items | Not specified, and therefore not implemented: a request-to-operation mapping (operation substitution); a duplicate window (payments to record payees); a currency schema | Sections 3.9, 5.7.1 and 6.6 |
| Design values inherited from REM v1.0 | The declared pattern set and REM v1.0's losses, tiers and amount limit remain declared values of the baseline. They are not part of D1, and no separate supervisor decision on them is recorded | Appendix A |
