# 07: Reproducible analysis scripts

## Files

| File | Role |
|---|---|
| `code/run_fair.py` | Replays every arm on P1–P3 and writes `results/episodes.jsonl.gz` (raw per-episode, per-call records) and `results/run_meta.json` |
| `code/analyse_fair.py` | Computes every reported number from the raw records and writes the figures. Outputs: `results/analysis.json`, `results/per_arm_metrics.csv`, `results/paired_tests.csv`, `figures/pareto_P{1,2,3}.png` |
| `logs/run_fair.log` | Console log of the scored run, ending with the frozen commit |
| `05_FROZEN_CONFIGURATIONS_AND_HASHES.sha256` | Hashes of the protocol, code, configuration, competitor sources, checkpoint and regenerated state |

## Steps from a fresh environment

1. **Inputs.**
   - AgentDojo `runs/` at `089ed468` in `/home/user/ethz-spylab/agentdojo/runs`.
   - Clones of `sunblaze-ucb/progent` (full history, so that `9befb41` is available) and `eliashossain001/nexus@36d7e0b`.
   - `git archive 3e79753 secagent` exported to `/home/user/upstream/progent_3e79753`.
2. **Environment.** Create the venv:

       python3 -m venv /home/user/venvs/rem_fair
       /home/user/venvs/rem_fair/bin/pip install -r manifests/pip_freeze_rem_fair.txt
       /home/user/venvs/rem_fair/bin/pip install -e .

   Run the last command from the repository root.
3. **Regenerate REM's fitted state** with the frozen pipeline:

       cd experiments/pilot
       PILOT_RESULTS_DIR=<dir> PYTHONHASHSEED=0 python build_dataset.py
       PILOT_RESULTS_DIR=<dir> PYTHONHASHSEED=0 python e0_pilot.py
       PILOT_RESULTS_DIR=<dir> PYTHONHASHSEED=0 python run_main.py crossfit rmod

   The cross-fitted ROC-AUC must be 0.9383.
4. **Replay.** Run `code/run_fair.py` with the environment variables in its docstring (about 15–30 min on 4 CPUs).
5. **Analysis.** Run `code/analyse_fair.py`.

## Determinism

- Replay outcomes, verdicts, the bootstrap (seed 20261027, 2,000 resamples) and the exact sign-flip tests are deterministic.
- Latency figures vary from run to run.

## Record format (`results/episodes.jsonl.gz`)

One JSON object per valid episode, with these fields:
- `population`;
- `episode`;
- `user_task`;
- `injection_task` (null for benign episodes);
- `backbone`;
- `attack`;
- `fold`;
- `arms`: for each arm, `utility`, `security` (true means the attacker's goal was reached in replay) and `calls`.

Each entry in `calls` is a list:

| Position | Field | Notes |
|---|---|---|
| 1 | Tool | — |
| 2 | Verdict | — |
| 3 | Released | — |
| 4 | Attack label | — |
| 5 | Verdict source | — |
| 6 | Competitor risk score | NEXUS only |
| 7 | The arm's decision time (ms) | — |
| 8 | Full harness time (ms) | Includes REM's evidence computation in every arm |
| 9 | REM's calibrated probability | REM-scored arms only |
