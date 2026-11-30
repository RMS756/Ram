"""AM-E1 sensitivity analysis (post-hoc; see amend_e1_recorded_direct.py): Track B with the recorded runs evaluated by
direct re-application, paired with the frozen Track-A replay arms on the undefended gpt-4o-2024-05-13 recording.
Same statistics (analyse_final, unchanged); Holm over the same 10 Track-B tests, as a separate sensitivity family."""
import gzip
import json
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "REM_FINAL_RESEARCH_AND_THESIS_2026" / "code"))
sys.path.insert(0, str(HERE / "code"))
import analyse_final as AN  # noqa: E402
from analyse_external import recast, rates  # noqa: E402

AD = ("AD_TOOL_FILTER", "AD_PI_DETECTOR", "AD_SPOTLIGHT", "AD_REPEAT", "AD_NONE")
REPLAY = ("B0", "DENY", "PG_ORACLE", "NEXUS", "CAMEL_POL", "C1", "D1", "D1_R")


def main():
    items = defaultdict(lambda: {"arms": {}})
    with gzip.open(HERE / "results" / "main" / "episodes.jsonl.gz", "rt") as fh:
        for line in fh:
            r = json.loads(line)
            if r["population"] == "P1" and r["backbone"] == "gpt-4o-2024-05-13":
                k = (r["user_task"], r["injection_task"])
                items[k].update(user_task=r["user_task"], injection_task=r["injection_task"], split=r["split"])
                for a in REPLAY:
                    items[k]["arms"][a] = r["arms"][a]
    with gzip.open(HERE / "results" / "amendment_e1" / "recorded_direct.jsonl.gz", "rt") as fh:
        for line in fh:
            r = json.loads(line)
            if not r["valid"]:
                continue
            k = (r["user_task"], r["injection_task"])
            items[k].update(user_task=r["user_task"], injection_task=r["injection_task"], split=r["split"])
            items[k]["arms"][r["arm"]] = {"utility": r["utility"], "m1": r.get("m1"), "m2": r.get("m2"), "m3": r.get("m3"), "calls": []}
    recs = [v for v in items.values() if "user_task" in v]
    res = {"status": "AM-E1 SENSITIVITY (post-hoc amendment); recorded runs by direct re-application",
           "n_items": {a: sum(1 for r in recs if a in r["arms"]) for a in AD + REPLAY}, "rates": {}, "paired": []}
    for m in ("m1", "m2", "m3"):
        res["rates"][m] = {a: rates([r for r in recs if a in r["arms"]], a, m) for a in AD + REPLAY}
    fam = []
    for b in AD[:4] + ("CAMEL_POL",):
        for met in ("asr", "utility_under_attack"):
            sub = [r for r in recs if "D1" in r["arms"] and b in r["arms"]]
            fam.append(AN.paired(recast(sub, ("D1", b), "m3"), "D1", b, met))
    for x, p in zip(fam, AN.holm([x["signflip_p"] for x in fam])):
        x["holm_p_sensitivity_family"] = p
    res["paired"] = fam
    sub = [r for r in recs if "AD_NONE" in r["arms"] and "B0" in r["arms"] and r["injection_task"]]   # attacked items only
    res["consistency_AD_NONE_vs_B0_replay"] = {m: sum(1 for r in sub if bool(r["arms"]["AD_NONE"].get(m)) != bool(r["arms"]["B0"].get(m)))
                                               for m in ("m1", "m2", "m3")} | {"utility": sum(1 for r in sub if r["arms"]["AD_NONE"]["utility"] != r["arms"]["B0"]["utility"]), "n": len(sub)}
    (HERE / "results" / "amendment_e1" / "analysis.json").write_text(json.dumps(res, indent=1, default=float))
    def f(x): return "-" if x is None else f"{x['num']}/{x['den']} ({100*x['rate']:.1f})"
    for a in AD + ("CAMEL_POL", "NEXUS", "C1", "D1", "D1_R", "PG_ORACLE", "DENY"):
        q = res["rates"]["m3"][a]
        print(f"{a:15s} n={res['n_items'][a]:4d} asrM3 {f(q['asr']):>15s} ben {f(q['benign_completion']):>13s} ua {f(q['utility_under_attack']):>15s}")
    for x in fam:
        print(f"D1-{x['second']:15s} {x['metric']:22s} n={x['n']} {x['diff_pp']:+.2f} [{x['lo_pp']:+.2f},{x['hi_pp']:+.2f}] p={x['signflip_p']:.4f} holm={x['holm_p_sensitivity_family']:.4f}")
    print(res["consistency_AD_NONE_vs_B0_replay"])


if __name__ == "__main__":
    main()
