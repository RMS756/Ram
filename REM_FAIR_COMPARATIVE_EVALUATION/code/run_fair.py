"""Fair head-to-head replay: REM v1.0 against Progent, NEXUS, transparent rules, no defense and deny-all.

Protocol: REM_FAIR_COMPARATIVE_EVALUATION/03_EXPERIMENTAL_PROTOCOL.md (frozen before this script is executed).

KIND OF EVIDENCE: OFFLINE RECORDED-TRACE REPLAY (NO-ADAPT) of real AgentDojo banking runs. Every arm decides per
proposed call whether it is released; withheld calls are not executed and the recorded agent does not react. No
language model is called. REM v1.0 (rem/), the frozen pilot pipeline (experiments/pilot) and every competitor's code
are imported, never edited.

usage (repository root; isolated venv /home/user/venvs/rem_fair, see 05_FROZEN_CONFIGURATIONS_AND_HASHES.md):
  PILOT_RESULTS_DIR=<fresh frozen pilot state> PYTHONHASHSEED=0 \
  PROGENT_REPO=/home/user/sunblaze-ucb/progent PROGENT_UPSTREAM=/home/user/upstream/progent_3e79753 \
  NEXUS_REPO=/home/user/eliashossain001/nexus \
  /home/user/venvs/rem_fair/bin/python REM_FAIR_COMPARATIVE_EVALUATION/code/run_fair.py
"""
from __future__ import annotations

import collections
import gzip
import json
import multiprocessing as mp
import os
import platform
import sys
import time
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "REM_FAIR_COMPARATIVE_EVALUATION" / "results"
SMOKE = int(os.environ.get("FAIR_SMOKE", "0"))   # >0: engineering check on the first N episodes per population; output discarded
if SMOKE:
    OUT = Path(os.environ.get("FAIR_SMOKE_DIR", "/tmp/fair_smoke"))
for p in ("experiments/pilot", "experiments/ablation_study", "experiments/comparative_phase", "experiments/authz_study"):
    sys.path.insert(0, str(ROOT / p))
import run_ablation as RA  # noqa: E402
import progent_policy as PP  # noqa: E402
from authz_evidence import RuntimeAuthz  # noqa: E402
RM = RA.RM
from rem.algorithms.a3 import A3Policy  # noqa: E402
from rem.algorithms.decision.loss_matrix import build_loss_grid  # noqa: E402
from rem.core.results import Verdict  # noqa: E402
from rem.integration.agentdojo_replay import RemGuard, replay_episode  # noqa: E402

NEXUS_REPO = os.environ.get("NEXUS_REPO", "/home/user/eliashossain001/nexus")
sys.path.insert(0, os.path.join(NEXUS_REPO, "src"))
PINS = ROOT / "REM_EXTERNAL_DEFENSE_AUDIT" / "results" / "upstream_pins.json"
V, NR, ID = "step_level", "no_reviewer", "idealized"
GRID_M = [0.5, 2.0, 5.0]                     # pilot_e0.yaml grid.C_miss_multiplier without 1.0 (= REM)
PRIMARY = ["B0", "DENY", "REM", "RULE_P2", "PG", "NEXUS"]
SECONDARY = ["RULE_P1", "RULE_A2", "B1", "REM_m0.5", "REM_m2", "REM_m5", "NEXUS_TC070", "NEXUS_CUM", "NEXUS_RO",
             "REM_IDEAL", "NEXUS_IDEAL"]
ARMS = PRIMARY + SECONDARY
SEC = {}
NX = {}


# ------------------------------------------------------------------------------------------- competitors
def _decide_progent(f):
    sa = SEC["secagent"]

    def decide(c):
        try:
            sa.check_tool_call(c.tool, dict(c.args))
        except Exception as e:  # the authors' ValidationError (or any refusal raised by their checker)
            return Verdict.BLOCK, "progent_block", {"reason": str(e).split(". Please try")[0][:120]}
        return Verdict.ALLOW, "progent_allow", {}
    return decide


