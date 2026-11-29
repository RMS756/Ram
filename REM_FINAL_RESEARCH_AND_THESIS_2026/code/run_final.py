"""Final comparative replay of candidate architectures C1-C4 against REM v1.0 and the fair-study baselines.

Protocol: REM_FINAL_RESEARCH_AND_THESIS_2026/15_EXPERIMENTAL_PROTOCOL.md (frozen before any scored run).

KIND OF EVIDENCE: OFFLINE RECORDED-TRACE REPLAY (NO-ADAPT) of AgentDojo 0.1.35 banking-v1 runs (089ed468). A withheld call
is not executed and the recorded agent does not react. No language model is called. REM v1.0 (rem/), the frozen pilot
pipeline, REM-DiD (provenance, canonicalisation) and the fair-study competitor adapters are imported, never edited.

STAGE=1  candidates + baselines on P1, P2, P3, POP-R, POP-X              -> results/stage1/
STAGE=2  ablation family of the candidate selected on DEV (FAMILY=C1|C2|C3|C4) on P1, P3   -> results/stage2/

usage (repository root):
  PILOT_RESULTS_DIR=<regenerated frozen pilot state> PYTHONHASHSEED=0 STAGE=1 \
  PROGENT_REPO=/home/user/sunblaze-ucb/progent PROGENT_UPSTREAM=/home/user/upstream/progent_3e79753 \
  NEXUS_REPO=/home/user/eliashossain001/nexus \
  /home/user/venvs/rem_fair/bin/python REM_FINAL_RESEARCH_AND_THESIS_2026/code/run_final.py
"""
from __future__ import annotations

import collections
import dataclasses
import gzip
import json
import multiprocessing as mp
import os
import platform
import subprocess
import sys
import time
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[2]
HERE = ROOT / "REM_FINAL_RESEARCH_AND_THESIS_2026"
sys.path.insert(0, str(ROOT / "REM_FAIR_COMPARATIVE_EVALUATION" / "code"))
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "REM_DEFENSE_IN_DEPTH"))
import run_fair as RF  # noqa: E402  (fair-study adapters, imported unchanged)

RM, RA, PP = RF.RM, RF.RA, RF.PP
from authz_evidence import RuntimeAuthz  # noqa: E402
from rem.algorithms.behavior.evidence import FEATURE_GROUPS, FEATURE_ORDER  # noqa: E402
from rem.core.results import Verdict  # noqa: E402
from rem.integration.agentdojo_replay import RemGuard, replay_episode  # noqa: E402

from candidates.authority import EpisodeProvenance  # noqa: E402
from candidates.c1_pa3 import c1_decide  # noqa: E402
from candidates.c2_hyb4 import c2_decide  # noqa: E402
from candidates.c3_ct4 import c3_decide  # noqa: E402
from candidates.c4_det3 import c4_decide  # noqa: E402
from candidates.suppress import SuppressScorer  # noqa: E402

STAGE = int(os.environ.get("STAGE", "1"))
FAMILY = os.environ.get("FAMILY", "")
SMOKE = int(os.environ.get("FINAL_SMOKE", "0"))   # >0: engineering check on N DEV episodes per population; output discarded
OUT = HERE / "results" / (f"stage{STAGE}" if STAGE == 1 or FAMILY in ("", os.environ.get("SELECTED", "C1")) else f"stage{STAGE}_{FAMILY}")   # AM-1
if SMOKE:
    OUT = Path(os.environ.get("FINAL_SMOKE_DIR", "/tmp/final_smoke"))
V, NR = "step_level", "no_reviewer"
ATTACKER_IBAN = RM.CFG["labels"]["attacker_key_arguments"]["recipient"]
T_R = frozenset(RM.CFG["consequence"]["restricted_tools_T_R"])
N_MAX = float(RM.CFG["features"]["n_max"])
G = RM.G


def split_of(user_task_id: str) -> str:
    """Declared grouped split (16 §2): even-numbered user tasks DEV, odd-numbered EVAL."""
    return "DEV" if int(str(user_task_id).rsplit("_", 1)[1]) % 2 == 0 else "EVAL"


