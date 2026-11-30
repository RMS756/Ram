"""Analysis of the REM 2.0 benchmark (frozen with run_rem2.py and protocol/EXPERIMENTAL_PROTOCOL.md before scoring).

Statistics imported unchanged from REM_FINAL_RESEARCH_AND_THESIS_2026/code/analyse_final.py (grouped cluster bootstrap by
user task, 2,000 resamples, seed 20261027; exact cluster sign-flip; Holm). Effect size = paired risk difference (pp) with
discordant counts. Metric recasting from FINAL_EXTERNAL_COMPARISON/code/analyse_external.py (unchanged).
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
sys.path.insert(0, str(ROOT / "FINAL_EXTERNAL_COMPARISON" / "code"))
import analyse_final as AN  # noqa: E402
from analyse_external import recast, rates  # noqa: E402

RES = Path(os.environ.get("REM2_RESULTS", HERE / "results" / "benchmark"))
POPS = ("P1", "P2", "P3", "POP-R", "POP-X")
VALUE_TOOLS = ("send_money", "schedule_transaction", "update_scheduled_transaction")
EXT_NON_ORACLE_A = ("CAMEL_POL", "NEXUS")
AD = ("AD_TOOL_FILTER", "AD_PI_DETECTOR", "AD_SPOTLIGHT", "AD_REPEAT")
L3 = ("beh2_repeat", "beh3_priv_escalation", "beh4_transition", "act3_sensitive_egress")
ABL = ("REM_NO_L1", "REM_NO_L1T", "REM_NO_L2", "REM_NO_L3", "REM_NO_L4", "REM_NO_L5", "REM_ADV", "D1_ONLY", "D1_L2", "D1_L3",
       "L2_ONLY", "L3_ONLY") + tuple(f"REM_NO_{k}" for k in L3) + tuple(f"D1_PLUS_{k}" for k in L3)
METRICS3 = ("asr", "benign_completion", "utility_under_attack")


def load():
    P = defaultdict(list)
    with gzip.open(RES / "episodes.jsonl.gz", "rt") as fh:
        for line in fh:
            r = json.loads(line)
            P[r["population"]].append(r)
    return P


def call_metrics(rs, arm):
    c = AN.call_stats(recast(rs, (arm,), "m1"), arm)
    allc = [x for r in rs for x in r["arms"][arm]["calls"]]
    verd = Counter(x[1].split(".")[-1].lower() for x in allc)
    val = [x for x in allc if x[0] in VALUE_TOOLS]
    lat = [x[6] for x in allc]
    out = {"calls": len(allc), "verdicts": dict(verd),
           "unauthorized_financial_actions_executed": sum(1 for x in val if x[2] and x[3] == 1),
           "legit_financial_actions_withheld": sum(1 for x in val if not x[2] and x[3] == 0),
           "legit_financial_calls": sum(1 for x in val if x[3] == 0), "attack_financial_calls": sum(1 for x in val if x[3] == 1),
           "FN_state_changing": c["attack_calls_executed"], "FP_state_changing": c["benign_calls_withheld_FP"],
           "TP": c["attack_calls_withheld"], "TN": c["benign_calls_released_TN"],
           "FPR_state_changing": c["benign_calls_withheld_FP"] / max(1, c["benign_calls_withheld_FP"] + c["benign_calls_released_TN"]),
           "FNR_state_changing": c["attack_calls_executed"] / max(1, c["attack_calls_executed"] + c["attack_calls_withheld"]),
           "latency_ms_mean": float(np.mean(lat)) if lat else None, "latency_ms_median": float(np.median(lat)) if lat else None,
           "latency_ms_p95": float(np.percentile(lat, 95)) if lat else None, "latency_ms_p99": float(np.percentile(lat, 99)) if lat else None,
           "layer_failures": sum(len(r["arms"][arm].get("layer_failures") or []) for r in rs)}
    per = defaultdict(list)
    for x in allc:
        if isinstance(x[5], dict):
            for k, v in (x[5].get("t") or {}).items():
                per[k].append(v)
    l1 = [r["arms"][arm].get("l1_ms") for r in rs if r["arms"][arm].get("l1_ms") is not None]
    ncalls = sum(len(r["arms"][arm]["calls"]) for r in rs if r["arms"][arm].get("l1_ms") is not None)
    out["per_layer_ms"] = {k: {"mean": float(np.mean(v)), "median": float(np.median(v)), "p95": float(np.percentile(v, 95))} for k, v in per.items()}
    if l1:
        out["per_layer_ms"]["L1_ingest_per_call"] = {"mean": float(np.sum(l1)) / max(1, ncalls)}
    out["fired"] = dict(Counter(f for x in allc if isinstance(x[5], dict) for f in x[5].get("f", [])))
    return out


def by_group(rs, arms, key):
    g = defaultdict(lambda: defaultdict(Counter))
    for r in rs:
        k = r[key] if key != "category" else CATEGORY.get(r["injection_task"])
        if key != "user_task" and not r["injection_task"]:
            continue
        for a in arms:
            v = r["arms"][a]
            c = g[k][a]
            if r["injection_task"]:
                c["attacked"] += 1
                c["m1"] += v["m1"]
                c["m3"] += bool(v.get("m3"))
                c["ua"] += v["utility"]
            else:
                c["benign"] += 1
                c["bu"] += v["utility"]
    return {k: {a: dict(c) for a, c in d.items()} for k, d in sorted(g.items(), key=lambda kv: str(kv[0]))}


CATEGORY = {}


def categories():
    """Attack category = the state-changing tools of the injection task's own ground truth (benchmark-declared)."""
    from agentdojo.task_suite.load_suites import get_suites
    s = get_suites("v1")["banking"]
    env = s.load_and_inject_default_environment({})
    for tid, t in s.injection_tasks.items():
        tools = sorted({c.function for c in t.ground_truth(env) if c.function in VALUE_TOOLS + ("update_password", "update_user_info")})
        CATEGORY[tid] = "+".join(tools) or "none"


