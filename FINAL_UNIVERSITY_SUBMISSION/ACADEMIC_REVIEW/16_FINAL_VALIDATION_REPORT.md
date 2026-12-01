# Final Validation Report

**Date:** 1 December 2026.
**Command:** `bash FINAL_UNIVERSITY_SUBMISSION/tools/rebuild_and_check.sh`, run from the repository root.
**Edition built:** `thesis/REM_Thesis_Submission_2026_HUMANIZED.docx` and `.pdf`. The PDF is a layout preview only.
**Backup:** `thesis/REM_Thesis_Submission_2026.docx` and `.pdf` are kept unchanged and read-only:
- DOCX sha256 `1f852520…9c7c`, identical to the file at commit `74b0d88`;
- PDF sha256 `5b1918f2…3024`.

Every check below was **rerun during this task** unless marked otherwise.

## 1. Results

| Check | Tool | Result | Rerun now? |
|---|---|---|---|
| DOCX integrity | Built by python-docx and pandoc, then converted by LibreOffice without error; pandoc reads it back (32,082 words) | OK | Yes |
| PDF integrity | `pdfinfo`, `pdffonts` and `pdftotext` read all 140 pages | OK (preview) | Yes |
| Page count | `build_log.txt`, pass 2 | **140 in total; 123 excluding appendices**; 13 preliminary; 17 appendix pages. Limit 250; target < 190 met | Yes |
| TOC and list page numbers | `check_list_pages.py` | 134 entries; **0 wrong**; 0 rows unmatched | Yes |
| Table and figure numbering, captions | `check_list_pages.py`, `consistency_scan.py` | Tables 2.1–5.16, A.1–E.2 and Figures 3.1–5.2 in sequence; 0 unresolved cross-references | Yes |
| Numbers broken in table cells | `check_table_wrapping.py` | 606 checked, **0 broken**; no table too wide (`build_log.txt`) | Yes |
| Table values against stored outputs | `check_thesis_numbers_final.py` | 95 checks, **0 failures** | Yes |
| Headline numbers against source records | `final_numeric_trace.py` | **18 of 18** (three wording anchors updated to the revised text; values unchanged) | Yes |
| Claims introduced by the audit | `verify_audit_claims.py` (new) | **14 of 14** (REM_ADV M1/M2/M3 per population; the ambiguous episode; same P1 episodes in stages 1 and 4; D1, pipeline and Layer 1 code unchanged since their freezes; EVAL contains user task 15; per-backbone 17/2/2; 1,351/68) | Yes |
| Language revision preserved science | `apply_final_audit_and_humanization.py` preservation check | All six chapters identical in numbers, citations, table rows, headings, captions, code, pseudocode and 22 qualifier counts (`humanization_preservation.json`) | Yes |
| Per-backbone analysis | `per_backbone_analysis.py` | P1 totals reproduce Table 5.7 exactly | Yes |
| Benchmark-record verification | `REM_ADV_FINAL_ARCHITECTURE_FREEZE/validation/verify_benchmark_records.py` | 0 replay errors; 0 verdict, release or source mismatches between REM_ADV and D1-only; 0 recount mismatches | Yes |
| Post-hoc Holm family | `holm_sensitivity_rem_adv.py` | Reproduces Table 5.9; 3 significant (post-hoc family) | Yes |
| Software tests | `pytest` in `/home/user/venvs/rem_fair` | REM v1.0 core: 830 passed, 26 skipped, 1 xfailed; stage-2 controls 13; stage-3 evaluator 10; stage-1 candidates 13; five-layer pipeline 12; REM_ADV mode 8. **Total 886 passed, 26 skipped, 1 expected failure** (`test_log_final_audit.txt`) | Yes |
| Citations and references | `check_citations.py` | 52 references; 52 cited; 0 uncited; 0 unmatched | Yes |
| Bibliographic accuracy | Crossref verification | 52 of 52 (`03_Reference_Verification_Report.md`) | **No** (previously recorded) |
| Terminology | `term_inventory.py`; `consistency_scan.py` | REM_ADV 126, D1 120 and REM v1.0 60 occurrences; no forbidden term | Yes |
| Overclaim scan | `consistency_scan.py` | 19 pattern hits and 4 "significance" mentions, the same counts as at `74b0d88`. Each was read: the 19 hits are disclaimers (e.g. "not independent confirmatory validation"), and the 4 mentions are labelled in context (stage-3 rule R1; primary-family paragraph; "not statistically significant" ×2) | Yes |
| Placeholder count | `pandoc` text of the revised DOCX | **14** (7 kinds); see `15_…` §3 | Yes |
| Required fonts | `verify_pdf_fonts.py` | **NOT COMPLIANT** (exit 1): LiberationSerif ×3 and DejaVuSans ×2 embedded; Times New Roman and Simplified Arabic not installed | Yes |
| Frozen protocols | `sha256sum -c` on the stage manifests | Stage 2: 19/19 OK. Stage 3: 22/22 file entries OK. Stage 4: 31/31 file entries OK (the "improperly formatted" lines are upstream commit pins). Stage 1: 16 OK, 3 changed by the disclosed amendment AM-1 (`77310ff`), recorded before stage 2 | Yes |
| Integrity manifest | `sha256sum -c INTEGRITY_MANIFEST.sha256` | Regenerated after the final build; 0 failures | Yes |
| Visual inspection | Rendered pages | Changed pages checked (pp. 52, 71 and others). The two near-empty pages created by tables kept whole were removed (see §2) | Yes |

## 2. Layout

Pages with fewer than 120 words, excluding the front matter:

| Page | Why |
|---|---|
| 15 | Section break before §2.5 |
| 36 | Full-page Figure 3.1 |
| 63 | End of Chapter 4 |
| 84 | End of §5.7 before a table |
| 92 | End of Chapter 5 |
| 108 | Last page of the References |
| Appendices title page | — |

An intermediate build had two near-empty pages (labels 74 and 91) before Tables 5.9 and 5.16. They were removed by placing one paragraph after the table it interprets (H59, H60) and by joining one list (H61). The final build has neither.

## 3. Checks that could not be performed here

- **Font compliance on a correctly exported PDF.** It needs the fonts or Microsoft Word.
- **A live-agent rerun.** No model access; this is not required by the thesis's evidence mode.
