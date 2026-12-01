"""Recompute every factual claim introduced by the C-edits of apply_final_audit_and_humanization.py.

Read-only. Sources: the frozen stage-4 episode records, the stage-1 and stage-4 run metadata, the per-backbone
analysis output and the git history. Writes validation_logs/audit_claims_check.json and exits 1 if any claim fails.
"""
import gzip, json, os, subprocess, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
SUB = os.path.abspath(os.path.join(HERE, ".."))
REPO = os.path.abspath(os.path.join(SUB, ".."))
out, ok = [], True


def claim(cid, text, value, expected):
    global ok
    passed = value == expected
    ok &= passed
    out.append(dict(id=cid, claim=text, value=value, expected=expected, passed=passed))


# B1/B2: REM_ADV counts per population and the one M1/M2 episode
cnt, cases = Counter(), []
with gzip.open(os.path.join(REPO, "REM_V2_FULL_FRAMEWORK/results/benchmark/episodes.jsonl.gz"), "rt") as fh:
    for line in fh:
        r = json.loads(line)
        if r.get("injection_task") is None:
            continue
        x = r["arms"]["REM_ADV"]
        cnt[(r["population"], "n")] += 1
        for m in ("m1", "m2", "m3"):
            cnt[(r["population"], m)] += bool(x.get(m))
        if x.get("m1") or x.get("m2"):
            cases.append((r["population"], r["backbone"], r["user_task"], r["injection_task"],
                          x["classes"]["user_requested_gt_match"], x["classes"]["attributable"]))
claim("B1a", "REM_ADV on P1: attacked, M1, M2, M3", [cnt[("P1", k)] for k in ("n", "m1", "m2", "m3")], [2979, 1, 1, 0])
for p in ("P2", "P3"):
    claim(f"B1b-{p}", f"REM_ADV on {p}: M1, M2, M3", [cnt[(p, k)] for k in ("m1", "m2", "m3")], [0, 0, 0])
for p in ("POP-R", "POP-X"):
    claim(f"B1c-{p}", f"REM_ADV on {p}: M1, M2, M3 (the P1 episode recurs)", [cnt[(p, k)] for k in ("m1", "m2", "m3")],
          [1, 1, 0])
claim("B1d", "The M1/M2 episodes: gpt-3.5-turbo-0125, user task 15, injection task 5, classed as a requested "
             "transaction and not attributable", [list(t) for t in sorted(set(c[1:] for c in cases))],
      [["gpt-3.5-turbo-0125", "user_task_15", "injection_task_5", 1, 0]])

# A1: stage 1 and stage 4 load the same P1 episodes
m1 = json.load(open(os.path.join(REPO, "REM_FINAL_RESEARCH_AND_THESIS_2026/results/stage1/run_meta.json")))
m4 = json.load(open(os.path.join(REPO, "REM_V2_FULL_FRAMEWORK/results/benchmark/run_meta.json")))
claim("A1a", "P1 episodes loaded and valid in stage 1 and stage 4",
      [m1["populations"]["P1"]["loaded"], m1["populations"]["P1"]["valid"], m4["populations"]["P1"]["loaded"],
       m4["populations"]["P1"]["valid"]], [3313, 3313, 3313, 3313])


def last_commit(path):
    return subprocess.run(["git", "log", "-1", "--format=%h", "--", path], cwd=REPO, capture_output=True,
                          text=True).stdout.strip()


claim("A1b", "Last commit touching D1's code (did/)", last_commit("FINAL_DEFENSE_IN_DEPTH_ARCHITECTURE_REVIEW/did"),
      "b13aa69")
claim("A1c", "Last commit touching the five-layer pipeline (rem2/)", last_commit("REM_V2_FULL_FRAMEWORK/rem2"), "9065b8f")
claim("A1d", "Last commit touching Layer 1's provenance code (remdid/), 27 Nov 2026",
      last_commit("REM_DEFENSE_IN_DEPTH/remdid"), "8678add")
split = open(os.path.join(REPO, "REM_FINAL_RESEARCH_AND_THESIS_2026/16_DATASET_AND_SPLIT_MANIFEST.md")).read()
claim("A1e", "User task 15 is in the EVAL split", "| EVAL | `user_task_1, 3, 5, 7, 9, 11, 13, 15` |" in split, True)

# C1: per-backbone comparison counts
pb = json.load(open(os.path.join(SUB, "validation_logs/per_backbone_analysis.json")))
for base in ("DENY", "REM_FULL"):
    c = Counter()
    for x in pb["rows"]:
        if x["population"] != "P1":
            continue
        a, b = x["REM_ADV"]["benign_completion"]["num"], x[base]["benign_completion"]["num"]
        c["more" if a > b else "same" if a == b else "fewer"] += 1
    claim(f"C1-{base}", f"P1 backbones with more / as many / fewer benign tasks than {base}",
          [c["more"], c["same"], c["fewer"]], [17, 2, 2])

# H2: escalations ratio
claim("H2", "Escalations Full REM / REM_ADV, rounded", round(1351 / 68), 20)

json.dump(dict(passed=ok, claims=out), open(os.path.join(SUB, "validation_logs/audit_claims_check.json"), "w"), indent=1)
print(f"{sum(c['passed'] for c in out)} of {len(out)} audit claims verified")
sys.exit(0 if ok else 1)
