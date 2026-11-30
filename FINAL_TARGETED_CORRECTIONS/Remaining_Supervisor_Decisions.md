# Remaining Supervisor Decisions and Open Items

**Date:** 30 November 2026.

**Edition:** `FINAL_TARGETED_CORRECTIONS/thesis/`.

None of the items in §1 was resolved by this correction round. The thesis records each one as pending (Section 3.10; Appendix E, Table E.1). `CLAUDE.md` was **not** changed: no approval of REM_ADV is documented.

## 1. Decisions for the supervisor (Dr. Omar)

| # | Decision | Why it is needed | Where recorded |
|---|---|---|---|
| S1 | **[SUPERVISOR DECISION REQUIRED]** **Confirm REM_ADV as the thesis framework.** This would replace REM v1.0's frozen learned decision engine (ridge logistic regression, Platt calibration, expected-loss verdict) and its Modify verdict | The project's design lock (`CLAUDE.md`) still freezes the REM v1.0 pipeline as the primary runtime pipeline. Replacing it is a change to a frozen design item and needs an explicit decision. If confirmed, `CLAUDE.md` should be updated by, or with the documented approval of, the supervisor | Section 3.10; Appendix E |
| S2 | **[SUPERVISOR DECISION REQUIRED]** **Approve the research questions** in Section 1.6, or revise them | The approved proposal states objectives. RQ1–RQ3 were derived from them and remain proposed wording | Section 1.6; Appendix E |
| S3 | **The three blocked design items:** a request-to-operation mapping (operation substitution), a duplicate window (payments to record payees) and a currency schema | Each needs a design value that is not specified. They are reported as open gaps and were **not** given values | Sections 3.9, 5.8.1, 6.6; Appendix E |
| S4 | **Design values inherited from REM v1.0:** the declared pattern set, and REM v1.0's losses, tiers and amount limit (baseline only) | Approve them, or state that they remain declared | Appendix A; Appendix E |
| S5 | **Holm (1979) citation** | Accept the journal record, or replace it after a JSTOR check | Appendix E; reference audit |
| S6 | **Statistical framing** | Confirm that reporting REM_ADV's three significant differences as a post-hoc sensitivity analysis is acceptable. The pre-specified primary family tested Full REM; the differences are numerically identical for REM_ADV | Sections 4.9, 5.5.3 |
| S7 | **Names and ranks** of the supervisor and co-supervisor, as approved | Not supplied and not invented | Cover, committee page, declaration, Arabic abstract |

## 2. Items for the student or the university (not supervisor decisions)

| # | Item | Owner |
|---|---|---|
| U1 | Personal details: name, degree title, month and year, university logo, dedication, acknowledgement, signature | Student |
| U2 | Examination committee and defense date | University, after the defense |
| U3 | Ten reference items needing manual verification: chen2025, elkan2001, guo2017, holm1979, good2005 (author), eu2024, owasp2025, li2025drift (third author), shi2026 (v3 date), and the cited CASEL sentence in the published version | Student (see `FINAL_SCIENTIFIC_CORRECTION_AUDIT/Reference_Verification_Report.md`) |
| U4 | **PDF font.** The PDF embeds Liberation Serif, not Times New Roman. Export the DOCX to PDF in Microsoft Word on a machine with Times New Roman, then confirm with `pdffonts` | Student |
| U5 | Guide items to confirm: Heading 3 size, table text size and spacing, Arabic font, inline-code font, and whether the abstract's title lines count toward 400 words | Student and university |

## 3. Formatting item observed in this round (not a review issue)

| Item | Status |
|---|---|
| Table 5.9: the narrow "Holm p" column wraps short values ("0.00 / 1"). Present in the audited edition too | Layout only; to fix in the formatting pass, for example by widening the column. Not changed here, because it was not among the review's 18 issues |

## 4. Readiness

| Purpose | Status |
|---|---|
| Sending to Dr. Omar for review | **Ready**, together with S1–S7 above |
| Official university submission | **Not ready.** U1–U5 and S1–S7 remain open |
