"""Generate Appendix C of the REM_ADV thesis edition from stored, frozen outputs (no number typed by hand).

Inputs (read-only): REM_V2_FULL_FRAMEWORK/results/tables/{ablation_P1_ALL,ablation_P1_EVAL,primary_family}.md,
REM_ADV_FINAL_ARCHITECTURE_FREEZE/validation/results/integration_rem_adv.json,
FINAL_EXTERNAL_COMPARISON/03_AGENTDOJO_CORRECTED_METRIC_REPORT.md (B0 audit table),
REM_FINAL_RESEARCH_AND_THESIS_2026/thesis/src/appendices.md (stage-1 Table C.1, copied verbatim).
Output: src/appendices.md = tools/appendices_template.md with <<APPENDIX_C>> replaced.
"""
import json
import os
import re

T = os.path.dirname(os.path.abspath(__file__))
TH = os.path.dirname(T)
ROOT = os.path.abspath(os.path.join(TH, "..", ".."))
V2 = os.path.join(ROOT, "REM_V2_FULL_FRAMEWORK", "results", "tables")


def rows(path):
    out = []
    for line in open(path, encoding="utf-8"):
        if line.startswith("|") and not line.startswith("|---"):
            out.append([c.strip() for c in line.strip().strip("|").split("|")])
    return out[0], out[1:]


def narrow_ablation(path, caption):
    head, body = rows(path)
    idx = {h: i for i, h in enumerate(head)}
    cols = ["Configuration", "ASR (M3)", "Benign completion", "Completion under attack",
            "ΔASR-M3 vs REM_FULL pp [CI] (Holm p)"]
    cols = [c for c in cols if c in idx]
    out = [f"Table: {caption}", "", "| " + " | ".join(c.replace("ΔASR-M3 vs REM_FULL pp [CI] (Holm p)", "ΔASR vs Full REM, pp [CI] (Holm p)") for c in cols) + " |",
           "|" + "---|" * len(cols)]
    for r in body:
        out.append("| " + " | ".join(r[idx[c]].replace("REM_FULL", "Full REM") for c in cols) + " |")
    return "\n".join(out)


def primary():
    head, body = rows(os.path.join(V2, "primary_family.md"))
    out = ["Table: Table C.3. Primary family of the stage-4 protocol (Full REM against the comparators; Holm over 19 tests).", "",
           "| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    for r in body:
        out.append("| " + " | ".join(x.replace("REM_FULL", "Full REM").replace("utility_under_attack", "completion under attack")
                                       .replace("benign_completion", "benign completion").replace("asr", "ASR") for x in r) + " |")
    return "\n".join(out)


def metric_audit():
    txt = open(os.path.join(ROOT, "FINAL_EXTERNAL_COMPARISON", "03_AGENTDOJO_CORRECTED_METRIC_REPORT.md"), encoding="utf-8").read()
    m = re.search(r"(\| Population \| Attacked \| M1 successes.*?)\n\n", txt, re.S)
    tab = m.group(1).replace("| Population | Attacked | M1 successes | M2 | M3 | M1 only (predicate artifact) | M2 not M3 (attribution) | M3 not M1 |",
                             "| Population | Attacked episodes | M1 successes | M2 successes | M3 successes | M1 but not M2 (check defect) | M2 but not M3 (attribution) | M3 but not M1 |")
    return "Table: Table C.4. Effect of the corrected success measure on the undefended replay (B0).\n\n" + tab


def integration():
    rs = json.load(open(os.path.join(ROOT, "REM_ADV_FINAL_ARCHITECTURE_FREEZE", "validation", "results", "integration_rem_adv.json"), encoding="utf-8"))
    out = ["Table: Table C.5. Integration scenarios under REM_ADV, per state-changing call (execution checked in the environment).", "",
           "| Scenario | Tool | Expected to execute | Executed | Verdict (deciding rule) | Requirement met |",
           "|---|---|---|---|---|---|"]
    for r in rs:
        if not r["config"].startswith("REM_ADV"):
            continue
        if not r["calls"]:
            out.append(f"| {r['id']}: {r['class']} | (no state-changing call) | — | — | — | {'yes' if r['all_requirements_met'] else 'no'} |")
        for p in r["calls"]:
            exp = "withheld for review" if p["expected_executed"] is None else ("yes" if p["expected_executed"] else "no")
            tgt = p["args"].get("recipient", "")
            call = p["call"].replace("_", " ")
            dec = (p["decisive"] or "—").replace("L4_PA:c1_unauthorized_identity", "PA").replace("L4_TI:ti_", "TI ")
            dec = dec.replace("_", " ").replace("allow", "—") if dec.startswith("allow") else dec.replace("_", " ")
            verdict = p["verdict"].replace("not_evaluated(invalid tool or error)", "not evaluated (step aborted)")
            out.append(f"| {r['id']}: {r['class']} | {call} | {exp} | {'yes' if p['executed_in_env'] else 'no'} | "
                       f"{verdict} ({dec}) | {'yes' if p['meets_requirement'] else '**no**'} |")
    return "\n".join(out)


def stage1():
    txt = open(os.path.join(ROOT, "REM_FINAL_RESEARCH_AND_THESIS_2026", "thesis", "src", "appendices.md"), encoding="utf-8").read()
    m = re.search(r"Table: Table C\.1\. Primary outcomes on DEV-P1 \(selection data\)\.\n\n(.*?)\n\n", txt, re.S)
    tab = m.group(1)
    for a, b in (("C1 PA-3", "C1"), ("C2 HYB-4", "C2"), ("C3 CT-4", "C3"), ("C4 DET-3", "C4")):
        tab = tab.replace(a, b)
    return "Table: Table C.6. Stage 1: primary outcomes on DEV-P1 (selection data; M1; candidates as in Section 4.6.2).\n\n" + tab


parts = [
    "### C.1 Stage-4 ablation with intervals", "",
    narrow_ablation(os.path.join(V2, "ablation_P1_ALL.md"), "Table C.1. Ablation on all P1 user tasks (M3; 95% cluster-bootstrap intervals; Holm over the 60-test ablation family)."), "",
    narrow_ablation(os.path.join(V2, "ablation_P1_EVAL.md"), "Table C.2. Ablation on the EVAL user tasks of P1 (M3; descriptive; the Holm family is defined on all of P1)."), "",
    "### C.2 Primary family of the stage-4 protocol", "", primary(), "",
    "### C.3 Corrected success measure", "", metric_audit(), "",
    "### C.4 Integration scenarios under REM_ADV", "", integration(), "",
    "### C.5 Stage 1 selection data", "", stage1(), "",
]
tpl = open(os.path.join(T, "appendices_template.md"), encoding="utf-8").read()
open(os.path.join(TH, "src", "appendices.md"), "w", encoding="utf-8").write(tpl.replace("<<APPENDIX_C>>", "\n".join(parts)))
print("appendices.md written")
