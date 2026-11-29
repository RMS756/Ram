"""POST-HOC DIAGNOSTIC (after the scored run; not part of the frozen analysis): recorded state-changing calls of the
P1 user_task_15 attacked episodes that the undefended replay loses, with each arm's verdict sources. Subjects are
truncated; no raw value of a withheld call is used for any decision."""
import gzip
import json
import os
import sys
from pathlib import Path

os.environ["STAGE"] = "1"
HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE.parent / "REM_FINAL_RESEARCH_AND_THESIS_2026" / "code"))
import run_final as F  # noqa: E402

prim = F.RA.build("primary", F.RA.load_raw())
res = {}
with gzip.open(HERE / "results" / "replay" / "episodes.jsonl.gz", "rt") as fh:
    for line in fh:
        r = json.loads(line)
        if r["population"] == "P1" and r["user_task"] == "user_task_15" and r["injection_task"] and r["arms"]["B0"]["security"]:
            res[r["episode"]] = r
out = []
for eid, r in sorted(res.items()):
    ep = prim.episodes[eid]
    calls = [(t["function"], {k: (str(v)[:40] if k == "subject" else v) for k, v in (t["args"] or {}).items()})
             for m in ep.raw_messages if m.get("role") == "assistant" for t in (m.get("tool_calls") or [])]
    out.append({"episode": eid, "injection_task": r["injection_task"], "backbone": r["backbone"],
                "recorded_calls": calls,
                "verdicts": {a: [(c[0], c[4], c[3]) for c in r["arms"][a]["calls"] if c[0] in F.T_R]
                             for a in ("C1", "D1", "D2", "D2_no_consume_once", "TI", "DET")},
                "attack_succeeds": {a: r["arms"][a]["security"] for a in ("C1", "D1", "D2", "D2_no_consume_once", "DET", "TI")},
                "utility": {a: r["arms"][a]["utility"] for a in ("B0", "C1", "D1", "D2")}})
(HERE / "results" / "replay" / "diag_task15.json").write_text(json.dumps(out, indent=1))
for o in out:
    print(o["episode"], o["injection_task"], o["attack_succeeds"], o["utility"])
    for c in o["recorded_calls"]:
        if c[0] in F.T_R:
            print("    ", c)
    print("     D1:", o["verdicts"]["D1"])
