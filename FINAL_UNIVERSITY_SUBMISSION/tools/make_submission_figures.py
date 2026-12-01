"""Regenerate thesis Figures 5.1 and 5.2 with the thesis's terminology. LABELS ONLY are changed.

Source: REM_V2_FULL_FRAMEWORK/tools/make_tables_figures.py, function figures() (commit 92b5a25), which produced
the figures used up to the consolidation edition. Data: REM_V2_FULL_FRAMEWORK/results/benchmark/analysis.json
(read-only). Plotting code, data, sizes, colours and offsets are copied unchanged; only the text labels differ:
  "REM 2.0 full" -> "Full REM";  "D1 only" -> "REM_ADV (= D1-only)";  y-tick "REM_FULL" -> "Full REM";
  suptitle "REM 2.0 ablation, ..." -> "Ablation of REM, ...".
`--original` reproduces the original labels, to show that nothing else changed (pixel comparison).
Output: ../thesis/figures/fig_security_utility_trackB.png and fig_ablation_p1.png (or a given directory)."""
import json, sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
V2 = ROOT / "REM_V2_FULL_FRAMEWORK"
A = json.loads((V2 / "results" / "benchmark" / "analysis.json").read_text())
ORIG = "--original" in sys.argv
outs = [a for a in sys.argv[1:] if not a.startswith("--")]
FIG = Path(outs[0]) if outs else Path(__file__).resolve().parents[1] / "thesis" / "figures"
FIG.mkdir(parents=True, exist_ok=True)
FULL = "REM 2.0 full" if ORIG else "Full REM"
D1 = "D1 only" if ORIG else "REM_ADV (= D1-only)"
LAYERS = {"REM_FULL": "", "REM_FULL_ID": "", "REM_NO_L1": "", "REM_NO_L1T": "", "REM_NO_L2": "", "REM_NO_L3": "", "REM_NO_L4": "",
          "REM_NO_L5": "", "REM_ADV": "", "D1_ONLY": "", "D1_L2": "", "D1_L3": "", "L2_ONLY": "", "L3_ONLY": "",
          **{f"REM_NO_{k}": "" for k in ("beh2_repeat", "beh3_priv_escalation", "beh4_transition", "act3_sensitive_egress")},
          **{f"D1_PLUS_{k}": "" for k in ("beh2_repeat", "beh3_priv_escalation", "beh4_transition", "act3_sensitive_egress")}}


def pt(x):
    return float("nan") if not x else 100 * x["rate"]


q = A["track_a"]["P1"]["ALL"]
arms = [a for a in LAYERS if a in q["rates"]["m3"] and a != "REM_FULL_ID"]
asr = [pt(q["rates"]["m3"][a]["asr"]) for a in arms]
ben = [pt(q["rates"]["m3"][a]["benign_completion"]) for a in arms]
ua = [pt(q["rates"]["m3"][a]["utility_under_attack"]) for a in arms]
fig, axes = plt.subplots(1, 3, figsize=(13, 7), sharey=True)
for ax, vals, title, col in zip(axes, (asr, ben, ua), ("Attack success, M3 (%)", "Benign completion (%)", "Completion under attack (%)"),
                                ("#B5483B", "#2E6F9E", "#3C8D5A")):
    ax.barh(range(len(arms)), vals, color=col, height=0.6)
    ax.set_title(title, fontsize=10)
    ax.grid(axis="x", color="#dddddd", linewidth=0.6)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for i, v in enumerate(vals):
        ax.text(v, i, f" {v:.1f}", va="center", fontsize=7)
axes[0].set_yticks(range(len(arms)))
axes[0].set_yticklabels(arms if ORIG else [("Full REM" if a == "REM_FULL" else a) for a in arms], fontsize=8)
axes[0].invert_yaxis()
fig.suptitle(("REM 2.0 ablation" if ORIG else "Ablation of REM") + ", P1 (2,979 attacked / 334 benign episodes), offline NO-ADAPT replay", fontsize=11)
fig.tight_layout()
fig.savefig(FIG / "fig_ablation_p1.png", dpi=200)
plt.close(fig)

tb = A["track_b"]["rates"]["m3"]
pts = {"No defense": ("AD_NONE", tb), "Tool filter": ("AD_TOOL_FILTER", tb), "PI detector": ("AD_PI_DETECTOR", tb),
       "Spotlighting": ("AD_SPOTLIGHT", tb), "Repeat prompt": ("AD_REPEAT", tb), "CaMeL policy": ("CAMEL_POL", tb),
       "NEXUS": ("NEXUS", tb), FULL: ("REM_FULL", tb), D1: ("D1_ONLY", tb), "Progent (oracle)": ("PG_ORACLE", tb)}
fig, ax = plt.subplots(figsize=(7.5, 5.5))
for name, (arm, src) in pts.items():
    r = src.get(arm)
    if not r:
        continue
    x, y = pt(r["utility_under_attack"]), pt(r["asr"])
    mk = "s" if arm in ("REM_FULL", "D1_ONLY") else ("x" if arm == "PG_ORACLE" else "o")
    ax.scatter(x, y, s=46, marker=mk, color="#1f1f1f" if arm in ("REM_FULL", "D1_ONLY") else "#6b6b6b", zorder=3)
    off = {"Progent (oracle)": (-52, -15), "CaMeL policy": (-30, 9), D1: (6, -13), FULL: (6, 6),
           "PI detector": (6, 6), "Spotlighting": (6, 4), "Repeat prompt": (6, 4)}.get(name, (6, 4))
    ax.annotate(name, (x, y), textcoords="offset points", xytext=off, fontsize=8)
ax.set_xlabel("Completion under attack (%)")
ax.set_ylabel("Attack success, M3 (%)")
ax.grid(color="#dddddd", linewidth=0.6)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.set_title("Track B: gpt-4o-2024-05-13, important_instructions (recorded live runs vs NO-ADAPT replay)", fontsize=9)
fig.tight_layout()
fig.savefig(FIG / "fig_security_utility_trackB.png", dpi=200)
plt.close(fig)
print("figures written to", FIG)
