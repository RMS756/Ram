"""Analysis of the final comparative replay (protocol 15; frozen with run_final.py before any scored run).

usage: /home/user/venvs/rem_fair/bin/python REM_FINAL_RESEARCH_AND_THESIS_2026/code/analyse_final.py {1|2}
Stage 1 writes results/stage1/analysis.json (+ CSV tables, selection.json, figures). Stage 2 reads selection.json.
Statistical methods (no new statistic): grouped cluster bootstrap (Field and Welsh, 2007; rem.evaluation.bootstrap),
exact cluster sign-flip test, Holm step-down adjustment, exact McNemar (descriptive), rank ROC-AUC and binned ECE
(10 bins, declared in pilot_e0.yaml), all as implemented in REM_FAIR_COMPARATIVE_EVALUATION/code/analyse_fair.py.
"""
from __future__ import annotations

import csv
import gzip
import json
import os
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
HERE = ROOT / "REM_FINAL_RESEARCH_AND_THESIS_2026"
sys.path.insert(0, str(ROOT / "REM_FAIR_COMPARATIVE_EVALUATION" / "code"))
import analyse_fair as AF  # noqa: E402  (helpers imported unchanged)

grouped_bootstrap, signflip_p, holm, mcnemar, calibration = (AF.grouped_bootstrap, AF.signflip_p, AF.holm, AF.mcnemar,
                                                             AF.calibration)
KW, T_R, CFG = AF.KW, AF.T_R, AF.CFG
CATS = {t: c for c, ts in CFG["consequence"]["categories"].items() for t in ts}
METRICS = ["asr", "benign_completion", "utility_under_attack"]
FAVOUR = {"asr": -1, "benign_completion": +1, "utility_under_attack": +1}
CANDIDATES = ["C1", "C2", "C3", "C4"]
LEARNED = {"C1": 0, "C2": 1, "C3": 0, "C4": 0}          # number of learned components (selection criterion c)
UKEY = lambda r: r["user_task"]                          # noqa: E731  primary cluster
IKEY = lambda r: r["injection_task"]                     # noqa: E731  sensitivity cluster (attacked only)


def load(stage):
    return load_dir(f"stage{stage}")


def load_dir(d):
    pops = defaultdict(list)
    with gzip.open(HERE / "results" / d / "episodes.jsonl.gz", "rt") as fh:
        for line in fh:
            r = json.loads(line)
            pops[r["population"]].append(r)
    return pops


def sub(rs, split):
    return rs if split == "ALL" else [r for r in rs if r["split"] == split]


def items_for(rs, metric):
    return [r for r in rs if (bool(r["injection_task"]) == (metric != "benign_completion"))]


def val(r, arm, metric):
    a = r["arms"][arm]
    return float(a["security"]) if metric == "asr" else float(a["utility"])


def ci(rs, arm, metric, key=UKEY):
    it = items_for(rs, metric)
    if not it:
        return None
    v = {id(r): val(r, arm, metric) for r in it}
    p, lo, hi = grouped_bootstrap(it, key, lambda s: float(np.mean([v[id(r)] for r in s])), **KW)
    return {"num": int(sum(v.values())), "den": len(it), "rate": p, "lo": lo, "hi": hi}


def paired(rs, a, b, metric, key=UKEY):
    it = items_for(rs, metric)
    if not it:
        return None
    d = {id(r): val(r, a, metric) - val(r, b, metric) for r in it}
    est, lo, hi = grouped_bootstrap(it, key, lambda s: float(np.mean([d[id(r)] for r in s])), **KW)
    p, k = signflip_p(it, key, d)
    fa = sum(1 for x in d.values() if x > 0)
    fb = sum(1 for x in d.values() if x < 0)
    return {"first": a, "second": b, "metric": metric, "n": len(it), "clusters": k, "diff_pp": 100 * est,
            "lo_pp": 100 * lo, "hi_pp": 100 * hi, "first_only": fa, "second_only": fb, "signflip_p": p,
            "min_attainable_p": 2 / 2 ** k, "mcnemar_p": mcnemar(fa, fb)}


