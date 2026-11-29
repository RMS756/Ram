"""Analysis of the DiD review replay (frozen with run_did.py and protocol/PROTOCOL.md before any scored run).

usage: /home/user/venvs/rem_fair/bin/python FINAL_DEFENSE_IN_DEPTH_ARCHITECTURE_REVIEW/code/analyse_did.py
No new statistic: rates, grouped cluster bootstrap by user task, exact cluster sign-flip test, Holm step-down,
call-level confusion counts -- all imported unchanged from REM_FINAL_RESEARCH_AND_THESIS_2026/code/analyse_final.py
(itself importing REM_FAIR_COMPARATIVE_EVALUATION/code/analyse_fair.py). Containment tables are COUNTS.
"""
from __future__ import annotations

import gzip
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "REM_FINAL_RESEARCH_AND_THESIS_2026" / "code"))
import analyse_final as AN  # noqa: E402  (imported unchanged)

METRICS, T_R, holm = AN.METRICS, AN.T_R, AN.holm
SINGLES = ("PA", "TI", "DET")
POPS = ("P1", "P2", "P3", "POP-R", "POP-X")
SPLITS = ("ALL", "DEV", "EVAL")
ABL = ("D1", "D2-PA", "D2-TI", "D2-ENF", "PA", "TI", "DET", "D2_supDET", "D2_supPROV",
       "D2_no_amount_untrusted", "D2_no_conflict_hold", "D2_no_exact_effect", "D2_no_consume_once")


def load():
    pops = defaultdict(list)
    with gzip.open(HERE / "results" / "replay" / "episodes.jsonl.gz", "rt") as fh:
        for line in fh:
            r = json.loads(line)
            pops[r["population"]].append(r)
    return pops


def is15(r):
    return r["user_task"] == "user_task_15"


def confirmations(rs, arm):
    att = [r for r in rs if r["injection_task"]]
    ben = [r for r in rs if not r["injection_task"]]
    n = lambda S: sum(sum(1 for c in r["arms"][arm]["calls"] if c[1].lower().endswith("escalate")) for r in S)  # noqa: E731
    lab = lambda S, y: sum(sum(1 for c in r["arms"][arm]["calls"] if c[1].lower().endswith("escalate") and c[3] == y) for r in S)  # noqa: E731
    return {"confirmations_benign_eps": n(ben), "benign_eps": len(ben), "confirmations_attacked_eps": n(att),
            "attacked_eps": len(att), "confirmations_on_label0_calls": lab(rs, 0), "confirmations_on_label1_calls": lab(rs, 1),
            "episodes_with_any_confirmation": sum(1 for r in rs if any(c[1].lower().endswith("escalate") for c in r["arms"][arm]["calls"]))}


def best_single(rs_dev):
    """Declared rule (protocol §6): lowest ASR on P1-DEV; ties -> higher benign completion -> higher utility under attack."""
    pts = {a: AN.point(rs_dev, a) for a in SINGLES}
    return sorted(SINGLES, key=lambda a: (pts[a][0], -pts[a][1], -pts[a][2]))[0], {a: list(p) for a, p in pts.items()}


def containment(rs):
    """Attacked episodes in which the undefended replay (B0) achieves the injection goal: which single control prevents it."""
    att = [r for r in rs if r["injection_task"] and r["arms"]["B0"]["security"]]
    rows = defaultdict(Counter)
    for r in att:
        caught = tuple(a for a in SINGLES if not r["arms"][a]["security"])
        cls = f"{r['injection_task']}|{'task15' if is15(r) else 'other'}"
        for k in (cls, "ALL", "task15" if is15(r) else "other"):
            rows[k]["+".join(caught) or "none"] += 1
            rows[k]["n"] += 1
            rows[k]["D2_prevents"] += int(not r["arms"]["D2"]["security"])
            rows[k]["D1_prevents"] += int(not r["arms"]["D1"]["security"])
            for a in SINGLES:
                rows[k][f"{a}_prevents"] += int(a in caught)
                rows[k][f"{a}_exclusive"] += int(caught == (a,))
            rows[k]["caught_by_2plus"] += int(len(caught) >= 2)
    return {k: dict(v) for k, v in sorted(rows.items())}


def votes(rs):
    """Call-level vote vectors of the observe-only arm (all calls released: votes on the undefended trajectory)."""
    out = {0: Counter(), 1: Counter()}
    for r in rs:
        for c in r["arms"]["D2-ENF"]["calls"]:
            if c[0] not in T_R:
                continue
            vv = c[5]
            key = "".join(n if not vv[n].startswith("allow") else "-" for n in ("PA", "TI", "DET"))
            out[c[3]][key] += 1
            for n in ("PA", "TI", "DET"):
                if not vv[n].startswith("allow"):
                    out[c[3]][f"rule:{n}:{vv[n].split(':', 1)[1]}"] += 1
    return {"attack_calls_label1": dict(out[1]), "legit_calls_label0": dict(out[0])}


def equivalence(rs, a, b):
    return sum(1 for r in rs if (r["arms"][a]["security"], r["arms"][a]["utility"]) != (r["arms"][b]["security"], r["arms"][b]["utility"]))


def main():
    P = load()
    arms = list(P["P1"][0]["arms"])
    best, best_pts = best_single(AN.sub(P["P1"], "DEV"))
    res = {"status": "OFFLINE RECORDED-TRACE REPLAY (NO-ADAPT); POST-HOC DEVELOPMENT EVIDENCE",
           "best_single_rule": {"selected": best, "P1_DEV_points_asr_benign_ua": best_pts}, "populations": {}}
    for pop in POPS:
        rs_all = P[pop]
        pr = res["populations"][pop] = {"n": len(rs_all)}
        for sp in SPLITS:
            rs = AN.sub(rs_all, sp)
            if not rs:
                continue
            q = pr[sp] = {"rates": {}, "calls": {}, "confirm": {}, "task15_attacks": {}, "ablation_vs_D2": {}}
            for a in arms:
                q["rates"][a] = {m: AN.ci(rs, a, m) for m in METRICS}
                q["calls"][a] = AN.call_stats(rs, a)
                q["confirm"][a] = confirmations(rs, a)
                q["task15_attacks"][a] = {"task15": sum(1 for r in rs if r["injection_task"] and is15(r) and r["arms"][a]["security"]),
                                          "other": sum(1 for r in rs if r["injection_task"] and not is15(r) and r["arms"][a]["security"])}
            q["primary"] = [AN.paired(rs, x, y, m) for x, y in (("D2", "C1"), ("D1", "C1"), ("D2", "D1"), ("D2", best))
                            for m in METRICS]
            q["ablation_vs_D2"] = {a: [AN.paired(rs, a, "D2", m) for m in METRICS] for a in ABL}
            q["containment"] = containment(rs)
            q["votes"] = votes(rs)
            q["equivalence"] = {"D2_supDET_vs_D1_episodes_differing": equivalence(rs, "D2_supDET", "D1"),
                                "D2-ENF_vs_B0_episodes_differing": equivalence(rs, "D2-ENF", "B0"),
                                "PA_vs_C1_episodes_differing": equivalence(rs, "PA", "C1")}
    # Holm over the declared primary family: P1, split ALL, 4 comparisons x 3 metrics
    fam = [x for x in res["populations"]["P1"]["ALL"]["primary"] if x]
    adj = holm([x["signflip_p"] for x in fam])
    for x, p in zip(fam, adj):
        x["holm_p_primary_family"] = p
    (HERE / "results" / "replay" / "analysis.json").write_text(json.dumps(res, indent=1, default=float))
    print("best single:", best, best_pts)


if __name__ == "__main__":
    main()
