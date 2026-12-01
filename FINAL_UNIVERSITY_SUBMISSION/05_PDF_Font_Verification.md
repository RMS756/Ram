# PDF Font Verification

**Date:** 1 December 2026. **File checked:** `thesis/REM_Thesis_Submission_2026_HUMANIZED.pdf` (revised edition after the final integrity audit and language revision: 140 pages; 123 excluding appendices); the result below was re-obtained on this file, with the same fonts and verdict as the 139-page edition.

**Tool:** `tools/verify_pdf_fonts.py`. It reads the fonts actually embedded in the PDF with `pdffonts`, not the fonts declared in the DOCX. It accepts only Times New Roman and Simplified Arabic families.

## Result: **NOT COMPLIANT**

Output of `pdffonts` (`validation_logs/pdffonts.txt`):

```
name                                 type              encoding         emb sub uni
BAAAAA+LiberationSerif-Italic        TrueType          WinAnsi          yes yes yes
CAAAAA+LiberationSerif-Bold          TrueType          WinAnsi          yes yes yes
DAAAAA+LiberationSerif               TrueType          WinAnsi          yes yes yes
EAAAAA+DejaVuSans                    TrueType          WinAnsi          yes yes yes
FAAAAA+DejaVuSans-Bold               TrueType          WinAnsi          yes yes yes
```

Verifier output (`validation_logs/verify_pdf_fonts.out.txt`, exit code 1):

```
FAIL DejaVuSans  (substitute for Simplified Arabic (not installed))
FAIL DejaVuSans-Bold  (substitute for Simplified Arabic (not installed))
FAIL LiberationSerif  (substitute for Times New Roman (metric-compatible; Times New Roman not installed))
FAIL LiberationSerif-Bold  (substitute for Times New Roman (metric-compatible; Times New Roman not installed))
FAIL LiberationSerif-Italic  (substitute for Times New Roman (metric-compatible; Times New Roman not installed))
NOT COMPLIANT: regenerate the PDF on a machine with the fonts (BUILD_INSTRUCTIONS.md)
```

## Why it could not be fixed here

- Neither font is installed in this environment.
- Installing Microsoft's core fonts requires accepting Microsoft's licence. An attempt to install the package with automatic licence acceptance was refused by this session's permission policy, and it was not retried or worked around.
- Simplified Arabic has no free distribution.
- No user computer with the fonts was connected to this session.

## What the DOCX declares (not proof of PDF compliance)

| Run property | Fonts declared in `word/document.xml`, `styles.xml` and `numbering.xml` |
|---|---|
| Latin (`ascii`, `hAnsi`) | Times New Roman only (411 declarations) |
| Complex script (`cs`) | Times New Roman (390); Simplified Arabic (16, the Arabic abstract) |
| Theme fonts | Set to Times New Roman |

The PDF becomes compliant only after it is exported where both fonts exist and the verifier prints `COMPLIANT`. See `10_Word_Export_Instructions.md`.
