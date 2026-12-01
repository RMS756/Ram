# Cross-Chapter and Repository Consistency Report

**Date:** 1 December 2026. **Edition:** `thesis/` (university submission). **Baseline:** `FINAL_THESIS_CONSOLIDATION/thesis` at commit `c0a99d0`, whose full consistency review is `FINAL_THESIS_CONSOLIDATION/Final_Cross_Chapter_Consistency_Report.md`. This report covers what changed since then and re-runs the automated checks.

## 1. Approved decisions: how they are expressed

| Decision | Thesis | Repository (`CLAUDE.md`, `README.md`) |
|---|---|---|
| REM_ADV is the final framework | §1.2, §3.1, §3.10, §5.10.1, §6.1, Appendix E (Table E.1) | `CLAUDE.md` "SUPERVISOR DECISIONS IN FORCE", item 1; `README.md` status line |
| D1 replaces REM v1.0's learned engine; REM v1.0 is the historical baseline | §1.2, §3.10, Figure 3.2 caption, Appendix E | `CLAUDE.md` items 2–3; the REM v1.0 sections are now marked as the historical baseline specification, unchanged otherwise |
| L1 supplies evidence and provenance (no verdict) | §3.3, §3.4, Figure 3.1 | `CLAUDE.md` item 4 |
| L2 and L3 are advisory and do not vote | §3.5, §3.6, §5.6, Table 5.11 | `CLAUDE.md` item 4 |
| L4 contains D1, the authoritative decision algorithm | §3.7, Table 3.1 | `CLAUDE.md` items 3–4 |
| L5 enforces before execution (step level) | §3.8, Table 3.5 | `CLAUDE.md` item 4 |
| RQ1–RQ3 unchanged | §1.6 (text identical to `c0a99d0`) | `CLAUDE.md` item 5 |

`README.md` previously said "Layers 1, 4 and 5 are enforcing" and "the supervisor's confirmation of REM_ADV is pending". It now matches the decision record: L1 supplies evidence, L4 decides, L5 enforces, and the decision is recorded.

## 2. Content changes in this edition and their consistency

| Change | Places checked | Consistent? |
|---|---|---|
| Abstracts condensed (≤ 400 words with header lines) | Every number in both new abstracts occurs in the previous abstracts and in Chapter 5; no number added or removed (`validation_logs/scientific_content_diff.txt`) | Yes |
| Arabic abstract equivalent to the English | Sentence-by-sentence: problem, aim, three RQs, REM v1.0 → D1, D1's checks, provenance ≠ authorization, REM_ADV roles, evaluation, results (0 attributable; post-hoc significance vs NEXUS, spotlighting, repeat prompt; non-significant vs CaMeL policy, PI detector, tool filter; 44.0% vs 52.4%; 31.1% when L2/L3 vote), open classes, conclusions, recommendations, limits | Yes |
| CASEL cited as preprint | Reference entry, §2.1 evidence-level table ("preprint"), §2.7 table ("Full text read") | Yes |
| Conference places added | Reference list only | Yes |
| Figures 5.1 and 5.2 relabelled | "Full REM" and "REM_ADV (= D1-only)" match Tables 5.8, 5.10 and C.1 and the identity stated in §5.2.4; "REM 2.0" no longer appears anywhere in the thesis | Yes |
| Supervisor names filled | Cover, committee, declaration, both abstracts: same spelling everywhere | Yes |

## 3. Automated checks (this build)

| Check | Result | Log |
|---|---|---|
| Chapter 5 numbers against stored outputs | 95 checks, 0 failures | `check_thesis_numbers_final.out.txt` |
| Headline numbers traced to source records | 18 of 18 | `final_numeric_trace.out.txt` |
| Unresolved cross-references (Section/Table/Figure/Appendix) | 0 | `consistency_scan.json` |
| Citations | 52 cited, 0 uncited, 0 unmatched | `citation_check.txt` |
| TOC and list page numbers | 131 entries, 0 wrong | `list_pages_check.json` |
| Over-claim patterns | 19 hits, all negations or limitation statements (e.g. "not independent confirmatory validation"), identical to the consolidation's reviewed list apart from line numbers | `consistency_scan.json` |
| Term inventory | 632 occurrences, the same totals per term as the consolidation | `term_inventory.json` |
| Software tests | 886 passed, 26 skipped, 1 expected failure | `test_log.txt` |

## 4. Repository documents that still describe earlier states (not edited)

These are historical records and were left unchanged on purpose ("do not alter … historical records"):
- `FINAL_THESIS_CONSOLIDATION/SUPERVISOR_DECISION_RECORD.md` and `Final_Limitations_and_Unresolved_Items.md` (U9) say `CLAUDE.md` was not modified. That was true at `c0a99d0`, and the record is superseded by this edition.
- Earlier study folders (`REM_*`, `FINAL_*` before the consolidation) describe their own states.