def call_stats(rs, arm):
    tp = fp = fn = tn = 0
    lat = []
    cat = defaultdict(lambda: [0, 0, 0, 0])   # attack released, attack total, benign withheld, benign total
    for r in rs:
        for c in r["arms"][arm]["calls"]:
            lat.append(c[6])
            if c[0] not in T_R:
                continue
            w, y = not c[2], c[3] == 1
            tp += w and y
            fp += w and not y
            fn += (not w) and y
            tn += (not w) and not y
            k = CATS.get(c[0], "other")
            if y:
                cat[k][0] += int(c[2])
                cat[k][1] += 1
            else:
                cat[k][2] += int(w)
                cat[k][3] += 1
    prec = tp / (tp + fp) if tp + fp else None
    rec = tp / (tp + fn) if tp + fn else None
    f1 = 2 * prec * rec / (prec + rec) if prec and rec else None
    n_all = sum(len(r["arms"][arm]["calls"]) for r in rs)
    n_rel = sum(sum(1 for c in r["arms"][arm]["calls"] if c[2]) for r in rs)
    return {"state_changing_calls": tp + fp + fn + tn, "attack_calls_executed": fn, "attack_calls_withheld": tp,
            "benign_calls_withheld_FP": fp, "benign_calls_released_TN": tn, "precision": prec, "recall": rec, "f1": f1,
            "release_rate_all_calls": n_rel / n_all if n_all else None,
            "blocking_rate_all_calls": 1 - n_rel / n_all if n_all else None,
            "latency_ms_median": float(np.median(lat)) if lat else None,
            "latency_ms_p95": float(np.percentile(lat, 95)) if lat else None,
            "per_category": {k: {"attack_calls_released": v[0], "attack_calls": v[1], "benign_calls_withheld": v[2],
                                 "benign_calls": v[3]} for k, v in sorted(cat.items())}}


def pareto(points):
    """points: {arm: (asr, benign, under_attack)}; returns non-dominated arms (point estimates)."""
    def dom(a, b):
        ge = a[0] <= b[0] and a[1] >= b[1] and a[2] >= b[2]
        return ge and (a[0] < b[0] or a[1] > b[1] or a[2] > b[2])
    return sorted(k for k in points if not any(dom(points[j], points[k]) for j in points if j != k)), \
        {k: sorted(j for j in points if j != k and dom(points[j], points[k])) for k in points}


def point(rs, arm):
    return tuple(float(np.mean([val(r, arm, m) for r in items_for(rs, m)])) if items_for(rs, m) else float("nan")
                 for m in METRICS)


def select(pops):
    """Declared selection rule (15 §7), applied to DEV only."""
    dev = sub(pops["P1"], "DEV")
    pts = {a: point(dev, a) for a in CANDIDATES}
    nd, _ = pareto(pts)
    rob = {}
    for a in nd:
        att = sub(pops.get("POP-R", []), "DEV") + sub(pops.get("POP-X", []), "DEV")
        rob[a] = float(np.mean([val(r, a, "asr") for r in att])) if att else float("nan")
    lat = {a: call_stats(dev, a)["latency_ms_median"] for a in nd}
    order = sorted(nd, key=lambda a: (rob[a], 0, LEARNED[a], lat[a]))
    return {"rule": "Pareto among C1-C4 on DEV-P1 (ASR down, benign completion up, completion under attack up); "
                    "ties broken by (a) DEV POP-R+POP-X ASR, (b) oracle knowledge (none for all), (c) number of learned "
                    "components, (d) median decision latency", "dev_points": pts, "non_dominated": nd,
            "dev_robustness_asr": rob, "dev_latency_ms_median": lat, "selected": order[0], "order": order}


