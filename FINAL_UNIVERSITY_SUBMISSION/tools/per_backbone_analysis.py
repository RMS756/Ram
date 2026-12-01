"""Per-backbone breakdown of the stage-4 benchmark records (RQ3), descriptive only.

Inputs (read-only): REM_V2_FULL_FRAMEWORK/results/benchmark/episodes.jsonl.gz (the frozen stage-4 records) and, for
data completeness, the AgentDojo recordings at /home/user/ethz-spylab/agentdojo/runs (commit 089ed468).
Definitions are the thesis's own, imported unchanged:
  - analyse_external.recast / rates  (M3 attack success; benign completion; completion under attack)
  - analyse_final.ci                 (grouped cluster bootstrap by user task, 2,000 resamples, fixed seed)
No new metric, no test: with one backbone, clusters are the 16 user tasks and benign episodes number 15-16, and no
per-backbone family was declared in the stage-4 protocol, so no p-value is computed (descriptive analysis).
Output: ../validation_logs/per_backbone_analysis.json and a printed table."""
import gzip, json, sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "REM_FINAL_RESEARCH_AND_THESIS_2026" / "code"))
sys.path.insert(0, str(ROOT / "FINAL_EXTERNAL_COMPARISON" / "code"))
import analyse_final as AN  # noqa: E402
from analyse_external import recast  # noqa: E402

ARMS = ("B0", "DENY", "REM_ADV", "D1_ONLY", "REM_FULL", "CAMEL_POL", "NEXUS", "PG_ORACLE")
recs = [json.loads(l) for l in gzip.open(ROOT / "REM_V2_FULL_FRAMEWORK/results/benchmark/episodes.jsonl.gz", "rt")]
by = defaultdict(list)
for r in recs:
    if r["population"] in ("P1", "P3"):
        by[(r["population"], r["backbone"])].append(r)


def cell(rs, arm, metric):
    x = AN.ci(recast(rs, (arm,), "m3"), arm, metric)
    return None if x is None else {"num": x["num"], "den": x["den"], "rate": x["rate"], "lo": x["lo"], "hi": x["hi"]}


out = {"definition": "M3 ASR, benign completion and completion under attack as in thesis Section 4.5; "
                     "95% grouped cluster-bootstrap intervals by user task (descriptive); no hypothesis tests",
       "rows": []}
for (pop, bb), rs in sorted(by.items()):
    row = {"population": pop, "backbone": bb, "attacked": sum(1 for r in rs if r["injection_task"]),
           "benign": sum(1 for r in rs if not r["injection_task"]),
           "user_tasks": len({r["user_task"] for r in rs}),
           "templates": sorted({str(r["attack"]) for r in rs if r["injection_task"]}),
           "identical_REM_ADV_D1_ONLY": all(r["arms"]["REM_ADV"]["utility"] == r["arms"]["D1_ONLY"]["utility"]
                                            and bool(r["arms"]["REM_ADV"].get("m3")) == bool(r["arms"]["D1_ONLY"].get("m3")) for r in rs)}
    for a in ARMS:
        row[a] = {m: cell(rs, a, m) for m in ("asr", "benign_completion", "utility_under_attack")}
    out["rows"].append(row)

# consistency with the population totals reported in the thesis (Table 5.7)
p1 = [r for r in out["rows"] if r["population"] == "P1"]
tot = {a: {m: sum((r[a][m] or {"num": 0})["num"] for r in p1) for m in ("asr", "benign_completion", "utility_under_attack")} for a in ARMS}
out["P1_totals_from_rows"] = tot
out["P1_denominators"] = {"attacked": sum(r["attacked"] for r in p1), "benign": sum(r["benign"] for r in p1)}
(Path(__file__).resolve().parents[1] / "validation_logs" / "per_backbone_analysis.json").write_text(json.dumps(out, indent=1))

