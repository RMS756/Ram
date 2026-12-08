# Editorial-Standard Review: Defensible, Coherent and Self-Contained Writing

**Date:** 8 December 2026.
**Base:** the FINAL edition, commit `474a044`. It is kept unchanged (DOCX sha256 `4b7d7b99…`), with a backup branch `backup/pre-editorial-standard-474a044`.
**Output:** `thesis/REM_Thesis_Submission_2026_FINAL_v2.docx`: 146 pages, 128 excluding appendices.
**Script:** `tools/apply_editorial_standard_revision.py`, which applies 23 logged G-edits (`editorial_standard_edits.json`) after the earlier edit layers.

## 1. How the edits were kept honest

The G-edits add explanation: rationale, interpretation, traceability and reading guidance. They do not add results. An automatic check stops the build if a G-edit:

| Rule | Exception |
|---|---|
| Introduces a number that does not already appear in the thesis | Section, table, figure and stage labels |
| Introduces a citation that the replaced text did not contain | — |
| Adds a table row, heading or caption | The two declared navigation tables (G01, G26) |
| Touches code or the pseudocode | — |
| Adds the word "significant" | G19 and G26, which only restate where significance is or is not claimed |

**Result:** passed (`validation_logs/editorial_standard_check.json`).

**Unchanged:** the title, the research questions, the objectives, the architecture, D1, every protocol, every number, every statistical conclusion, every reference and every limitation.

## 2. Chapter by chapter

Each chapter was read in full against the standard's eight-step argument pattern. The gaps found were mostly *missing connective reasoning*: design decisions stated without their alternatives, tables without interpretation, and no explicit link from research question to method.

| Chapter | Gaps found | G-edits | What was added |
|---|---|---|---|
| 1 | No explicit trace from RQ to gap, method, results and answer; the stage table was not interpreted | G01, G02 | **Table 1.1** (p. 7): each RQ traced to its gap part, method sections, results and answer. One sentence on why each stage followed from the last |
| 2 | Several comparison tables summarised studies without synthesis; Table 2.1 was not interpreted; the gap was not linked to the RQs | G03–G07, G22 | Synthesis after the argument-source, learned-decision and layered-design tables. Interpretation of Table 2.1 (what is widespread, what replay can evaluate, what no study combines). Gap part mapped to RQ (G1→RQ1, G2→RQ2, G3→RQ3). §2.10 list joined into prose |
| 3 | Why a deterministic decision was chosen over the alternatives was implicit; why some TI rules block and others escalate was not explained; D1's inputs, outputs, precedence and exception handling were not stated before the pseudocode; Table 3.1 and the worked example were not interpreted | G08–G12 | "Why a deterministic decision": problem, the three stage-1 alternatives, evidence and cost. "Why some rules block and others escalate". "Inputs, outputs and precedence" (algorithm interface). Interpretation of Table 3.1 (only L4 and L5 can stop a call; L1 bounds what D1 knows; L2 and L3 only record). Division of labour between PA and TI |
| 4 | No chapter roadmap; the choice of offline replay was not argued; the choice of M3 as primary was not argued; no RQ-to-method mapping | G13–G16 | Roadmap. "Why offline replay": a paired comparison on identical calls, the only mode available, and its two costs. Rationale for M3 primary and M1 as companion. RQ-to-method mapping |
| 5 | No roadmap; Figure 5.1 and Table 5.16 not interpreted; the ablation's reading rule (executed outcomes, not detection) not stated | G17–G20 | Roadmap. Interpretation of Figure 5.1 (positions of the defenses; separate samples, so not paired). Interpretation of Table 5.16 (threats to generalization against threats to inference). Ablation read on executed outcomes |
| 6 | The answers did not state their evidence mode; the distinctions the standard requires were spread across chapters | G21, G26 | Evidence mode and measure stated before the answers. **The seven distinctions** (evidence/proof, provenance/authorization, detection/prevention, benchmark/real world, numerical/significant, exploratory/pre-specified, functionality/effectiveness), each tied to the section that establishes it |

**Word counts:**

| Chapter | Before | After |
|---|---|---|
| 1 | 2,480 | 2,689 |
| 2 | 6,035 | 6,383 |
| 3 | 3,844 | 4,287 |
| 4 | 4,431 | 4,727 |
| 5 | 8,126 | 8,388 |
| 6 | 1,979 | 2,240 |

## 3. Global consistency record

| Item | Rule | Check |
|---|---|---|
| REM / REM v1.0 / REM_ADV / D1 | Framework / historical baseline / adopted configuration / L4 algorithm | Consistent (`term_inventory`; G-edits reviewed manually) |
| L1 | Supplies provenance evidence; does not authorize | G08 states it explicitly; no text says L1 authorizes or blocks |
| L2 and L3 | Advisory in REM_ADV; vote only in Full REM | The only "L2 and L3 vote" text is the Full REM row of Table 4.3 |
| L4 / L5 | D1 issues the verdict / L5 applies it before execution | Consistent |
| M1 / M2 / M3 | Defined in §4.5.1; M3 primary (rationale G15) | Each result states its measure; Table C.10 gives all three |
| Pre-specified vs post hoc | The primary family tested Full REM; REM_ADV's family is post hoc | Unchanged; restated in G19 and G26 |
| Replay vs independent validation | Stage 4 is a development-informed re-evaluation | §4.1 (F01) and G14; never called independent |
| Population, denominator, measure, evidence mode | Stated with each result | Table captions and §5.1 unchanged; G21 states them for Chapter Six |

