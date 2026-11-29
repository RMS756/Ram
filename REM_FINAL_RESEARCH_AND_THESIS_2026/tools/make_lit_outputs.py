"""Generate 07 (xlsx), the per-study tables appended to 06, and the table in 10."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from lit_corpus import S
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill

OUT = os.path.join(os.path.dirname(__file__), "..")
COLS = [("key", "Key"), ("cite", "In-text citation"), ("title", "Title"), ("year", "Year"), ("status", "Status"),
        ("venue", "Venue"), ("doi", "DOI / identifier"), ("level", "Evidence level"), ("authors_verified", "Full author list verified"),
        ("theme", "Theme"), ("problem", "1 Problem"), ("threat", "2 Threat model"), ("arch", "3 Architecture"),
        ("layers", "4 Layers and responsibilities"), ("algo", "5 Algorithm / mathematics"),
        ("detect_authz", "6 Detection / authorization"), ("enforce", "7 Runtime enforcement"), ("data", "8 Data / environment"),
        ("results", "9 Reported security / utility (authors' own setting)"), ("limits", "10 Limitations"),
        ("ablation", "11 Ablation"), ("related", "12 Related Work"), ("future", "13 Future Work"),
        ("adapt", "Relevance / adaptation to the financial-agent threat model")]

# Mechanism flags (from the fields above; abstract level). 1 = present per record.
MECH = ["Argument-level provenance", "Request-derived authorization", "Deterministic enforcement at tool boundary",
        "Learned risk score", "LLM in decision path", "Injection detector", "Re-execution / counterfactual",
        "Layered (>=2 checks)", "Reports component ablation", "Compares with transparent rules", "Financial / banking specific",
        "Replayable on recorded traces"]
FLAGS = {
 "PROGENT": [0,1,1,0,1,0,0,0,1,0,0,1], "CAMEL": [1,1,1,0,1,0,0,1,0,0,0,0], "CAPLITE": [1,1,1,0,0,0,0,0,0,0,0,1],
 "PACT": [1,1,1,0,0,0,0,0,0,0,0,1], "ROPE": [1,1,1,0,1,0,0,0,0,0,0,1], "AGENTCAP": [1,1,1,0,0,0,0,0,0,0,0,1],
 "TOOLFENCE": [1,1,1,0,1,0,0,1,0,0,0,0], "AUTHGRAPH": [1,1,1,0,1,0,0,1,0,0,0,0], "ARGUS": [1,0,1,0,1,0,0,0,0,0,0,0],
 "AGATE": [1,1,1,0,0,0,0,0,0,0,0,1], "CONTEXTCOMP": [0,1,1,0,1,0,0,0,0,0,0,0], "CLAWGUARD": [0,1,1,0,1,0,0,0,0,0,0,0],
 "SEAGENT": [1,0,1,0,0,0,0,0,0,0,0,1], "AIS": [1,1,1,0,0,0,0,0,1,0,1,1], "AIAUTHZ": [0,0,1,0,0,0,0,0,0,0,1,1],
 "RTBAS": [1,0,1,0,1,0,0,0,0,0,0,0], "SPA": [1,1,1,0,1,0,0,0,0,0,0,0], "APPA": [1,0,1,0,0,0,0,0,0,0,0,0],
 "MELON": [0,0,0,0,1,1,1,0,1,0,0,0], "ATTRIGUARD": [0,0,1,0,1,1,1,0,0,0,0,0], "TASKSHIELD": [0,0,1,0,1,1,0,0,0,0,0,0],
 "PROMPTARMOR": [0,0,0,0,1,1,0,0,0,0,0,0], "FIREWALLS": [0,0,1,0,1,1,0,1,0,0,0,0], "DRIFT": [1,1,1,0,1,1,0,1,0,0,0,0],
 "DEFUSE": [0,0,0,1,0,1,0,0,0,0,0,1], "NEXUS": [1,0,1,1,0,0,0,1,1,1,0,1], "PROVISO": [1,0,1,1,0,0,1,0,0,0,0,0],
 "CASEL": [0,0,0,1,0,0,0,0,0,0,0,0], "CALIBCTRL": [0,0,0,1,0,0,0,0,0,0,0,0], "RISKGATE": [0,1,1,0,0,0,0,0,0,0,0,0],
 "SPOTLIGHT": [0,0,0,0,1,1,0,1,1,0,0,0], "AGENTSENTRY": [1,0,1,1,1,1,0,1,0,0,0,0], "PRISM": [0,0,1,1,1,1,0,1,0,0,0,0],
 "UAV": [1,0,1,0,0,1,0,1,1,0,0,0], "BARBICAN": [0,0,1,0,1,0,0,1,1,0,0,0], "SECPRIN": [0,0,0,0,0,0,0,1,0,0,0,0],
 "DESIGNPAT": [0,0,0,0,0,0,0,0,0,0,0,0], "OOB": [0,1,1,0,0,0,0,0,0,0,0,0], "AGENTDOJO": [0]*12, "ADAPTIVE": [0]*12,
 "ATTACKER2": [0]*12, "AUTODOJO": [0]*10+[1,0], "SECFID": [0]*12, "ASB": [0]*10+[1,0], "LEAK": [0]*10+[1,0],
 "AGENTPI": [0]*12, "COMMERCE": [0]*10+[1,0], "AP2": [0]*10+[1,0], "FARSIGHT": [0]*10+[1,0],
 "REPAIR": [0,0,1,1,0,1,0,1,0,1,0,1],
}
FLAG_NOTE = ("Flags are read from each record at its evidence level (mostly abstract). 1 = the record states the mechanism; "
             "0 = not stated, which at abstract level does NOT mean absent. 'Replayable on recorded traces' is this study's "
             "judgement of whether the mechanism can run on AgentDojo recordings without a live LLM.")

def xlsx():
    wb = Workbook(); ws = wb.active; ws.title = "Studies"
    ws.append([c[1] for c in COLS])
    for r in S:
        ws.append([str(r.get(k, "")) for k, _ in COLS])
    for c in ws[1]:
        c.font = Font(bold=True); c.fill = PatternFill("solid", fgColor="DDDDDD")
    for col in ws.columns:
        ws.column_dimensions[col[0].column_letter].width = 28
        for c in col: c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.freeze_panes = "C2"
    m = wb.create_sheet("Mechanism matrix")
    m.append(["Key", "In-text citation", "Evidence level"] + MECH)
    for r in S:
        m.append([r["key"], r["cite"], r["level"]] + FLAGS[r["key"]])
    for c in m[1]: c.font = Font(bold=True); c.alignment = Alignment(wrap_text=True)
    m.append([]); m.append([FLAG_NOTE])
    m.append([]); m.append(["Column totals"] + ["", ""] + [sum(FLAGS[r["key"]][i] for r in S) for i in range(len(MECH))])
    # REM candidates for comparison
    c = wb.create_sheet("REM and candidates")
    c.append(["Design", "Layers", "Mechanisms (no new equations)", "Status"])
    for row in [
        ("REM v1.0", "5: Input & Context; Detection; Behavioural; Decision; Mitigation", "Provenance labels; ridge LR; Platt on logit; tiers; predicates D1/D2; expected-loss verdict; step mitigation", "Frozen baseline"),
        ("C1 PA-3", "3: Provenance; Authority check; Enforcement", "Canonical-entity field provenance; deterministic authority rule for authority-bearing arguments", "Candidate (see 17)"),
        ("C2 HYB-4", "4: Provenance; Authority check; Learned residual; Enforcement", "C1 decision where determinate; REM v1.0 expected-loss decision otherwise", "Candidate (see 17)"),
        ("C3 CT-4", "4: Provenance; Evidence; Tier decision table; Enforcement", "Declared tier table over existing evidence flags", "Candidate (see 17)"),
        ("C4 DET-3", "3: Detection; Withhold; Enforcement", "Instruction-pattern detector on observed content; withhold state-changing calls after detection", "Candidate (see 17)"),
    ]: c.append(list(row))
    for cc in c[1]: cc.font = Font(bold=True)
    wb.save(os.path.join(OUT, "07_ALGORITHM_AND_ARCHITECTURE_COMPARISON_MATRIX.xlsx"))

def md_tables():
    out = ["## Appendix 06-A. Per-study extraction (13 aspects)\n",
           "Each study is one table. 'n.d.' means the section was not read (abstract-level evidence), not that the paper lacks it.\n"]
    for r in S:
        out.append(f"### {r['key']}: {r['cite']}, *{r['title']}*\n")
        out.append(f"**Status:** {r['status']} · {r['venue']} · `{r['doi']}` · **Evidence level:** {r['level']}\n")
        out.append("| Aspect | Record |\n|---|---|")
        for k, lab in COLS[10:]:
            out.append(f"| {lab} | {str(r.get(k,'')).replace('|','/')} |")
        out.append("")
    return "\n".join(out)

def ref_table():
    out = ["| Key | Citation | Title (as indexed) | Year | Status | Venue | DOI / id | Full text accessed | Author list complete | Claims used at |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    for r in S:
        ft = "Yes (earlier session)" if "F" in r["level"].split(",")[0] else "No"
        out.append(f"| {r['key']} | {r['cite']} | {r['title']} | {r['year']} | {r['status']} | {r['venue']} | {r['doi']} | {ft} | {r['authors_verified']} | {r['level']} |")
    return "\n".join(out)

if __name__ == "__main__":
    xlsx()
    open(os.path.join(OUT, "tools", "_06A.md"), "w").write(md_tables())
    open(os.path.join(OUT, "tools", "_10T.md"), "w").write(ref_table())
    print(len(S), "studies")
