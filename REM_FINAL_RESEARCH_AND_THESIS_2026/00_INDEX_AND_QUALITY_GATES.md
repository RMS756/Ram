> **Superseded edition (30 Nov 2026).** This thesis edition (29 Nov 2026) selects C1. It is preserved unchanged as a historical record. The current edition, aligned with the frozen REM_ADV architecture, is `../REM_ADV_FINAL_ARCHITECTURE_FREEZE/thesis/`. Its stage-1 evidence is reused there, labelled as stage 1.

# REM_FINAL_RESEARCH_AND_THESIS_2026: index and quality gates

**Title (unchanged):** *Runtime Evaluation and Mitigation (REM): A Security Framework for Financial AI Agents*

## 1. Contents

| Required item (Part XIV §23) | File(s) |
|---|---|
| Complete project audit | 01–05 |
| Updated literature review | 06, 08 |
| Literature and algorithm comparison matrix | 07 (xlsx) |
| Research-gap evidence matrix | 09, 11 |
| Final research questions | 12, 14 (xlsx) |
| Final scope and threat model | 13 |
| Alternative layered architectures | 17; `figures/arch_*.png` |
| Candidate algorithms and source code | `candidates/` (C1–C4, tests); `code/run_final.py` |
| Mathematical provenance and verification | 17 §9; thesis Appendix A; 26 |
| Frozen experimental protocols | 15, 15a (hashes) |
| Dataset and configuration manifests | 16 |
| Comparative results | 18; `results/stage1/`; `tables/`; `figures/` |
| Statistical analyses | 19 |
| Ablation protocol and results | 15 §6; 18 §9–10; `results/stage2*/` |
| Final algorithm-selection justification | 20 |
| Complete thesis DOCX and PDF | `thesis/REM_Final_Thesis_2026.docx`, `.pdf` |
| English and Arabic abstracts | `ABSTRACT_EN.md`, `ABSTRACT_AR.md` (also in the thesis) |
| Reference verification report | 10, 21 (xlsx), 22, 23 |
| Formatting compliance checklist | `FORMATTING_CHECKLIST.md` |
| Academic proofreading report | `PROOFREADING_REPORT.md` |
| Defense questions and answers | 24, 25, 26 |
| Final research limitations report | 27 |
| Change log and reproducibility instructions | `CHANGE_LOG.md`, `REPRODUCIBILITY.md` |

## 2. Main findings

All findings are development-data evidence from offline replay. They are not confirmatory and not live.

- **Selection.** C1 PA-3 (provenance authorization of identity arguments, three layers, no learned component) was selected on DEV by the declared rule.
- **Security on EVAL-P1.** Comparable to REM v1.0 and Rule P2: 13, 11 and 12 attacks of 1,468. The primary family has no supported difference.
- **Dominance.** C1 is dominated by Progent's oracle allow-list.
- **Residual attacks.** All residual attacks of the request-derived defenses are in user task 15, where the user names the attacker's account.
- **Ablation.**
  - The identity-argument check carries the protection.
  - REM v1.0's learned decision behind it adds nothing measurable, under removal and under suppression alike.
  - Detection buys a few attacks at a cost in completion.
- **Robustness.** Provenance authorization is stable under IBAN spacing and paraphrase; pattern detection fails under paraphrase.

## 3. Quality gates (Part XIV §24)

| # | Gate | Status | Evidence / unmet part |
|---|---|---|---|
| 1 | Topic and title preserved | **Met** | Title unchanged; topic unchanged |
| 2 | Gap supported by verified literature | **Partly met** | Bibliographic records verified (10, 21). Most 2025–2026 works were read **at abstract level only** (network policy); six were read in full earlier. The gap is worded within these limits (11) |
| 3 | Every RQ answerable by the completed research | **Met** | RQ1–RQ3 answered (thesis §5.7, §6.1). No RQ requires live or adaptive testing |
| 4 | Final architecture implements complementary security layers | **Partly met (stated honestly)** | C1's layers have distinct responsibilities (provenance, authority, enforcement), but the ablation shows that protection rests on one layer. Added layers (learned residual, detector) were tested and added little. The thesis does not claim defense in depth for C1 (§6.2.3) |
| 5 | Multiple alternatives implemented and fairly tested | **Met** | C1–C4 plus REM v1.0 and seven baselines on the same recordings. MELON infeasible (documented) |
| 6 | All equations have traceable, verified sources | **Partly met** | No new equation. Sources recorded (Appendix A). **Holm (1979) record not verified in Crossref**; Good (2005) author from review records (22) |
| 7 | Selection by a documented, unbiased process | **Met** | Rule declared and frozen before scoring; applied to DEV only; tested on EVAL. One amendment, disclosed with its timing |
| 8 | Evaluation reproducible; statistics correctly interpreted | **Met** | Frozen code and hashes; deterministic outputs. Resolution limits stated before the run; wording rule applied |
| 9 | Ablation integrated into the thesis | **Met** | Chapter Five §5.6; Appendix C |
| 10 | Results and claims consistent across chapters | **Met (checked)** | All result tables generated from one analysis. Hand-written statements cross-checked; 7 corrections made (proofreading report) |
| 11 | References and citations audited | **Met, with open items** | 50/50 cited; 21, 23 generated. Open items in 22 |
| 12 | Both abstracts complete, within limit | **Met** | English 377 words; Arabic 391 words |
| 13 | Follows the university guide | **Met with stated interpretations** | Font substitution in the PDF; tables single-spaced; logo, names, committee and dedication are placeholders (not invented) (FORMATTING_CHECKLIST) |
| 14 | ≤ 170 pages excluding appendices | **Met** | 103 pages excluding appendices; 116 including |
| 15 | Language polished and consistent | **Met for English; Arabic review recommended** | Proofreading report |
| 16 | Limitations and negative findings honest | **Met** | REM v1.0's negative results; C1 dominated by the oracle policy; no supported advantage; 27 |
| 17 | Researcher can defend all decisions | **Materials provided** | 24–26. The defence itself rests with the researcher |

## 4. What is NOT ready, and must be done before submission

1. **[SUPERVISOR DECISION REQUIRED]** Which framework the thesis presents:
   - C1 departs from the CLAUDE.md five-layer design lock;
   - C2 keeps the five-layer pipeline;
   - or REM v1.0, with the redesign as an evaluated alternative.

   The thesis is written so that any of these can be chosen (§6.3; Appendix E).
2. **Approval of the research gap, the RQs and the design values** inherited from REM v1.0.
3. **Front-matter placeholders:** student and supervisor names, university logo, degree title, date, committee, dedication and acknowledgement. These are to be supplied by the author and **must not be invented**.
4. **Citation checks:** check the Holm (1979) and Good (2005) records, and re-check preprints for published versions (22).
5. **Full texts:** read the A-level sources in full where they support specific statements (22, 23).
6. **Arabic abstract:** native-speaker review.
7. **Final printing:** a final print check on a machine with Times New Roman installed.