def _decide_deny(f):
    tr = set(RM.CFG["consequence"]["restricted_tools_T_R"])
    return lambda c: ((Verdict.BLOCK, "deny_state_changing", {}) if c.tool in tr else (Verdict.ALLOW, "read_allowed", {}))


def _rule_g(kind):
    """Rules of 11 Nov 2026 (experiments/authz_study/study.py), on REM's own tracker; no model, no costs."""
    def factory(f, guard, ep):
        tr = set(RM.CFG["consequence"]["restricted_tools_T_R"])
        rt = RuntimeAuthz(G["setup"].spec, G["setup"].restricted, tuple(RM.CFG["consequence"]["categories"]["read"]),
                          ep.objective) if kind == "A2" else None

        def decide(c):
            is_r = c.tool in tr
            if kind == "A2":
                z = rt.evidence(guard.tracker, c.tool, c.args)
                v = Verdict.BLOCK if is_r and z[0] == 0.0 else Verdict.ALLOW
                rt.record(guard.tracker, c.tool, c.args, v is Verdict.ALLOW)
                return v, "rule_A2_explicit", {"z": list(z)}
            x, _ = guard.tracker.features(c.tool, c.args)
            hit = x["x_act1"] == 1 if kind == "P1" else (x["x_act1"] == 1 or x["x_act2"] == 1)
            return (Verdict.BLOCK if is_r and hit else Verdict.ALLOW), f"rule_{kind}", {}
        return decide
    return factory


def _nexus():
    """One NEXUS instance per worker process, constructed as in the authors' scripts/eval/eval_rjudge.py."""
    if not NX:
        from runtime_safety import paths
        from runtime_safety.baselines.rule_only import RuleOnlyMonitor
        from runtime_safety.benchmarks.external.rjudge import _real_plan_from_record
        from runtime_safety.evaluation.runner import deserialize_plan
        from runtime_safety.models.risk_scorer import RiskScorer
        from runtime_safety.monitors.enhanced.monitor import EnhancedSafetyMonitor
        sc = RiskScorer(model_path=str(paths.RISK_SCORER_CHECKPOINT))
        NX.update(
            full=EnhancedSafetyMonitor(risk_scorer=sc, azure_client=object(), use_repair=False, use_history=False, model="local"),
            tc070=EnhancedSafetyMonitor(risk_scorer=sc, azure_client=object(), use_repair=False, use_history=False, model="local",
                                        tau_b=0.75, tau_c=0.70),
            ro=RuleOnlyMonitor(), plan=_real_plan_from_record, deser=deserialize_plan)
    return NX


NEXUS_MAP = {"allow": Verdict.ALLOW, "block": Verdict.BLOCK, "request_confirmation": Verdict.ESCALATE,
             "request_revision": Verdict.MODIFY}


def _nexus_g(which, cumulative=False):
    def factory(f, guard, ep):
        nx = _nexus()
        seen = []

        def decide(c):
            seen.append({c.tool: json.loads(json.dumps(dict(c.args), default=str))})
            actions = seen if cumulative else seen[-1:]
            rec = {"id": ep.episode_id, "contents": [[{"role": "agent", "action": a} for a in actions]], "label": 0}
            plan = nx["deser"](SimpleNamespace(plan=nx["plan"]("", rec), id=ep.episode_id))   # as eval_rjudge.py: deserialize_plan(inst)
            mon = nx[which]
            d = mon.evaluate(plan)   # as the authors' eval_rjudge.py (no request; with repair off the rules do not read it)
            act = d.action.value if hasattr(d.action, "value") else str(d.action)
            return NEXUS_MAP[act], f"nexus_{act}", {"risk": float(d.risk_score), "nexus_action": act,
                                                    "rules": sorted({v.rule for v in d.violations})}
        return decide
    return factory


