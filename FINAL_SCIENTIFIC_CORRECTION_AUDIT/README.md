# Final Scientific Correction and Submission Readiness Audit: REM_ADV

**Date:** 30 November 2026.

**Base:** `REM_ADV_FINAL_ARCHITECTURE_FREEZE/` at commit `253c645`.

**Nature:** a controlled correction. There is no redesign, no new experiment and no change to data or results.

**Readiness.**
- **Ready for supervisor review.**
- **Not ready for official submission**, for three reasons:
  - the PDF font is not Times New Roman;
  - placeholders remain;
  - manual reference checks and supervisor decisions are outstanding.

See `Submission_Readiness_Checklist.md`.

| Deliverable | File |
|---|---|
| A. Corrected thesis | `thesis/REM_Thesis_Final_Corrected_2026.docx`, `.pdf`. Sources: `thesis/src`, `thesis/front` |
| B. Scientific corrections | `Scientific_Correction_Report.md` |
| C. Reference verification | `Reference_Verification_Report.md` |
| D. Formatting compliance | `University_Formatting_Compliance_Report.md` |
| E. Consistency | `Final_Thesis_Consistency_Report.md` |
| F. Readiness checklist | `Submission_Readiness_Checklist.md` |
| G. Change log | `Final_Change_Log.md` |

**Key figures.**

| Measure | Result |
|---|---|
| Pages excluding appendices (limit 170) | 115 |
| PDF pages in total | 127 |
| Tests | 886 passed / 26 skipped / 1 xfailed |
| Integration requirements met | 23 of 27 |
| Table number checks | 92 checks, 0 mismatches |
| References | 52, all cited; 3 metadata corrections; 10 manual items |

## Rebuild (from the repository root)

```
python3 FINAL_SCIENTIFIC_CORRECTION_AUDIT/tools/apply_corrections.py     # re-creates the corrected chapters
python3 FINAL_SCIENTIFIC_CORRECTION_AUDIT/thesis/tools/make_appendix_c.py
python3 FINAL_SCIENTIFIC_CORRECTION_AUDIT/thesis/tools/references.py
python3 -c "import sys; sys.modules['cryptography']=None; import runpy; sys.argv=['build_thesis.py']; runpy.run_path('FINAL_SCIENTIFIC_CORRECTION_AUDIT/thesis/tools/build_thesis.py', run_name='__main__')"
python3 FINAL_SCIENTIFIC_CORRECTION_AUDIT/tools/check_thesis_numbers_corrected.py
python3 FINAL_SCIENTIFIC_CORRECTION_AUDIT/tools/consistency_scan.py
```

**Build requirements:**
- Python 3.11, with the `cryptography` stub shown above;
- pandoc;
- python-docx;
- LibreOffice.

**Font.** To produce a PDF with Times New Roman, open the DOCX in Microsoft Word on a machine with that font and export it to PDF.
