# Change Log: University Submission Edition

**Date:** 1 December 2026. **Base:** `FINAL_THESIS_CONSOLIDATION/` at commit `c0a99d0`, unchanged.

**Machine-readable record:** `submission_edits_applied.json`. Every source edit is logged there with its exact old text, new text and reason. Each edit is an exact string replacement applied by `tools/apply_submission_edits.py` to a fresh copy of the consolidation sources, so the edition can be reproduced exactly.

## 1. Thesis content

| # | File | Change | Reason |
|---|---|---|---|
| 1 | `front/abstract_en.md` | Condensed from 402 to 373 words (398 with the title and name lines). No number, result or claim added or removed | Guide: ≤ 400 words (pp. 4, 15); the title lines may count |
| 2 | `front/abstract_ar.md` | Condensed from 420 to 371 words (396 with the header lines and «الملخص»); supervisor names filled; supervisor and co-supervisor on separate lines; kept equivalent to the English | As 1; placeholder closure |
| 3 | `front/front.json` | Supervisor "Prof. Omar Ahmad Alzubi", co-supervisor "Dr. Husam Fakhouri"; committee rows 1–2 named; `dedication` set to null | Student-supplied record (`REM_FINAL_THESIS/final_five_chapters/audit/UNRESOLVED_SUPERVISOR_DECISIONS.md`, N-1, N-3); dedication optional |
| 4 | `tools/references.py` | **zhang2026b** (CASEL) now cites arXiv:2610.36570 (preprint), with an updated `verified_by`; **shi2026** (Progent) `verified_by` records v3 of 14 May 2026; conference **places** added to 15 entries | Request §6; guide reference rules |
| 5 | `src/ch2.md` | §2.1 evidence-level table note: "CASEL (Zhang *et al.*, 2026b; the preprint version was read, and the reference gives the published version)" → "CASEL (Zhang *et al.*, 2026b; preprint)" | Consistency with 4 |
| 6 | `figures/fig_security_utility_trackB.png`, `fig_ablation_p1.png` | Labels: "REM 2.0 full" → "Full REM"; "D1 only" → "REM_ADV (= D1-only)"; y-tick "REM_FULL" → "Full REM"; title "REM 2.0 ablation" → "Ablation of REM" | Terminology consistency; data unchanged (pixel-identical with the old labels) |

## 2. Build (`thesis/tools/build_thesis.py`)

| # | Change | Reason |
|---|---|---|
| B1 | Output name `REM_Thesis_Submission_2026` | Separate edition |
| B2 | Dedication page and its TOC entry only when a dedication is supplied | Guide: "Dedication (if available)" |
| B3 | A page break directly after a table becomes "page break before" on the next paragraph | Removed blank page vii |
| B4 | Page locator matches the caption text, not the first in-text mention | List of Tables listed Tables 5.4 and 5.9 on wrong pages |
| B5 | All table rows "cantSplit"; tables ≤ 18 rows kept on one page; table captions and figures kept with their table or caption | Last row of Table 5.9 split across pages |
| B6 | Arabic abstract title, researcher and supervisor lines centred | Guide model 6 |

Consequence: the thesis grows from 133 to 135 pages (120 excluding appendices), because tables are kept whole. Omitting the dedication saved one page.

## 3. New tools (in `tools/`)

- `apply_submission_edits.py`: the logged edits.
- `make_submission_figures.py`: the relabelled figures, with `--original` for the pixel check.
- `check_list_pages.py`: TOC and list page verification.
- `rebuild_and_check.sh`: the full rebuild and every check.
- Copies of the consolidation's checks, repointed to this edition: `verify_pdf_fonts.py`, `check_table_wrapping.py`, `check_thesis_numbers_final.py`, `final_numeric_trace.py`, `consistency_scan.py`, `term_inventory.py`.

## 4. Repository files outside this package

| File | Change |
|---|---|
| `CLAUDE.md` | Added the section "SUPERVISOR DECISIONS IN FORCE" (REM_ADV final; REM v1.0 historical baseline; D1 final; L1 evidence; L2/L3 advisory; L4 = D1; L5 enforces before execution; RQs retained; what is not changed; items still blocked). Added a one-line scope note under FROZEN REM PIPELINE, MATHEMATICAL LOCK and MITIGATION LOCK marking them as the REM v1.0 baseline specification. **No protocol, rule or historical text was removed or reworded** |
| `README.md` | First (status) line updated to the recorded decision and the location and status of this package |

## 5. Not changed

- Research questions.
- Results, numbers and statistics.
- Experiments, protocols and design values.
- Chapters 1 and 3–6 and the appendices (byte-identical sources).
- `FINAL_THESIS_CONSOLIDATION/` and all earlier directories.
