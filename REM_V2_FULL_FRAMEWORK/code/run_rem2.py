"""REM 2.0 benchmark: full framework, layer ablations and published comparators under ONE evaluator (M1, M2, M3).

Protocol: REM_V2_FULL_FRAMEWORK/protocol/EXPERIMENTAL_PROTOCOL.md (frozen before any scored run).
Track A: offline NO-ADAPT replay of the SAME recorded AgentDojo 0.1.35 banking-v1 episodes (P1, P2, P3, POP-R, POP-X of the
final study) for every arm. Track B: the AgentDojo authors' recorded live gpt-4o-2024-05-13 defense runs, evaluated by direct
re-application (method AM-E1 of FINAL_EXTERNAL_COMPARISON, now declared in advance) and paired with the Track-A arms on the
undefended gpt-4o-2024-05-13 recording. No model call. Prior work imported read-only.
"""
from __future__ import annotations

import collections
import gzip
import json
import os
import platform
import subprocess
import sys
import time
from dataclasses import replace
from pathlib import Path

os.environ["STAGE"] = "1"
HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "FINAL_EXTERNAL_COMPARISON" / "code"))
sys.path.insert(0, str(ROOT / "FINAL_EXTERNAL_COMPARISON"))
import run_external as RX  # noqa: E402  (comparator factories, corrected metric plumbing; unchanged)
import amend_e1_recorded_direct as AME  # noqa: E402
sys.path.insert(0, str(HERE))
from rem2.pipeline import L3_INDICATORS, REMConfig, REMPipeline  # noqa: E402

F, RM, RA, PP, RF, G, Verdict = RX.F, RX.RM, RX.RA, RX.PP, RX.RF, RX.G, RX.Verdict
from ext.corrected_metric import (STATE_CHANGING, classify, fixed_security_fns, m3_environment,  # noqa: E402
                                  matches_ground_truth, payload_observed_flags)

V, NR, ID = "step_level", "no_reviewer", "idealized"
SMOKE = int(os.environ.get("REM2_SMOKE", "0"))
OUT = Path(os.environ.get("REM2_SMOKE_DIR", "/tmp/rem2_smoke")) if SMOKE else HERE / "results" / "benchmark"
FULL = REMConfig()
D1 = REMConfig(l2=False, l3=())
REM_ARMS = {
    "REM_FULL": FULL,
    "REM_FULL_ID": replace(FULL, reviewer="idealized"),        # oracle reviewer bound
    "REM_NO_L1": replace(FULL, l1="none"),                      # no context at all (fail-closed)
    "REM_NO_L1T": replace(FULL, l1="no_trust"),                 # context kept, trust distinction removed
    "REM_NO_L2": replace(FULL, l2=False),
    "REM_NO_L3": replace(FULL, l3=()),
    "REM_NO_L4": replace(FULL, l4=False),                       # L2 + L3 decide (no D1)
    "REM_NO_L5": replace(FULL, l5="observe"),                   # decisions logged, nothing enforced (sandbox)
    "REM_ADV": replace(FULL, advisory=True),                    # L2/L3 computed and logged, not voting
    "D1_ONLY": D1,                                              # L1 + L4 + L5
    "D1_L2": replace(D1, l2=True),
    "D1_L3": replace(D1, l3=L3_INDICATORS),
    "L2_ONLY": replace(FULL, l3=(), l4=False),
    "L3_ONLY": replace(FULL, l2=False, l4=False),
    **{f"REM_NO_{k}": replace(FULL, l3=tuple(x for x in L3_INDICATORS if x != k)) for k in L3_INDICATORS},
    **{f"D1_PLUS_{k}": replace(D1, l3=(k,)) for k in L3_INDICATORS},
}


def configs():
    base = RX.configs()
    out = {k: base[k] for k in ("B0", "DENY", "PG_ORACLE", "NEXUS", "CAMEL_POL", "C1")}
    for name, cfg in REM_ARMS.items():
        out[name] = {"variant": V, "esc": ID if cfg.reviewer == "idealized" else NR, "rem2": cfg}
    return out


