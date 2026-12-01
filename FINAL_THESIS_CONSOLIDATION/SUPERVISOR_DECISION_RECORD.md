# Supervisor Decision Record

**Recorded:** 30 November 2026.

**Source:** communicated by the student in the consolidation request: "my supervisor, Dr. Omar, has approved the following decisions".

| # | Decision | Effect in the thesis |
|---|---|---|
| 1 | **REM_ADV is the final adopted framework configuration** | §1.2, §3.1, §3.10 and Appendix E (Table E.1) present REM_ADV as adopted. Full REM, D1-only and the stage candidates remain experimental configurations; REM v1.0 remains the historical baseline |
| 2 | **The deterministic D1 algorithm replaces the learned decision engine of REM v1.0** | §3.10 and Appendix E. The learned engine (ridge logistic regression, Platt calibration, expected-loss verdict, Modify) is described only as part of the REM v1.0 baseline |
| 3 | **The proposed research questions (§1.6) are approved and retained** | §1.6 and Appendix E. The RQs were not reworded |
| 4 | The thesis presents REM_ADV as the adopted design and documents REM v1.0 and the other configurations as historical or experimental | Applied throughout (`Final_Cross_Chapter_Consistency_Report.md` §2) |

## Not covered by these decisions (remain open)

- The three blocked design items (Appendix E, Table E.2).
- The design values inherited from REM v1.0 (Appendix E, Table E.2).
- The supervisor's own name, rank and title: not supplied, so they remain placeholders.

## Repository governance note

`CLAUDE.md`, the project's design-lock file for automated assistants, still describes the REM v1.0 learned pipeline as the frozen primary pipeline. It was **not modified** in this round, because the request did not ask for it.

To align the repository with this decision, add a dated "supervisor decision" section to `CLAUDE.md` recording items 1–3. Its own source-of-truth order places the latest supervisor decision first.
