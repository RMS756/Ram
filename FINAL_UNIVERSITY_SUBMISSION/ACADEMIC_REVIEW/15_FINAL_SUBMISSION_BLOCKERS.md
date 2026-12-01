# Final Submission Blockers

**Date:** 1 December 2026. **Edition:** `thesis/REM_Thesis_Submission_2026_HUMANIZED.docx` (140 pages; 123 excluding appendices).

**Severity:**
- **Critical:** blocks official submission.
- **Major:** must be settled before submission, but does not block the defense.
- **Minor:** a confirmation.

**No scientific item blocks the defense.**

## 1. Scientific and methodological

| # | Item | Severity | Status | Owner |
|---|---|---|---|---|
| S1 | No independent evaluation population: stage 4 replays the recordings used throughout development | Major (inherent; disclosed) | Disclosed in §1.8, §4.1, §4.3, Table 5.16 and §6.3; future work §6.6 (4). Cannot be resolved without new data | Student, at the defense |
| S2 | REM_ADV's significant comparisons are post hoc | Major (inherent; disclosed) | Disclosed in §4.9, §5.5.3, §5.11, §6.2 and both abstracts | Student, at the defense |
| S3 | Post-refusal agent behaviour not observed (replay) | Major (inherent; disclosed) | Disclosed in §4.2 (A5), §4.4.1, Table 5.16, §6.3 and §6.6 (3) | Student, at the defense |
| S4 | Blocked design items: request-to-operation mapping, duplicate window, currency schema | Major (design; open) | Recorded in §3.9 and Appendix E (Table E.2) for the supervisor. Not chosen by the author, as the design lock requires | Supervisor |

None of S1–S4 can be fixed by editing. They are limits of the evidence, stated as such.

## 2. Technical and formatting

| # | Item | Severity | Status | Owner |
|---|---|---|---|---|
| T1 | **PDF fonts.** The preview PDF embeds Liberation Serif and DejaVu Sans; `verify_pdf_fonts.py` prints **NOT COMPLIANT** (exit 1) | **Critical** | Times New Roman and Simplified Arabic are not installed here; installing Microsoft fonts was refused by policy and not retried | Student: export from Microsoft Word, or on a machine with both fonts, then run `tools/verify_pdf_fonts.py <file.pdf>` until it prints **COMPLIANT** |
| T2 | After any edit in Word: TOC and list page numbers | Major | 134 entries, 0 wrong in this build | Student: update fields in Word; rerun `tools/check_list_pages.py` on the exported PDF |
| T3 | Faculty formatting questions: chapter-based numbering, Heading 3 size, "2026a/b", logo on the Arabic abstract, whether the acknowledgement is optional | Minor | Open (`01_Formatting_Compliance_Report.md` §3) | Student / Faculty |

## 3. Administrative placeholders (14, re-counted in the revised DOCX)

| # | Exact placeholder | Location (PDF page label) | Owner |
|---|---|---|---|
| P1–P2 | `[University logo — to be inserted by the author]` ×2 | Cover (1); English abstract page (xii) | Student (logo from the Faculty) |
| P3 | `[degree title as approved by the Faculty of Graduate Studies]` | Cover (1) | Student / Faculty |
| P4 | `[Month, Year]` | Cover (1) | Student |
| P5 | `[date]` | Examination Committee page (ii) | Student, after the defense |
| P6–P7 | `[Name of Committee Member]` ×2 | ii | Faculty appointment |
| P8 | `[Name of External Examiner]` | ii | Faculty appointment |
| P9–P12 | `[Academic Rank, Specialization]` ×4 | ii | Student / committee |
| P13 | `[Academic Rank, Specialization, University]` | ii | Student / committee |
| P14 | `[Acknowledgement: to be written by the author. …]` | Acknowledgement (iv) | Student |

**Filled values that still need confirmation:**
- the supervisor and co-supervisor names and titles, including whether the co-supervisor's name is spelled "Husam" or "Hussam";
- the student's Arabic name, «روان اللحام»;
- the committee roles.

Owner: the student, against the appointment letter.

## 4. Printing and deposit

Requirements (guide p. 26):
- binding;
- three CDs with the PDF and Word files, a CV and the scanned signature pages;
- written authorization and declaration;
- the library form.

Owner: the student, after the defense corrections.

## 5. Verdicts

- **Academic and defense readiness: READY WITH DISCLOSED LIMITATIONS.**
- **Official university submission: NOT READY.** T1 and the 14 placeholders are critical and unresolved.