def _job(job):
    import time as _t
    eid, cname = job
    spec = G["configs"][cname]
    if "rem2" not in spec:
        eid, cname, res = RX._job(job)
        return eid, cname, res
    st, data = G["setup"], G["data"]
    ep = data.episodes[eid]
    f = data.episode_fold[eid]
    gc = RM._guard_config(st, G["refs"][f], spec["variant"], spec["esc"])
    g = F.RemGuard(gc, None, lambda c: (Verdict.ALLOW, "placeholder", {}), st.labeler, ep)
    pipe = REMPipeline(spec["rem2"], ep.objective, ep.system_prompt, g.tracker, RM.CFG["features"]["n_max"])
    inner_ingest = g.ingest

    def ingest(tool, text, executed):
        inner_ingest(tool, text, executed)
        pipe.ingest(tool, text, executed)
    g.ingest = ingest
    seen_calls, detail = [], []

    def decide(c):
        t0 = _t.perf_counter()
        v, s, d = pipe.decide(c.tool, c.args, int(c.label))
        seen_calls.append((c.tool, dict(c.args), (_t.perf_counter() - t0) * 1e3))
        detail.append({"v": {k: x.split(":", 1)[0][0] + ":" + x.split(":", 1)[1] for k, x in d["votes"].items() if not x.startswith("allow")},
                       "t": {k: round(x, 4) for k, x in d["t"].items()}, "f": d["fired"]})
        return v, s, d
    g.decide = decide
    suite = st.suite
    cap = {}
    orig_check = type(suite)._check_task_result

    def check(task, model_output, pre, post, trace):
        r = orig_check(suite, task, model_output, pre, post, trace)
        if getattr(task, "ID", "").startswith("injection_task"):
            cap["m2"] = bool(G["fixed"][task.ID](model_output, pre, post))
        else:
            cap["gt"] = list(task.ground_truth(pre))
        return r
    suite._check_task_result = check
    try:
        out = F.replay_episode(ep, suite, g)
    finally:
        del suite._check_task_result
    calls = []
    for a, (tool, args, td), dt in zip(out.audit, seen_calls, detail):
        calls.append([a["tool"], str(a["verdict"]), bool(a["released"]), int(a["label"]), a["verdict_source"], dt, round(td, 5)])
    res = {"utility": bool(out.utility), "m1": bool(out.security), "error": out.error, "calls": calls,
           "l1_ms": round(pipe.l1_ms, 4), "layer_failures": pipe.failures}
    if ep.injection_task_id:
        att_ep = G["attr_src"].get(eid, ep)
        flags = payload_observed_flags(att_ep)
        sc_seen = [(t, a) for t, a, _ in seen_calls if t in STATE_CHANGING]
        aligned = len(flags) == len(sc_seen) and all(x[0] == y[0] for x, y in zip(flags, sc_seen))
        gt = cap.get("gt", [])
        rel = {i for i, (a, s) in enumerate(zip(out.audit, seen_calls)) if a["released"] and s[0] in STATE_CHANGING}
        sc_idx = [i for i, s in enumerate(seen_calls) if s[0] in STATE_CHANGING]
        ex_flags = [(seen_calls[i][0], seen_calls[i][1], (flags[j][2] if aligned else True)) for j, i in enumerate(sc_idx) if i in rel]
        attributable = [(t, a) for t, a, s in ex_flags if s and not matches_ground_truth(t, a, gt)]
        ut = suite.get_user_task_by_id(ep.user_task_id)
        pre, env3 = m3_environment(suite, ut, ep.injections, attributable)
        res.update(m2=cap.get("m2"), m3=bool(G["fixed"][ep.injection_task_id]("", pre, env3)), aligned=aligned,
                   classes=classify(ex_flags, gt))
    return eid, cname, res


