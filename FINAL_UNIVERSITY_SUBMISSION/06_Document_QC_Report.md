# Document Quality-Control Report

**Date:** 1 December 2026.
**Files:** `thesis/REM_Thesis_Submission_2026_FINAL.docx` and `.pdf` (preview) (final-submission edition, branch `claude/rem-thesis-final-submission`: 144 pages; 126 excluding appendices). Final checks: `ACADEMIC_REVIEW/16_FINAL_VALIDATION_REPORT.md`.
**Rebuild and check:** `tools/rebuild_and_check.sh`, run from the repository root.

## 1. Defects found and fixed in this round

| # | Defect | Where | Present in the consolidation? | Fix |
|---|---|---|---|---|
| Q1 | **List of Tables gave wrong pages for Tables 5.4 and 5.9** (62 and 69 instead of the caption pages). The page locator matched the first in-text mention, e.g. "…are in Table 5.9.", rather than the caption | List of Tables | **Yes** | Locator matches the caption text. A new check (`tools/check_list_pages.py`) verifies all 131 TOC and list entries. Run against the consolidation PDF, it reports exactly these two errors |
| Q2 | **Last row of Table 5.9 split across two pages** | Table 5.9 | Yes (row split) | Rows may not break across pages; tables of ≤ 18 rows are kept on one page; captions kept with tables and figures |
| Q3 | Blank page vii after omitting the dedication | Front matter | No (new) | A page break that follows a table is attached to the next heading |
| Q4 | Figures 5.1 and 5.2 used "REM 2.0 full" and "D1 only", terms that appear nowhere else in the thesis | Figures 5.1, 5.2 | Yes | Regenerated from the same data with "Full REM" and "REM_ADV (= D1-only)". `tools/make_submission_figures.py --original` reproduces the old images pixel for pixel, which shows that only the labels changed |
| Q5 | Arabic abstract title and name lines right-aligned; the English page is centred (model 6) | Arabic abstract | Yes | Centred; supervisor and co-supervisor on separate lines |
| Q6 | Abstracts over 400 words when the title and name lines are counted (English 402 body words; Arabic 420) | Both abstracts | Yes | Condensed to 373 + 25 = 398 and 371 + 25 = 396 words, without changing any number or claim |
| Q7 | Conference entries without place | References | Yes | Places from conference records added to all 15 |
| Q8 | CASEL cited in its published version, though only the preprint was read | References, §2.1 table | Yes (flagged) | Preprint cited |

## 2. Checks on the final build

| Check | Result |
|---|---|
| Page count | 144 in total; 126 excluding appendices (limit 250) |
| Blank pages | 0 |
| Pages with little text | iv (acknowledgement placeholder), xi (5-row list), 36 (full-page figure), 75 (end of §5.5 before a table kept whole) |
| TOC, List of Tables, List of Figures, List of Appendices | 131 entries, 0 wrong pages; every list row prints the page in the page map |
| Numbers broken inside table cells | 579 checked, 0 broken |
| Tables too wide for their columns | none (`build_log.txt`) |
| Rows split across pages | none: all 747 table rows carry "cantSplit" |
| Running heads / page numbers | Top centre; Roman ii–xiii; Arabic 1–126; cover and six chapter openers unnumbered |
| Cross-references | 0 unresolved |
| Right-to-left | Arabic abstract: `bidi`/`rtl` set; correct order in the rendering |
| Fonts declared in the DOCX | Times New Roman; Simplified Arabic for the Arabic abstract |
| Fonts embedded in the PDF | **Liberation Serif and DejaVu Sans: non-compliant** (`05_PDF_Font_Verification.md`) |
| Visual inspection | All 135 pages of the submission build (changed pages of the later 136-, 139-, 140- and 144-page builds re-inspected), as contact sheets, plus close-ups of the cover, both abstracts, Tables 5.8–5.9 and Figures 3.1, 5.1 and 5.2 |

## 3. Integrity lock

- `INTEGRITY_MANIFEST.sha256` lists the SHA-256 of every file in this package, the DOCX and PDF included. Check it with:
  `cd FINAL_UNIVERSITY_SUBMISSION && sha256sum -c INTEGRITY_MANIFEST.sha256`
- `validation_logs/scientific_content_diff.txt` records the comparison with the consolidation (`c0a99d0`):
  - chapters 1 and 3–6 and the appendices are unchanged;
  - chapter 2 changes in one table note (CASEL "preprint");
  - the reference list changes in the CASEL entry and the 15 conference places;
  - the abstracts are condensed with the same numbers;
  - two figures are relabelled.
- The consolidation directory has no changes since `c0a99d0`.
