# Formatting checklist: university guide (Al-Balqa Applied University, Faculty of Graduate Studies)

**Files checked:**
- `thesis/REM_Final_Thesis_2026.docx` and `.pdf`, built by `thesis/tools/build_thesis.py`.

**How they were checked:**
- DOCX properties were read from the document XML.
- Page positions come from the PDF outline (`thesis/build/page_map.json`).
- Page images were inspected.

**Status legend:**

| Mark | Meaning |
|---|---|
| ✓ | Met |
| ~ | Met with a stated interpretation |
| ✗ | Not met |

| Requirement (guide) | Implementation | Status |
|---|---|---|
| Maximum 170 pages excluding appendices (all pages counted, including preliminary pages and references) | **103 pages excluding appendices** (14 preliminary pages, the six chapters, the references and the Arabic abstract); **116 pages including appendices** (13 appendix pages) | ✓ |
| A4 paper | pgSz 11906 × 16838 twips | ✓ |
| Margins 3.5 cm binding side, 2.5 cm elsewhere | left 1,984 twips (3.5 cm), right/top/bottom 1,417 twips (2.5 cm) | ✓ (binding on the left, single-sided printing assumed) |
| Times New Roman, body 12 pt | Styles set to Times New Roman 12 pt | ~ The PDF substitutes the metric-compatible Liberation Serif (TNR not installed); the DOCX specifies TNR, so it prints in TNR on a machine that has it |
| Main headings 14 pt, bold | Heading 1 and 2: 14 pt bold; Heading 3: 12 pt bold | ✓ |
| Double line spacing | Body, lists and references at double spacing (line = 480) | ~ Tables, the TOC and lists of tables/figures are single-spaced (as in the guide's own sample tables); headings 1.5 |
| Each chapter starts on a new page | Each chapter is a new section with a next-page break | ✓ |
| Title and chapter titles bold | Yes | ✓ |
| Table captions above, bold | "Table: …" captions above tables, bold style | ✓ |
| Figure captions below, bold | Image captions below, bold | ✓ |
| Sequential numbering of tables and figures | By chapter (Table 5.3, Figure 3.2); appendices A.1, B.1, C.1–C.12, E.1 | ✓ |
| Lists of tables, figures, abbreviations, appendices | Present, with page numbers filled from the rendered PDF | ✓ |
| Preliminary pages in lower-case Roman numerals; cover counted but not numbered | Section 1: lowerRoman from i; cover is the unnumbered first page; numbering visible from ii | ✓ |
| Main text in Arabic numerals from Chapter One | Decimal from 1 at Chapter One | ✓ |
| Chapter opening pages counted but not numbered | titlePg with an empty first-page header in every main section | ✓ |
| Page numbers at the top centre | Centred PAGE field in the header | ✓ |
| Cover (models 1–2) | English cover following model 2 | ~ The university logo is a placeholder (not available to the author of this build); names, degree and date are placeholders |
| Committee page | Model text with placeholders; **no names, ranks, signatures or dates invented** | ~ To be completed after the defence |
| Declaration | Guide's English template text with placeholders | ~ Name and signature to be added |
| Dedication (optional), Acknowledgement | Placeholder pages; content to be written by the author | ~ |
| TOC (models 3–4) | Bordered table with dot leaders and page column | ✓ |
| English abstract ≤ 400 words, no references, tables or figures | 377 words | ✓ |
| Arabic abstract at the end, ≤ 400 words | 391 words, right-to-left, last section | ✓ |
| References: APA-based guide style, full author lists, "and" before the last author, venue in bold, alphabetical, hanging indent | 50 entries generated from `thesis/tools/references.py`; all cited; no "et al." | ✓ |
| In-text forms (Berry, 1988); Parker and Van (2019); Kogan *et al.* (2017) | Used throughout; *et al.* italic | ✓ |
| Arabic and English references separated | No Arabic references are cited | ✓ (n/a) |
| Order: preliminary pages, chapters, references, appendices, Arabic abstract | As built | ✓ |

**Page counts (from the page map).**
- PDF: 116 pages.
- Preliminary: 14 (i–xiv).
- Chapter One begins on PDF page 15.
- Appendices: 13 pages.
- **Total excluding appendices: 103.**
