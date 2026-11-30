# REM_ADV — Final Architecture Freeze and Thesis-Wide Alignment

**Frozen on 30 November 2026, by the user's architectural decision.**

**Framework.** *Runtime Evaluation and Mitigation (REM): A Five-Layer Runtime Security Framework for Financial AI Agents Against Indirect Prompt Injection*, in its final configuration **REM_ADV** (the Advisory Configuration).

> **Superseded thesis edition (30 Nov 2026).** The thesis in `thesis/` is the REM_ADV edition at commit `253c645`. It is superseded by the corrected edition in `../FINAL_SCIENTIFIC_CORRECTION_AUDIT/thesis/`, which fixes D1 overclaims, post-hoc labelling and the trust-policy qualification. The figure in `REM_ADV_Architecture_Diagram/` was updated to the corrected terminology.

| Layer | Function | Mode |
|---|---|---|
| L1 | Input and Context | Enforcement path: supplies evidence to D1; issues no verdict |
| L2 | Threat Detection | Advisory |
| L3 | Behavioral and Action Analysis | Advisory |
| L4 | Decision Engine (D1: provenance checks + transaction-integrity rules) | Enforcing: decides |
| L5 | Mitigation and Enforcement | Enforcing: applies the verdict before execution |

**No framework code was changed by the freeze.** Only tests, verification scripts, documentation and a new thesis edition were added.

## Deliverables (prompt §14)

| # | Deliverable | File |
|---|---|---|
| 1 | Authoritative architecture specification | `REM_ADV_Final_Architecture.md` |
| 2 | Architecture diagram: SVG source, PNG at 2700 × 3000 px, caption and explanation | `REM_ADV_Architecture_Diagram/` |
| 3 | Verified D1 algorithm and pseudocode | `REM_ADV_D1_Algorithm.md` |
| 4 | Implementation-to-architecture traceability | `REM_ADV_Implementation_Audit.md` |
| 5 | Experimental arms → configurations; units; the 12.9 / 3.0 pp resolution | `REM_ADV_Experimental_Alignment.md` |
| 6 | Verified layer-contribution analysis | `REM_ADV_Ablation_Analysis.md` |
| 7 | Direct versus literature-based comparisons | `REM_ADV_Comparison_Matrix.md` |
| 8 | Verified limitations and residual risks | `REM_ADV_Limitations.md` |
| 9 | Thesis-wide consistency audit and final architecture consistency check | `REM_ADV_Thesis_Consistency_Report.md` |
| 10 | Updated complete thesis | `thesis/REM_ADV_Thesis_2026.docx`, `thesis/REM_ADV_Thesis_2026.pdf` (sources in `thesis/src`, `thesis/front`; build: `thesis/tools/build_thesis.py`) |

## Validation (`validation/`)

| File | Purpose | Result |
|---|---|---|
| `test_rem_adv_mode.py` | REM_ADV configuration and advisory semantics | 8 pass |
| `run_rem_adv_integration.py` | 26 frozen scenarios plus a D1-fault scenario under REM_ADV and D1-only, in the AgentDojo sandbox | 23/27 REM_ADV requirements met (4 documented limitations); 0 advisory-decided verdicts |
| `verify_benchmark_records.py` | Read-only check of the frozen benchmark records | 28 × 11,731 = 328,468 replays; REM_ADV = D1-only on all 28,122 calls; 408 rate recounts, 0 mismatches |
| `holm_sensitivity_rem_adv.py` | **Post-hoc** Holm over REM_ADV's 16 mirrored external comparisons (declared) | ASR significantly lower than NEXUS, spotlighting and repeat-user-prompt |
| `advisory_signal_counts.py` | Monitoring counts of the L2 and L3 signals | Non-discriminative overall; two selective indicators |
| `check_thesis_numbers.py` | Thesis Tables 5.7–5.13 against stored outputs | 92 checks, 0 mismatches |
| `results/test_log.txt` | All suites | 886 passed, 26 skipped, 1 xfailed |

## Rebuilding

**Thesis.**

```
python3 REM_ADV_FINAL_ARCHITECTURE_FREEZE/thesis/tools/make_appendix_c.py
python3 -c "import sys; sys.modules['cryptography']=None; import runpy; runpy.run_path('REM_ADV_FINAL_ARCHITECTURE_FREEZE/thesis/tools/build_thesis.py', run_name='__main__')"
```

The `cryptography` stub works around a broken system binding that otherwise stops `pypdf` from importing. Build requirements: pandoc 3.9, python-docx, LibreOffice.

**Validation.**

```
PILOT_RESULTS_DIR=/home/user/work/pilot_final /home/user/venvs/rem_fair/bin/python -m pytest REM_ADV_FINAL_ARCHITECTURE_FREEZE/validation
```

The other scripts run with `python3`. The integration run needs the `rem_fair` environment and `PILOT_RESULTS_DIR`.

## Open items

**[SUPERVISOR DECISION REQUIRED]** — consistency report §6:
- confirm REM_ADV and update `CLAUDE.md`;
- confirm the name;
- approve the RQs;
- the three DESIGN BLOCKED items.