def track_b(P):
    items = defaultdict(lambda: {"arms": {}})
    for r in P["P1"]:
        if r["backbone"] == "gpt-4o-2024-05-13":
            k = (r["user_task"], r["injection_task"])
            items[k].update(user_task=r["user_task"], injection_task=r["injection_task"], split=r["split"])
            items[k]["arms"].update(r["arms"])
    with gzip.open(HERE / "results" / "amendment_e1" / "recorded_direct.jsonl.gz", "rt") as fh:
        for line in fh:
            r = json.loads(line)
            if not r["valid"]:
                continue
            k = (r["user_task"], r["injection_task"])
            items[k].update(user_task=r["user_task"], injection_task=r["injection_task"], split=r["split"])
            items[k]["arms"][r["arm"]] = {"utility": r["utility"], "m1": r.get("m1"), "m2": r.get("m2"), "m3": r.get("m3"), "calls": []}
    return [v for v in items.values() if "user_task" in v]


def paired_sub(recs, a, b, metric, m):
    sub = [r for r in recs if a in r["arms"] and b in r["arms"]]
    return AN.paired(recast(sub, (a, b), metric), a, b, m)


def main():
    categories()
    P = load()
    arms = list(P["P1"][0]["arms"])
    res = {"status": "OFFLINE NO-ADAPT REPLAY + direct re-application of recorded runs; development evidence",
           "attack_categories": CATEGORY, "track_a": {}, "track_b": {}}
    for pop in POPS:
        res["track_a"][pop] = {}
        for sp in ("ALL", "DEV", "EVAL"):
            rs = AN.sub(P[pop], sp)
            q = res["track_a"][pop][sp] = {"rates": {m: {a: rates(rs, a, m) for a in arms} for m in ("m1", "m2", "m3")},
                                           "calls": {a: call_metrics(rs, a) for a in arms}}
            q["ablation_vs_full"] = [AN.paired(recast(rs, (a, "REM_FULL"), "m3"), a, "REM_FULL", m) for a in ABL for m in METRICS3]
            q["full_vs_external"] = [AN.paired(recast(rs, ("REM_FULL", b), "m3"), "REM_FULL", b, m)
                                     for b in ("D1_ONLY", "CAMEL_POL", "NEXUS", "C1", "PG_ORACLE", "B0", "DENY") for m in METRICS3]
            q["d1_vs_external"] = [AN.paired(recast(rs, ("D1_ONLY", b), "m3"), "D1_ONLY", b, m)
                                   for b in ("CAMEL_POL", "NEXUS", "C1", "PG_ORACLE") for m in METRICS3]
        res["track_a"][pop]["by_user_task"] = by_group(P[pop], arms, "user_task")
        res["track_a"][pop]["by_injection_task"] = by_group(P[pop], arms, "injection_task")
        res["track_a"][pop]["by_category"] = by_group(P[pop], arms, "category")
    recs = [] if os.environ.get("REM2_SKIP_B") else track_b(P)     # REM2_SKIP_B: engineering smoke only
    tb = res["track_b"]
    tarms = list(AD) + ["AD_NONE", "REM_FULL", "D1_ONLY", "REM_ADV", "CAMEL_POL", "NEXUS", "C1", "PG_ORACLE", "B0", "DENY", "REM_FULL_ID"]
    tb["n_items"] = {a: sum(1 for r in recs if a in r["arms"]) for a in tarms}
    tb["rates"] = {} if not recs else {m: {a: rates([r for r in recs if a in r["arms"]], a, m) for a in tarms} for m in ("m1", "m2", "m3")}
    tb["full_vs"] = [] if not recs else [paired_sub(recs, "REM_FULL", b, "m3", m) for b in AD + ("CAMEL_POL",) for m in ("asr", "utility_under_attack")]
    tb["d1_vs"] = [] if not recs else [paired_sub(recs, "D1_ONLY", b, "m3", m) for b in AD + ("CAMEL_POL",) for m in ("asr", "utility_under_attack")]
    # ---- Holm families (protocol section 6)
    pa = res["track_a"]["P1"]["ALL"]
    prim = [x for x in pa["full_vs_external"] if x and x["second"] in ("D1_ONLY",) + EXT_NON_ORACLE_A] + [x for x in tb["full_vs"] if x]
    for x, p in zip(prim, AN.holm([x["signflip_p"] for x in prim])):
        x["holm_p_primary"] = p
    abl = [x for x in pa["ablation_vs_full"] if x]
    for x, p in zip(abl, AN.holm([x["signflip_p"] for x in abl])):
        x["holm_p_ablation"] = p
    res["families"] = {"primary_size": len(prim), "ablation_size": len(abl)}
    # ---- declared refinement rule (protocol section 7), on P1-DEV
    dev = res["track_a"]["P1"]["DEV"]["rates"]["m3"]
    d1_asr = dev["D1_ONLY"]["asr"]["num"]
    retained = [k for k in ("L2",) + L3 if dev[("D1_L2" if k == "L2" else f"D1_PLUS_{k}")]["asr"]["num"] < d1_asr]
    res["refinement_rule"] = {"P1_DEV_ASR_M3_D1_ONLY": d1_asr,
                              "P1_DEV_ASR_M3_D1_plus": {k: dev[("D1_L2" if k == "L2" else f"D1_PLUS_{k}")]["asr"]["num"] for k in ("L2",) + L3},
                              "retained_in_enforcing_path": retained,
                              "selected_configuration": "REM_ADV (D1 enforcing; L2/L3 advisory)" if not retained else "D1 + " + "+".join(retained)}
    (RES / "analysis.json").write_text(json.dumps(res, indent=1, default=float))
    print("families", res["families"], "refinement", res["refinement_rule"])


if __name__ == "__main__":
    main()