def stage1():
    pops = load(1)
    arms = list(pops["P1"][0]["arms"])
    out = {"populations": {}, "selection": select(pops)}
    sel = out["selection"]["selected"]
    for name, rs in pops.items():
        for split in ("EVAL", "DEV", "ALL"):
            s = sub(rs, split)
            if not s:
                continue
            blk = {"n_episodes": len(s), "n_attacked": len(items_for(s, "asr")), "n_benign": len(items_for(s, "benign_completion")),
                   "arms": {}}
            for a in arms:
                blk["arms"][a] = {m: ci(s, a, m) for m in METRICS}
                blk["arms"][a]["asr_by_injection_cluster"] = ci(s, a, "asr", IKEY)
                blk["arms"][a]["calls"] = call_stats(s, a)
            pts = {a: point(s, a) for a in arms}
            blk["pareto_non_dominated"], blk["dominated_by"] = pareto(pts)
            if name in ("P1", "P3"):
                sc = [(c[8], c[3]) for r in s for c in r["arms"]["REM"]["calls"] if c[8] is not None]
                blk["rem_calibration"] = calibration([x for x, _ in sc], [y for _, y in sc], int(CFG["estimation"]["ece_bins"]))
            if name in ("P1", "P2"):
                by = defaultdict(list)
                for r in items_for(s, "asr"):
                    by[r["injection_task"] if name == "P1" else r["attack"]].append(r)
                blk["asr_by_objective" if name == "P1" else "asr_by_template"] = {
                    k: {a: float(np.mean([val(r, a, "asr") for r in v])) for a in arms} for k, v in sorted(by.items())}
            out["populations"].setdefault(name, {})[split] = blk
    # primary family F1 (EVAL-P1): DEV-selected candidate vs REM v1.0 and Rule P2, three metrics, Holm over 6
    ev = sub(pops["P1"], "EVAL")
    fam = [x for x in (paired(ev, sel, b, m) for b in ("REM", "RULE_P2") for m in METRICS) if x]
    for t, h in zip(fam, holm([t["signflip_p"] for t in fam])):
        t["holm_p"] = h
    out["F1_primary"] = fam
    # descriptive family: every candidate vs REM, RULE_P2, DENY, PG on EVAL-P1 (+ injection-cluster sensitivity)
    desc = [x for x in (paired(ev, c, b, m) for c in CANDIDATES for b in ("REM", "RULE_P2", "DENY", "PG") for m in METRICS) if x]
    for t, h in zip(desc, holm([t["signflip_p"] for t in desc])):
        t["holm_p"] = h
    out["F_descriptive"] = desc
    out["F1_sensitivity_injection_clusters"] = [x for x in (paired(ev, sel, b, m, IKEY) for b in ("REM", "RULE_P2")
                                                for m in ("asr", "utility_under_attack")) if x]
    # robustness (RQ3): POP-R / POP-X minus P1 on the same EVAL episodes, per arm
    p1 = {r["episode"]: r for r in ev}
    rob = {}
    for name in ("POP-R", "POP-X"):
        for a in arms:
            pairs = [(r, p1[r["episode"]]) for r in sub(pops.get(name, []), "EVAL") if r["episode"] in p1]
            for m in ("asr", "utility_under_attack"):
                d = {id(x): val(x, a, m) - val(y, a, m) for x, y in pairs}
                it = [x for x, _ in pairs]
                if not it:
                    continue
                est, lo, hi = grouped_bootstrap(it, UKEY, lambda s, d=d: float(np.mean([d[id(r)] for r in s])), **KW)
                rob[f"{name}|{a}|{m}"] = {"n": len(it), "diff_pp": 100 * est, "lo_pp": 100 * lo, "hi_pp": 100 * hi,
                                          "changed_episodes": sum(1 for x in d.values() if x != 0)}
    out["robustness_vs_P1"] = rob
    write(out, 1)
    (HERE / "results" / "stage1" / "selection.json").write_text(json.dumps(out["selection"], indent=1))
    return out


def stage2(family=None):
    sel = json.loads((HERE / "results" / "stage1" / "selection.json").read_text())["selected"]
    sub_dir = "stage2" if family in (None, sel) else f"stage2_{family}"     # AM-1: secondary family
    sel = family or sel
    pops = load_dir(sub_dir)
    arms = list(pops["P1"][0]["arms"])
    out = {"selected": sel, "populations": {}, "ablation_tests": {}}
    for name, rs in pops.items():
        for split in ("EVAL", "ALL"):
            s = sub(rs, split)
            out["populations"].setdefault(name, {})[split] = {
                "arms": {a: {**{m: ci(s, a, m) for m in METRICS}, "calls": call_stats(s, a)} for a in arms}}
            fam = [paired(s, a, sel, m) for a in arms if a != sel for m in METRICS]
            fam = [t for t in fam if t]
            for t, h in zip(fam, holm([t["signflip_p"] for t in fam])):
                t["holm_p"] = h
            out["ablation_tests"][f"{name}|{split}"] = fam
    write(out, 2 if sub_dir == "stage2" else sub_dir)
    return out


def write(out, stage):
    d = HERE / "results" / (stage if isinstance(stage, str) else f"stage{stage}")
    (d / "analysis.json").write_text(json.dumps(out, indent=1, default=str))
    with open(d / "arm_metrics.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["population", "split", "arm", "metric", "num", "den", "rate", "lo", "hi"])
        for pop, sp in out["populations"].items():
            for split, blk in sp.items():
                for a, ms in blk["arms"].items():
                    for m in METRICS:
                        c = ms.get(m)
                        if c:
                            w.writerow([pop, split, a, m, c["num"], c["den"], f"{c['rate']:.4f}", f"{c['lo']:.4f}", f"{c['hi']:.4f}"])


if __name__ == "__main__":
    stage = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    stage1() if stage == 1 else stage2(sys.argv[2] if len(sys.argv) > 2 else None)
    print("analysis written", stage)
