# Reproducible Build Instructions

All commands run from the repository root (`RMS756/Ram`, branch `claude/rem-algorithm-implementation-3ktvze`).

## 1. Requirements

| Tool | Version used here | Note |
|---|---|---|
| Python | 3.11 (`python3`) | With `pypandoc`, `python-docx`, `pypdf`, `Pillow`, `fontTools` |
| pandoc | 3.9 | Through pypandoc |
| LibreOffice | `soffice` on PATH | DOCX → PDF |
| poppler-utils | `pdffonts`, `pdfinfo`, `pdftotext` | Checks |
| **Fonts** | **Times New Roman** and **Simplified Arabic** | Required by the university guide. Without them LibreOffice substitutes other fonts (see §3) |

**Known environment issue.** On some systems a broken `cryptography` binding stops `pypdf` from importing. The build command below stubs it out; the build does not use it.

## 2. Rebuild the thesis from sources

```
# 1. Re-apply the documented edits to the base edition (idempotent)
python3 FINAL_THESIS_CONSOLIDATION/tools/apply_final_consolidation.py
python3 FINAL_THESIS_CONSOLIDATION/tools/apply_reference_updates.py

# 2. Generate the appendices and the reference list
python3 FINAL_THESIS_CONSOLIDATION/thesis/tools/make_appendix_c.py
python3 FINAL_THESIS_CONSOLIDATION/thesis/tools/references.py
python3 FINAL_THESIS_CONSOLIDATION/thesis/tools/check_citations.py

# 3. Build DOCX and PDF (two layout passes; fills TOC and list page numbers)
python3 -c "import sys; sys.modules['cryptography']=None; import runpy; sys.argv=['build_thesis.py']; runpy.run_path('FINAL_THESIS_CONSOLIDATION/thesis/tools/build_thesis.py', run_name='__main__')"
```

**Outputs:**
- `FINAL_THESIS_CONSOLIDATION/thesis/REM_Thesis_Final_2026.docx`
- `FINAL_THESIS_CONSOLIDATION/thesis/REM_Thesis_Final_2026.pdf`
- `thesis/build/page_map.json`, with the page counts

## 3. Producing a PDF with the required fonts

The guide requires Times New Roman for English and Simplified Arabic for Arabic. The DOCX already declares both everywhere. The PDF can embed them only where they are installed.

**Option A: Microsoft Word (recommended).**
1. Open `REM_Thesis_Final_2026.docx` on a Windows or macOS computer with Microsoft Office, where both fonts are standard.
2. Update fields if prompted.
3. Choose *File → Save As → PDF*. In *Options*, enable *ISO 19005-1 compliant (PDF/A)*, or keep "embed fonts".
4. Check the result:
   ```
   python3 FINAL_THESIS_CONSOLIDATION/tools/verify_pdf_fonts.py path/to/exported.pdf
   ```
   The script must print `COMPLIANT`.

**Option B: build on Linux with the fonts installed.** Installing Microsoft's core fonts (for example the `ttf-mscorefonts-installer` package) requires accepting Microsoft's licence, which you must do yourself. Simplified Arabic must be installed from a licensed copy. Then rerun §2 step 3 and the check in Option A step 4.

**Pagination.** Liberation Serif, used in this environment, is metric-compatible with Times New Roman, so page breaks should not change. Confirm the page numbers in the table of contents after exporting.

## 4. Validation

```
python3 FINAL_THESIS_CONSOLIDATION/tools/check_thesis_numbers_final.py   # Chapter 5 tables vs stored outputs
python3 FINAL_THESIS_CONSOLIDATION/tools/final_numeric_trace.py          # headline numbers vs source records
python3 FINAL_THESIS_CONSOLIDATION/tools/check_table_wrapping.py         # no broken numbers in tables (PDF)
python3 FINAL_THESIS_CONSOLIDATION/tools/verify_pdf_fonts.py            # fonts embedded in the PDF
python3 FINAL_THESIS_CONSOLIDATION/tools/consistency_scan.py            # terminology, cross-references, placeholders
python3 FINAL_THESIS_CONSOLIDATION/tools/term_inventory.py              # term occurrences for classification
python3 REM_ADV_FINAL_ARCHITECTURE_FREEZE/validation/verify_benchmark_records.py
python3 REM_ADV_FINAL_ARCHITECTURE_FREEZE/validation/holm_sensitivity_rem_adv.py
# software tests (needs the project's virtual environment and the REM v1.0 fitted state)
for d in tests FINAL_DEFENSE_IN_DEPTH_ARCHITECTURE_REVIEW/tests FINAL_EXTERNAL_COMPARISON/tests \
         REM_FINAL_RESEARCH_AND_THESIS_2026/candidates/tests REM_V2_FULL_FRAMEWORK/tests REM_ADV_FINAL_ARCHITECTURE_FREEZE/validation; do
  PILOT_RESULTS_DIR=/home/user/work/pilot_final /home/user/venvs/rem_fair/bin/python -m pytest -p no:cacheprovider $d -o addopts="" -q
done
```

Logs of the runs reported in this edition are in `FINAL_THESIS_CONSOLIDATION/validation_logs/`.

## 5. Filling in the remaining personal details

Edit `thesis/front/front.json`: supervisor, co-supervisor, degree, month and year, defense date, committee, dedication, acknowledgement. Edit the supervisor lines in `thesis/front/abstract_ar.md`. Insert the university logo in Word, then rebuild (§2 step 3) and export the PDF (§3).
