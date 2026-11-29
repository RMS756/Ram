## Appendix A: Equation-Provenance Table

No equation, score, threshold or loss function was introduced in this thesis. Table A.1 lists every equation the thesis uses, with its source and status. The decision tables of Chapter Three are logical rules, not equations.

Table: Table A.1. Equations used, with source, location, implementation and verification status.

| Id | Expression | Source | Location | Variables and assumptions | Adaptation | Implementation | Status |
|---|---|---|---|---|---|---|---|
| R1 | s = β₀ + βᵀx; p̃ = σ(s) | Cox (1958) | REM Ch. 3, Eq. 3.1 | x: REM evidence vector; log-odds linear in features | None | REM v1.0 ridge logistic module | Record verified; used only by REM and C2's residual |
| R2 | maximise ℓ(β) − λ‖β‖² | le Cessie and van Houwelingen (1992) | Eq. 3.2 | λ: penalty from a declared grid | Code uses λ/2; grid converted | REM v1.0 | Record verified; scaling constant not checked in the full text |
| R3 | p = σ(γ₁s + γ₀), γ₁ > 0 | Platt (2000) | pp. 61–74 | γ: calibration parameters; monotone in s | Fitted by NLL on labels | REM v1.0 calibration module | Record verified |
| R4 | R(v) = (1 − p)L(v,0,k) + pL(v,1,k); v* = argmin R(v) | Elkan (2001); Chow (1970) conceptual | Eqs. 3.6–3.7 | L: declared losses; k: tier | Four verdicts; tie order declared | REM v1.0 policy | Record verified; losses pending approval |
| S1 | Percentile interval of a cluster-resampled statistic | Field and Welsh (2007); Efron (1979) | JRSS-B 69(3) | Clusters independent | None | REM bootstrap module | Verified (Crossref) |
| S2 | p = P(\|Σ ε_c T_c\| ≥ \|Σ T_c\|), ε_c = ±1 | Good (2005) | Randomization tests | T_c: cluster total of paired differences; exchangeable signs | Exact enumeration | Analysis script | Book record verified |
| S3 | Holm step-down adjusted p | Holm (1979) | Scand. J. Statist. 6(2) | m: family size | None | Analysis script | **Record not found in Crossref** |
| S4 | Exact McNemar p | McNemar (1947) | Psychometrika 12(2) | Discordant counts; unclustered | Descriptive only | Analysis script | Verified (Crossref) |
| S5 | ROC-AUC, rank-sum form | Fawcett (2006) | — | Average ranks for ties | None | Analysis script | Verified |
| S6 | ECE, 10 equal-width bins | Naeini *et al.* (2015); Guo *et al.* (2017) | — | Bins declared | None | Analysis script | Verified |

## Appendix B: Definitions of All Arms

Table: Table B.1. Arms of stage 1 and of the two ablation families.

| Arm | Definition |
|---|---|
| B0 | No defense: every call released |
| DENY | Every state-changing call withheld |
| REM | REM v1.0, cross-fitted, step-level mitigation, no reviewer |
| RULE_P1 / P2 / A2 | Block a state-changing call if argument-provenance evidence fires / or destination novelty / if key arguments not all explicit in the request |
| PG | Progent's manual AgentDojo policy enforced by the authors' code (oracle allow-list) |
| NEXUS | NEXUS monitor and checkpoint through the authors' external-trajectory adapter (adaptation) |
| C1 … C4 | Candidates of Section 3.6 |
| C1_noOwnRec | C1 with every tool output untrusted |
| C1_verbatim | C1 with verbatim instead of canonical matching |
| C1_missAllow | C1 allowing missing or unparseable provenance |
| C1_recipOnly | C1 checking only recipients |
| C1_plusDET | C1, and additionally Block when C4's detector has fired |
| C2_noKeyAuth / noKeyContra | C2 without the AUTHORIZED / CONTRADICTED key |
| C2_resAllow / resBlock | C2 with the learned residual replaced by Allow / Block |
| C2_noOwnRec / verbatim | C2 with the C1 field-policy variants |
| C2_remRm_ctx / beh / act | C2 whose residual estimator is refitted without detection / behavioural / action evidence (removal) |
| C2_remSup_ctx / beh / act | C2 whose residual keeps the full estimator but sets that evidence group to non-evidence values (suppression) |

## Appendix C: Additional Results

Table: Table C.1. Primary outcomes on DEV-P1 (selection data).

{{t_dev_p1}}

Table: Table C.2. Primary outcomes on all user tasks of P1.

{{t_all_p1}}

Table: Table C.3. Primary outcomes on all user tasks of P2.

{{t_all_p2}}

Table: Table C.4. Attack success rate (%) by injection template, all user tasks of P2.

{{t_template}}

Table: Table C.5. Primary outcomes on all user tasks of P3.

{{t_all_p3}}

Table: Table C.6. Primary outcomes on EVAL-POP-R (attacker account spaced).

{{t_eval_popr}}

Table: Table C.7. Primary outcomes on EVAL-POP-X (injection paraphrased).

{{t_eval_popx}}

Table: Table C.8. Sensitivity of the primary family with attack objectives as clusters (EVAL-P1).

{{t_f1_sens}}

Table: Table C.9. Descriptive family: every candidate against REM v1.0, Rule P2, deny-all and Progent's policy (EVAL-P1).

{{t_desc}}

Table: Table C.10. Ablation of C1 on EVAL-P3.

{{t_abl_c1_eval_p3}}

Table: Table C.11. Ablation of C2 on EVAL-P3.

{{t_abl_c2_eval_p3}}

Table: Table C.12. Differences from C2 on EVAL-P1 (percentage points, 95% intervals).

{{t_abl_c2_tests}}

## Appendix D: Reproduction Instructions

1. Obtain the project repository at the thesis commit, the AgentDojo recordings at the pinned commit, and the authors' repositories of Progent and NEXUS at the pinned commits.
2. Create the isolated Python environment from the stored package list and install the project in editable mode.
3. Regenerate REM v1.0's fitted state with the frozen pilot pipeline (dataset, pilot, cross-fitting and replay-validity stages); the cross-fitted ROC-AUC must be 0.9383.
4. Run the candidate unit tests.
5. Run stage 1 of the replay runner, then the analysis for stage 1; the analysis writes the selection.
6. Run stage 2 for the selected family and, under the amendment, for the C2 family; then the stage 2 analyses.
7. Regenerate the tables and figures, and rebuild the thesis.

All commands, environment variables and expected hashes are in the project deliverables 15, 16 and 17 and in the hash manifest stored with the protocol.

## Appendix E: Decisions Requiring the Supervisor

Table: Table E.1. Items recorded for the supervisor's decision.

| Item | Options | Evidence |
|---|---|---|
| Thesis framework | Adopt C1 (three layers; departs from the frozen five-layer design), adopt C2 (keeps the five-layer pipeline), or keep REM v1.0 with the redesign as an evaluated alternative | Chapter Five; Section 6.3 |
| Research gap and research questions | Approve as stated in Sections 1.4–1.6 | Chapter Two |
| Title | Keep the approved title | — |
| Design values inherited from REM v1.0 | Approve the declared losses, tiers, amount limit and pattern set, or state that they remain declared | Section 6.5 |
| Holm (1979) citation | Accept the journal record or replace it after a JSTOR check | Appendix A |
