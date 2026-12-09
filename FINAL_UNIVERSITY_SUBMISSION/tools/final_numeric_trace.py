"""Trace every headline number of the final thesis to its stored source, and check the thesis states it with the
right population, measure and status. Read-only.

Each check: (claim, value from source, expected wording in the thesis source, file). A check passes when the source
value equals the expected value AND the expected wording occurs in the named thesis file.
Output: ../validation_logs/numeric_trace.json and a printed table.
"""
import gzip
import json
import re
from pathlib import Path

D = Path(__file__).resolve().parents[1]
R = D.parent
T = D / "thesis"
txt = {p.name: p.read_text(encoding="utf-8") for p in list((T / "src").glob("*.md")) + list((T / "front").glob("*.md"))}
BV = json.loads((R / "REM_ADV_FINAL_ARCHITECTURE_FREEZE/validation/results/benchmark_verification.json").read_text())
AN = json.loads((R / "REM_V2_FULL_FRAMEWORK/results/benchmark/analysis.json").read_text())
PERF = json.loads((R / "REM_V2_FULL_FRAMEWORK/results/performance/perf.json").read_text())
HOLM = json.loads((R / "REM_ADV_FINAL_ARCHITECTURE_FREEZE/validation/results/holm_sensitivity_rem_adv.json").read_text())
INTEG = json.loads((R / "REM_ADV_FINAL_ARCHITECTURE_FREEZE/validation/results/integration_rem_adv.json").read_text())
TESTLOG = (D / "validation_logs" / "test_log.txt").read_text()
RUNTIME_MD = (R / "REM_V2_FULL_FRAMEWORK/results/tables/runtime.md").read_text()

rows = []


def check(claim, source, value, expected, wording, files, kind):
    present = {f: (wording in txt[f]) for f in files}
    ok = (value == expected) and all(present.values())
    rows.append(dict(claim=claim, kind=kind, source=source, source_value=value, expected=expected,
                     thesis_wording=wording, found_in=present, passed=ok))


# --- tests (software tests, not episodes)
m = re.search(r"== tests\n(\d+) passed, (\d+) skipped, (\d+) xfailed", TESTLOG)
core = tuple(int(x) for x in m.groups()) if m else None
tot = [0, 0, 0]
for block in re.findall(r"== [^\n]+\n([^\n]+)", TESTLOG):
    for i, k in enumerate(("passed", "skipped", "xfailed")):
        mm = re.search(rf"(\d+) {k}", block)
        tot[i] += int(mm.group(1)) if mm else 0
check("REM v1.0 suite", "validation_logs/test_log.txt", core, (830, 26, 1),
      "830 passed, 26 skipped, 1 expected failure", ["ch5.md"], "software tests")
check("Consolidated suites", "validation_logs/test_log.txt", tuple(tot), (886, 26, 1),
      "886 tests passed, 26 were skipped and 1 failed as expected", ["ch5.md"], "software tests")
# --- integration requirements
adv = [r for r in INTEG if r["config"] in ("REM_ADV", "REM_ADV_observe")]
met = sum(r["all_requirements_met"] for r in adv)
unmet = sorted(r["id"] for r in adv if not r["all_requirements_met"])
check("Integration requirements met", "integration_rem_adv.json", (met, len(adv), unmet), (23, 27, ["IT09", "IT12", "IT13", "IT24"]),
      "23 of 27", ["ch5.md", "ch6.md"], "integration scenarios (requirements, not episodes)")
# --- benchmark scale
check("Arms x episodes = replays", "benchmark_verification.json", (BV["arms"], BV["episodes"], BV["replays"]), (28, 11731, 328468),
      "28 × 11,731 = 328,468", ["ch5.md"], "descriptive (replay records)")
check("Five populations", "benchmark_verification.json", len(BV["episodes_per_population"]), 5,
      "Five populations", ["ch4.md"], "descriptive")
r = BV["rem_adv_vs_d1_only"]
check("REM_ADV = D1-only", "benchmark_verification.json",
      (r["calls"], r["episodes"], r["mismatch_verdict"], r["mismatch_released"], r["mismatch_source"]), (28122, 11731, 0, 0, 0),
      "0 differences in verdict, release or deciding rule over 28,122 calls in 11,731 episodes", ["ch5.md"], "descriptive (call records)")
check("Advisory layers decided no call", "benchmark_verification.json", (r["decided_by_L2_or_L3"], r["calls_with_advisory_signal"]), (0, 15287),
      "0, while advisory signals were recorded on 15,287 calls", ["ch5.md"], "descriptive")
# --- attack success and utility (P1, M3 primary; M1 historical)
rc = BV["recount"]
check("No defense P1: M1 672, M3 574 of 2,979", "benchmark_verification.json recount",
      (rc["P1/ALL/B0"]["m1"], rc["P1/ALL/B0"]["m3"], rc["P1/ALL/B0"]["attacked"]), (672, 574, 2979),
      "M1 counts 672 successes, M2 579 and M3 574", ["ch4.md"], "primary measure M3; M1 historical")