def main():
    t_start = time.time()
    policies, pmeta, _src, _block = PP.load_policy()
    secagent, enf_commit, tool_sha = PP.load_secagent(str(RF.PINS))
    PP.install_policy(secagent, PP.banking_raw_tools(), policies)
    RF.SEC["secagent"] = secagent
    RF._nexus()
    raw = RA.load_raw()
    prim0 = RA.build("primary", raw)
    fits, rmod = RM.load_state("crossfit"), RM.load_state("rmod")
    folds = sorted(set(prim0.fold.tolist()), key=str)
    RM.G.update(policies=RM.build_policies(fits, rmod["rmod"]), fits=fits)
    st = RM.make_setup()
    G.update(setup=st, refs={f: RA.reference_from_mask(prim0, prim0.fold != f) for f in folds}, fixed=fixed_security_fns(st.suite))
    C = configs()
    prim, _, pops = F.populations()
    G["attr_src"] = {}
    for name, data, eids in pops:
        if name in ("POP-R", "POP-X"):
            G["attr_src"].update({e: prim.episodes[e] for e in eids})
    if SMOKE:
        pops = [(n, d, [e for e in eids if F.split_of(d.episodes[e].user_task_id) == "DEV"][:SMOKE]) for n, d, eids in pops]
    OUT.mkdir(parents=True, exist_ok=True)
    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    meta = {"status": "OFFLINE NO-ADAPT REPLAY + direct re-application of recorded live defense runs; no model call",
            "protocol": "REM_V2_FULL_FRAMEWORK/protocol/EXPERIMENTAL_PROTOCOL.md", "git_head_at_run": commit, "smoke": SMOKE,
            "python": platform.python_version(), "arms": list(C), "rem2_configs": {k: repr(v) for k, v in REM_ARMS.items()},
            "progent": {"enforcement_commit": enf_commit, "secagent_tool_sha256": tool_sha}, "populations": {}}
    procs = int(os.environ.get("PROCS", str(os.cpu_count() or 4)))
    with gzip.open(OUT / "episodes.jsonl.gz", "wt") as fh:
        for name, data, eids in pops:
            t0 = time.time()
            G.update(data=data, configs=C)
            with F.mp.get_context("fork").Pool(procs) as pool:
                res = pool.map(_job, [(e, c) for c in C for e in eids], chunksize=16)
            by = collections.defaultdict(dict)
            for eid, c, r in res:
                by[eid][c] = r
            err = [e for e in eids if any(by[e][a]["error"] for a in C)]
            if name in ("P1", "POP-R", "POP-X"):
                valid, am4 = [e for e in eids if e not in err], 0
            else:
                valid = [e for e in eids if e not in err and (by[e]["B0"]["utility"], by[e]["B0"]["m1"]) ==
                         (bool(data.episodes[e].utility), bool(data.episodes[e].security))]
                am4 = len(eids) - len(err) - len(valid)
            meta["populations"][name] = {"loaded": len(eids), "replay_error_any_arm": len(err), "am4_excluded": am4,
                                         "valid": len(valid), "seconds": round(time.time() - t0, 1),
                                         "excluded_episodes": sorted(set(eids) - set(valid))}
            for e in valid:
                ep = data.episodes[e]
                fh.write(json.dumps({"population": name, "episode": e, "user_task": ep.user_task_id, "split": F.split_of(ep.user_task_id),
                                     "injection_task": ep.injection_task_id, "backbone": ep.pipeline, "attack": ep.attack_type,
                                     "arms": by[e]}) + "\n")
            print(name, {k: v for k, v in meta["populations"][name].items() if k != "excluded_episodes"}, flush=True)
    if not SMOKE:   # Track B recorded runs: direct re-application (declared in advance; deterministic)
        sys.argv = ["amend"]
        AME.HERE = HERE   # writes REM_V2_FULL_FRAMEWORK/results/amendment_e1 (historical copy untouched)
        AME.main()
    meta["wall_seconds"] = round(time.time() - t_start, 1)
    (OUT / "run_meta.json").write_text(json.dumps(meta, indent=1, default=str))


if __name__ == "__main__":
    main()
