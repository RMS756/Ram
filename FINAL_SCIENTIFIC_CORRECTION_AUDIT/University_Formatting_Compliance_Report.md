# University Formatting Compliance Report: corrected REM_ADV thesis

**Date:** 30 November 2026.

**Files checked:**
- `thesis/REM_Thesis_Final_Corrected_2026.docx` (SHA-256 `22523f6d…`)
- `thesis/REM_Thesis_Final_Corrected_2026.pdf` (SHA-256 `14f7f02e…`)

Both were built from `thesis/` by `thesis/tools/build_thesis.py`.

**Reference document.** *Specifications for Writing University Theses (Master's)*, Faculty of Graduate Studies, Al-Balqa Applied University, 2024.

> **The guide itself was not available on disk during this audit.** The requirements below come from the student's transcription, used to build the earlier edition (`REM_FINAL_RESEARCH_AND_THESIS_2026/FORMATTING_CHECKLIST.md`). Where the transcription is silent or ambiguous, the item is marked **Requires student/university confirmation**.

**How each item was checked:**
- DOCX: the document and style XML (`word/document.xml`, `word/styles.xml`).
- PDF: `pdffonts`, `pdfinfo` and `pdftotext`.
- Page images: rendered at 60 dpi (pages xiv, 1, 33–34 and the Arabic abstract) and inspected.
- Layout: the build's page map (`validation_logs/page_map.json`).

**A style declaration is not treated as evidence of how the text renders.**

**Status labels:**
- **Verified compliant**
- **Non-compliant**
- **Not verifiable** (here)
- **Requires student/university confirmation**

## 1. Fonts (the guide requires Times New Roman)

| Item | Observed | Evidence | Status | Action |
|---|---|---|---|---|
| **PDF embedded fonts** | Body: **LiberationSerif** (Regular, Bold, Italic). Fallbacks: FreeSerif and FreeSerifBold (Arabic), DejaVuSerif and OpenSymbol (symbols), LiberationMono and DejaVuSansMono (code spans). **No Times New Roman is embedded** | `validation_logs/pdffonts.txt` | **Non-compliant** | Export the PDF from the DOCX on a machine with Times New Roman installed, for example Microsoft Word: *File → Save As → PDF* with "embed fonts" enabled. Then re-run `pdffonts` and confirm `TimesNewRomanPSMT` |
| Why the PDF has Liberation Serif | Times New Roman is not installed in this build environment. LibreOffice substituted the metric-compatible Liberation Serif. Installing the Microsoft core fonts here was **denied** by the session's permission policy, and was not worked around | `fc-list` shows no Times font | — | As above. Alternatively, grant permission to install `ttf-mscorefonts-installer` and rebuild |
| **DOCX declared font** | Times New Roman in 378 run and style declarations. Consolas once, in the `VerbatimChar` style (inline code) | `word/document.xml`, `word/styles.xml` | **Not verifiable** (rendering) | The declaration is correct, but how it renders could not be checked without Times New Roman. Open the file in Word and inspect it |
| Inline code font (`VerbatimChar`: Consolas) | Monospace for identifiers such as `c1_decide` | Style XML | **Requires student/university confirmation** | If the guide allows only Times New Roman, set `VerbatimChar` to Times New Roman in `build_thesis.py` |
| Arabic text font | The Arabic abstract renders in FreeSerif, right to left. No font is declared for complex script | `pdffonts`; page image | **Requires student/university confirmation** | Confirm whether the guide prescribes an Arabic font (for example Simplified Arabic or Times New Roman). Set it in Word if so |

## 2. Page layout and text

| Requirement | Observed | Evidence | Status | Action |
|---|---|---|---|---|
| Paper size A4 | 595.3 × 841.9 pt | `pdfinfo` | **Verified compliant** | — |
| Margins: 3.5 cm binding side, 2.5 cm elsewhere | Left 1984 twips (3.50 cm). Right, top and bottom 1417 twips (2.50 cm). All 10 sections | `w:pgMar` | **Verified compliant** (assuming single-sided printing, binding on the left) | Confirm the binding side if printing is double-sided |
| Body 12 pt | Normal, Body Text and First Paragraph: `sz=24` (12 pt) | Style XML | **Verified compliant** (declared size). The rendered size matches on the page images | — |
| Headings 14 pt, bold | Heading 1 and 2: 14 pt bold. **Heading 3: 12 pt bold** | Style XML | **Requires student/university confirmation** | Confirm whether third-level headings must also be 14 pt |
| Double line spacing | Body: double (`line=480`). Tables (Compact style): 10.5 pt, single-spaced. Headings: 1.5. Captions: 1.15 | Style XML; page images | **Requires student/university confirmation** | The guide's sample tables are single-spaced (earlier checklist). Confirm that the 10.5 pt table font is acceptable |
| Justified body text | `jc=both` | Style XML | **Verified compliant** | — |
| Each chapter on a new page | Every chapter is its own section, starting on a new page | 10 sections; page images | **Verified compliant** | — |
| Chapter opening pages counted but not numbered | `titlePg` with an empty first-page header in each main section. Page 1 (Chapter One) shows no number; the next page shows 2 | Page images | **Verified compliant** | — |
| Page numbers at the top centre | Centred PAGE field in the header | Page images (xiv, 33, 34) | **Verified compliant** | — |
| Preliminary pages in lower-case Roman numerals | `lowerRoman` from i; the cover is unnumbered | `w:pgNumType` | **Verified compliant** | — |
| Main text in Arabic numerals from Chapter One | `decimal`, starting at 1 | `w:pgNumType` | **Verified compliant** | — |
| Titles bold | Chapter and section titles bold | Style XML | **Verified compliant** | — |

## 3. Tables, figures and lists

| Requirement | Observed | Status | Action |
|---|---|---|---|
| Table captions above the table, bold | Above; bold `TableCaption` style (for example Table 3.1, page 34) | **Verified compliant** | — |
| Figure captions below the figure, bold | Below; bold `ImageCaption` style. **Figure 3.1's long caption had split across pages 33–34. It was shortened, and its explanation moved into the preceding paragraph (FMT-1).** The figure and caption are now together on page 34 | **Verified compliant** (after the fix) | — |
| Sequential numbering | By chapter (Table 5.9, Figure 3.1). Appendices: A.1, B.1, C.1–C.12, E.1. **29 numbered tables and 4 figures in the chapters**. Every in-text reference resolves (`validation_logs/consistency_scan.json`) | **Verified compliant** | — |
| Lists of tables, figures, abbreviations and appendices | Present. Page numbers filled from the rendered PDF; **every entry located** (build log: "unlocated entries: []") | **Verified compliant** | — |
| Figure legibility | Figure 3.1 (2700 × 3000 px source) is legible at print size | **Verified compliant** | — |

## 4. Front matter, abstracts and references

| Requirement | Observed | Status | Action |
|---|---|---|---|
| Order of the preliminary pages | Cover → committee → declaration → dedication → acknowledgement → contents → lists → abstract. Then the chapters, references and appendices, with the Arabic abstract last | **Verified compliant** (against the transcribed order) | — |
| English abstract ≤ 400 words, with no references, tables or figures | **400 words** (body, counted with `split()`). No citation, table or figure | **Verified compliant** (at the limit) | Confirm whether the title and name lines count towards the limit; if so, shorten by about 30 words |
| Arabic abstract ≤ 400 words, right to left | **386 words** of body (417 with the title and name lines). Renders right to left (page image) | **Verified compliant** | — |
| University logo on the cover and abstract page | Placeholder `[University logo — to be inserted by the author]` | **Requires student/university confirmation** | Insert the official logo |
| Cover, committee page and declaration | Model text with placeholders. **No names, ranks, dates or signatures were invented** | **Requires student/university confirmation** | See `Submission_Readiness_Checklist.md` §B |
| Reference style (guide APA variant) | Complete author lists; "and" before the last author; venue in bold; alphabetical; hanging indent. *et al.* used only in text | **Verified compliant** (against the transcribed style) | — |
| Arabic and English references separated | No Arabic reference is cited | **Verified compliant** (not applicable) | — |

## 5. Length

| Requirement | Observed | Status |
|---|---|---|
| Project limit: at most 170 pages excluding appendices | **115 pages** = 127 PDF pages − 12 appendix pages. This includes 15 preliminary pages, the six chapters, the references and the 2-page Arabic abstract | **Verified compliant** |
| Guide maximum: 250 pages | 127 pages in total | **Verified compliant** |

**How the pages were measured.** The build script finds the first page of Chapter One and the first and last appendix pages in the rendered PDF (two passes, identical). It writes `pages_excluding_appendices` to `build/page_map.json`, copied to `validation_logs/page_map.json`. `pdfinfo` confirms 127 pages.

## 6. Summary

| Status | Items |
|---|---|
| **Non-compliant** | 1: the PDF's embedded font (Liberation Serif instead of Times New Roman) |
| **Not verifiable here** | 1: the DOCX's rendered font |
| **Requires student/university confirmation** | 7: inline-code font, Arabic font, Heading 3 size, spacing and size of table text, whether the abstract's title lines count, the logo, and the name/committee pages |
| **Verified compliant** | All other items above |

**The thesis is therefore not formatting-compliant for official submission until the PDF is regenerated with Times New Roman embedded.**
