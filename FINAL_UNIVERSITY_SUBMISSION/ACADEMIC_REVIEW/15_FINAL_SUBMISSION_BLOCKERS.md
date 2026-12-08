# Final Submission Blockers

**Date:** 1 December 2026. **Edition:** `thesis/REM_Thesis_Submission_2026_FINAL_v2.docx` (146 pages; 128 excluding appendices; same placeholders and page labels for the front matter as FINAL; Arabic abstract now p. 132).

**No scientific item blocks the defense.**

## 1. Scientific (inherent; disclosed; not resolvable by editing)

| # | Item | Severity | Status | Owner |
|---|---|---|---|---|
| S1 | No independent evaluation population. Stage 4 re-evaluates recordings used in development; the published recordings contain no unused population with a financial injection goal | Major (inherent) | Disclosed in §1.8, §4.1, §4.3, Table 5.16 and §6.3; future work §6.6 (4) | Student, at the defense |
| S2 | REM_ADV's significant comparisons are post hoc | Major (inherent) | Disclosed in §4.9, §5.5.3, §5.11, §6.2, §6.3 and both abstracts | Student, at the defense |
| S3 | Replay only; post-refusal behaviour unobserved; non-adaptive attacker | Major (inherent) | Disclosed in §4.2, §4.4.1, Table 5.16, §6.3 and §6.6 | Student, at the defense |
| S4 | Blocked design items: request-to-operation mapping, duplicate window, currency schema | Major (design) | §3.9; Appendix E | Supervisor |
| S5 | DRIFT reference: Crossref gives the third author as "CHIU Chun"; the list has "Chiu, H.-C." | Minor | To be checked manually against the NeurIPS 2025 proceedings page | Student |

## 2. Technical and formatting

| # | Item | Severity | Status | Owner |
|---|---|---|---|---|
| T1 | **PDF fonts.** The preview embeds Liberation Serif and DejaVu Sans, and `verify_pdf_fonts.py` prints **NOT COMPLIANT** (exit 1). Times New Roman and Simplified Arabic are not installed here (`fc-list` checked today), and installing Microsoft's fonts was refused by policy earlier, so it was not retried | **Critical** | Open | Student: follow §4 below |
| T2 | Word fields after any edit: TOC and lists | Major | 135 entries, 0 wrong in this build | Student: update fields before export |
| T3 | Faculty format questions: chapter-based numbering; Heading 3 size; "2026a/b" | Minor | Open | Faculty |

## 3. Administrative placeholders: 15 (re-counted in the FINAL DOCX)

| # | Exact placeholder | Location (page label) | Required value | Source needed | Responsible |
|---|---|---|---|---|---|
| P1 | `[University logo — to be inserted by the author]` | Cover (1) | University logo image | Faculty of Graduate Studies | Student |
| P2 | same | English abstract page (xii) | same | same | Student |
| P3 | `[شعار الجامعة — تُدرجه الباحثة]` | Arabic abstract page (132) | same. Guide item 11: the abstract pages, models 5 **and** 6, include the logo | same | Student |
| P4 | `[degree title as approved by the Faculty of Graduate Studies]` | Cover (1) | Exact degree and programme title | Faculty approval letter | Student / Faculty |
| P5 | `[Month, Year]` | Cover (1) | Submission month and year | — | Student |
| P6 | `[date]` | Examination Committee page (ii) | Defense date | Faculty schedule | Student, after the defense |
| P7–P8 | `[Name of Committee Member]` ×2 | ii | Internal examiners' names | Faculty appointment | Faculty |
| P9 | `[Name of External Examiner]` | ii | External examiner's name | Faculty appointment | Faculty |
| P10–P13 | `[Academic Rank, Specialization]` ×4 | ii | Rank and specialization of the supervisor, the co-supervisor and two members | Appointment records | Student / committee |
| P14 | `[Academic Rank, Specialization, University]` | ii | Same, plus the external examiner's university | Appointment record | Student / committee |
| P15 | `[Acknowledgement: …]` | iv | The student's own text, limited to the committees and helpers (guide p. 12, item 5) | The student. **Expected:** the guide's TOC model lists "Acknowledgement" without "(if available)", unlike the dedication | Student |

**Values filled from student-supplied records that still need confirmation:**
- the supervisor's name and title (Prof. Omar Ahmad Alzubi / «أ.د. عمر أحمد الزعبي»);
- the co-supervisor's name and title (Dr. Husam Fakhouri / «د. حسام فاخوري»). Crossref has one publication spelling it "Hussam", while the repository record says "Husam". No official record is available here, so neither spelling was chosen silently. **Confirm against the appointment letter;**
- the student's Arabic name, «روان اللحام»;
- the committee roles (Chairman = supervisor; Co-chairman = co-supervisor).

## 4. Producing the compliant PDF (no content change)

1. On a computer with Microsoft Word (Windows or macOS), which includes Times New Roman and normally Simplified Arabic, open `thesis/REM_Thesis_Submission_2026_FINAL_v2.docx`.
2. Insert the logo on the cover, the English abstract page and the Arabic abstract page, replacing P1–P3. Fill P4–P15.
3. Select all (Ctrl+A) and press F9 to update the TOC, lists and page fields. Check that the TOC page numbers did not change. If they did, that is expected after inserting the logos and filling the text.
4. **File → Save As → PDF**, with the option "ISO 19005-1 compliant (PDF/A)" or "Embed fonts" enabled.
5. Copy the PDF to `thesis/REM_Thesis_Submission_2026_FINAL_v2.pdf` and run `python3 tools/verify_pdf_fonts.py thesis/REM_Thesis_Submission_2026_FINAL_v2.pdf`. It must print **COMPLIANT**.
6. Run `python3 tools/check_list_pages.py` on the exported PDF. If Word reflowed the pages, update fields (step 3) and export again.

## 5. Printing and deposit (guide p. 26)

- olive-green hard-cover binding with gold lettering;
- copies for the committee, the department and the Faculty of Graduate Studies;
- three CDs containing the PDF and Word files, a CV, and the scanned signature and declaration pages;
- written authorization and declaration;
- the library form.

Owner: the student.

## 6. Verdicts

- **Academic and defense readiness: READY WITH DISCLOSED LIMITATIONS.**
- **Official university submission: NOT READY.** T1 and the 15 placeholders are critical and unresolved.
