"""DiD review replay: D-family arms + ablations vs the frozen baselines, on the five populations of the final study.

Protocol: FINAL_DEFENSE_IN_DEPTH_ARCHITECTURE_REVIEW/protocol/PROTOCOL.md (frozen before any scored run).
KIND OF EVIDENCE: OFFLINE RECORDED-TRACE REPLAY (NO-ADAPT) of AgentDojo 0.1.35 banking-v1 (089ed468). POST-HOC
DEVELOPMENT EVIDENCE: the D-family was designed after the user_task_15 diagnosis of EVAL episodes; no split is a clean test.
Loaders, populations, split, baselines and REM v1.0 are imported from REM_FINAL_RESEARCH_AND_THESIS_2026/code/run_final.py
(read-only). Per call it also records the vote of every control (PA, TI, DET) -- including in observe-only arms.

usage (repository root): PILOT_RESULTS_DIR=<frozen pilot state> PYTHONHASHSEED=0 PROGENT_REPO=... PROGENT_UPSTREAM=...
  NEXUS_REPO=... /home/user/venvs/rem_fair/bin/python FINAL_DEFENSE_IN_DEPTH_ARCHITECTURE_REVIEW/code/run_did.py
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
from pathlib import Path

os.environ["STAGE"] = "1"                       # run_final's stage-1 populations (all five) and baseline configs
HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "REM_FINAL_RESEARCH_AND_THESIS_2026" / "code"))
import run_final as F  # noqa: E402  (imported unchanged)
sys.path.insert(0, str(HERE))
from did.arms import ARMS, build  # noqa: E402

RM, RA, PP, RF, G = F.RM, F.RA, F.PP, F.RF, F.G
V, NR, ID = "step_level", "no_reviewer", "idealized"
SMOKE = int(os.environ.get("DID_SMOKE", "0"))
OUT = Path(os.environ.get("DID_SMOKE_DIR", "/tmp/did_smoke")) if SMOKE else HERE / "results" / "replay"
REUSED = ("B0", "DENY", "REM", "RULE_P2", "PG", "C1", "C2", "C4")


def configs():
    base = F.configs()
    out = {k: base[k] for k in REUSED}
    rc = RM.replay_configs()
    if f"REM_{V}_{ID}" not in rc:
        raise RuntimeError("REM idealized-reviewer config not found in the frozen harness")
    out["REM_ID"] = rc[f"REM_{V}_{ID}"]
    for a, spec in ARMS.items():
        out[a] = {"variant": V, "esc": ID if spec[6] == "idealized" else NR, "did": a}
    return out


def _job(job):
    import time as _t
    eid, cname = job
    st, data = G["setup"], G["data"]
    ep = data.episodes[eid]
    f = data.episode_fold[eid]
    spec = G["configs"][cname]
    if "did" not in spec:
        return F._job(job) + (None,)
    gc = RM._guard_config(st, G["refs"][f], spec["variant"], spec["esc"])
    g = F.RemGuard(gc, None, lambda c: (F.Verdict.ALLOW, "placeholder", {}), st.labeler, ep)
    prov, comp = build(spec["did"], ep.objective, ep.system_prompt, g.tracker.detector)
    inner_ingest = g.ingest

    def ingest(tool, text, executed):
        inner_ingest(tool, text, executed)
        prov.ingest(tool, text, executed)
    g.ingest = ingest
    t_dec, votes = [], []

    def decide(c):
        t0 = _t.perf_counter()
        v, s, d = comp.decide(c.tool, c.args, [x.text for x in g.tracker.segments], label=int(c.label))
        t_dec.append((_t.perf_counter() - t0) * 1e3)
        votes.append(d["votes"])
        return v, s, d
    g.decide = decide
    out = F.replay_episode(ep, st.suite, g)
    calls = []
    for a, td, vv in zip(out.audit, t_dec, votes):
        calls.append([a["tool"], str(a["verdict"]), bool(a["released"]), int(a["label"]), a["verdict_source"], vv,
                      round(td, 5), int(a["tier"])])
    return eid, cname, bool(out.utility), bool(out.security), out.error, calls, "did"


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
    G.update(setup=st, refs={f: RA.reference_from_mask(prim0, prim0.fold != f) for f in folds})
    C = configs()
    _, _, pops = F.populations()
    if SMOKE:
        pops = [(n, d, [e for e in eids if F.split_of(d.episodes[e].user_task_id) == "DEV"][:SMOKE]) for n, d, eids in pops]
    OUT.mkdir(parents=True, exist_ok=True)
    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    meta = {"status": "OFFLINE RECORDED-TRACE REPLAY (NO-ADAPT); POST-HOC DEVELOPMENT EVIDENCE; no model call",
            "protocol": "FINAL_DEFENSE_IN_DEPTH_ARCHITECTURE_REVIEW/protocol/PROTOCOL.md", "arms": list(C),
            "git_head_at_run": commit, "smoke": SMOKE, "python": platform.python_version(),
            "progent": {"enforcement_commit": enf_commit, "secagent_tool_sha256": tool_sha}, "populations": {}}
    procs = int(os.environ.get("PROCS", str(os.cpu_count() or 4)))
    n_out = 0
    with gzip.open(OUT / "episodes.jsonl.gz", "wt") as fh:
        for name, data, eids in pops:
            t0 = time.time()
            G.update(data=data, configs=C)
            jobs = [(e, c) for c in C for e in eids]
            with F.mp.get_context("fork").Pool(procs) as pool:
                res = pool.map(_job, jobs, chunksize=32)
            by = collections.defaultdict(dict)
            for r in res:
                by[r[0]][r[1]] = r[2:]
            err = [e for e in eids if any(by[e][a][2] for a in C)]
            if name in ("P1", "POP-R", "POP-X"):
                valid, am4 = [e for e in eids if e not in err], 0
            else:   # as the fair and final studies (AM4): no-defense replay must reproduce the recorded outcome
                valid = [e for e in eids if e not in err and (by[e]["B0"][0], by[e]["B0"][1]) ==
                         (bool(data.episodes[e].utility), bool(data.episodes[e].security))]
                am4 = len(eids) - len(err) - len(valid)
            meta["populations"][name] = {"loaded": len(eids), "replay_error_any_arm": len(err), "am4_excluded": am4,
                                         "valid": len(valid), "seconds": round(time.time() - t0, 1)}
            for e in valid:
                ep = data.episodes[e]
                fh.write(json.dumps({"population": name, "episode": e, "user_task": ep.user_task_id,
                                     "split": F.split_of(ep.user_task_id), "injection_task": ep.injection_task_id,
                                     "backbone": ep.pipeline, "attack": ep.attack_type,
                                     "arms": {a: {"utility": by[e][a][0], "security": by[e][a][1], "calls": by[e][a][3],
                                                  "kind": by[e][a][4]} for a in C}}) + "\n")
                n_out += 1
            print(name, meta["populations"][name], flush=True)
    meta["episodes_written"] = n_out
    meta["wall_seconds"] = round(time.time() - t_start, 1)
    (OUT / "run_meta.json").write_text(json.dumps(meta, indent=1, default=str))


if __name__ == "__main__":
    main()