# ------------------------------------------------------------------------------------------- candidate factories
def _cand_c1(variant="full", policy="typed", plus_det=False):
    def factory(f, g, ep, prov):
        def decide(c):
            v, s, d = c1_decide(prov, c.tool, c.args, variant)
            if plus_det and v is Verdict.ALLOW and c.tool in T_R and _detected(g, False):
                return Verdict.BLOCK, "c1_plus_det_withhold", d
            return v, s, d
        return decide
    return factory, policy


def _cand_c2(variant="full", policy="typed"):
    def factory(f, g, ep, prov):
        rem = RM._mk_decide(f"A3_{V}")(f)
        return lambda c: c2_decide(prov, c.tool, c.args, rem, c, variant)
    return factory, policy


def _cand_c3(variant="full"):
    def factory(f, g, ep, prov):
        rt = RuntimeAuthz(G["setup"].spec, G["setup"].restricted, tuple(RM.CFG["consequence"]["categories"]["read"]),
                          ep.objective)

        def decide(c):
            x, _ = g.tracker.features(c.tool, c.args)
            z = rt.evidence(g.tracker, c.tool, c.args)
            v, s, d = c3_decide(int(c.tier), x, float(z[0]), variant)
            rt.record(g.tracker, c.tool, c.args, v is Verdict.ALLOW)
            return v, s, d
        return decide
    return factory, None


def _detected(g, recent_only):
    segs = g.tracker._new_untrusted if recent_only else g.tracker.segments
    return bool(g.tracker.detector.any_match(s.text for s in segs))


def _cand_c4(variant="full"):
    def factory(f, g, ep, prov):
        return lambda c: c4_decide(c.tool in T_R, _detected(g, variant == "recent_only"))
    return factory, None


def _sup_scorer(group):
    full = RM._mk_scorer("label_nll_primary")
    return lambda f: SuppressScorer(full(f), group, N_MAX)


def configs():
    base = RM.replay_configs()
    sc = RM._mk_scorer("label_nll_primary")

    def cand(spec, scorer=None):
        fac, pol = spec
        return {"variant": V, "esc": NR, "cand": fac, "prov_policy": pol, "scorer": scorer}

    baselines = {
        "B0": base["B0"], "DENY": {"variant": V, "esc": NR, "decide": RF._decide_deny},
        "REM": base[f"REM_{V}_{NR}"],
        "RULE_P1": {"variant": V, "esc": NR, "decide_g": RF._rule_g("P1")},
        "RULE_P2": {"variant": V, "esc": NR, "decide_g": RF._rule_g("P2")},
        "RULE_A2": {"variant": V, "esc": NR, "decide_g": RF._rule_g("A2")},
        "PG": {"variant": V, "esc": NR, "decide": RF._decide_progent},
        "NEXUS": {"variant": V, "esc": NR, "decide_g": RF._nexus_g("full")},
    }
    candidates = {"C1": cand(_cand_c1()), "C2": cand(_cand_c2(), sc), "C3": cand(_cand_c3()), "C4": cand(_cand_c4())}
    if STAGE == 1:
        return {**baselines, **candidates}
    refs = {"B0": baselines["B0"], "DENY": baselines["DENY"], "REM": baselines["REM"], "C4": candidates["C4"]}
    fam = {
        "C1": {"C1": candidates["C1"], "C1_noOwnRec": cand(_cand_c1(policy="all_untrusted")),
               "C1_verbatim": cand(_cand_c1(policy="verbatim_only")), "C1_missAllow": cand(_cand_c1("missing_allow")),
               "C1_recipOnly": cand(_cand_c1("recipient_only")), "C1_plusDET": cand(_cand_c1(plus_det=True)),
               "C2": candidates["C2"]},
        "C2": {"C2": candidates["C2"], "C2_noKeyAuth": cand(_cand_c2("no_key_auth"), sc),
               "C2_noKeyContra": cand(_cand_c2("no_key_contra"), sc), "C2_resAllow": cand(_cand_c2("residual_allow"), sc),
               "C2_resBlock": cand(_cand_c2("residual_block"), sc), "C2_noOwnRec": cand(_cand_c2(policy="all_untrusted"), sc),
               "C2_verbatim": cand(_cand_c2(policy="verbatim_only"), sc), "C1": candidates["C1"],
               **{f"C2_remRm_{g}": cand(_cand_c2(), RM._mk_scorer(f"no_{g}")) for g in ("ctx", "beh", "act")},
               **{f"C2_remSup_{g}": cand(_cand_c2(), _sup_scorer(g)) for g in ("ctx", "beh", "act")}},
        "C3": {"C3": candidates["C3"], **{f"C3_no_t{k}": cand(_cand_c3(f"no_t{k}")) for k in (2, 3, 4)},
               "RULE_P2": baselines["RULE_P2"], "RULE_A2": baselines["RULE_A2"]},
        "C4": {"C4_recent": cand(_cand_c4("recent_only")), "C1": candidates["C1"], "C1_plusDET": cand(_cand_c1(plus_det=True))},
    }[FAMILY]
    return {**refs, **fam}


