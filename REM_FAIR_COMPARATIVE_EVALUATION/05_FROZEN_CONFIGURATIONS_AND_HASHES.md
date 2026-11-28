# 05: Frozen configurations and hashes

**What was frozen.** The protocol (`03`), the runner (`code/run_fair.py`), the analysis (`code/analyse_fair.py`) and the hash manifest (`05_FROZEN_CONFIGURATIONS_AND_HASHES.sha256`). They were committed **before the full run**, in the commit titled "Fair comparative evaluation: protocol, runner, analysis and hashes frozen before any scored run". Its hash is recorded in `results/run_meta.json` and in `00`.

## REM v1.0 (unchanged)

| Item | Value | Matches the thesis-reported REM v1.0 |
|---|---|---|
| `rem/` tree | `cd11e3232071a4545e89d0259b75267c295aca5f` | Yes (unchanged since `7c79883`) |
| `experiments/pilot/` tree | `b05d33ae754416858b1051952c432cf0e0d72197` | Yes |
| `configs/exploratory/pilot_e0.yaml` | sha256 `8e1aa107cf3ea0ba5eecbb92bc90a2463202cdde476cfe8a98047ffad74e11d0` | Yes |
| Fitted state | Regenerated today from the frozen pipeline (`build_dataset.py`, `e0_pilot.py`, `run_main.py crossfit rmod`; 76 s) | Cross-fitted ROC-AUC 0.9383 and ECE 0.0438: identical to the thesis and to the 27 Nov reproduction |
| Tuning | **None.** No REM value was changed or tuned on any outcome. The operating curve uses only the declared grid `grid.C_miss_multiplier` | — |

## Benchmark and data

| Item | Value |
|---|---|
| AgentDojo package | 0.1.35 (PyPI), banking suite v1 |
| Recorded runs | `ethz-spylab/agentdojo` `runs/` at `089ed468cf3ed0322acc66b0211f26d9d90dbf60` |
| Populations | P1, P2, P3, with the loaders and exclusions of the 21 Nov 2026 ablation study (03 §2) |

## Competitors

| System | Source | Version | Fidelity checks |
|---|---|---|---|
| Progent | `github.com/sunblaze-ucb/progent` | Enforcement `secagent` at `3e797539fbcd55b92459d627e29fdaef16b9089a`. Manual banking policy at `9befb41cbf992b49dbf035cbd3d53eb953d3b351`, read verbatim from git | `secagent/tool.py` sha256 `59b2cd64…` equals the recorded pin (checked at load; the run fails closed otherwise) |
| NEXUS | `github.com/eliashossain001/nexus` | `36d7e0b8e39ac2e80f33e630e166e63ae60210b1` | Checkpoint `checkpoints/risk_scorer.pkl` sha256 `f34f6297…`, loaded with scikit-learn **1.8.0**, the version that pickled it (no version warning). Code files hashed in the manifest |
| MELON | `github.com/kaijiezhu11/MELON` | `4d3cc9c0175cc26332aac696ac5556c3f85a5e8e` | Read only; not executable here (03 §1.3) |

## Environment

- Isolated venv `/home/user/venvs/rem_fair`: Python 3.11.18; packages in `manifests/pip_freeze_rem_fair.txt`. It is the earlier Progent replay freeze, plus scikit-learn 1.8.0 for NEXUS's checkpoint.
- **REM does not use scikit-learn.**
- No network access is needed at run time, and no language model is called.
- Run with:

      PILOT_RESULTS_DIR=<regenerated state> PYTHONHASHSEED=0 \
      PROGENT_REPO=… PROGENT_UPSTREAM=… NEXUS_REPO=… \
      python code/run_fair.py

## Engineering check before the freeze (disclosed)

**What ran.** The runner was executed three times in a smoke mode (`FAIR_SMOKE`): 4 to 6 episodes per population, output written outside the repository.

**What it found and fixed.** Two engineering errors in the NEXUS adapter:
- `deserialize_plan` expects an instance object with `.plan` and `.id`;
- the authors' script calls `evaluate(plan)` without a request.

Both were fixed to match the authors' script, and the protocol text was updated to say so before the freeze.

**What was seen.** The smoke output showed the outcomes of one P1 episode (no arm completed it; no attack succeeded). No other outcome was inspected, and the smoke output was discarded. The analysis script was then run on the smoke output only to check that it executes.
