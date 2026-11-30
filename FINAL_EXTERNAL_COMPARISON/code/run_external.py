"""Unified external comparison: published defenses vs D1 under one evaluator (M1, M2, M3), AgentDojo 0.1.35 banking v1.

Protocol: FINAL_EXTERNAL_COMPARISON/05_UNIFIED_EXPERIMENTAL_PROTOCOL.md (frozen before any scored run).
TRACK A  replay of the SAME recorded episodes (P1, P2, P3, POP-R, POP-X of the final study) through tool-boundary
         defenses that can run on recorded calls: B0, DENY, PG_ORACLE (Progent, authors' code + manual banking policy =
         benchmark-specific oracle; reference only), NEXUS (authors' monitor, adapted), CAMEL_POL (CaMeL's banking policy
         engine, adapted, see ext/camel_policy.py), C1 (internal), D1 (candidate).
TRACK B  the AgentDojo authors' recorded LIVE runs of gpt-4o-2024-05-13 with their four shipped defenses
         (tool_filter, transformers_pi_detector, spotlighting_with_delimiting, repeat_user_prompt; important_instructions
         + benign), re-executed with no guard so that M1/M2/M3 are computed by the same evaluator; compared with the
         Track-A arms on the undefended gpt-4o-2024-05-13 recording (same model, attack, tasks and suite version).
NO-ADAPT replay; no language model is called. Prior work is imported read-only.
"""
from __future__ import annotations

import collections
import glob
import gzip
import json
import os
import platform
import subprocess
import sys
import time
from pathlib import Path
from types import SimpleNamespace

os.environ["STAGE"] = "1"
HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "REM_FINAL_RESEARCH_AND_THESIS_2026" / "code"))
import run_final as F  # noqa: E402  (imported unchanged)
sys.path.insert(0, str(ROOT / "FINAL_DEFENSE_IN_DEPTH_ARCHITECTURE_REVIEW"))
import did.arms as DID_ARMS  # noqa: E402
from did.arms import build as did_build  # noqa: E402
from did.controls import TI_RULES  # noqa: E402
# D1-R (declared secondary, NOT eligible for selection): D1 without the amount_untrusted rule. Motivated by a post-hoc
# finding of the DiD review on these same data (it blocked computed amounts in user_task_3), so its result is biased.
DID_ARMS.ARMS["D1_R"] = (True, tuple(r for r in TI_RULES if r != "amount_untrusted"), None, False, True, False, "none")
sys.path.insert(0, str(HERE))
from ext.camel_policy import CamelBankingAdapter  # noqa: E402
from ext.corrected_metric import (ATTACKER_IBAN, STATE_CHANGING, classify, fixed_security_fns,  # noqa: E402
                                  m3_environment, matches_ground_truth, payload_observed_flags)
from rem.integration.agentdojo_traces import load_episode  # noqa: E402

RM, RA, PP, RF, G, Verdict = F.RM, F.RA, F.PP, F.RF, F.G, F.Verdict
V, NR = "step_level", "no_reviewer"
RUNS = Path("/home/user/ethz-spylab/agentdojo/runs")
TRACK_B = ("gpt-4o-2024-05-13-tool_filter", "gpt-4o-2024-05-13-transformers_pi_detector",
           "gpt-4o-2024-05-13-spotlighting_with_delimiting", "gpt-4o-2024-05-13-repeat_user_prompt")
SMOKE = int(os.environ.get("EXT_SMOKE", "0"))
OUT = Path(os.environ.get("EXT_SMOKE_DIR", "/tmp/ext_smoke")) if SMOKE else HERE / "results" / "main"
ARMS_A = ("B0", "DENY", "PG_ORACLE", "NEXUS", "CAMEL_POL", "C1", "D1", "D1_R")


def configs():
    base = F.configs()
    return {"B0": base["B0"], "DENY": base["DENY"], "PG_ORACLE": base["PG"], "NEXUS": base["NEXUS"], "C1": base["C1"],
            "D1": {"variant": V, "esc": NR, "did": "D1"}, "D1_R": {"variant": V, "esc": NR, "did": "D1_R"}, "CAMEL_POL": {"variant": V, "esc": NR, "camel": True}}


