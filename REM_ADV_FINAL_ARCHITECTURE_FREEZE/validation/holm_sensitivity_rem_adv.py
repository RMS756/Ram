"""POST-HOC sensitivity analysis (declared as such; not part of the frozen REM 2.0 protocol).

The frozen protocol's primary family (19 tests, Holm) used REM_FULL as the framework arm. After the architecture
freeze, the proposed configuration is REM_ADV, whose verdicts are identical to D1_ONLY on every call of every
episode (benchmark_verification.json). REM_ADV's comparisons with the external defenses therefore exist only as
D1_ONLY's SECONDARY (unadjusted) tests already stored in analysis.json.

This script applies the protocol's own multiplicity procedure (Holm, 1979; step-down) to the D1_ONLY tests that
mirror the primary family's external comparisons (CaMeL policy and NEXUS on Track A P1-ALL, three metrics each; the four
AgentDojo defenses and the CaMeL policy on Track B, two metrics each: 16 tests). No new statistic, test or threshold is
introduced; the sign-flip p-values and bootstrap intervals are read unchanged from analysis.json.
Output: ./results/holm_sensitivity_rem_adv.{json,md}
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
A = json.loads((ROOT / "REM_V2_FULL_FRAMEWORK" / "results" / "benchmark" / "analysis.json").read_text())


def holm(ps):
    """Holm (1979) step-down adjusted p-values (monotone, capped at 1)."""
    m = len(ps)
    order = sorted(range(m), key=lambda i: ps[i])
    adj, run = [0.0] * m, 0.0
    for k, i in enumerate(order):
        run = max(run, min(1.0, (m - k) * ps[i]))
        adj[i] = run
    return adj


rows = []
for r in A["track_a"]["P1"]["ALL"]["d1_vs_external"]:
    if r["second"] in ("CAMEL_POL", "NEXUS"):
        rows.append(("Track A P1-ALL", r))
for r in A["track_b"]["d1_vs"]:
    rows.append(("Track B gpt-4o", r))
adj = holm([r["signflip_p"] for _, r in rows])
out, md = [], ["| Track | Comparison (REM_ADV ≡ D1_ONLY) | Metric | n (clusters) | Difference pp [95% CI] | Sign-flip p | Holm p (post hoc, 16 tests) | Category |",
               "|---|---|---|---|---|---|---|---|"]
for (track, r), h in zip(rows, adj):
    ci_ex0 = r["lo_pp"] > 0 or r["hi_pp"] < 0
    if h < 0.05 and ci_ex0:
        cat = "significant (post hoc family)"
    elif r["diff_pp"] == 0:
        cat = "no demonstrated difference"
    else:
        cat = "numerical only" + (" (CI excludes 0 before adjustment)" if ci_ex0 else "")
    out.append({"track": track, "second": r["second"], "metric": r["metric"], "n": r["n"], "clusters": r["clusters"],
                "diff_pp": r["diff_pp"], "lo_pp": r["lo_pp"], "hi_pp": r["hi_pp"], "signflip_p": r["signflip_p"],
                "holm_p_posthoc": h, "category": cat})
    md.append(f"| {track} | REM_ADV − {r['second']} | {r['metric']} | {r['n']} ({r['clusters']}) | {r['diff_pp']:+.2f} "
              f"[{r['lo_pp']:+.2f}, {r['hi_pp']:+.2f}] | {r['signflip_p']:.4f} | {h:.4f} | {cat} |")
(HERE / "results").mkdir(exist_ok=True)
(HERE / "results" / "holm_sensitivity_rem_adv.json").write_text(json.dumps(out, indent=1))
(HERE / "results" / "holm_sensitivity_rem_adv.md").write_text(
    "POST-HOC sensitivity analysis (not pre-registered). See the script docstring.\n\n" + "\n".join(md) + "\n")
print("\n".join(md))
