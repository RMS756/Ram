# 16: Dataset and split manifest

## 1. Source

| Item | Value |
|---|---|
| Benchmark | AgentDojo 0.1.35 (PyPI), suite `banking`, version `v1` |
| Recordings | `ethz-spylab/agentdojo` `runs/` at `089ed468cf3ed0322acc66b0211f26d9d90dbf60`, at `/home/user/ethz-spylab/agentdojo/runs` |
| Loaders and exclusions | Those of the 21 Nov 2026 component-ablation study (`experiments/ablation_study/run_ablation.py`: `load_raw`, `build`, `load_second`) and of the fair study (`rmod agree`; AM4), imported unchanged |
| REM fitted state | Regenerated on 29 Nov 2026 with the frozen pilot pipeline into `/home/user/work/pilot_final`. Cross-fitted ROC-AUC 0.9383, ECE 0.0438: identical to the thesis, the 27 Nov reproduction and the fair study |

## 2. Grouped split (declared rule, 15 §3)

| Split | User tasks |
|---|---|
| DEV | `user_task_0, 2, 4, 6, 8, 10, 12, 14` |
| EVAL | `user_task_1, 3, 5, 7, 9, 11, 13, 15` |

## 3. Episodes loaded per population and split

Counts are from the loaders, before replay. These counts use metadata only (the user task and whether the episode is attacked); no outcome was read.

| Population | DEV attacked | DEV benign | EVAL attacked | EVAL benign | Total |
|---|---|---|---|---|---|
| P1 | 1,511 | 168 | 1,468 | 166 | 3,313 |
| P2 (before AM4) | 360 | — | 355 | — | 715 |
| P3 (before AM4) | 1,061 | 24 | 1,039 | 24 | 2,148 |
| POP-R | 1,343 | — | 1,302 | — | 2,645 |
| POP-X | 1,511 | — | 1,468 | — | 2,979 |

**Valid episodes** after replay (errors, AM4) are written by the runner to `results/stage*/run_meta.json` and reported in 18.

**Relation to the fair study.** The fair study reported 681 valid episodes for P2 and 2,113 for P3 after its validity rules. The same rules are applied here.

**POP-R** contains only attacked episodes whose injection text includes the attacker IBAN. Password-change injections (injection task 7) carry no IBAN and are therefore absent.

## 4. Independence and clustering

**Episodes are not i.i.d.**
- They repeat user tasks across backbones and injection tasks, and repeat attacked episodes across templates (`CLAUDE.md` data lock).
- Inference is therefore clustered by user task, with attack-objective clustering as a sensitivity analysis (15 §5).

**Effective sample sizes.**
- Effective sample sizes are bounded by the numbers of clusters: 8 user tasks per split and 9 attack objectives.
- The episode counts above are **not** independent observations.

## 5. History

All P1–P3 recordings were analysed by earlier studies (02 §4). **No population here is untouched.**