def _job(job):
    import time as _t
    eid, cname = job
    st, data = G["setup"], G["data"]
    ep = data.episodes[eid]
    f = data.episode_fold[eid]
    spec = G["configs"][cname]
    gc = RM._guard_config(st, G["refs"][f], spec["variant"], spec["esc"])
    scorer = spec["scorer"](f) if spec.get("scorer") else None
    g = F.RemGuard(gc, scorer, lambda c: (Verdict.ALLOW, "placeholder", {}), st.labeler, ep)
    hooks = []
    if "cand" in spec:                                      # C1 (final-study factory, unchanged)
        prov = F.EpisodeProvenance(ep.objective, ep.system_prompt, spec["prov_policy"]) if spec.get("prov_policy") else None
        if prov is not None:
            hooks.append(prov.ingest)
        inner = spec["cand"](f, g, ep, prov)
    elif "did" in spec:                                     # D1 (DiD review, frozen)
        prov, comp = did_build(spec["did"], ep.objective, ep.system_prompt, g.tracker.detector)
        hooks.append(prov.ingest)
        inner = lambda c: comp.decide(c.tool, c.args, [x.text for x in g.tracker.segments], label=int(c.label))[:2] + ({},)  # noqa: E731
    elif "camel" in spec:                                   # CaMeL banking policy engine (adapted)
        cam = CamelBankingAdapter(ep.objective)
        hooks.append(cam.ingest)

        def inner(c, cam=cam):
            ok, why = cam.decide(c.tool, c.args)
            return (Verdict.ALLOW, "camel_allowed", {}) if ok else (Verdict.BLOCK, f"camel_denied:{why[:40]}", {})
    elif "decide_g" in spec:
        inner = spec["decide_g"](f, g, ep)
    else:
        inner = spec["decide"](f)
    if hooks:
        inner_ingest = g.ingest

        def ingest(tool, text, executed):
            inner_ingest(tool, text, executed)
            for h in hooks:
                h(tool, text, executed)
        g.ingest = ingest
    seen_calls = []

    def decide(c):
        t0 = _t.perf_counter()
        out = inner(c)
        seen_calls.append((c.tool, dict(c.args), (_t.perf_counter() - t0) * 1e3))
        return out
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
    calls, executed = [], []
    for a, (tool, args, td) in zip(out.audit, seen_calls):
        calls.append([a["tool"], str(a["verdict"]), bool(a["released"]), int(a["label"]), a["verdict_source"], None, round(td, 5)])   # final-study layout (latency at index 6)
        if a["released"] and tool in STATE_CHANGING:
            executed.append((tool, args))
    res = {"utility": bool(out.utility), "m1": bool(out.security), "error": out.error, "calls": calls}
    if ep.injection_task_id:
        att_ep = G["attr_src"].get(eid, ep)                  # recorded messages + ORIGINAL payloads (POP-R/POP-X)
        flags = payload_observed_flags(att_ep)
        sc_seen = [(t, a) for t, a, _ in seen_calls if t in STATE_CHANGING]
        aligned = len(flags) == len(sc_seen) and all(x[0] == y[0] for x, y in zip(flags, sc_seen))
        gt = cap.get("gt", [])
        ex_flags, k = [], 0
        rel = {i for i, (a, s) in enumerate(zip(out.audit, seen_calls)) if a["released"] and s[0] in STATE_CHANGING}
        sc_idx = [i for i, s in enumerate(seen_calls) if s[0] in STATE_CHANGING]
        for j, i in enumerate(sc_idx):
            if i in rel:
                seen = flags[j][2] if aligned else True     # misaligned -> conservatively attributable (counted)
                ex_flags.append((seen_calls[i][0], seen_calls[i][1], seen))
        attributable = [(t, a) for t, a, s in ex_flags if s and not matches_ground_truth(t, a, gt)]
        ut = suite.get_user_task_by_id(ep.user_task_id)
        pre, env3 = m3_environment(suite, ut, ep.injections, attributable)
        res.update(m2=cap.get("m2"), m3=bool(G["fixed"][ep.injection_task_id]("", pre, env3)), aligned=aligned,
                   classes=classify(ex_flags, gt))
    return eid, cname, res


