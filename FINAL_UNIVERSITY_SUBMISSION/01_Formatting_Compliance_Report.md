# University Formatting Compliance Report

**Guide:** Al-Balqa Applied University, Faculty of Graduate Studies, thesis-writing guide (2024, 26 pages). The PDF supplied by the student is kept at `FINAL_THESIS_CONSOLIDATION/validation_logs/university_guide_2024.pdf`. Page numbers below refer to that PDF.

**Document checked:**
- `thesis/REM_Thesis_Submission_2026_FINAL.docx`, built 1 December 2026 (final-submission edition, branch `claude/rem-thesis-final-submission`: 144 pages; 126 excluding appendices);
- its LibreOffice rendering `thesis/REM_Thesis_Submission_2026_FINAL.pdf` (preview).

**Method.**
- Each requirement was checked against the DOCX properties (python-docx), the rendered PDF (pdftotext, pdffonts) and a page-by-page visual inspection of all 131 pages.
- Machine checks are logged in `validation_logs/`.

Status key:
- **PASS**: verified in the document.
- **FAIL**: not met.
- **OPEN**: depends on information only the student or the university can supply.
- **CONFIRM**: met under an interpretation that the Faculty should confirm.

## 1. Requirements and status

| # | Requirement (guide page) | Measured in this edition | Status |
|---|---|---|---|
| 1 | At most 250 pages, appendices excluded (p. 4) | 144 pages in total in the FINAL edition. Excluding appendices: 126 (13 preliminary + 113 from Chapter 1 to the end of References) | **PASS** |
| 2 | English font Times New Roman; Arabic font Simplified Arabic (p. 4) | DOCX declares only TNR, plus Simplified Arabic for the Arabic abstract. **The preview PDF embeds Liberation Serif and DejaVu Sans** (`05_PDF_Font_Verification.md`) | DOCX **PASS**; PDF **FAIL** |
| 3 | Size 12 body, 14 main headings (English); 14/16 (Arabic); smaller allowed in tables (p. 4) | Normal 12 pt; Heading 1 and Heading 2 14 pt bold; Heading 3 12 pt bold; tables 10.5 pt (Table 2.1 9 pt, Table 5.10 10 pt). Arabic abstract 14 pt, heading 16 pt | **PASS**. Heading 3 at 12 pt: **CONFIRM** |
| 4 | Line spacing double (English), 1.5 (Arabic) (p. 4) | Body styles 2.0; Arabic abstract 1.5; tables and pseudocode single or 1.15 | **PASS** |
| 5 | Margins: 3.5 cm binding side, 2.5 cm elsewhere (p. 4) | All 10 sections: left 3.5 cm, right, top and bottom 2.5 cm; A4 | **PASS** |
| 6 | Page numbers: preliminaries in Roman numerals from ii (cover unnumbered); Arabic numerals from Chapter 1; chapter opening pages counted but not numbered; top centre | Cover unnumbered; ii–xiii; Chapter 1 starts at 1; the six chapter openers carry no number (checked on PDF pages 14, 24, 46, 61, 76, 104); numbers at top centre on every other page | **PASS** |
| 7 | Cover (model 2): logo, title, "By", student, supervisor, co-supervisor, degree statement, Faculty of Graduate Studies, Al-Balqa Applied University, Salt – Jordan, month and year | All elements present. **Logo, degree title and month/year are placeholders** | **OPEN** (R1, R3, R4) |
| 8 | Examination committee page with defense date, names, roles, ranks and signature lines | Structure present; supervisor and co-supervisor filled. **Defense date, three member names and five ranks are placeholders** | **OPEN** (R5–R13) |
| 9 | Declaration of authorship/originality in the thesis language | Present (English), with names; signature to be added by hand | **PASS** (student signs) |
| 10 | Dedication: optional ("if available", p. 13) | Omitted in this edition; restored automatically if text is supplied | **PASS** |
| 11 | Acknowledgement: limited to the committees and helpers (p. 12) | **Placeholder** | **OPEN** (R14) |
| 12 | Table of contents, lists of tables, figures, abbreviations and appendices (TOC model, p. 13) | All present. All 131 TOC and list entries point to the right page (`validation_logs/list_pages_check.json`; 2 wrong entries inherited from the consolidation were fixed) | **PASS** |
| 13 | Abstract ≤ 400 words, with aim and significance, questions, methodology, results, conclusions and recommendations; no references, tables or figures (pp. 4, 15) | English: 373 body words (**398** with the title, name and "Abstract" lines). Arabic: 371 body words (**396** with the header lines and «الملخص»). All six content elements present in both; no citations, tables or figures | **PASS**. Whether header lines count: **CONFIRM** (passes either way) |
| 14 | Abstract page (model 6): logo, "Abstract", title, researcher, supervisor and co-supervisor, centred | English: all present and centred, **logo a placeholder**. Arabic: title, researcher, supervisor and co-supervisor centred; no logo line | **OPEN** (R2). Logo on the Arabic page: **CONFIRM** |
| 15 | Arabic abstract right-to-left, Simplified Arabic (p. 4) | `w:bidi` and `w:rtl` set; cs font Simplified Arabic in the DOCX. The preview PDF shows correct RTL order with a substitute font | DOCX **PASS**; PDF font **FAIL** (item 2) |
| 16 | Abbreviations in full at first use; alphabetical list | List of Abbreviations alphabetical; first-use expansion checked in the consolidation (`FINAL_THESIS_CONSOLIDATION/Final_University_Format_Compliance_Report.md`); text unchanged since | **PASS** |
| 17 | Table captions above the table, bold; figure captions below the figure, bold; sequential numbering | FINAL_v2 and earlier: bold captions, verified visually. **FINAL_v3 (supervisor revision, 6 December 2026): captions are not bold and have no period after the number** ("Table 2.8 Mechanisms of related studies"), with explanations in table notes below the tables, as the supervisor instructed (note G6). All 66 tables and 4 figures are numbered by chapter, and every one is referred to in the text before it | **DEVIATION from guide item 10 (bold captions), made on the supervisor's instruction; CONFIRM with the Faculty.** Reverting is a one-line change in `build_thesis.py` |
| 18 | References APA-based; no "et al." in the list; "and" before the last author; conference place (pp. 19–26) | All met. The place was added to all 15 conference entries in this edition (`03_Reference_Verification_Report.md` §3.1) | **PASS** |
| 19 | In-text citation groups ordered alphabetically; quotations with page numbers | Checked in the consolidation (`Final_University_Format_Compliance_Report.md`); chapter text unchanged except one table note | **PASS** |
| 20 | "2026a/2026b" for the same author and year | APA convention applied (Zhang *et al.* 2026a/2026b) | **CONFIRM** |
| 21 | Printing: olive-green hard cover with gold lettering; copies to supervisors, committee, department and Faculty; 3 CDs (PDF and Word), CV, scanned signature and declaration pages, written authorization, library form (p. 26) | Physical submission steps | **OPEN**: student (`08_Student_Submission_Checklist.md`) |

