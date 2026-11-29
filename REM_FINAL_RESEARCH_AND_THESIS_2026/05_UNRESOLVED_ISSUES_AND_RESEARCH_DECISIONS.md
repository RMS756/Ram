# 05: Unresolved issues and research decisions (decision log)

**Status codes:**

| Code | Meaning |
|---|---|
| CF | Confirmed finding |
| EX | Exploratory finding |
| PC | Proposed change |
| IC | Implemented change (in this project directory only) |
| SA | Supervisor approval required |
| UQ | Unresolved question |

## A. Inherited unresolved issues

| # | Issue | Source | Status |
|---|---|---|---|
| A1 | Official title vs topic wording ("Defense in Depth…") | Reconciliation 03 §1 | **SA**. The title is kept |
| A2 | Design values (costs, tiers, predicates, feature set, label rule) are exploratory declarations, not approved | `SUPERVISOR_DECISIONS_REQUIRED.md`, `pilot_e0.yaml` | SA |
| A3 | M1 (λ scale): documented; SC-2 (tie rule): 0 ties counted; SC-4 (calibration target) | Consolidation 03 | SA (acknowledgement and approval) |
| A4 | Platt chapter title and content; Kull "prove" wording; Holm citation record | Consolidation 03, 09 | UQ (source checks) |
| A5 | α grid: one invalid sensitivity cell | Consolidation 03 | SA |
| A6 | Mitigation semantics: step-level reference vs episode-level variant (SC-1 / D-2) | Thesis Ch. 3 §3.8 | SA |
| A7 | No live-agent, adaptive-attack or human-reviewer evidence | All studies | CF (a limitation) |
| A8 | Full texts of most 2026 literature inaccessible (network policy; Scholar Gateway needs sign-in; Elicit plan) | Consolidation 01 | UQ |
| A9 | No untouched AgentDojo banking population | 02 §4 | CF (a limitation) |

## B. Decisions taken in this project (29 Nov 2026)

| # | Decision | Reason | Status |
|---|---|---|---|
| B1 | REM v1.0 code, configuration, results and thesis editions are **not modified**. New work goes in `REM_FINAL_RESEARCH_AND_THESIS_2026/` | Instruction; `CLAUDE.md` | IC |
| B2 | **The architecture is open to redesign** (layer count and mechanisms). Candidates are research artifacts. Adopting any of them as "the thesis framework" changes frozen design items (`CLAUDE.md`: exactly five layers; the ridge/Platt/expected-loss pipeline) | Instruction (Part V) vs `CLAUDE.md` hard lock | **SA.** Recorded as **[SUPERVISOR DECISION REQUIRED]**: change the frozen architecture, or present the selected design as an evaluated alternative beside REM v1.0 |
| B3 | Candidates use **no new equations**: decision tables, deterministic rules and REM v1.0's existing, sourced estimator | Part VI; the instruction of 27 Nov | IC |
| B4 | "Separate branch per candidate": candidates live in **separate directories** on the working branch. This session may push only to `claude/rem-algorithm-implementation-3ktvze` | Session git policy | IC; the user can ask for branches |
| B5 | All experiments are **development-data evidence** (A9). A grouped split separates design-time inspection (DEV) from selection scoring (EVAL), and robustness transforms (POP-R, POP-X) are added. Nothing is called confirmatory | Part VII §12 | IC |
| B6 | MELON stays literature-only. Live agents remain infeasible (no model access; Ollama and Hugging Face refused) | 01 §4; MELON study | CF |
| B7 | The thesis is **rewritten** to the university guide: double spacing; 3.5 / 2.5 cm margins; top-centre page numbers; ≤ 170 pages excluding appendices; six chapters | Part X | IC (Phase 9) |
| B8 | Earlier text is reused only where it is accurate under 04 | 04 | IC |

## C. Open questions for the supervisor (carried to the thesis decision register)

1. Approve the redesigned architecture (B2) as the thesis's proposed framework, or keep REM v1.0 as the proposed framework with the redesign as an evaluated alternative.
2. Approve the research gap and RQs (11, 12).
3. Approve the title (A1).
4. Approve the design values (A2) or state that they remain declared.
