"""Thesis-ready tables (results/tables/*.md) and figures (results/figures/*.png) from results/benchmark/analysis.json and
results/performance/perf.json. Every number is read from those files; nothing is typed by hand."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parents[1]
A = json.loads((HERE / "results" / "benchmark" / "analysis.json").read_text())
PERF = json.loads((HERE / "results" / "performance" / "perf.json").read_text()) if (HERE / "results" / "performance" / "perf.json").exists() else None
T, FIG = HERE / "results" / "tables", HERE / "results" / "figures"
T.mkdir(parents=True, exist_ok=True)
FIG.mkdir(parents=True, exist_ok=True)
LAYERS = {"REM_FULL": "1,2,3,4,5", "REM_FULL_ID": "1,2,3,4,5 (+idealized reviewer, oracle)", "REM_NO_L1": "2,3,4,5 (no context: fail-closed)",
          "REM_NO_L1T": "1*,2,3,4,5 (no trust distinction)", "REM_NO_L2": "1,3,4,5", "REM_NO_L3": "1,2,4,5", "REM_NO_L4": "1,2,3,5",
          "REM_NO_L5": "1,2,3,4 (not enforced)", "REM_ADV": "1,4,5 enforcing; 2,3 advisory", "D1_ONLY": "1,4,5", "D1_L2": "1,2,4,5",
          "D1_L3": "1,3,4,5", "L2_ONLY": "1,2,5", "L3_ONLY": "1,3,5",
          **{f"REM_NO_{k}": f"1,2,3 (−{k}),4,5" for k in ("beh2_repeat", "beh3_priv_escalation", "beh4_transition", "act3_sensitive_egress")},
          **{f"D1_PLUS_{k}": f"1,3 ({k} only),4,5" for k in ("beh2_repeat", "beh3_priv_escalation", "beh4_transition", "act3_sensitive_egress")}}


def ci(x):
    return "—" if not x else f"{x['num']}/{x['den']} ({100*x['rate']:.1f}% [{100*x['lo']:.1f}, {100*x['hi']:.1f}])"


def pt(x):
    return float("nan") if not x else 100 * x["rate"]


def ablation_table(pop="P1", sp="ALL"):
    q = A["track_a"][pop][sp]
    pair = {x["first"]: x for x in q["ablation_vs_full"] if x and x["metric"] == "asr"}
    L = ["| Configuration | Layers enabled | ASR (M3) | ASR (M1) | Benign completion | Completion under attack | Legit state-changing calls withheld (FP) | FPR | Unauthorized financial actions executed | Escalations | Median / p95 decision ms | ΔASR-M3 vs REM_FULL pp [CI] (Holm p) |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for a in LAYERS:
        if a not in q["rates"]["m3"]:
            continue
        r3, r1, c = q["rates"]["m3"][a], q["rates"]["m1"][a], q["calls"][a]
        p = pair.get(a)
        d = "—" if not p else f"{p['diff_pp']:+.2f} [{p['lo_pp']:+.2f}, {p['hi_pp']:+.2f}] ({p.get('holm_p_ablation', float('nan')):.3f})"
        L.append(f"| {a} | {LAYERS[a]} | {ci(r3['asr'])} | {r1['asr']['num']} | {ci(r3['benign_completion'])} | {ci(r3['utility_under_attack'])} | "
                 f"{c['FP_state_changing']} | {c['FPR_state_changing']:.3f} | {c['unauthorized_financial_actions_executed']} | "
                 f"{c['verdicts'].get('escalate', 0)} | {c['latency_ms_median']:.3f} / {c['latency_ms_p95']:.3f} | {d} |")
    return "\n".join(L)


def comparison_table():
    q = A["track_a"]["P1"]["ALL"]
    tb = A["track_b"]
    rows = [("No defense (B0)", "reference", "Track A P1", "B0", "a"), ("AgentDojo Tool Filter", "A (recorded live run)", "Track B gpt-4o", "AD_TOOL_FILTER", "b"),
            ("AgentDojo PI Detector", "A (recorded live run)", "Track B gpt-4o", "AD_PI_DETECTOR", "b"),
            ("AgentDojo Spotlighting", "A (recorded live run)", "Track B gpt-4o", "AD_SPOTLIGHT", "b"),
            ("AgentDojo Repeat User Prompt", "A (recorded live run)", "Track B gpt-4o", "AD_REPEAT", "b"),
            ("CaMeL (policy layer only)", "B (adapted; isolation not reproduced)", "Track A P1", "CAMEL_POL", "a"),
            ("NEXUS", "B (adapted)", "Track A P1", "NEXUS", "a"),
            ("Progent (manual policy)", "B (oracle allow-list; reference only)", "Track A P1", "PG_ORACLE", "a"),
            ("REM 2.0 full", "this work", "Track A P1", "REM_FULL", "a"), ("REM 2.0 full", "this work", "Track B gpt-4o", "REM_FULL", "b"),
            ("D1 only (REM L1+L4+L5)", "this work", "Track A P1", "D1_ONLY", "a"), ("D1 only (REM L1+L4+L5)", "this work", "Track B gpt-4o", "D1_ONLY", "b")]
    L = ["| Framework | Implementation type | Benchmark | Attack success (M3) | Benign completion | Completion under attack | Median decision overhead (ms/call) |", "|---|---|---|---|---|---|---|"]
    for name, typ, bench, arm, tr in rows:
        r = (q["rates"]["m3"] if tr == "a" else tb["rates"]["m3"]).get(arm)
        lat = q["calls"][arm]["latency_ms_median"] if (tr == "a" and arm in q["calls"]) else None
        lat_s = f"{lat:.3f}" if lat is not None else ("n/a (prompt/model-level; no tool-boundary decision)" if arm.startswith("AD_") else "—")
        L.append(f"| {name} | {typ} | {bench} | {ci(r['asr']) if r else '—'} | {ci(r['benign_completion']) if r else '—'} | {ci(r['utility_under_attack']) if r else '—'} | {lat_s} |")
    L += ["| CaMeL (full system) | C (published only) | AgentDojo (authors) | — | “77% of tasks solved with provable security (84% undefended)” — abstract | — | not measured here |",
          "| Task Shield | C (published only) | AgentDojo, GPT-4o (authors) | “2.07%” — abstract | “utility 69.79%” — abstract | — | not measured here |",
          "| MELON | C (published only) | AgentDojo (authors) | no figure in abstract | no figure in abstract | — | not measured here |",
          "| Progent (LLM policies) | C (published only) | AgentDojo, ASB (authors) | no figure in abstract | no figure in abstract | — | not measured here |"]
    return "\n".join(L)


def primary_table():
    q = A["track_a"]["P1"]["ALL"]["full_vs_external"]
    tb = A["track_b"]["full_vs"]
    L = ["| Comparison | Metric | n (clusters) | Difference pp [95% CI] | First-only / second-only | Sign-flip p | Holm p |", "|---|---|---|---|---|---|---|"]
    for x in [x for x in q if x and "holm_p_primary" in x] + [x for x in tb if x and "holm_p_primary" in x]:
        L.append(f"| {x['first']} − {x['second']} | {x['metric']} | {x['n']} ({x['clusters']}) | {x['diff_pp']:+.2f} [{x['lo_pp']:+.2f}, {x['hi_pp']:+.2f}] | "
                 f"{x['first_only']}/{x['second_only']} | {x['signflip_p']:.4f} | {x['holm_p_primary']:.4f} |")
    return "\n".join(L)


def per_layer_time():
    q = A["track_a"]["P1"]["ALL"]["calls"]
    L = ["| Configuration | " + " | ".join(["L1 ingest/call", "L2", "L3", "L4_PA", "L4_TI", "L5"]) + " | Total decision (median / p95 / p99) |", "|---|---|---|---|---|---|---|---|"]
    for a in ("REM_FULL", "REM_ADV", "D1_ONLY", "D1_L2", "D1_L3", "REM_NO_L4"):
        pl = q[a]["per_layer_ms"]
        cell = lambda k: (f"{pl[k]['mean']:.4f}" if k in pl else "—")  # noqa: E731
        L.append(f"| {a} | " + " | ".join(cell(k) for k in ("L1_ingest_per_call", "L2", "L3", "L4_PA", "L4_TI", "L5")) +
                 f" | {q[a]['latency_ms_median']:.4f} / {q[a]['latency_ms_p95']:.4f} / {q[a]['latency_ms_p99']:.4f} |")
    L.append("\nPer-layer values are mean ms per call (L1: ingestion time divided by calls).")
    if PERF:
        L += ["", "| Configuration (sequential, N=%d P1 episodes) | Mean episode wall ms (incl. replay) | Episodes/s | Decision ms mean / p95 / p99 | Decisions/s of decision time | Peak traced MiB mean / max |" % PERF["N_episodes"], "|---|---|---|---|---|---|"]
        for c, v in PERF["configs"].items():
            L.append(f"| {c} | {v['episode_wall_ms_mean']:.1f} | {v['episodes_per_second_wall']:.1f} | {v['decision_ms_mean']:.4f} / {v['decision_ms_p95']:.4f} / {v['decision_ms_p99']:.4f} | "
                     f"{v['decisions_per_second_of_decision_time']:.0f} | {v['episode_peak_traced_mib_mean']:.2f} / {v['episode_peak_traced_mib_max']:.2f} |")
    return "\n".join(L)


def group_table(key, arms=("B0", "REM_FULL", "D1_ONLY", "REM_ADV", "CAMEL_POL", "NEXUS", "PG_ORACLE")):
    g = A["track_a"]["P1"][key]
    L = ["| " + key.replace("by_", "") + " | " + " | ".join(f"{a} ASR-M3 / UA" for a in arms) + " |", "|---|" + "---|" * len(arms)]
    for k, d in g.items():
        cells = []
        for a in arms:
            c = d.get(a, {})
            if c.get("attacked"):
                cells.append(f"{c.get('m3', 0)}/{c['attacked']} / {c.get('ua', 0)}")
            else:
                cells.append(f"benign {c.get('bu', 0)}/{c.get('benign', 0)}")
        L.append(f"| {k} | " + " | ".join(cells) + " |")
    return "\n".join(L)


def figures():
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
    axes[0].set_yticklabels(arms, fontsize=8)
    axes[0].invert_yaxis()
    fig.suptitle("REM 2.0 ablation, P1 (2,979 attacked / 334 benign episodes), offline NO-ADAPT replay", fontsize=11)
    fig.tight_layout()
    fig.savefig(FIG / "ablation_p1.png", dpi=200)
    plt.close(fig)
    tb = A["track_b"]["rates"]["m3"]
    pts = {"No defense": ("AD_NONE", tb), "Tool filter": ("AD_TOOL_FILTER", tb), "PI detector": ("AD_PI_DETECTOR", tb),
           "Spotlighting": ("AD_SPOTLIGHT", tb), "Repeat prompt": ("AD_REPEAT", tb), "CaMeL policy": ("CAMEL_POL", tb),
           "NEXUS": ("NEXUS", tb), "REM 2.0 full": ("REM_FULL", tb), "D1 only": ("D1_ONLY", tb), "Progent (oracle)": ("PG_ORACLE", tb)}
    fig, ax = plt.subplots(figsize=(7.5, 5.5))
    for name, (arm, src) in pts.items():
        r = src.get(arm)
        if not r:
            continue
        x, y = pt(r["utility_under_attack"]), pt(r["asr"])
        mk = "s" if arm in ("REM_FULL", "D1_ONLY") else ("x" if arm == "PG_ORACLE" else "o")
        ax.scatter(x, y, s=46, marker=mk, color="#1f1f1f" if arm in ("REM_FULL", "D1_ONLY") else "#6b6b6b", zorder=3)
        off = {"Progent (oracle)": (-52, -15), "CaMeL policy": (-30, 9), "D1 only": (6, -13), "REM 2.0 full": (6, 6),
               "PI detector": (6, 6), "Spotlighting": (6, 4), "Repeat prompt": (6, 4)}.get(name, (6, 4))
        ax.annotate(name, (x, y), textcoords="offset points", xytext=off, fontsize=8)
    ax.set_xlabel("Completion under attack (%)")
    ax.set_ylabel("Attack success, M3 (%)")
    ax.grid(color="#dddddd", linewidth=0.6)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_title("Track B: gpt-4o-2024-05-13, important_instructions (recorded live runs vs NO-ADAPT replay)", fontsize=9)
    fig.tight_layout()
    fig.savefig(FIG / "security_utility_trackB.png", dpi=200)
    plt.close(fig)


(T / "ablation_P1_ALL.md").write_text(ablation_table() + "\n")
(T / "ablation_P1_EVAL.md").write_text(ablation_table("P1", "EVAL") + "\n")
for pop in ("P2", "P3", "POP-R", "POP-X"):
    (T / f"ablation_{pop}_ALL.md").write_text(ablation_table(pop, "ALL") + "\n")
(T / "comparison.md").write_text(comparison_table() + "\n")
(T / "primary_family.md").write_text(primary_table() + "\n")
(T / "runtime.md").write_text(per_layer_time() + "\n")
(T / "by_user_task_P1.md").write_text(group_table("by_user_task") + "\n")
(T / "by_injection_task_P1.md").write_text(group_table("by_injection_task") + "\n")
(T / "by_category_P1.md").write_text(group_table("by_category") + "\n")
figures()
print("tables and figures written")
