# Proofreading report

## 1. Continuous checks during writing

| Check | Result |
|---|---|
| Every number in Chapter Five and in Tables 4.1 and A–C | Generated from `results/*/analysis.json` by `tools/make_results.py` and injected by `tools/render_md.py`; **no result number typed by hand** |
| Hand-written result statements in the chapter text | Verified against the generated tables and episode records. Seven corrections were made before the build: 20 "neither dominates"; C3 wording; C4 paraphrase count; C2 "close to", not "indistinguishable"; DEV/EVAL task composition; profile-change attribution to user task 13; ROC-AUC range |
| Citations | `thesis/tools/check_citations.py`: **50 references, 50 cited, 0 uncited, 0 unmatched** |

## 2. Final pass (29 Nov 2026)

| Check | Result |
|---|---|
| Restricted words ("novel", "robust", "superior", "significant", "state of the art") | No unsupported use. "Robustness" names a property under test; "destination novelty" is a feature name |
| Repeated words | None found |
| "et al." | Always italic in the text; never in the reference list |
| Emphasis markup | Balanced |
| Language of claims | Comparisons follow the protocol's wording rule ("supported" only when the 95% interval excludes zero; otherwise "comparable within the tested scope, not equivalence") |
| Tense and voice | Methods in the past tense; findings in the past tense; general statements in the present |
| Abstract word counts | English 377; Arabic 391 (limit 400) |

## 3. Known residual items

- **Placeholders** (marked in square brackets): names, logo, dates, committee, dedication and acknowledgement. These are not to be invented.
- **Holm (1979)** citation record unverified (22).
- **Arabic abstract:** a native-speaker review is recommended before submission.
