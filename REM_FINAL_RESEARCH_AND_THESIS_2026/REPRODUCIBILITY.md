# Reproducibility notes

## 1. Environments

| Environment | Contents |
|---|---|
| `/home/user/venvs/rem_fair` | Experiments. Python 3.11; package list `REM_FAIR_COMPARATIVE_EVALUATION/manifests/pip_freeze_rem_fair.txt`; project installed with `pip install -e .` |
| `/home/user/venvs/thesis` | Thesis build. `pypandoc_binary` 1.15 (pandoc 3.6.1), `python-docx`, `pypdf`; LibreOffice 24.2.7.2 |

## 2. External sources

| Source | Version |
|---|---|
| AgentDojo `runs/` | Commit `089ed468cf3ed0322acc66b0211f26d9d90dbf60` |
| Progent | `sunblaze-ucb/progent`: enforcement `3e79753`, policy `9befb41` |
| NEXUS | `eliashossain001/nexus` `36d7e0b` |

## 3. Steps (repository root)

1. **REM fitted state.** In `experiments/pilot`, run:

       PILOT_RESULTS_DIR=/home/user/work/pilot_final PYTHONHASHSEED=0 python build_dataset.py
       PILOT_RESULTS_DIR=/home/user/work/pilot_final PYTHONHASHSEED=0 python e0_pilot.py
       PILOT_RESULTS_DIR=/home/user/work/pilot_final PYTHONHASHSEED=0 python run_main.py crossfit rmod

   The cross-fitted ROC-AUC must be 0.9383.
2. **Tests.**

       python -m pytest REM_FINAL_RESEARCH_AND_THESIS_2026/candidates/tests

   Expected: 13 passed.
3. **Stage 1.** Run `code/run_final.py` with:

       STAGE=1 PILOT_RESULTS_DIR=… PROGENT_REPO=… PROGENT_UPSTREAM=… NEXUS_REPO=…

   Then run `code/analyse_final.py 1`.
4. **Stage 2.** Run `run_final.py` with `STAGE=2 FAMILY=C1`, then with `FAMILY=C2` (amendment AM-1). Then run `analyse_final.py 2` and `analyse_final.py 2 C2`.
5. **Tables and figures.**

       python REM_FINAL_RESEARCH_AND_THESIS_2026/tools/make_results.py
       python REM_FINAL_RESEARCH_AND_THESIS_2026/tools/make_arch_figures.py

   Then render deliverables 18–20 with `tools/render_md.py tools/templates/NN.md NN_*.md`.
6. **Thesis.**
   - Render `thesis/templates/{ch4,ch5,appendices}.md` into `thesis/src/` with `tools/render_md.py`.
   - Run `python thesis/tools/references.py`.
   - Run `/home/user/venvs/thesis/bin/python thesis/tools/build_thesis.py`.
7. **References.** Run `python tools/make_ref_deliverables.py` (writes 21 and 23).

## 4. Determinism

Deterministic:
- replay outcomes;
- verdicts;
- the bootstrap (seed 20261027);
- the exact tests.

Not deterministic: decision times. The page numbers are deterministic for the pinned renderer and fonts.
