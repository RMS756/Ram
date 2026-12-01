# Change Log and Scientific-Content Diff (academic review)

**Baseline:** commit `ee48b73`. **Mechanism:** the edits are added to `FINAL_UNIVERSITY_SUBMISSION/tools/apply_submission_edits.py` (section 5, "Academic-review edits"). Each is an exact, logged string replacement, recorded in `submission_edits_applied.json` (35 edits in total, 15 of them from this round). The full rebuild and every check run with `tools/rebuild_and_check.sh`.

## 1. Thesis edits

| ID | File / location | Old → new (abridged) | Reason |
|---|---|---|---|
| A1 | `ch5.md` §5.5.3 "Answer to RQ1" | New bullet: "**Transparent baselines.** REM_ADV matched deny-all's attack success (zero for both) while completing 147 rather than 105 of the 334 benign tasks, and 1,318 rather than 989 tasks under attack (Table 5.7). Provenance authorization alone (C1) completed as many benign tasks but let four attributable attacks through. These are point estimates: no test against deny-all or C1 was part of a declared family." | RQ1 names transparent baselines; the answer did not state the comparison |
| A1 | `ch5.md` §5.11 | New sub-bullet: matches deny-all's zero attack success with more completed tasks; unlike C1, no attack through (point estimates, not tested) | As above |
| A1 | `ch6.md` §6.2 | New bullet: "It matched the trivial deny-all baseline's zero attack success while completing more tasks (147 against 105 of 334 benign tasks; descriptive, not tested)." | As above |
| A2 | `ch5.md` §5.11 RQ2 | "reduce completion" → "reduce completion in the point estimates (not statistically significant after Holm adjustment)" | Qualifier aligned with §5.6.5 and §6.2 |
| A3 | `ch5.md` §5.7 | "NEXUS let 49 of its 49 attacks through in the recurring-payment category" → "All 49 of NEXUS's successful attacks were recurring-payment hijacks (49 of the 50 that succeed without defense in that category)" | Ambiguous wording |
| A4 | `ch5.md` §5.10.4 | "it keeps more completed tasks than most" → "in point estimates, it keeps more completed tasks than most comparators (no completion difference is statistically significant after Holm adjustment)" | Over-reading of non-significant differences |
| A5 | `ch2.md` §2.7.1, §2.8.2, §2.11.1 | NEXUS: "repository states … no gain in binary detection" → "repository reports the same binary-detection F1 as its rule-only baseline on its main evaluations" (§2.11.1 adds "with a small, non-significant gain on R-Judge") | Precision against the repository text |
| A6 | `ch2.md` Table 2.3 and its lead sentence | Limitations marked *(this review)*, *(authors: …)* or *(public issue reports)*; G3 adds "Validated only on static benchmarks (authors: Narisetty *et al.*)" | Separate authors' stated limitations from the thesis's observations |
| A7 | `ch5.md` §5.1 | "92 checks" → "95 checks" | Current check script |
| A8 | `ch2.md` §2.1 | "Abstract only" → "Abstract or bibliographic record only … (background works … checked against their bibliographic records)" | Exact evidence level |

**Not changed:**
- research questions;
- abstracts;
- figures;
- references;
- appendices;
- Chapters 1, 3 and 4;
- any table value, statistic or result.

## 2. Scientific-content diff against `ee48b73`

Full machine output: `scientific_content_diff_vs_ee48b73.txt`.

| Item | Change |
|---|---|
| `ch1.md`, `ch3.md`, `ch4.md`, `appendices.md`, `references.md` | 0 lines |
| `ch2.md` | 16 changed lines (A5, A6, A8): wording of literature descriptions only |
| `ch5.md` | 10 changed lines (A1–A4, A7) |
| `ch6.md` | 1 added line (A1) |
| Abstracts, front matter, figures | Identical |
| Numbers in added lines | All already reported in the baseline. The only new token, "1,318", is Table 5.7's "1318" with a thousands separator |

## 3. Rebuilt document and checks

| Check | Result |
|---|---|
| Pages | 136 in total; **121 excluding appendices** (was 120; limit 250) |
| Chapter 5 numbers against stored outputs | 95 checks, 0 failures |
| Headline traces | 18 of 18 |
| TOC and lists | 131 entries, 0 wrong pages |
| Table tokens | 579, 0 broken |
| Citations | 52 cited, 0 uncited, 0 unmatched |
| PDF fonts | **NOT COMPLIANT** (unchanged; Liberation Serif and DejaVu Sans substitutes) |

**DOCX and PDF.**
- The DOCX was regenerated: `thesis/REM_Thesis_Submission_2026.docx`. Its formatting was verified by the checks above, and it declares the required fonts.
- The PDF is a **layout preview only**. Its fonts are not verified as compliant, so it is not presented as a final PDF.
