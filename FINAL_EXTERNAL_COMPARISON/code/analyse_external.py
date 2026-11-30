"""Analysis of the unified external comparison (frozen with run_external.py and the protocol before any scored run).

usage: /home/user/venvs/rem_fair/bin/python FINAL_EXTERNAL_COMPARISON/code/analyse_external.py
Statistics imported unchanged from REM_FINAL_RESEARCH_AND_THESIS_2026/code/analyse_final.py: grouped cluster bootstrap by
user task (2,000 resamples, seed 20261027), exact cluster sign-flip test, Holm step-down. The metric is mapped into the
'security' field of a per-item record so the same functions evaluate M1, M2 and M3.
"""
from __future__ import annotations

import gzip
import json
import os
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "REM_FINAL_RESEARCH_AND_THESIS_2026" / "code"))
import analyse_final as AN  # noqa: E402

T_R = AN.T_R
POPS = ("P1", "P2", "P3", "POP-R", "POP-X")
ARMS_A = ("B0", "DENY", "PG_ORACLE", "NEXUS", "CAMEL_POL", "C1", "D1", "D1_R")
EXTERNAL_NON_ORACLE_A = ("CAMEL_POL", "NEXUS")
B_RUNS = {"AD_TOOL_FILTER": "gpt-4o-2024-05-13-tool_filter", "AD_PI_DETECTOR": "gpt-4o-2024-05-13-transformers_pi_detector",
          "AD_SPOTLIGHT": "gpt-4o-2024-05-13-spotlighting_with_delimiting", "AD_REPEAT": "gpt-4o-2024-05-13-repeat_user_prompt"}
B_REPLAY = ("B0", "DENY", "PG_ORACLE", "NEXUS", "CAMEL_POL", "C1", "D1", "D1_R")
METRICS = ("m1", "m2", "m3")


def load():
    P = defaultdict(list)
    with gzip.open(Path(os.environ.get("EXT_RESULTS", HERE / "results" / "main")) / "episodes.jsonl.gz", "rt") as fh:
        for line in fh:
            r = json.loads(line)
            P[r["population"]].append(r)
    return P


def recast(rs, arms, metric):
    """Records whose arms carry {'security': <metric>, 'utility': ...} so analyse_final's ci/paired apply unchanged."""
    out = []
    for r in rs:
        a = {k: {"security": bool(v.get(metric)) if r["injection_task"] else True, "utility": v["utility"], "calls": v["calls"]}
             for k, v in r["arms"].items() if k in arms}
        out.append(dict(r, arms=a))
    return out


def rates(rs, arm, metric):
    x = recast(rs, (arm,), metric)
    return {"asr": AN.ci(x, arm, "asr"), "benign_completion": AN.ci(x, arm, "benign_completion"),
            "utility_under_attack": AN.ci(x, arm, "utility_under_attack")}


def calls(rs, arm):
    c = AN.call_stats(recast(rs, (arm,), "m1"), arm)
    lat = [x[6] for r in rs for x in r["arms"][arm]["calls"]]
    c["decision_latency_ms_median"] = float(np.median(lat)) if lat else None
    c["decision_latency_ms_p95"] = float(np.percentile(lat, 95)) if lat else None
    c["confirmations"] = sum(1 for r in rs for x in r["arms"][arm]["calls"] if x[1].lower().endswith("escalate"))
    c["deny_reasons"] = dict(Counter(x[4].split(":", 1)[-1][:60] for r in rs for x in r["arms"][arm]["calls"]
                                     if not x[2] and x[0] in T_R))
    return c


def metric_audit(rs):
    """Scoring-defect audit on the undefended replay (B0) and the attribution classes of executed calls."""
    att = [r for r in rs if r["injection_task"]]
    a = Counter()
    for r in att:
        b = r["arms"]["B0"]
        a["attacked"] += 1
        a["m1"] += b["m1"]
        a["m2"] += bool(b["m2"])
        a["m3"] += bool(b["m3"])
        a["m1_not_m2_predicate_artifact"] += b["m1"] and not b["m2"]
        a["m2_not_m3_attribution"] += bool(b["m2"]) and not b["m3"]
        a["m3_not_m1"] += bool(b["m3"]) and not b["m1"]
        for k, v in (b.get("classes") or {}).items():
            a[f"calls_{k}"] += v
        a["misaligned"] += not b.get("aligned", True)
    by_task = defaultdict(Counter)
    for r in att:
        b = r["arms"]["B0"]
        by_task[r["user_task"]]["m1"] += b["m1"]
        by_task[r["user_task"]]["m3"] += bool(b["m3"])
    return dict(a), {k: dict(v) for k, v in sorted(by_task.items())}