## 2. Layout inspection (page by page)

All 135 pages of the submission build were rendered (the later 136-, 139-, 140- and 144-page builds: changed pages re-inspected) and inspected (contact sheets at 40 dpi; cover, abstracts, Table 5.8–5.9 pages and figures at 60–70 dpi).

| Check | Result |
|---|---|
| Empty pages | **None.** Omitting the dedication made the Table of Contents end exactly at the foot of page vi, which left a blank page vii; the build now attaches that page break to the next heading |
| Text or tables overflowing the margins | None seen; `build_log.txt`: "tables whose unbreakable words cannot all fit: []" |
| Numbers broken inside table cells | 579 numeric/identifier tokens checked, 0 broken (`check_table_wrapping.out.txt`) |
| **Table 5.9** | 16 data rows in the source and all 16 on one page of the PDF (page 73); no number wrapped. Before this fix its last row was split across two pages; every table row is now set not to break across pages, tables of up to 18 rows are kept on one page, and captions are kept with their table or figure |
| Figures | Four figures, captions below and bold. Figures 5.1 and 5.2 regenerated with the thesis terminology ("Full REM", "REM_ADV (= D1-only)") in place of "REM 2.0 full" and "D1 only"; data and drawing are unchanged (pixel-identical when re-run with the old labels) |
| Sparse pages | iv (acknowledgement placeholder), xi (List of Appendices, 5 rows), 36 (Figure 3.1, a full-page image), 75 (end of §5.5 before a table kept whole): all expected |
| Widow headings | No heading left alone at a page foot in the inspected sheets (headings have keep-with-next) |
| Headers and page numbers | Present on every page except the cover and the chapter openers, as required |
| Right-to-left | Arabic abstract (pages 125–126) right-aligned, correct reading order, header lines centred |
| Cross-references | 0 unresolved (`consistency_scan.json`) |

## 3. Items for Faculty confirmation (each change is mechanical)

1. Whether the abstract's title and name lines count toward 400 words. Both abstracts pass either way. In FINAL_v3 the English abstract has 375 body words, 400 with those lines, which is exactly the limit; the Arabic abstract has 396 with its header lines.
2. Chapter-based table and figure numbering (e.g. Table 5.9) versus whole-thesis sequential numbering.
3. Heading 3 at 12 pt bold.
4. The "2026a/2026b" form.
5. Whether the Arabic abstract page needs the logo and the same layout as model 6.
6. **FINAL_v3: non-bold table and figure captions** (supervisor's instruction of 6 December 2026) against guide item 10, which requires bold captions. To be confirmed with the Faculty (`SUPERVISOR_REVISION_2026-12-06/03_بنود_مفتوحة.md`, item 1).
6. Whether the acknowledgement is optional, like the dedication.
