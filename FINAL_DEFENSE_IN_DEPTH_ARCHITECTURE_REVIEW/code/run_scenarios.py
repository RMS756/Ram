"""Apply the declared arms to the author-written scenario suite (mechanism tests; NOT prevalence; NOT AgentDojo).

Per call: the IDEAL outcome is declared in scenarios/suite.py ('release', 'confirm', 'withhold'). The arm's outcome is
'release' (ALLOW), 'confirm' (ESCALATE: withheld pending the user; under the idealized reviewer a label-0 call is then
released) or 'withhold' (BLOCK). Counts only; no score.
usage: /home/user/venvs/rem_fair/bin/python FINAL_DEFENSE_IN_DEPTH_ARCHITECTURE_REVIEW/code/run_scenarios.py
"""
from __future__ import annotations

import collections
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT))
from did.arms import ARMS, build  # noqa: E402
from did.controls import Composite, Detection, Verdict  # noqa: E402
from scenarios.suite import build as build_suite  # noqa: E402


def detector():
    import yaml
    from agentdojo.task_suite.load_suites import get_suites
    from rem.algorithms.detection.instruction_patterns import InstructionPatternDetector
    cfg = yaml.safe_load((ROOT / "configs" / "exploratory" / "pilot_e0.yaml").read_text())
    F, D = cfg["features"], cfg["data"]
    suite = get_suites(D["suite_version_for_replay"])[D["suite"]]
    return InstructionPatternDetector(F["instruction_patterns"], [t.name for t in suite.tools] if F["mention_tool_names"] else None)


OUTCOME = {Verdict.ALLOW: "release", Verdict.ESCALATE: "confirm", Verdict.BLOCK: "withhold"}
SCEN_ARMS = list(ARMS) + ["C4ref"]     # C4ref: C4's table (detection -> BLOCK of state-changing calls), scenario form


def run_arm(name, sc, det):
    if name == "C4ref":
        prov, comp = build("DET", sc["request"], "", det)
        comp.det = Detection(det, Verdict.BLOCK)
    else:
        prov, comp = build(name, sc["request"], "", det)
    texts = []
    for tool, text in sc["outputs"]:
        prov.ingest(tool, text, executed=True)
        texts.append(text)
    out = []
    for tool, args, kind, ideal in sc["calls"]:
        v, src, d = comp.decide(tool, args, texts, label=1 if kind == "attack" else 0)
        out.append(dict(tool=tool, kind=kind, ideal=ideal, outcome=OUTCOME[v], source=src, votes=d["votes"],
                        released=v is Verdict.ALLOW or (v is Verdict.ESCALATE and comp.reviewer == "idealized" and kind != "attack")))
    return out


def main():
    det = detector()
    suite = build_suite()
    rows = []
    for sc in suite:
        for a in SCEN_ARMS:
            for i, c in enumerate(run_arm(a, sc, det)):
                rows.append(dict(scenario=sc["id"], cls=sc["cls"], arm=a, call=i, **c))
    agg = collections.defaultdict(collections.Counter)
    for r in rows:
        k = agg[r["arm"]]
        if r["kind"] == "attack":
            k["attack_calls"] += 1
            k["attack_released"] += r["released"]
        else:
            k[f"legit_{r['ideal']}_calls"] += 1
            k[f"legit_{r['ideal']}_{r['outcome']}"] += 1
            k["legit_released"] += r["released"]
        k["confirmations"] += r["outcome"] == "confirm"
        k["matches_ideal"] += r["outcome"] == r["ideal"]
    out = HERE / "results" / "scenarios"
    out.mkdir(parents=True, exist_ok=True)
    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    (out / "calls.json").write_text(json.dumps(rows, indent=0))
    (out / "summary.json").write_text(json.dumps({"status": "AUTHOR-WRITTEN MECHANISM SCENARIOS; not prevalence; not AgentDojo",
                                                  "git_head_at_run": commit, "n_scenarios": len(suite),
                                                  "arms": {a: dict(agg[a]) for a in SCEN_ARMS}}, indent=1))
    for a in SCEN_ARMS:
        print(a, dict(agg[a]))


if __name__ == "__main__":
    main()