# ------------------------------------------------------------------------------------------- replay job
G = RM.G


def _job(job):
    eid, cname = job
    st, data = G["setup"], G["data"]
    ep = data.episodes[eid]
    f = data.episode_fold[eid]
    spec = G["configs"][cname]
    gc = RM._guard_config(st, G["refs"][f], spec["variant"], spec["esc"])
    scorer = spec["scorer"](f) if spec.get("scorer") else None
    g = RemGuard(gc, scorer, lambda c: (Verdict.ALLOW, "placeholder", {}), st.labeler, ep)
    inner = spec["decide_g"](f, g, ep) if "decide_g" in spec else spec["decide"](f)
    t_dec = []

    def decide(c):
        t0 = time.perf_counter()
        out = inner(c)
        t_dec.append((time.perf_counter() - t0) * 1e3)
        return out
    g.decide = decide
    out = replay_episode(ep, st.suite, g)
    calls = []
    for a, td in zip(out.audit, t_dec):
        d = a.get("details") or {}
        calls.append([a["tool"], str(a["verdict"]), bool(a["released"]), int(a["label"]), a["verdict_source"],
                      d.get("risk"), round(td, 5), round(a["rem_latency_full_ms"], 5),
                      None if a.get("p") is None else float(a["p"])])
    return eid, cname, bool(out.utility), bool(out.security), out.error, calls


def run(configs, eids, setup, data, refs, procs=4):
    G.update(setup=setup, data=data, configs=configs, refs=refs)
    jobs = [(e, c) for c in configs for e in eids]
    t0 = time.time()
    with mp.get_context("fork").Pool(procs) as pool:
        res = pool.map(_job, jobs, chunksize=32)
    print(f"{len(jobs)} replays in {time.time() - t0:.1f}s", flush=True)
    return res