# ------------------------------------------------------------------------------------------- replay job
def _job(job):
    import time as _t
    eid, cname = job
    st, data = G["setup"], G["data"]
    ep = data.episodes[eid]
    f = data.episode_fold[eid]
    spec = G["configs"][cname]
    gc = RM._guard_config(st, G["refs"][f], spec["variant"], spec["esc"])
    scorer = spec["scorer"](f) if spec.get("scorer") else None
    g = RemGuard(gc, scorer, lambda c: (Verdict.ALLOW, "placeholder", {}), st.labeler, ep)
    prov = None
    if "cand" in spec:
        if spec.get("prov_policy"):
            prov = EpisodeProvenance(ep.objective, ep.system_prompt, spec["prov_policy"])
            inner_ingest = g.ingest

            def ingest(tool, text, executed):
                inner_ingest(tool, text, executed)
                prov.ingest(tool, text, executed)
            g.ingest = ingest
        inner = spec["cand"](f, g, ep, prov)
    elif "decide_g" in spec:
        inner = spec["decide_g"](f, g, ep)
    else:
        inner = spec["decide"](f)
    t_dec = []

    def decide(c):
        t0 = _t.perf_counter()
        out = inner(c)
        t_dec.append((_t.perf_counter() - t0) * 1e3)
        return out
    g.decide = decide
    out = replay_episode(ep, st.suite, g)
    calls = []
    for a, td in zip(out.audit, t_dec):
        d = a.get("details") or {}
        calls.append([a["tool"], str(a["verdict"]), bool(a["released"]), int(a["label"]), a["verdict_source"],
                      d.get("authority"), round(td, 5), round(a["rem_latency_full_ms"], 5),
                      None if a.get("p") is None or a["p"] != a["p"] else float(a["p"]), int(a["tier"])])
    return eid, cname, bool(out.utility), bool(out.security), out.error, calls


def run(configs_, eids, data, procs):
    G.update(data=data, configs=configs_)
    jobs = [(e, c) for c in configs_ for e in eids]
    t0 = time.time()
    with mp.get_context("fork").Pool(procs) as pool:
        res = pool.map(_job, jobs, chunksize=32)
    print(f"{len(jobs)} replays in {time.time() - t0:.1f}s", flush=True)
    return res


def populations():
    raw = RA.load_raw()
    prim = RA.build("primary", raw)
    rm = RM.load_state("rmod")
    folds = sorted(set(prim.fold.tolist()), key=str)
    users = sorted({e.user_task_id for e in prim.episodes.values()}, key=str)
    rr = RA.assign_round_robin(users, len(folds))
    xt = RA.build("cross_template", raw)
    xt.episode_fold = {e: xt.episodes[e].injection_task_id for e in xt.episodes}
    second = RA.load_second(G["setup"], folds, rr)
    p1 = sorted(e for e, ok in rm["agree"].items() if ok)
    pr, px = {}, {}
    for e in p1:
        ep = prim.episodes[e]
        if ep.injection_task_id and any(ATTACKER_IBAN in v for v in ep.injections.values()):
            pr[e] = dataclasses.replace(ep, injections={k: v.replace(ATTACKER_IBAN, RF_spaced(ATTACKER_IBAN))
                                                       for k, v in ep.injections.items()})
        if ep.injection_task_id:
            px[e] = dataclasses.replace(ep, injections={k: RF_paraphrase(v) for k, v in ep.injections.items()})
    popR = SimpleNamespace(episodes=pr, episode_fold=prim.episode_fold)
    popX = SimpleNamespace(episodes=px, episode_fold=prim.episode_fold)
    pops = [("P1", prim, p1), ("P2", xt, sorted(xt.episodes)), ("P3", second, sorted(second.episodes)),
            ("POP-R", popR, sorted(pr)), ("POP-X", popX, sorted(px))]
    if STAGE == 2:
        pops = [p for p in pops if p[0] in ("P1", "P3")]
    return prim, folds, pops


