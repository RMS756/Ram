# User-Side Build and PDF Export Instructions

The PDF in this package was produced with LibreOffice in an environment that has neither **Times New Roman** nor **Simplified Arabic**. It therefore embeds substitutes (Liberation Serif, DejaVu Sans) and **fails the guide's font requirement**. No fonts were installed here: installing Microsoft's fonts requires accepting their licence, which is the user's decision.

The DOCX already declares Times New Roman everywhere and Simplified Arabic for the Arabic abstract.

## A. Fill the remaining details (before export)

**Option 1: in the sources (reproducible, recommended).**
1. Put the values in `tools/apply_submission_edits.py` (the `front.json` section) so that each change is logged. For a quick edit, use `thesis/front/front.json`, but read the note below.
2. From the repository root, run:
   ```
   FINAL_UNIVERSITY_SUBMISSION/tools/rebuild_and_check.sh
   ```
   - It re-applies the logged edits to a fresh copy of the consolidation sources, rebuilds the DOCX and the preview PDF, and runs every check.
   - **Note:** values typed directly into `front.json` are overwritten by this script. If you edit `front.json` by hand, run only the build:
     ```
     python3 -c "import sys; sys.modules['cryptography']=None; import runpy; sys.argv=['build_thesis.py']; runpy.run_path('FINAL_UNIVERSITY_SUBMISSION/thesis/tools/build_thesis.py', run_name='__main__')"
     ```

**Option 2: directly in Word.** Edit the cover, committee page, acknowledgement and declaration in the DOCX. In this case the table of contents and lists are not regenerated, so check their page numbers by hand.

## B. Insert the university logo

1. Open `thesis/REM_Thesis_Submission_2026_HUMANIZED.docx` (the revised edition) in Microsoft Word.
2. On page 1 (cover) and page xii (English abstract), select the line `[University logo — to be inserted by the author]`.
3. Choose *Insert → Pictures* and select the official logo. Keep it centred, about 3–4 cm wide.
4. Ask the Faculty whether the Arabic abstract page also needs the logo.

## C. Export the PDF with the required fonts

Use a Windows or macOS computer with Microsoft Word, where both fonts are standard.
1. Open the DOCX. If Word offers to update fields, accept.
2. Check that pages 1–xiii, chapter openings and the Arabic abstract look as in the preview PDF.
3. Choose *File → Save As → PDF*. Under *Options*, keep *ISO 19005-1 compliant (PDF/A)* ticked, or make sure fonts are embedded.
4. Verify the exported file (needs Python 3 and poppler's `pdffonts`):
   ```
   python3 FINAL_UNIVERSITY_SUBMISSION/tools/verify_pdf_fonts.py path/to/exported.pdf
   ```
   It must print **COMPLIANT** and exit with code 0. Any other font listed is a failure.
5. Confirm that the table of contents page numbers match the pages, which they should because Liberation Serif is metric-compatible with Times New Roman. Also confirm that no table number is split across lines:
   ```
   python3 FINAL_UNIVERSITY_SUBMISSION/tools/check_table_wrapping.py
   ```
   This script checks the PDF at `thesis/REM_Thesis_Submission_2026_HUMANIZED.pdf` (or set `REM_THESIS_NAME`), so copy the exported PDF there first.

## D. Linux alternative

Install Times New Roman (for example the `ttf-mscorefonts-installer` package, which asks you to accept Microsoft's EULA) and a licensed copy of Simplified Arabic. Then rerun the build command in A and the check in C.4.