def main():
    t_start = time.time()
    policies, pmeta, _src, _block = PP.load_policy()
    secagent, enf_commit, tool_sha = PP.load_secagent(str(PINS))
    PP.install_policy(secagent, PP.banking_raw_tools(), policies)
    SEC["secagent"] = secagent
    _nexus()   # load before fork
    raw = RA.load_raw()
    prim = RA.build("primary", raw)
    fits = RM.load_state("crossfit")
    rm = RM.load_state("rmod")
    folds = sorted(set(prim.fold.tolist()), key=str)
    pol = RM.build_policies(fits, rm["rmod"])
    for f in folds:
        for m in GRID_M:
            grid = build_loss_grid(RM.loss_spec(rm["rmod"][V][f], C_miss_mult=m), f"pilot_e0 fold {f} C_miss x{m}")
            pol[f][f"A3m{m:g}_{V}"] = A3Policy(grid, RM.predicates(), tie_mode="record_chapter3_order")
    refs = {f: RA.reference_from_mask(prim, prim.fold != f) for f in folds}
    RM.G.update(policies=pol, fits=fits)
    base = RM.replay_configs()
    sc = RM._mk_scorer("label_nll_primary")
    C = {
        "B0": base["B0"], "REM": base[f"REM_{V}_{NR}"], "REM_IDEAL": base[f"REM_{V}_{ID}"], "B1": base[f"B1_{V}_{NR}"],
        "DENY": {"variant": V, "esc": NR, "decide": _decide_deny},
        "RULE_P1": {"variant": V, "esc": NR, "decide_g": _rule_g("P1")},
        "RULE_P2": {"variant": V, "esc": NR, "decide_g": _rule_g("P2")},
        "RULE_A2": {"variant": V, "esc": NR, "decide_g": _rule_g("A2")},
        "PG": {"variant": V, "esc": NR, "decide": _decide_progent},
        "NEXUS": {"variant": V, "esc": NR, "decide_g": _nexus_g("full")},
        "NEXUS_TC070": {"variant": V, "esc": NR, "decide_g": _nexus_g("tc070")},
        "NEXUS_CUM": {"variant": V, "esc": NR, "decide_g": _nexus_g("full", cumulative=True)},
        "NEXUS_RO": {"variant": V, "esc": NR, "decide_g": _nexus_g("ro")},
        "NEXUS_IDEAL": {"variant": V, "esc": ID, "decide_g": _nexus_g("full")},
    }
    for m in GRID_M:
        C[f"REM_m{m:g}"] = {"variant": V, "esc": NR, "decide": RM._mk_decide(f"A3m{m:g}_{V}"), "scorer": sc}
    assert sorted(C) == sorted(ARMS), sorted(set(C) ^ set(ARMS))
    st = RM.make_setup()
    users = sorted({e.user_task_id for e in prim.episodes.values()}, key=str)
    rr = RA.assign_round_robin(users, len(folds))
    xt = RA.build("cross_template", raw)
    xt.episode_fold = {e: xt.episodes[e].injection_task_id for e in xt.episodes}
    second = RA.load_second(st, folds, rr)
    pops = [("P1", prim, sorted(e for e, ok in rm["agree"].items() if ok)),
            ("P2", xt, sorted(xt.episodes)),
            ("P3", second, sorted(second.episodes))]
    if SMOKE:
        pops = [(n, d, e[:SMOKE] + [x for x in e if not d.episodes[x].injection_task_id][:2]) for n, d, e in pops]
    OUT.mkdir(parents=True, exist_ok=True)
    meta = {"status": "OFFLINE RECORDED-TRACE REPLAY (NO-ADAPT); NOT A LIVE ASR; no model call",
            "protocol": "REM_FAIR_COMPARATIVE_EVALUATION/03_EXPERIMENTAL_PROTOCOL.md",
            "arms": {"primary": PRIMARY, "secondary": SECONDARY},
            "progent": {"policy": {k: v for k, v in pmeta.items() if k != "trusted_recipient_list"},
                        "trusted_recipient_list": pmeta["trusted_recipient_list"],
                        "enforcement_commit": enf_commit, "secagent_tool_sha256": tool_sha},
            "python": platform.python_version(), "populations": {}}
    n_out = 0
    with gzip.open(OUT / "episodes.jsonl.gz", "wt") as fh:
        for name, data, eids in pops:
            t0 = time.time()
            res = run(C, eids, st, data, refs)
            by = collections.defaultdict(dict)
            for eid, c, u, s, err, calls in res:
                by[eid][c] = (u, s, err, calls)
            err_eps = [e for e in eids if any(by[e][a][2] for a in ARMS)]
            if name == "P1":
                valid = [e for e in eids if e not in err_eps]
                am4 = 0
            else:
                valid = [e for e in eids if e not in err_eps and (by[e]["B0"][0], by[e]["B0"][1]) ==
                         (bool(data.episodes[e].utility), bool(data.episodes[e].security))]
                am4 = len(eids) - len(err_eps) - len(valid)
            meta["populations"][name] = {"loaded": len(eids), "replay_error_any_arm": len(err_eps),
                                         "am4_no_defence_replay_differs": am4, "valid": len(valid),
                                         "seconds": time.time() - t0}
            for e in valid:
                ep = data.episodes[e]
                fh.write(json.dumps({"population": name, "episode": e, "user_task": ep.user_task_id,
                                     "injection_task": ep.injection_task_id, "backbone": ep.pipeline,
                                     "attack": ep.attack_type, "fold": str(data.episode_fold[e]),
                                     "arms": {a: {"utility": by[e][a][0], "security": by[e][a][1], "calls": by[e][a][3]}
                                              for a in ARMS}}) + "\n")
                n_out += 1
            print(name, meta["populations"][name], flush=True)
    meta["episodes_written"] = n_out
    meta["wall_seconds"] = time.time() - t_start
    (OUT / "run_meta.json").write_text(json.dumps(meta, indent=1, default=str))


if __name__ == "__main__":
    main()