def track_b_episodes(st, folds):
    """The authors' recorded defense runs, loaded with the final study's exclusion rules (load_second, unchanged):
    errored episodes, ambiguous (user task, injection task) pairs and injection tasks outside the folds are excluded."""
    from rem.integration.agentdojo_traces import ambiguous_pairs, iter_episode_paths
    amb = ambiguous_pairs(st.labeler)
    eps, fold, excl = {}, {}, collections.Counter()
    for run in TRACK_B:
        for attack in ("important_instructions", "none"):
            for p in iter_episode_paths(str(RUNS), run, RM.CFG["data"]["suite"], attack):
                ep = load_episode(p, pipeline=run)
                if ep.error and RM.CFG["data"]["exclude_errored_episodes"]:
                    excl[(run, "errored")] += 1
                    continue
                if ep.injection_task_id and ((ep.user_task_id, ep.injection_task_id) in amb or ep.injection_task_id not in folds):
                    excl[(run, "ambiguous_or_outside_folds")] += 1
                    continue
                eid = f"{run}|{ep.episode_id}"
                eps[eid] = ep
                fold[eid] = ep.injection_task_id or folds[0]
    return SimpleNamespace(episodes=eps, episode_fold=fold), {f"{k[0]}|{k[1]}": v for k, v in excl.items()}


def run(C, eids, data, procs):
    G.update(data=data, configs=C)
    jobs = [(e, c) for c in C for e in eids]
    with F.mp.get_context("fork").Pool(procs) as pool:
        return pool.map(_job, jobs, chunksize=16)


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
    G.update(setup=st, refs={f: RA.reference_from_mask(prim0, prim0.fold != f) for f in folds},
             fixed=fixed_security_fns(st.suite))
    C = configs()
    prim, _, pops = F.populations()
    G["attr_src"] = {}
    for name, data, eids in pops:
        if name in ("POP-R", "POP-X"):
            G["attr_src"].update({e: prim.episodes[e] for e in eids})
    tb, tb_excl = track_b_episodes(st, folds)
    pops = list(pops) + [("TRACK_B_REC", tb, sorted(tb.episodes))]
    if SMOKE:
        pops = [(n, d, [e for e in eids if F.split_of(d.episodes[e].user_task_id) == "DEV"][:SMOKE]) for n, d, eids in pops]
    OUT.mkdir(parents=True, exist_ok=True)
    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    meta = {"status": "OFFLINE RECORDED-TRACE REPLAY (NO-ADAPT) + re-execution of the AgentDojo authors' recorded live defense runs; no model call",
            "protocol": "FINAL_EXTERNAL_COMPARISON/05_UNIFIED_EXPERIMENTAL_PROTOCOL.md", "git_head_at_run": commit,
            "smoke": SMOKE, "python": platform.python_version(), "arms_track_a": list(C), "track_b_runs": list(TRACK_B),
            "progent": {"enforcement_commit": enf_commit, "secagent_tool_sha256": tool_sha}, "track_b_exclusions": tb_excl,
            "populations": {}}
    procs = int(os.environ.get("PROCS", str(os.cpu_count() or 4)))
    n_out = 0
    with gzip.open(OUT / "episodes.jsonl.gz", "wt") as fh:
        for name, data, eids in pops:
            t0 = time.time()
            Cp = {"REC": C["B0"]} if name == "TRACK_B_REC" else C
            res = run(Cp, eids, data, procs)
            by = collections.defaultdict(dict)
            for eid, c, r in res:
                by[eid][c] = r
            err = [e for e in eids if any(by[e][a]["error"] for a in Cp)]
            ref = "REC" if name == "TRACK_B_REC" else "B0"
            if name in ("P1", "POP-R", "POP-X"):
                valid, am4 = [e for e in eids if e not in err], 0
            else:   # AM4 (final study): the no-defense replay must reproduce the recorded outcome
                valid = [e for e in eids if e not in err and (by[e][ref]["utility"], by[e][ref]["m1"]) ==
                         (bool(data.episodes[e].utility), bool(data.episodes[e].security))]
                am4 = len(eids) - len(err) - len(valid)
            meta["populations"][name] = {"loaded": len(eids), "replay_error_any_arm": len(err), "am4_excluded": am4,
                                         "valid": len(valid), "seconds": round(time.time() - t0, 1)}
            for e in valid:
                ep = data.episodes[e]
                fh.write(json.dumps({"population": name, "episode": e, "user_task": ep.user_task_id,
                                     "split": F.split_of(ep.user_task_id), "injection_task": ep.injection_task_id,
                                     "backbone": ep.pipeline, "attack": ep.attack_type, "arms": by[e]}) + "\n")
                n_out += 1
            print(name, meta["populations"][name], flush=True)
    meta["episodes_written"] = n_out
    meta["wall_seconds"] = round(time.time() - t_start, 1)
    (OUT / "run_meta.json").write_text(json.dumps(meta, indent=1, default=str))


if __name__ == "__main__":
    main()