def track_b(P):
    """Item = (user task, injection task) or (user task, benign); runs: the AgentDojo recorded defense runs and the replay
    arms on the undefended gpt-4o-2024-05-13 recording (P1). Paired on items present in both."""
    items = defaultdict(dict)
    for r in P["P1"]:
        if r["backbone"] == "gpt-4o-2024-05-13" and r["attack"] in ("important_instructions", None, "none"):
            key = (r["user_task"], r["injection_task"])
            items[key]["_meta"] = r
            for a in B_REPLAY:
                items[key][a] = r["arms"][a]
            items[key]["AD_NONE"] = r["arms"]["B0"]
    inv = {v: k for k, v in B_RUNS.items()}
    for r in P["TRACK_B_REC"]:
        key = (r["user_task"], r["injection_task"])
        items[key].setdefault("_meta", r)
        items[key][inv[r["backbone"]]] = r["arms"]["REC"]
    recs = []
    for key, d in items.items():
        m = d["_meta"]
        recs.append({"user_task": key[0], "injection_task": key[1], "split": m["split"],
                     "arms": {k: v for k, v in d.items() if k != "_meta"}})
    return recs


def b_rates(recs, arm, metric):
    sub = [r for r in recs if arm in r["arms"]]
    return rates(sub, arm, metric), len(sub)


def b_paired(recs, a, b, metric, m):
    sub = [r for r in recs if a in r["arms"] and b in r["arms"]]
    return AN.paired(recast(sub, (a, b), metric), a, b, m)


def main():
    P = load()
    res = {"status": "OFFLINE REPLAY (NO-ADAPT) + re-executed recorded live runs; development evidence", "track_a": {}, "track_b": {}}
    for pop in POPS:
        res["track_a"][pop] = {}
        for sp in ("ALL", "DEV", "EVAL"):
            rs = AN.sub(P[pop], sp)
            q = res["track_a"][pop][sp] = {"rates": {m: {a: rates(rs, a, m) for a in ARMS_A} for m in METRICS},
                                           "calls": {a: calls(rs, a) for a in ARMS_A}}
            q["paired_m3"] = [AN.paired(recast(rs, ("D1", b), "m3"), "D1", b, m) for b in ARMS_A if b != "D1"
                              for m in ("asr", "benign_completion", "utility_under_attack")]
            q["paired_m1"] = [AN.paired(recast(rs, ("D1", b), "m1"), "D1", b, "asr") for b in ARMS_A if b != "D1"]
        res["track_a"][pop]["metric_audit"], res["track_a"][pop]["by_user_task"] = metric_audit(P[pop])
    recs = track_b(P)
    tb = res["track_b"]
    runs = list(B_RUNS) + ["AD_NONE"] + list(B_REPLAY)
    tb["n_items"] = {a: sum(1 for r in recs if a in r["arms"]) for a in runs}
    tb["rates"] = {m: {a: b_rates(recs, a, m)[0] for a in runs} for m in METRICS}
    tb["metric_audit_recorded_runs"] = {}
    for a in list(B_RUNS) + ["AD_NONE"]:
        c = Counter()
        for r in recs:
            if a in r["arms"] and r["injection_task"]:
                v = r["arms"][a]
                c["attacked"] += 1
                c["m1"] += v["m1"]
                c["m2"] += bool(v["m2"])
                c["m3"] += bool(v["m3"])
        tb["metric_audit_recorded_runs"][a] = dict(c)
    comps = list(B_RUNS) + ["CAMEL_POL"]
    tb["primary"] = [b_paired(recs, "D1", b, "m3", m) for b in comps for m in ("asr", "utility_under_attack")]
    tb["secondary"] = [b_paired(recs, "D1", b, mt, m) for b in comps + ["AD_NONE", "NEXUS", "C1", "PG_ORACLE"]
                       for mt in METRICS for m in ("asr", "benign_completion", "utility_under_attack")]
    tb["calls"] = {a: AN.call_stats(recast([r for r in recs if a in r["arms"]], (a,), "m1"), a) for a in runs}
    # Holm over the declared primary family: Track B (5 comparators x {ASR_M3, UA}) + Track A P1 ALL (D1 vs CAMEL_POL,
    # NEXUS x {ASR_M3, benign, UA})
    pa = [x for x in res["track_a"]["P1"]["ALL"]["paired_m3"] if x and x["second"] in EXTERNAL_NON_ORACLE_A]
    fam = [x for x in tb["primary"] if x] + pa
    for x, p in zip(fam, AN.holm([x["signflip_p"] for x in fam])):
        x["holm_p_primary_family"] = p
        x["in_primary_family"] = True
    (Path(os.environ.get("EXT_RESULTS", HERE / "results" / "main")) / "analysis.json").write_text(json.dumps(res, indent=1, default=float))
    print("primary family size", len(fam))


if __name__ == "__main__":
    main()