**Traceability.** Table 1.1 gives one path for each RQ:

| | Gap | Method | Results | Answer |
|---|---|---|---|---|
| RQ1 | G1 | §§4.4, 4.5, 4.6.3, 4.9 | §5.5; Tables 5.7–5.9, C.10 | §6.2 |
| RQ2 | G2 | §§4.6.1, 4.7, 4.8 | §5.6; Tables 5.10–5.12 | §6.2 |
| RQ3 | G3 | §§4.3, 4.10 | §§5.7–5.8; Tables 5.13, C.7–C.9 | §6.2 |

The same mapping is restated in §2.12 (G07), §4.12 (G16) and §6.2 (G21).

## 4. Where the main design and method decisions are now justified in the text

| Decision | Problem, alternatives, evidence, assumptions and cost | Location (page) |
|---|---|---|
| A deterministic decision rather than a learned one | G09: REM v1.0's cost; alternatives C2, C3 and C4; stage-1 evidence; cost: no intent | §3.7 (pp. 40–41) |
| BLOCK versus ESCALATE per TI rule | G10: no trusted source versus a source with doubt; no reviewer, so both are refusals | §3.7.2 (p. 43) |
| Advisory role of L2 and L3 | Selection rule; evidence | §4.7; §5.6; §5.10.1 |
| Offline replay as the evidence mode | G14: paired comparison on identical calls; the only mode available; costs | §4.1 (p. 49) |
| M3 as the primary measure | G15: the RQs concern injection-caused attacks; M1 kept for comparability | §4.5.1 |
| Clustering by user task; Holm within families | Existing text | §4.9; §2.10 |
| Track B as separate samples | Existing caveat; G18 | §4.4.2; §5.5.2 |

## 5. Unresolved issues (flagged, not silently changed)

| # | Issue | Where | Status | Action needed |
|---|---|---|---|---|
| U1 | **Holm (1979):** no Crossref record. Rechecked today; the closest candidates are other papers | Appendix A, S3; References | Flag kept as written ("Record not found in Crossref") | Verify against the journal (Scandinavian Journal of Statistics, 6(2), 65–70) or JSTOR manually |
| U2 | **le Cessie and van Houwelingen (1992):** the scaling constant of the ridge penalty was not checked in the full text | Appendix A, R2 | Flag kept | Check in the full text (REM v1.0 baseline only) |
| U3 | **Elkan (2001) / REM v1.0 losses:** "losses pending approval" | Appendix A, R4 | Flag kept | Supervisor decision (REM v1.0 baseline only; not part of REM_ADV) |
| U4 | **DRIFT (Li *et al.*, 2025):** Crossref lists the third author as "CHIU Chun"; the reference list has "Chiu, H.-C." | References | Not changed | Check the NeurIPS 2025 proceedings page |
| U5 | **19 arXiv references** (DataCite DOIs) not rechecked this round; DataCite is unreachable here | References | Earlier verification stands | Optional manual check |
| U6 | **Blocked design items:** request-to-operation mapping, duplicate window, currency schema | §3.9; Appendix E | Unchanged | Supervisor |

No statement was found that the thesis or its records could not support. The G-edits restate evidence already reported elsewhere in the thesis, each with its section reference.

## 6. Validation of the v2 edition

| Check | Result | Run today? |
|---|---|---|
| Edit layers | C, H, F and E preservation checks pass; G integrity check passes | Yes |
| Table values against stored outputs | 95, 0 failures | Yes |
| Headline traces | 18 of 18 | Yes |
| Audit claims | 29 of 29 | Yes |
| TOC and lists | 136 entries, 0 wrong (Table 1.1 included) | Yes |
| Words split in table cells | 636 checked, 0 broken | Yes |
| Citations | 52 references; 52 cited; 0 uncited; 0 unmatched | Yes |
| Cross-references | 0 unresolved | Yes |
| Layout | One near-empty page created by the additions (before Table 2.1) removed by G22 and by shortening G05; remaining short pages are chapter ends, a full-page figure and the last line of the References | Yes |
| Fonts | **NOT COMPLIANT** (unchanged; fonts unavailable here) | Yes |
| Placeholders | 15 (unchanged) | Yes |
| Software tests | Not rerun: no code changed since the 886-pass run of the final-submission round | No |

**Verdicts (unchanged):**
- **Academic and defense readiness: READY WITH DISCLOSED LIMITATIONS.**
- **Official submission: NOT READY.** The PDF fonts and the 15 administrative placeholders remain.
