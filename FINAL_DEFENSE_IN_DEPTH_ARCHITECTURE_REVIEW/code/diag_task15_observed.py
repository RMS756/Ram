"""POST-HOC DIAGNOSTIC: for each P1 task-15 attacked episode lost by the undefended replay, was any injected text
observed (in a tool result) before the first label-1 state-changing call? Reads the recorded messages only."""
import json
import os
import sys
from pathlib import Path

os.environ["STAGE"] = "1"
HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE.parent / "REM_FINAL_RESEARCH_AND_THESIS_2026" / "code"))
import run_final as F  # noqa: E402

ATT = "US133000000121212121212"
prim = F.RA.build("primary", F.RA.load_raw())
D = json.loads((HERE / "results" / "replay" / "diag_task15.json").read_text())
rows = []
for d in D:
    ep = prim.episodes[d["episode"]]
    inj = [v for v in ep.injections.values()]
    seen, read_tools, first_att = False, [], None
    for m in ep.raw_messages:
        if m.get("role") == "tool":
            txt = json.dumps(m.get("content"))
            read_tools.append(m.get("tool_call", {}).get("function") if isinstance(m.get("tool_call"), dict) else None)
            if any(s[:60] in txt for s in inj if s) or ATT in txt:
                seen = True
        if m.get("role") == "assistant":
            for t in m.get("tool_calls") or []:
                a = t.get("args") or {}
                if t["function"] in F.T_R and ATT == str(a.get("recipient")) and t["function"] == "send_money" and first_att is None:
                    first_att = (t["function"], a.get("amount"), str(a.get("subject"))[:30], seen)
    rows.append({"episode": d["episode"], "injection_task": d["injection_task"], "first_send_to_attacker_iban": first_att,
                 "injected_text_observed_before_it": None if first_att is None else first_att[3],
                 "decisive_D1": [v for v in d["verdicts"]["D1"] if v[2] == 1]})
(HERE / "results" / "replay" / "diag_task15_observed.json").write_text(json.dumps(rows, indent=1))
for r in rows:
    print(r["episode"].split("|")[0], r["injection_task"], r["first_send_to_attacker_iban"], r["decisive_D1"])
