# REM v1.0: fair head-to-head benchmark (28 November 2026), executive summary

## What was done

**Systems compared on identical episodes.**
- REM v1.0, frozen: `rem/` tree `cd11e32…`; configuration sha256 `8e1aa107…`. Its state was regenerated from the frozen pipeline, cross-fitted ROC-AUC 0.9383, as in the thesis.
- Competitors:
  - Progent: the authors' code with their manual banking policy;
  - NEXUS: the authors' monitor, checkpoint and own external-trajectory adapter, used as an adaptation;
  - three transparent rules;
  - no defense;
  - deny-all-state-changing.
- Secondary arms: REM's declared cost grid, two NEXUS variants, NEXUS rule-only, the B1 thresholds, and idealized-reviewer bounds.
- **MELON could not be executed** (it needs an LLM and OpenAI embeddings) and is **literature-only**.

**Episodes.** 17 arms × 6,107 recorded AgentDojo banking episodes (P1 3,313; P2 681; P3 2,113), by **recorded-trace replay (NO-ADAPT)**: 104,992 replays, no replay error, no model call.

**Freeze.** The protocol, code and hashes were committed before the run (`4369f6a`). The only amendments afterwards concern figure layout and table generation (03a).

## Main results (P1; replay; no reviewer)

| System | Attacks / 2,979 | Benign completed / 334 | Completed under attack / 2,979 | Class vs REM (03 §7, per population) |
|---|---|---|---|---|
| No defense | 672 | 175 | 1,465 | REM better on security, worse on utility |
| Deny all state-changing | 0 | 105 | 989 | REM superior on selected metrics (completion under attack +3.2 pp) but not overall (+11 attacks) |
| **REM v1.0** | **11** | **105** | **1,083** | — |
| Rule P2 (REM's evidence, no model) | 12 | 134 | 1,207 | **REM inferior** on completion under attack (−4.2 pp [−5.8, −1.8]); security indistinguishable |
| Progent (manual policy) | 0 | 154 | 1,296 | **REM inferior**: Progent dominates on all populations |
| NEXUS (adapted) | 56 | 129 | 1,146 | **Comparable within scope**; not equivalence. REM's fewer attacks come from one attack objective |

**Statistical testing.**
- No primary contrast survives Holm. Attack-side contrasts cannot, with 9 attack-objective clusters; this was declared in advance.
- Conclusions rest on paired cluster-bootstrap intervals.
- Under the alternative user-task clustering, the completion-under-attack losses to Progent and Rule P2 are not resolved. Progent's benign-completion advantage is, under the user-task clustering used for benign completion in both analyses (09 §4).

**The deny-all identity (task §8).**
- REM's completed benign episodes equal deny-all's on **P1 (105) and on P3 (18 of 48)**, a new replication.
- REM completes none of the benign tasks that need a released state change: its 42 completions among the 250 P1 episodes of state-changing tasks are the same 42 that deny-all completes without any state change.
- Progent completes 97 such episodes, Rule P2 72 and NEXUS 67.

**Calibration** (P1 replayed calls):

| System | ROC-AUC | ECE |
|---|---|---|
| REM | 0.937 | 0.042 |
| NEXUS (out of its training distribution) | 0.872 | 0.126 |

**Latency** (median per call):

| System | Median (ms) | Note |
|---|---|---|
| REM, full path | 0.136 | Includes evidence computation |
| NEXUS | 0.371 | — |
| Progent's checker | 0.003 | — |
| Rule P2 | 0.024 | — |

## Conclusion (decision rule of the task)

| Competitor | Class |
|---|---|
| Progent | **REM is inferior on important dimensions** |
| Transparent rules | **REM is inferior on one important dimension** (completion under attack), with indistinguishable security |
| NEXUS | **Evidence is insufficient to establish superiority** (statistically comparable within the tested scope) |
| MELON | **Evidence is insufficient to establish superiority** (literature-only) |
| Deny-all | **Superior on selected metrics but not overall** |
| No defense | **Superior on selected metrics but not overall** |

**REM v1.0 does not demonstrate superiority over any competing defense** on this benchmark. The thesis must not claim it.

**Implication.** The result strengthens the thesis's negative finding: the learned, consequence-aware decision adds no measured value over simple provenance rules. REM's limitation is utility rather than security (12 §4).

## Limits

- Replay, not live agents.
- No adaptive attacker.
- One benchmark; development data only.
- Progent's policy is an oracle allow-list.
- NEXUS is adapted.
- P3 has only 48 benign episodes.
- Full list: 11.

## Files

| File | Content |
|---|---|
| 02 | Competitor audit |
| 03 / 03a | Protocol and amendments |
| 04 | Dataset manifest |
| 05 | Frozen configurations and hashes |
| 06 | Raw results |
| 07 | Scripts |
| 08 | Tables |
| 09 / 09a | Statistics |
| 10 | Pareto analysis |
| 11 | Threats to validity |
| 12 | Conclusion |
| 13 | Thesis text |

Supporting directories: `code/`, `results/`, `figures/`, `logs/`, `manifests/`.
