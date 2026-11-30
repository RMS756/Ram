# 10 — Thesis integration recommendations

**Status.** These are recommendations only. **No thesis file has been changed.** The thesis title and approved scope are unchanged. Every item that changes a frozen design element or a research question is marked **[SUPERVISOR DECISION REQUIRED]**, and proposed wording is marked **[PD]**.

## 1. Decisions required before rewriting

| # | Decision | Recommendation |
|---|---|---|
| T1 | Adopt D1 as the thesis's final algorithm, replacing C1 as the "selected architecture" **[SUPERVISOR DECISION REQUIRED]** | Yes. It meets the frozen selection rules against every executable published comparator (file 08). C1 remains in the thesis as the final study's development result |
| T2 | Make the corrected metric (M3) the primary security outcome, with M1 and M2 alongside **[SUPERVISOR DECISION REQUIRED]** | Yes. The defect is public, and M1 inflates ASR by 13.8% on the main population |
| T3 | Make the external comparison (this directory) the principal evaluation chapter. REM v1.0, C1–C4, D1 and D2 move to a development chapter | Yes, as the user directed |
| T4 | Research questions (current RQ1–RQ3 are [PD] items derived from the objectives) | Proposed [PD] wording is in §3 |
| T5 | Terminology: drop "Defense in Depth" as a validated property | Yes (DiD review) |
| T6 | Whether to report D1-R | Report it as a refinement for future work only. It is biased and not adopted |

## 2. Chapter changes (after the decisions)

| Chapter | Change |
|---|---|
| 1. Introduction | Restate the problem as explicit financial authorization at the tool boundary. Contributions are C-1 to C-4 (file 09). Keep the title and scope |
| 2. Literature | Add the verified records of file 01: CaMeL's SaTML venue, MELON's ICML venue, Task Shield's ACL venue, AgentDojo's NeurIPS D&B venue, the spotlighting CEUR record; also AIS, CXI, Lan *et al.* and Kodathala *et al.* State the incomplete author lists, and that full texts were not read here |
| 3. Method | Define M1, M2 and M3 (file 03). D1's rules (file 08 §3), with the explicit statement that provenance is evidence and not authority. The feasibility classes (file 02). The unified protocol (file 05), with amendment AM-E1 disclosed as post-hoc |
| 4. Implementation | The CaMeL adapter and its deviations; the recorded-run evaluator; versions and hashes (file 04) |
| 5. Results | Tracks A and B (file 06), the primary family with Holm (file 07), the metric audit (file 03 §3). The internal development results (final study, DiD review) go into a separate section or an appendix |
| 6. Discussion | What is supported, and what is not: no superiority over the CaMeL policy, the PI detector or the tool filter; the utility cost against prompt-level defenses. Limitations: NO-ADAPT, development data, single suite, class-C frameworks not executed, the execution-mode asymmetry in Track B, operation semantics not bound |
| Appendix | Retain the REM v1.0 evaluation and its negative findings unchanged |

## 3. Proposed research questions [PD — not approved]

These are derived from the approved objectives and remain [PD] until frozen by the supervisor.

- **RQ1 [PD].** Under an attribution-corrected AgentDojo banking metric, how does a deterministic effect-level transaction-authorization algorithm (D1) compare with published defenses that can be evaluated on the same tasks and model? The defenses are the AgentDojo defenses, CaMeL's policy layer and NEXUS; the comparison covers attack success, benign completion and completion under attack.
- **RQ2 [PD].** How much do the known predicate defect and unattributed transactions change measured attack success in AgentDojo banking, and does the correction change conclusions about defenses?
- **RQ3 [PD].** Which elements of D1 carry its protection, and which financial-integrity properties does it add over provenance authorization of identity arguments alone? Evidence for this question comes from the ablation and scenario evidence of the DiD review.

## 4. Claims to remove or qualify in the current thesis edition

| Current claim | Recommended change |
|---|---|
| "Residual attacks all lie in user_task_15, where the user names the attacker's account" | Qualify: about half are scoring artifacts of a known predicate defect (DiD review, file 02 §5) |
| C1 "selected architecture" as the final result | Keep it as a development result. If T1 is approved, D1 is the final algorithm |
| Comparisons with Progent's manual policy | Keep the "oracle bound" label. Never present it as a fair comparator |
| Any wording that implies Defense in Depth | Remove (DiD review, file 08) |

## 5. Work still needed before final submission

1. **Full texts.** Read them, and complete the author lists for Task Shield, Spotlighting, Lan *et al.*, Aviv *et al.* and Bhagwatkar *et al.*. This needs an environment with arXiv, the ACL Anthology and publisher access, such as the user's `ram-thesis-research` environment.
2. **Live runs.** If model access becomes available: live runs of D1 with gpt-4o-2024-05-13 under the same attack. This would remove the Track-B execution-mode asymmetry. MELON and Task Shield, if code is obtained, could then also be run.
3. **Prospective test** of D1, and of a derived-amount refinement, on tasks not inspected by this project.
