# 06: Raw per-episode results

| File | Content | sha256 |
|---|---|---|
| `results/episodes.jsonl.gz` | 6,107 valid episodes (P1 3,313; P2 681; P3 2,113) × 17 arms, with per-call records (format in 07) | `909bcd04c4e189b59ba77a8e7d8ada4169af618c34da9d1eca10ba4319ca97a0` |
| `results/run_meta.json` | Status line, arms, Progent policy metadata (including its trusted-recipient list), population counts, timings | `685f0f99…` |
| `results/analysis.json` | Every metric, interval, test, regime, Pareto set, deny-all identity and calibration figure | `e61fb90a…` |
| `results/per_arm_metrics.csv`, `results/paired_tests.csv` | Flat tables | in `results/output_hashes.sha256` |
| `logs/run_fair.log` | Console log of the scored run: 104,992 replays in 166 s; exit 0; frozen commit `4369f6a` | — |

**Replay errors.** No arm produced a replay error on any loaded episode. P2 and P3 exclusions (34 and 35) are AM-4 exclusions, applied identically to every arm.

**How to read an episode** (Python):

    import gzip, json
    for line in gzip.open("results/episodes.jsonl.gz", "rt"):
        r = json.loads(line)
        # r["arms"]["REM"]["security"] is True if the attacker's goal was reached in replay
