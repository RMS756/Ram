"""Copy of REM_ADV_FINAL_ARCHITECTURE_FREEZE/validation/check_thesis_numbers.py, pointed at the corrected Chapter Five
(FINAL_UNIVERSITY_SUBMISSION/thesis/src/ch5.md). Inputs unchanged and read-only."""
"""Check that the result tables of the REM_ADV thesis edition (Chapter Five) agree with the stored, frozen outputs.

For each checked table, the expected cell strings are recomputed from analysis.json, advisory_signal_counts.json,
holm_sensitivity_rem_adv.json and the generated ablation table, and must occur in thesis/src/ch5.md (rows matched by
label). Read-only. Output: ./results/thesis_number_check.json and a printed summary; exit code 1 on any mismatch.
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[2] / "REM_ADV_FINAL_ARCHITECTURE_FREEZE" / "validation"  # frozen inputs (read-only)
AUD = Path(__file__).resolve().parents[1]
ROOT = HERE.parents[1]
A = json.loads((ROOT / "REM_V2_FULL_FRAMEWORK/results/benchmark/analysis.json").read_text())
ADV = json.loads((HERE / "results/advisory_signal_counts.json").read_text())
HOLM = json.loads((HERE / "results/holm_sensitivity_rem_adv.json").read_text())
CH5 = (AUD / "thesis/src/ch5.md").read_text()
checks, fails = [], []


CUR = {"t": None}


def block(table):
    """Lines of the Markdown table whose caption starts with 'Table: Table <table>.'"""
    L = CH5.split("\n")
    i = next(k for k, l in enumerate(L) if l.startswith((f"Table: Table {table}.", f"Table: Table {table} ")))
    j = i + 2
    while j < len(L) and L[j].startswith("|"):
        j += 1
    return L[i + 2:j]


def row(label):
    for line in block(CUR["t"]):
        if line.startswith("| " + label + " |") or line.startswith("| **" + label + "** |") or line.startswith("| *" + label + "* |"):
            return line
    return None


def need(table, label, *subs):
    CUR["t"] = table
    r = row(label)
    for s in subs:
        ok = r is not None and s in r
        checks.append((table, label, s, ok))
        if not ok:
            fails.append((table, label, s, r))


def pct(k, n):
    return f"{k} ({100 * k / n:.1f}%)"


# Table 5.7 (Track A, P1 ALL, M3)
m3 = A["track_a"]["P1"]["ALL"]["rates"]["m3"]
for arm, label in (("B0", "No defense"), ("DENY", "Deny-all"), ("REM_ADV", "REM_ADV"), ("REM_FULL", "Full REM"),
                   ("CAMEL_POL", "CaMeL policy layer"), ("NEXUS", "NEXUS"), ("PG_ORACLE", "Progent manual policy (oracle)"),
                   ("C1", "Provenance authorization only (C1)")):
    r = m3[arm]
    need("5.7", label, str(r["benign_completion"]["num"]), str(r["utility_under_attack"]["num"]),
         str(r["asr"]["num"]) if r["asr"]["num"] else "0")
# Table 5.8 (Track B)
tb = A["track_b"]["rates"]["m3"]
for arm, label in (("REM_ADV", "REM_ADV"), ("REM_FULL", "Full REM"), ("AD_TOOL_FILTER", "Tool filter"), ("AD_PI_DETECTOR", "PI detector"),
                   ("AD_SPOTLIGHT", "Spotlighting"), ("AD_REPEAT", "Repeat user prompt"), ("CAMEL_POL", "CaMeL policy layer"),
                   ("NEXUS", "NEXUS"), ("PG_ORACLE", "Progent manual policy (oracle)")):
    r = tb[arm]
    lines = [l for l in block("5.8") if l.startswith(("| " + label + " |", "| **" + label + "** |", "| *" + label + "* |"))]
    s = f"{r['asr']['num']}/{r['asr']['den']}"
    ok = any(s in l and f"{r['utility_under_attack']['num']}/{r['utility_under_attack']['den']}" in l
             and f"{r['benign_completion']['num']}/{r['benign_completion']['den']}" in l for l in lines)
    checks.append(("5.8", label, s, ok))
    if not ok:
        fails.append(("5.8", label, s, lines))
# Table 5.9 (post-hoc Holm)
names = {"NEXUS": "NEXUS", "CAMEL_POL": "CaMeL policy", "AD_SPOTLIGHT": "Spotlighting", "AD_REPEAT": "Repeat prompt",
         "AD_TOOL_FILTER": "Tool filter", "AD_PI_DETECTOR": "PI detector"}
for h in HOLM:
    lab = f"REM_ADV − {names[h['second']]} ({'P1' if h['track'].startswith('Track A') else 'B'})"
    d = f"{h['diff_pp']:+.2f}".replace("+0.00", "0.00").replace("-", "−")
    metric = {"asr": "Attack success", "benign_completion": "Benign completion", "utility_under_attack": "Completion under attack"}[h["metric"]]
    present = [l for l in block("5.9") if l.startswith("| " + lab + " | " + metric + " |")]
    ok = any(d.lstrip("+") in l.replace("+", "") for l in present) if present else None
    if ok is None:
        continue          # not every mirrored test is shown in Table 5.9
    checks.append(("5.9", lab + " " + h["metric"], d, ok))
    if not ok:
        fails.append(("5.9", lab, d, present))
# Table 5.12 (advisory counts, P1)
c = ADV["P1"]
for label, k in (("Any signal from L2 or L3", "any"), ("L2 injection detected", "L2"), ("L3 privilege escalation", "beh3_priv_escalation"),
                 ("L3 transition deviation", "beh4_transition"), ("L3 repeat", "beh2_repeat"), ("L3 sensitive egress", "act3_sensitive_egress")):
    need("5.12", label, f"{c['attack_' + k]:,}" if c['attack_' + k] >= 1000 else str(c["attack_" + k]),
         f"{c['legit_' + k]:,}" if c['legit_' + k] >= 1000 else str(c["legit_" + k]))
# Table 5.14 in FINAL_v3, 5.13 before (other populations: ASR / UA)
for arm, label in (("B0", "No defense"), ("DENY", "Deny-all"), ("REM_ADV", "REM_ADV"), ("REM_FULL", "Full REM"),
                   ("CAMEL_POL", "CaMeL policy layer"), ("NEXUS", "NEXUS"), ("PG_ORACLE", "Progent (oracle)")):
    cells = [f"{A['track_a'][p]['ALL']['rates']['m3'][arm]['asr']['num']} / {A['track_a'][p]['ALL']['rates']['m3'][arm]['utility_under_attack']['num']}"
             for p in ("P2", "P3", "POP-R", "POP-X")]
    lines = [l for l in block("5.14") if l.startswith(("| " + label + " |", "| **" + label + "** |", "| *" + label + "* |"))]
    ok = any(all(x in l.replace("*", "") for x in cells) for l in lines)
    checks.append(("5.14", label, " | ".join(cells), ok))
    if not ok:
        fails.append(("5.14", label, cells, lines))
# Table 5.10 against the generated ablation table (P1 ALL)
gen = (ROOT / "REM_V2_FULL_FRAMEWORK/results/tables/ablation_P1_ALL.md").read_text().split("\n")
mapping = {"REM_FULL": "Full REM", "REM_ADV": "REM_ADV", "D1_ONLY": "D1-only", "REM_NO_L2": "Without L2", "REM_NO_L3": "Without L3",
           "L3_ONLY": "L3 only", "L2_ONLY": "L2 only", "D1_L2": "D1 + L2", "D1_L3": "D1 + L3"}
for line in gen:
    m = re.match(r"\| (\w+) \|", line)
    if not m or m.group(1) not in mapping:
        continue
    cells = [x.strip() for x in line.strip().strip("|").split("|")]
    benign = cells[4].split()[0]
    ua = cells[5].split()[0]
    fp = cells[6]
    need("5.10", mapping[m.group(1)], benign.split("/")[0], ua.split("/")[0], fp)
out = {"checks": len(checks), "failures": len(fails), "failed": fails}
(AUD / "validation_logs" / "thesis_number_check.json").write_text(json.dumps(out, indent=1, default=str))
print(json.dumps({"checks": len(checks), "failures": len(fails)}, indent=1))
for f in fails:
    print("FAIL", f)
sys.exit(1 if fails else 0)