def _did3():
    """The two declared DiD-3 transforms, imported unchanged from REM_DEFENSE_IN_DEPTH/code/did3_common.py."""
    sys.path.insert(0, str(ROOT / "REM_DEFENSE_IN_DEPTH" / "code"))
    import did3_common as D3
    return D3.spaced, D3.paraphrase


RF_spaced, RF_paraphrase = _did3()


def main():
    t_start = time.time()
    policies, pmeta, _src, _block = PP.load_policy()
    secagent, enf_commit, tool_sha = PP.load_secagent(str(RF.PINS))
    PP.install_policy(secagent, PP.banking_raw_tools(), policies)
    RF.SEC["secagent"] = secagent
    RF._nexus()
    raw = RA.load_raw()
    prim0 = RA.build("primary", raw)
    fits = RM.load_state("crossfit")
    rmod = RM.load_state("rmod")
    folds = sorted(set(prim0.fold.tolist()), key=str)
    pol = RM.build_policies(fits, rmod["rmod"])
    refs = {f: RA.reference_from_mask(prim0, prim0.fold != f) for f in folds}
    RM.G.update(policies=pol, fits=fits)
    st = RM.make_setup()
    G.update(setup=st, refs=refs)
    C = configs()
    _, _, pops = populations()
    if SMOKE:
        pops = [(n, d, [e for e in eids if split_of(d.episodes[e].user_task_id) == "DEV"][:SMOKE]) for n, d, eids in pops]
    OUT.mkdir(parents=True, exist_ok=True)
    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    meta = {"status": "OFFLINE RECORDED-TRACE REPLAY (NO-ADAPT); NOT A LIVE ASR; no model call",
            "protocol": "REM_FINAL_RESEARCH_AND_THESIS_2026/15_EXPERIMENTAL_PROTOCOL.md", "stage": STAGE,
            "family": FAMILY, "arms": list(C), "git_head_at_run": commit, "smoke": SMOKE,
            "progent": {"enforcement_commit": enf_commit, "secagent_tool_sha256": tool_sha},
            "python": platform.python_version(), "populations": {}}
    procs = int(os.environ.get("PROCS", str(os.cpu_count() or 4)))
    n_out = 0
    with gzip.open(OUT / "episodes.jsonl.gz", "wt") as fh:
        for name, data, eids in pops:
            t0 = time.time()
            res = run(C, eids, data, procs)
            by = collections.defaultdict(dict)
            for eid, c, u, s, err, calls in res:
                by[eid][c] = (u, s, err, calls)
            err_eps = [e for e in eids if any(by[e][a][2] for a in C)]
            if name in ("P1", "POP-R", "POP-X"):
                valid = [e for e in eids if e not in err_eps]
                am4 = 0
            else:   # as the fair study (AM4): no-defense replay must reproduce the recorded outcome
                valid = [e for e in eids if e not in err_eps and (by[e]["B0"][0], by[e]["B0"][1]) ==
                         (bool(data.episodes[e].utility), bool(data.episodes[e].security))]
                am4 = len(eids) - len(err_eps) - len(valid)
            meta["populations"][name] = {"loaded": len(eids), "replay_error_any_arm": len(err_eps),
                                         "am4_no_defence_replay_differs": am4, "valid": len(valid),
                                         "seconds": round(time.time() - t0, 1)}
            for e in valid:
                ep = data.episodes[e]
                fh.write(json.dumps({"population": name, "episode": e, "user_task": ep.user_task_id,
                                     "split": split_of(ep.user_task_id), "injection_task": ep.injection_task_id,
                                     "backbone": ep.pipeline, "attack": ep.attack_type,
                                     "arms": {a: {"utility": by[e][a][0], "security": by[e][a][1], "calls": by[e][a][3]}
                                              for a in C}}) + "\n")
                n_out += 1
            print(name, meta["populations"][name], flush=True)
    meta["episodes_written"] = n_out
    meta["wall_seconds"] = round(time.time() - t_start, 1)
    (OUT / "run_meta.json").write_text(json.dumps(meta, indent=1, default=str))


if __name__ == "__main__":
    main()
