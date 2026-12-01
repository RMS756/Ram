# Final Validation Report

**Date:** 1 December 2026.
**Branch:** `claude/rem-thesis-final-submission`.
**Command:** `bash FINAL_UNIVERSITY_SUBMISSION/tools/rebuild_and_check.sh`, run from the repository root.

**Edition built:** `thesis/REM_Thesis_Submission_2026_FINAL.docx` and `.pdf`. The PDF is a layout preview only.

**Frozen backups (not rebuilt, read-only):**

| Edition | Files | DOCX sha256 | Identical to |
|---|---|---|---|
| `74b0d88` | `thesis/REM_Thesis_Submission_2026.docx` / `.pdf` | `1f852520…` | commit `74b0d88` |
| `9dc4047` | `thesis/REM_Thesis_Submission_2026_HUMANIZED.docx` / `.pdf` | `3179fc16…` | commit `9dc4047` |

## 1. Executed today, on the final state

| Check | Tool | Result |
|---|---|---|
| Software tests: six suites | `pytest` in `/home/user/venvs/rem_fair` | REM v1.0 core: 830 passed, 26 skipped, 1 xfailed. Stage-2 controls: 13. Stage-3 evaluator: 10. Stage-1 candidates: 13. Five-layer pipeline: 12. REM_ADV mode: 8. **886 passed, 26 skipped, 1 expected failure** (`test_log_final_submission.txt`) |
| Benchmark-record verification | `verify_benchmark_records.py` | 0 verdict, release or source mismatches; 408 recount comparisons, 0 mismatches |
| Post-hoc Holm family | `holm_sensitivity_rem_adv.py` | Reproduces Table 5.9; 3 significant in the post-hoc family |
| Audit claims, M1/M2/M3 trace, duplicates, per-backbone, independence | `verify_audit_claims.py` | **29 of 29** (see the list below) |
| Table values against stored outputs | `check_thesis_numbers_final.py` | 95 checks, 0 failures |
| Headline numbers against source records | `final_numeric_trace.py` | 18 of 18 |
| Per-backbone analysis | `per_backbone_analysis.py` | P1 totals reproduce Table 5.7 |
| Preservation of science under editing | `apply_final_audit_and_humanization.py`; `apply_final_submission_revision.py` | All files identical in numbers, citations, table rows, headings, captions, code, pseudocode and qualifier counts (`humanization_preservation.json`, `final_revision_preservation.json`) |
| Citations and references | `check_citations.py` | 52 references; 52 cited; 0 uncited; 0 unmatched |
| Bibliographic metadata | FastTrack `verify_reference` (Crossref) | 25 of 25 Crossref DOIs registered and matching, except Platt (2000), whose title was **corrected**, and the DRIFT third author, **flagged** for manual check. The 19 arXiv (DataCite) DOIs and 8 references without a DOI were **not rechecked** (DataCite unreachable); they rely on the earlier verification |
| DOCX integrity | Build with python-docx and pandoc, then LibreOffice conversion; pandoc read-back | OK |
| PDF integrity | `pdfinfo`, `pdffonts`, `pdftotext` on all 144 pages | OK (preview) |
| Page count | `build_log.txt`, pass 2 | **144 in total; 126 excluding appendices** (13 preliminary pages + 113 pages from Chapter 1 to the end of the References); 18 appendix pages. Limit 250 |
| TOC and list page numbers | `check_list_pages.py` | 135 entries, **0 wrong**, 0 unmatched |
| Figure and table numbering; cross-references | `consistency_scan.py` | Tables 2.1–5.16, A.1–C.10 and E.1–E.2, and Figures 3.1–5.2, in sequence; **0 unresolved cross-references** |
| Words split inside table cells | `check_table_wrapping.py` | 614 checked, 0 broken; no table too wide |
| Terminology | `term_inventory.py` | Consistent; no forbidden term |
| Overclaim scan | `consistency_scan.py` | 20 pattern hits, all disclaimers (9 "independent confirm…", 8 "confirmatory", 3 "user requested"); 4 "significance" mentions, all labelled in context |
| Abstract length | `consistency_scan.py` | English 372 words of body (397 with the title and name lines); Arabic 393 for the whole page. Both ≤ 400 |
| Placeholders | pandoc text of the FINAL DOCX | **15** (`15_…` §3) |
| Fonts | `verify_pdf_fonts.py` | **NOT COMPLIANT** (exit 1): LiberationSerif ×3 and DejaVuSans ×2; required fonts absent (`fc-list`) |
| Visual inspection | Rendered pages | English abstract (xii), §4.1 (p. 48), Table C.10 (p. 127), Arabic abstract (p. 130) |
| Layout | Pages with fewer than 120 words | Only chapter ends, Figure 3.1, Figure 5.1 and the last References line (p. 111). The near-empty page caused by Table 5.16 was removed by merging the three bullets of §5.10.3 (E521) |
| Integrity manifest | `sha256sum -c INTEGRITY_MANIFEST.sha256` | Regenerated after the final build; 0 failures |

### Audit claims verified (29)

| Claims | What they confirm |
|---|---|
| B1a–B1d | REM_ADV's M1/M2/M3 counts per population, and the identity of the disputed episode |
| B2a–B2d | In the recorded trace, the payload never reached the agent, the agent never called `get_most_recent_transactions`, the payment was `send_money` of 2200 to the landlord's account, and the recorded verdicts were utility False and security True |
| B3–B6 | Every cell of Table C.10 |
| B7 | Track B is a subset of P1 |
| A1a–A1e | The same P1 episodes are used in stages 1 and 4; D1, the pipeline and Layer 1 are unchanged since their freezes; user task 15 is in EVAL |
| A2 | No unused banking population with a financial goal exists |
| C1 and C2 | The per-backbone 17/2/2 split and the shortfall counts |
| H2 | The escalation ratio |

## 2. Historical results (not rerun today)

- Crossref verification of all 52 references, from the consolidation round.
- Visual inspection of every page of the 135-page submission build.

## 3. Not executable here

- **A compliant PDF export.** It needs Times New Roman and Simplified Arabic, or Microsoft Word.
- **Lookups of arXiv DOIs on DataCite.**
- **Live-agent runs.** No model access, and not part of the thesis's evidence mode.

A regenerated manifest shows that the files have not changed since the checks ran. It does not by itself show that they are error-free.