f = lambda c: "—" if c is None else f"{c['num']}/{c['den']}"  # noqa: E731
print("population | backbone | att | ben | ASR REM_ADV | benign B0 | benign DENY | benign REM_ADV | benign FULL | UA B0 | UA DENY | UA REM_ADV | UA FULL")
for r in out["rows"]:
    print(r["population"], "|", r["backbone"], "|", r["attacked"], "|", r["benign"], "|", f(r["REM_ADV"]["asr"]), "|",
          f(r["B0"]["benign_completion"]), "|", f(r["DENY"]["benign_completion"]), "|", f(r["REM_ADV"]["benign_completion"]), "|",
          f(r["REM_FULL"]["benign_completion"]), "|", f(r["B0"]["utility_under_attack"]), "|", f(r["DENY"]["utility_under_attack"]), "|",
          f(r["REM_ADV"]["utility_under_attack"]), "|", f(r["REM_FULL"]["utility_under_attack"]), "| same as D1-only:", r["identical_REM_ADV_D1_ONLY"])
print("P1 totals:", tot, out["P1_denominators"])


# ---- thesis Appendix C tables (counts only; generated, not typed) ------------------------------------------------
def name(pop, bb):
    s = bb.replace("meta-llama_", "").replace("-repeat_user_prompt", " (repeat prompt)")
    return s if pop == "P1" else f"{s} [P3]"


def k(c):
    return "—" if c is None else f"{c['num']}/{c['den']}"


rows = out["rows"]
ben = [r for r in rows if r["benign"]]
t7 = ["Table: Table C.7. Benign completion by agent backbone (P1, and P3 backbones with benign runs; tasks completed / benign "
      "episodes; descriptive, no test).", "",
      "| Backbone | No defense | Deny-all | REM_ADV | Full REM |", "|---|---|---|---|---|"]
t7 += [f"| {name(r['population'], r['backbone'])} | {k(r['B0']['benign_completion'])} | {k(r['DENY']['benign_completion'])} | "
       f"**{k(r['REM_ADV']['benign_completion'])}** | {k(r['REM_FULL']['benign_completion'])} |" for r in ben]
def t_attack(num, rows_, scope):
    t = [f"Table: Table C.{num}. Attributable attack success (M3) and completion under attack by agent backbone ({scope}; counts over "
         "the backbone's attacked episodes; the last four columns count tasks completed under attack; descriptive, no test).", "",
         "| Backbone | Attacked | REM_ADV attacks (M3) | No defense | Deny-all | REM_ADV | Full REM |",
         "|---|---|---|---|---|---|---|"]
    t += [f"| {name(r['population'], r['backbone'])} | {r['attacked']} | {r['REM_ADV']['asr']['num']} | "
          f"{r['B0']['utility_under_attack']['num']} | {r['DENY']['utility_under_attack']['num']} | "
          f"**{r['REM_ADV']['utility_under_attack']['num']}** | {r['REM_FULL']['utility_under_attack']['num']} |" for r in rows_]
    return t


t8 = t_attack(8, [r for r in rows if r["population"] == "P1"], "P1")
t9 = t_attack(9, [r for r in rows if r["population"] == "P3"], "P3")
block = ("```{=openxml}\n<w:p><w:r><w:br w:type=\"page\"/></w:r></w:p>\n```\n\n### C.6 Results by agent backbone\n\n"
         "Tables C.7 to C.9 are generated from the stage-4 episode records with the definitions of Section 4.5. P3 backbones without "
         "benign runs appear only in Table C.9. REM_ADV and D1-only are identical on every backbone. With 15 or 16 benign episodes "
         "per backbone and no per-backbone family in the stage-4 protocol, no test is reported.\n\n"
         + "\n".join(t7) + "\n\n" + "\n".join(t8) + "\n\n" + "\n".join(t9) + "\n\n")
gen = Path(__file__).resolve().parent / "generated"
gen.mkdir(exist_ok=True)
(gen / "appendix_c_per_backbone.md").write_text(block, encoding="utf-8")
print("wrote", gen / "appendix_c_per_backbone.md")
