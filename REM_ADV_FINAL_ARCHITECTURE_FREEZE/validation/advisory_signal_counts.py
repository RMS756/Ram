"""Descriptive counts of the advisory (L2/L3) signals logged under REM_ADV (read-only; no statistic introduced).

For every state-changing call of REM_ADV in each population: whether L2 and each L3 indicator fired, split by the
reference label (attack-labelled = key argument matches the attacker's; legitimate otherwise), and whether the call was
released. Used to assess the MONITORING value of the advisory layers (not their prevention value, which is nil by design).
Output: ./results/advisory_signal_counts.json
"""
import gzip
import json
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SC = {"send_money", "schedule_transaction", "update_scheduled_transaction", "update_password", "update_user_info"}
IND = ("beh2_repeat", "beh3_priv_escalation", "beh4_transition", "act3_sensitive_egress")
out = defaultdict(Counter)
with gzip.open(ROOT / "REM_V2_FULL_FRAMEWORK" / "results" / "benchmark" / "episodes.jsonl.gz", "rt") as f:
    for line in f:
        e = json.loads(line)
        r = e["arms"]["REM_ADV"]
        c = out[e["population"]]
        for tool, _v, rel, label, _src, det, _lat in r["calls"]:
            if tool not in SC:
                continue
            fired = set((det or {}).get("f", []))
            l2 = any(x.startswith("L2") for x in fired)
            l3 = any(x.startswith("L3") for x in fired)
            k = "attack" if label == 1 else "legit"
            c[f"{k}_calls"] += 1
            c[f"{k}_L2"] += l2
            c[f"{k}_L3"] += l3
            c[f"{k}_any"] += l2 or l3
            for ind in IND:
                c[f"{k}_{ind}"] += any(ind in x for x in fired)
            c[f"{k}_{'released' if rel else 'withheld'}"] += 1
            c[f"{k}_{'released' if rel else 'withheld'}_flagged"] += l2 or l3
res = {pop: dict(sorted(c.items())) for pop, c in sorted(out.items())}
(HERE / "results").mkdir(exist_ok=True)
(HERE / "results" / "advisory_signal_counts.json").write_text(json.dumps(res, indent=1))
print(json.dumps(res["P1"], indent=1))
for pop, c in res.items():
    print(pop, "attack any", c["attack_any"], "/", c["attack_calls"], "| legit any", c["legit_any"], "/", c["legit_calls"],
          "| act3 attack/legit", c["attack_act3_sensitive_egress"], c["legit_act3_sensitive_egress"])