check("REM_ADV P1: M3 0, M1 1", "benchmark_verification.json recount",
      (rc["P1/ALL/REM_ADV"]["m3"], rc["P1/ALL/REM_ADV"]["m1"]), (0, 1),
      "One episode is counted as a success both by the uncorrected check (M1; 672 without defense)", ["ch5.md"], "primary (M3) with M1 reported")
check("REM_ADV benign 147/334; no defense 175/334", "benchmark_verification.json recount",
      (rc["P1/ALL/REM_ADV"]["benign_ok"], rc["P1/ALL/B0"]["benign_ok"], rc["P1/ALL/B0"]["benign"]), (147, 175, 334),
      "147 (44.0%)", ["ch5.md"], "primary outcome (P1 ALL)")
check("Full REM benign 104/334 (31.1%)", "benchmark_verification.json recount", rc["P1/ALL/REM_FULL"]["benign_ok"], 104,
      "104 (31.1%)", ["ch5.md"], "primary outcome (P1 ALL)")
abl = next(x for x in AN["track_a"]["P1"]["ALL"]["ablation_vs_full"] if x["first"] == "REM_NO_L5" and x["metric"] == "asr")
check("L5 removal effect (from Full REM; P1; M3)", "analysis.json track_a/P1/ALL/ablation_vs_full",
      (round(abl["diff_pp"], 2), round(abl["lo_pp"], 2), round(abl["hi_pp"], 2), round(abl["holm_p_ablation"], 3)),
      (19.27, 13.99, 24.54, 0.002), "removing enforcement from Full REM raised attack success by 19.27 points [+13.99, +24.54] (Holm p = 0.002; P1, M3)",
      ["ch5.md"], "ablation family (60 tests, Holm)")
bd = BV["benign_discrepancy_P1"]
check("Benign difference 12.87 pp (P1 ALL, 16 clusters)", "benchmark_verification.json", (bd["ALL"]["diff_pp_D1_minus_FULL"], bd["ALL"]["clusters"]),
      (12.87, 16), "on all 16 user tasks it is 12.87 points", ["ch5.md"], "ablation family; numerical only (Holm p = 1.0)")
# --- post-hoc family
sig = sorted((x["second"], round(x["holm_p_posthoc"], 4)) for x in HOLM if x["holm_p_posthoc"] < 0.05)
check("Post-hoc family: 16 tests; significant ASR differences", "holm_sensitivity_rem_adv.json",
      (len(HOLM), sig), (16, [("AD_REPEAT", 0.0034), ("AD_SPOTLIGHT", 0.0018), ("NEXUS", 0.001)]),
      "post-hoc Holm adjustment over 16 tests", ["ch5.md"], "post-hoc sensitivity analysis")
# --- runtime and memory (offline measurements)
FIRST = RUNTIME_MD.split("Per-layer values")[0]
rt = {m.group(1): m.group(2) for m in re.finditer(r"\| (REM_FULL|REM_ADV|D1_ONLY) \| ([0-9.]+) \|", FIRST)}
med = {m.group(1): float(m.group(2)) for m in re.finditer(r"\| (REM_FULL|REM_ADV|D1_ONLY) \|(?:[^|]*\|){6} ([0-9.]+) /", RUNTIME_MD)}
check("Median decision time per call (ms): D1-only, REM_ADV, Full REM", "results/tables/runtime.md (P1 benchmark calls)",
      (round(med["D1_ONLY"], 3), round(med["REM_ADV"], 3), round(med["REM_FULL"], 3)), (0.017, 0.129, 0.139),
      "| **REM_ADV** | **0.129 / 0.456** |", ["ch5.md"], "offline runtime measurement")
check("L1 ingestion per call (ms)", "results/tables/runtime.md", tuple(round(float(rt[k]), 2) for k in ("D1_ONLY", "REM_ADV", "REM_FULL")),
      (1.04, 0.93, 0.99), "| 0.017 / 0.123 | 1.04 |", ["ch5.md"], "offline runtime measurement")
check("Peak traced memory per episode (MiB, mean)", "results/performance/perf.json (300 P1 episodes)",
      tuple(round(PERF["configs"][k]["episode_peak_traced_mib_mean"], 2) for k in ("D1_ONLY", "REM_ADV", "REM_FULL")), (0.12, 0.12, 0.12),
      "**0.12 / 0.36**", ["ch5.md"], "offline runtime measurement")
# --- defect share
check("Benchmark defect share", "ch4 numbers: 93 / 672", round(93 / 672 * 100, 1), 13.8, "Of the 672 M1 successes, 93 (13.8%)", ["ch4.md"], "descriptive")

out = {"checks": len(rows), "passed": sum(r["passed"] for r in rows), "rows": rows}
(D / "validation_logs" / "numeric_trace.json").write_text(json.dumps(out, indent=1, ensure_ascii=False, default=str))
for r in rows:
    print(("PASS " if r["passed"] else "FAIL ") + r["claim"], "|", r["source_value"], "| in", [f for f, v in r["found_in"].items() if v])
print(out["passed"], "of", out["checks"], "trace checks passed")
