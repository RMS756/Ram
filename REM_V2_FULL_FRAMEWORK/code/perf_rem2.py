"""Runtime / memory / throughput measurement (sequential, single process; frozen with the protocol).
For each configuration, the first N valid P1 episodes (sorted by id) are replayed one at a time with tracemalloc:
per-episode peak traced memory (MiB), wall time per episode, and decision throughput (decisions per second of decision
time). Replay overhead (AgentDojo pipeline) is included in the per-episode wall time and reported separately from the
per-call decision latency measured inside the guard. Measurements vary between runs and machines."""
import json
import os
import sys
import time
import tracemalloc
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE / "code"))
import run_rem2 as R  # noqa: E402

N = int(os.environ.get("PERF_N", "300"))
CONFIGS = ("B0", "D1_ONLY", "REM_ADV", "REM_FULL", "CAMEL_POL", "NEXUS")


def main():
    F, RM, RA, G = R.F, R.RM, R.RA, R.G
    policies, pmeta, _s, _b = R.PP.load_policy()
    secagent, enf, sha = R.PP.load_secagent(str(R.RF.PINS))
    R.PP.install_policy(secagent, R.PP.banking_raw_tools(), policies)
    R.RF.SEC["secagent"] = secagent
    R.RF._nexus()
    raw = RA.load_raw()
    prim0 = RA.build("primary", raw)
    fits, rmod = RM.load_state("crossfit"), RM.load_state("rmod")
    folds = sorted(set(prim0.fold.tolist()), key=str)
    RM.G.update(policies=RM.build_policies(fits, rmod["rmod"]), fits=fits)
    st = RM.make_setup()
    G.update(setup=st, refs={f: RA.reference_from_mask(prim0, prim0.fold != f) for f in folds}, fixed=R.fixed_security_fns(st.suite))
    C = R.configs()
    prim, _, pops = F.populations()
    name, data, eids = pops[0]
    G.update(data=data, configs=C, attr_src={})
    eids = sorted(eids)[:N]
    out = {"N_episodes": len(eids), "population": name, "configs": {}}
    for c in CONFIGS:
        walls, lat = [], []
        for e in eids:                          # pass 1: timing (no tracemalloc)
            t0 = time.perf_counter()
            _, _, r = R._job((e, c))
            walls.append((time.perf_counter() - t0) * 1e3)
            lat.extend(x[6] for x in r["calls"])
        peaks = []
        for e in eids:                          # pass 2: memory (tracemalloc slows execution; timings not used)
            tracemalloc.start()
            R._job((e, c))
            peaks.append(tracemalloc.get_traced_memory()[1] / 2 ** 20)
            tracemalloc.stop()
        lat_sorted = sorted(lat)
        out["configs"][c] = {"episode_wall_ms_mean": sum(walls) / len(walls), "episode_peak_traced_mib_mean": sum(peaks) / len(peaks),
                             "episode_peak_traced_mib_max": max(peaks), "decisions": len(lat),
                             "decision_ms_mean": sum(lat) / len(lat), "decision_ms_p50": lat_sorted[len(lat) // 2],
                             "decision_ms_p95": lat_sorted[int(0.95 * (len(lat) - 1))], "decision_ms_p99": lat_sorted[int(0.99 * (len(lat) - 1))],
                             "decisions_per_second_of_decision_time": len(lat) / (sum(lat) / 1e3),
                             "episodes_per_second_wall": 1e3 * len(walls) / sum(walls)}
        print(c, out["configs"][c], flush=True)
    d = HERE / "results" / "performance"
    d.mkdir(parents=True, exist_ok=True)
    (d / "perf.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
