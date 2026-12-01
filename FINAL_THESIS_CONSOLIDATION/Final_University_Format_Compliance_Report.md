# Final University Format Compliance Report

**Date:** 30 November 2026.

**Authoritative source:** *دليل مواصفات كتابة الرسائل الجامعية (الماجستير)* (Specifications for Writing University Theses, Master's), Faculty of Graduate Studies, Al-Balqa Applied University, 2024, 26 pages. It was re-read in full for this report from the supplied file (copy: `validation_logs/university_guide_2024.pdf`).

**Correction to earlier assumptions.** The guide sets the maximum length at **250 pages excluding appendices**. The 170-page figure used earlier was a project target, not the guide's limit.

**Files checked:**
- `thesis/REM_Thesis_Final_2026.docx`
- `thesis/REM_Thesis_Final_2026.pdf`

**How each item was checked:** DOCX XML (styles, sections, numbering, fonts); `pdffonts`; `pdfinfo`; `pdftotext`; rendered page images; the build's page map.

**Status labels:** Compliant / Non-compliant / Requires confirmation / Not applicable.

## 1. General form (guide, section 1)

| # | Requirement (guide) | Observed | Status |
|---|---|---|---|
| 1.1 | Clear, correct language; Arabic abstract (thesis in English) of **at most 400 words** | English abstract 400 words; Arabic 400 words of body (whitespace word count, title and name lines excluded) | Compliant. **Requires confirmation** whether the title and name lines count; if they do, the abstracts need shortening |
| 1.1 | Abstract contains the aim and significance, **questions**, tools/methodology, results, conclusions and **recommendations** (sections 1.1 and 3.11) | Rewritten to contain all six elements, in both languages | Compliant |
| 1.2 | At most **250 pages, excluding appendices** | **119 pages excluding appendices**; 133 in total | Compliant |
| 1.3 | Font: **Times New Roman** (English), **Simplified Arabic** (Arabic) | DOCX: every style, run, bullet and theme font declares Times New Roman; the Arabic abstract declares Simplified Arabic. **PDF: embeds Liberation Serif and DejaVu Sans** (substitutes), because neither font is installed in the build environment | **DOCX compliant; PDF non-compliant.** See §5 |
| 1.4 | 12 pt text and 14 pt main headings (English); 14/16 pt for Arabic; smaller type allowed in tables and long equations | Body 12 pt. Heading 1 and 2: 14 pt bold. Heading 3: 12 pt bold. Tables 10.5 pt, with Table 2.1 at 9 pt and Table 5.10 at 10 pt. Arabic abstract 14 pt, heading 16 pt | Compliant. Heading 3 at 12 pt is read as a sub-heading, not a "main heading": **requires confirmation** |
| 1.5 | Line spacing: double (English); 1.5 (Arabic) | Body double (line = 480). Arabic abstract 1.5. Tables single; captions 1.15; headings 1.5 | Compliant (tables and captions follow the guide's own samples) |
| 1.6 | Margins: 3.5 cm on the binding side, 2.5 cm elsewhere | Left 1,984 twips (3.50 cm); top, right and bottom 1,417 twips (2.50 cm); all 10 sections; A4 | Compliant (binding on the left) |
| 1.7 | Abbreviations written in full at first use with the abbreviation in parentheses; alphabetical list at the front | First uses of AI, CI, IBAN, NIST, PI and PRISMA fixed; AI, IT, NIST, OWASP, PRISMA and RQ added to the list; list alphabetical | Compliant. System names (NEXUS, MELON, CaMeL, AIS, ROPE…) are proper names, not abbreviations |
| 1.8 | Chapters start on a new page, never mid-page | Each chapter is its own section, starting on a new page | Compliant |
| 1.9 | Title and chapter titles bold | Bold | Compliant |
| 1.10 | Table captions above, bold; figure captions below, bold; captions descriptive | As required | Compliant |
| 1.10 | Tables and figures numbered "sequentially, each within the thesis"; placed directly after first mention; lists at the front | Numbered by chapter (Table 5.9, Figure 3.1); placed after first mention; lists present, with page numbers from the rendered PDF (all located) | **Requires confirmation.** The guide's examples number 1, 2, 3 across the thesis; chapter-based numbering is a common reading of "sequential". Renumbering is mechanical if required |

## 2. Page numbering (guide, section 2)

| Requirement | Observed | Status |
|---|---|---|
| Preliminary pages in Roman numerals from ii; cover unnumbered | `lowerRoman` from 1; cover unnumbered; ii on the committee page | Compliant |
| Main text in Arabic numerals (model 4: Chapter 1 = 1) | Decimal from 1 at Chapter One | Compliant |
| Chapter opening pages counted but not numbered | `titlePg` with an empty first-page header in each chapter section | Compliant |
| Number at the top centre | Centred PAGE field in the header | Compliant |

## 3. Contents of the thesis (guide, section 3)

| Component | Observed | Status |
|---|---|---|
| Cover (model 2): title, student name as registered, supervisor and co-supervisor, degree statement, faculty, university, Salt – Jordan, month and year | Student name **Rawan Al-Lahham** inserted. Logo, supervisor, co-supervisor, degree title and month/year are placeholders | **Requires student and supervisor input** |
| Committee page | Model text; 5 committee rows and the defense date are placeholders | Requires university input (after the defense) |
| Declaration of authorship | Guide's English template; student name inserted; supervisor names are placeholders | Requires input and a signature |
| Dedication (optional, simple) and acknowledgement (committees and helpers only) | Placeholders; **not written or invented** | Requires student input |
| Table of contents in a table with dot leaders | As model 4 | Compliant |
| Lists of tables, figures, abbreviations and appendices | Present, with pages filled from the PDF | Compliant |
| Abstract page (model 6): logo, "Abstract", title, researcher, supervisor, co-supervisor, centred | As the model; logo and supervisor names are placeholders | Requires input |
| Order: chapters, conclusions and recommendations, references, appendices, Arabic abstract last | Chapters 1–6 (Chapter 6 = conclusions and recommendations), references, appendices A–E, Arabic abstract | Compliant |

## 4. Documentation (guide, section 4)

| Requirement | Observed | Status |
|---|---|---|
| APA-based list; new page headed "References" centred; only cited works; alphabetical by surname; full author lists, no "et al."; "and" before the last author; year in parentheses; venue in bold; hanging indent | Generated by `references.py`; 52 references, all cited | Compliant |
| In-text: (Berry, 1988); Parker and Van (2019); Kogan et al. (2017) | Used throughout | Compliant |
| Several references in one parenthesis separated by semicolons and **ordered alphabetically** | 7 groups were out of order and are now sorted | Compliant (fixed) |
| Same author and year distinguished by letters | "2026a/2026b" (APA form; the guide's example writes "2017, a, b") | **Requires confirmation** of the exact form |
| Short quotations (under 40 words) with **page number** | The 4 literature quotations had no page number available and were paraphrased | Compliant (fixed) |
| Conference entries include the place | Places not recorded for most entries; none invented | **Requires student decision** |

## 5. The font requirement: PDF status and remedy

| Item | Evidence | Status |
|---|---|---|
| DOCX English font | All 16 styles, 383+ runs, bullet levels and theme fonts declare Times New Roman (`word/styles.xml`, `document.xml`, `numbering.xml`, `theme1.xml`) | Compliant |
| DOCX Arabic font | Arabic-abstract runs declare `w:cs="Simplified Arabic"` at 14 pt (heading 16 pt) | Compliant |
| PDF embedded fonts | `pdffonts`: LiberationSerif (Regular, Bold, Italic) and DejaVuSans (Regular, Bold). `tools/verify_pdf_fonts.py` exits with **NOT COMPLIANT** (`validation_logs/pdf_font_verification.json`) | **Non-compliant** |
| Characters outside Times New Roman | Four characters (⟨ ⟩ ∈ ⁻) replaced; symbol fallback fonts eliminated (OpenSymbol, LiberationMono, DejaVuSerif no longer embedded) | Fixed |

**Why the PDF is non-compliant.** Neither Times New Roman nor Simplified Arabic is installed in this build environment. Installing the Microsoft core fonts requires accepting Microsoft's licence; that step was refused by this session's permission policy earlier and was not attempted again. Liberation Serif is metric-compatible with Times New Roman, so line breaks and pagination will not change when the real font is used. It is still a different typeface, so the requirement is not met by this PDF.

**Remedy (reproducible).** See `BUILD_INSTRUCTIONS.md` §3.
1. Open `REM_Thesis_Final_2026.docx` in Microsoft Word on a computer with Times New Roman and Simplified Arabic.
2. Choose *File → Save As → PDF*, with *ISO 19005-1 (PDF/A)* or with "embed fonts" enabled.
3. Run `python3 tools/verify_pdf_fonts.py <exported.pdf>` and confirm the output is COMPLIANT.

Alternatively, run the same build on a machine where both fonts are installed; the build script uses them automatically.

## 6. Layout checks executed

| Check | Result |
|---|---|
| Table 5.9: Holm p column | Fixed: all 16 rows render "0.001", "0.002", "0.003" and the other p-values unbroken (page image inspected) |
| All tables: unbreakable numbers and identifiers | 579 checked in the PDF; **0 broken** (`validation_logs/table_wrapping_check.json`). The same check finds 28 broken values in the previous edition |
| Tables whose words cannot fit at 10.5 pt | Table 2.1 set at 9 pt; Table 5.10 at 10 pt; none left unfittable |
| Pseudocode (§3.7.4) | Times New Roman, left-aligned, indentation preserved (page image inspected) |
| Headings or captions stranded at a page end | None found (automated scan of all 133 pages) |
| TOC, lists of tables, figures and appendices | All entries located in the PDF (build log: "unlocated entries: []") |
| Cross-references (Section, Table, Figure, Appendix) | 0 unresolved (`validation_logs/consistency_scan.json`) |
| Equations | No equation numbering in the chapters. Appendix A lists REM v1.0's sourced equations as a table (R1–R4), not numbered displays |
| Arabic abstract | Right-to-left; 14 pt; 1.5 spacing; page image inspected |

## 7. Summary

| Status | Items |
|---|---|
| **Non-compliant** | PDF fonts (substitutes embedded). Remedy in §5 |
| **Requires student or supervisor input** | Logo; supervisor and co-supervisor names and ranks; degree title; month and year; dedication; acknowledgement; signatures; committee and defense date (after the defense) |
| **Requires confirmation** | Whether the abstract's title lines count toward 400 words; chapter-based table and figure numbering; Heading 3 size; the "2026a/2026b" form; conference places |
| **Compliant** | All other items above |
