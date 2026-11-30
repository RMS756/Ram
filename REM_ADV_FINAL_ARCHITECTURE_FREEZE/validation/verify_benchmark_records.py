"""Read-only verification of the frozen REM 2.0 benchmark records for the REM_ADV architecture freeze.

Input (unchanged): REM_V2_FULL_FRAMEWORK/results/benchmark/{episodes.jsonl.gz, run_meta.json, analysis.json}.
Checks:
  1. arms x episodes = replays; per-population episode counts; replay errors; layer failures;
  2. REM_ADV vs D1_ONLY: identical verdict, released flag and decisive source on every call of every episode;
     no REM_ADV verdict decided by L2 or L3; advisory signals logged;
  3. recount from raw records of the headline rates (ASR M1/M3, benign completion, completion under attack) for the
     configurations named in the thesis, compared with analysis.json;
  4. the benign-completion discrepancy (REM_FULL vs D1_ONLY: 12.9 pp vs 3.0 pp) by population split.
Output: ./results/benchmark_verification.json (and a printed summary). No result file is modified.
"""
import gzip
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
B = ROOT / "REM_V2_FULL_FRAMEWORK" / "results" / "benchmark"
ARMS_CHECK = ("B0", "DENY", "REM_FULL", "REM_ADV", "D1_ONLY", "CAMEL_POL", "NEXUS", "PG_ORACLE")


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    meta = json.loads((B / "run_meta.json").read_text())
    ana = json.loads((B / "analysis.json").read_text())
    pops, arms_seen = Counter(), Counter()
    errors, failures = Counter(), Counter()
    adv = {"episodes": 0, "calls": 0, "mismatch_verdict": 0, "mismatch_released": 0, "mismatch_source": 0,
           "decided_by_L2_or_L3": 0, "calls_with_advisory_signal": 0}
    cnt = defaultdict(lambda: Counter())          # (pop, split, arm) -> counts
    with gzip.open(B / "episodes.jsonl.gz", "rt") as f:
        for line in f:
            e = json.loads(line)
            pop, split = e["population"], e["split"]
            pops[pop] += 1
            attacked = e["injection_task"] is not None
            for arm, r in e["arms"].items():
                arms_seen[arm] += 1
                if r.get("error"):
                    errors[arm] += 1
                if r.get("layer_failures"):
                    failures[arm] += len(r["layer_failures"])
                if arm in ARMS_CHECK:
                    for sp in ("ALL", split):
                        c = cnt[(pop, sp, arm)]
                        if attacked:
                            c["attacked"] += 1
                            c["m1"] += bool(r["m1"])
                            c["m3"] += bool(r.get("m3"))
                            c["ua"] += bool(r["utility"])
                        else:
                            c["benign"] += 1
                            c["benign_ok"] += bool(r["utility"])
            a, d = e["arms"].get("REM_ADV"), e["arms"].get("D1_ONLY")
            if a is not None and d is not None:
                adv["episodes"] += 1
                for ca, cd in zip(a["calls"], d["calls"]):
                    adv["calls"] += 1
                    adv["mismatch_verdict"] += ca[1] != cd[1]
                    adv["mismatch_released"] += ca[2] != cd[2]
                    adv["mismatch_source"] += ca[4] != cd[4]
                    adv["decided_by_L2_or_L3"] += str(ca[4]).startswith(("L2", "L3"))
                    det = ca[5] or {}
                    adv["calls_with_advisory_signal"] += bool(det.get("f"))
                adv["mismatch_verdict"] += len(a["calls"]) != len(d["calls"])
    n_arms = len(arms_seen)
    n_ep = sum(pops.values())
    replays = sum(arms_seen.values())
    recount = {}
    diffs = []
    compared = Counter()
    for (pop, sp, arm), c in sorted(cnt.items()):
        recount[f"{pop}/{sp}/{arm}"] = dict(c)
        rates = ana["track_a"].get(pop, {}).get(sp, {}).get("rates", {})
        for variant, metric, k_raw, k_den in (("m3", "asr", "m3", "attacked"), ("m1", "asr", "m1", "attacked"),
                                               ("m3", "benign_completion", "benign_ok", "benign"),
                                               ("m3", "utility_under_attack", "ua", "attacked")):
            v = rates.get(variant, {}).get(arm, {}).get(metric)
            if v is None:
                continue
            compared["n"] += 1
            if (v["num"], v["den"]) != (c[k_raw], c[k_den]):
                diffs.append((pop, sp, arm, variant, metric, (v["num"], v["den"]), (c[k_raw], c[k_den])))
    disc = {}
    for sp in ("ALL", "DEV", "EVAL"):
        f, d1 = cnt[("P1", sp, "REM_FULL")], cnt[("P1", sp, "D1_ONLY")]
        disc[sp] = {"benign_n": f["benign"], "REM_FULL_benign_ok": f["benign_ok"], "D1_ONLY_benign_ok": d1["benign_ok"],
                    "diff_pp_D1_minus_FULL": round(100 * (d1["benign_ok"] - f["benign_ok"]) / f["benign"], 2)}
        for r in ana["track_a"]["P1"][sp]["ablation_vs_full"] + ana["track_a"]["P1"][sp]["full_vs_external"]:
            if r["first"] == "REM_FULL" and r["second"] == "D1_ONLY" and r["metric"] == "benign_completion":
                disc[sp].update(analysis_diff_pp=round(r["diff_pp"], 2), ci=[round(r["lo_pp"], 2), round(r["hi_pp"], 2)],
                                clusters=r["clusters"], signflip_p=r["signflip_p"], holm_p=r.get("holm_p"))
    out = {"inputs_sha256": {p.name: sha(p) for p in (B / "episodes.jsonl.gz", B / "run_meta.json", B / "analysis.json")},
           "git_head_at_run": meta.get("git_head_at_run"),
           "arms": n_arms, "arm_names": sorted(arms_seen), "episodes_per_population": dict(pops), "episodes": n_ep,
           "replays": replays, "replays_equal_arms_x_episodes": replays == n_arms * n_ep,
           "replay_errors": dict(errors), "layer_failures": dict(failures),
           "rem_adv_vs_d1_only": adv, "recount_vs_analysis_compared": compared["n"], "recount_vs_analysis_mismatches": diffs,
           "benign_discrepancy_P1": disc, "recount": recount}
    (HERE / "results").mkdir(exist_ok=True)
    (HERE / "results" / "benchmark_verification.json").write_text(json.dumps(out, indent=1, default=str))
    print(json.dumps({k: v for k, v in out.items() if k != "recount"}, indent=1, default=str))


if __name__ == "__main__":
    main()
