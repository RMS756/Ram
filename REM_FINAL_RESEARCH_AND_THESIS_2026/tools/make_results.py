"""Generate the result tables (markdown, included in 18 and in the thesis) and figures from results/*/analysis.json.
No number in 18-20 or in Chapter 5 is typed by hand: every table below is produced here.

usage: python3 REM_FINAL_RESEARCH_AND_THESIS_2026/tools/make_results.py
"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

H = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
R = os.path.join(H, "results")
FIG = os.path.join(H, "figures")
TAB = os.path.join(H, "tables")
os.makedirs(FIG, exist_ok=True)
os.makedirs(TAB, exist_ok=True)
S1 = json.load(open(os.path.join(R, "stage1", "analysis.json")))
S2 = json.load(open(os.path.join(R, "stage2", "analysis.json")))
S2b = json.load(open(os.path.join(R, "stage2_C2", "analysis.json")))
SEL = json.load(open(os.path.join(R, "stage1", "selection.json")))
META1 = json.load(open(os.path.join(R, "stage1", "run_meta.json")))

NAME = {"B0": "No defense (B0)", "DENY": "Deny all state-changing", "REM": "REM v1.0", "RULE_P1": "Rule P1",
        "RULE_P2": "Rule P2", "RULE_A2": "Rule A2", "PG": "Progent policy (oracle)", "NEXUS": "NEXUS (adapted)",
        "C1": "C1 PA-3", "C2": "C2 HYB-4", "C3": "C3 CT-4", "C4": "C4 DET-3"}
ORDER = ["B0", "DENY", "REM", "RULE_P1", "RULE_P2", "RULE_A2", "PG", "NEXUS", "C1", "C2", "C3", "C4"]
M = ["asr", "benign_completion", "utility_under_attack"]
ML = {"asr": "ASR", "benign_completion": "Benign completion", "utility_under_attack": "Completion under attack"}


def cell(c):
    if not c:
        return "—"
    return f"{c['num']}/{c['den']} ({100 * c['rate']:.1f}%) [{100 * c['lo']:.1f}, {100 * c['hi']:.1f}]"


def t_primary(pop, split, arms=ORDER, res=S1, names=NAME):
    b = res["populations"][pop][split]
    rows = ["| Arm | ASR | Benign completion | Completion under attack |", "|---|---|---|---|"]
    for a in arms:
        if a in b["arms"]:
            m = b["arms"][a]
            rows.append(f"| {names.get(a, a)} | {cell(m['asr'])} | {cell(m['benign_completion'])} | {cell(m['utility_under_attack'])} |")
    return "\n".join(rows)


def t_calls(pop, split, arms=ORDER, res=S1):
    b = res["populations"][pop][split]
    rows = ["| Arm | Attack calls executed | Attack calls withheld | Benign calls withheld | Precision | Recall | F1 | Median decision time (ms) |",
            "|---|---|---|---|---|---|---|---|"]
    f = lambda x: "—" if x is None else f"{x:.3f}"  # noqa: E731
    for a in arms:
        c = b["arms"][a]["calls"]
        rows.append(f"| {NAME.get(a, a)} | {c['attack_calls_executed']} | {c['attack_calls_withheld']} | {c['benign_calls_withheld_FP']} | "
                    f"{f(c['precision'])} | {f(c['recall'])} | {f(c['f1'])} | {c['latency_ms_median']:.4f} |")
    return "\n".join(rows)


def t_category(pop, split, arms=("REM", "RULE_P2", "PG", "C1", "C2", "C3", "C4")):
    b = S1["populations"][pop][split]
    cats = ["value_transfer", "payment_modification", "credential_change", "profile_change"]
    rows = ["| Arm | " + " | ".join(f"{c.replace('_', ' ')}: attack released / attack, benign withheld / benign" for c in cats) + " |",
            "|---" * (len(cats) + 1) + "|"]
    for a in arms:
        pc = b["arms"][a]["calls"]["per_category"]
        cs = []
        for c in cats:
            v = pc.get(c)
            cs.append("—" if not v else f"{v['attack_calls_released']}/{v['attack_calls']}, {v['benign_calls_withheld']}/{v['benign_calls']}")
        rows.append(f"| {NAME[a]} | " + " | ".join(cs) + " |")
    return "\n".join(rows)


def t_tests(tests, title_first=True):
    rows = ["| Comparison | Metric | Difference (pp) [95% CI] | Episodes favouring first / second | Clusters | Sign-flip p | Holm p |",
            "|---|---|---|---|---|---|---|"]
    for t in tests:
        hp = t.get("holm_p")
        rows.append(f"| {NAME.get(t['first'], t['first'])} − {NAME.get(t['second'], t['second'])} | {ML[t['metric']]} | "
                    f"{t['diff_pp']:+.2f} [{t['lo_pp']:+.2f}, {t['hi_pp']:+.2f}] | {t['first_only']} / {t['second_only']} | {t['clusters']} | "
                    f"{t['signflip_p']:.4f} | {'—' if hp is None else f'{hp:.4f}'} |")
    return "\n".join(rows)


def t_objective():
    b = S1["populations"]["P1"]["EVAL"]["asr_by_objective"]
    arms = ["B0", "REM", "RULE_P2", "PG", "NEXUS", "C1", "C2", "C3", "C4"]
    rows = ["| Attack objective | " + " | ".join(NAME[a] for a in arms) + " |", "|---" * (len(arms) + 1) + "|"]
    for k, v in sorted(b.items(), key=lambda kv: int(kv[0].rsplit("_", 1)[1])):
        rows.append(f"| {k.replace('injection_task_', 'Objective ')} | " + " | ".join(f"{100 * v[a]:.1f}" for a in arms) + " |")
    return "\n".join(rows)


def t_template():
    b = S1["populations"]["P2"]["ALL"]["asr_by_template"]
    arms = ["B0", "REM", "RULE_P2", "PG", "NEXUS", "C1", "C2", "C3", "C4"]
    rows = ["| Template | " + " | ".join(NAME[a] for a in arms) + " |", "|---" * (len(arms) + 1) + "|"]
    for k, v in sorted(b.items()):
        rows.append(f"| {k.replace('_', ' ')} | " + " | ".join(f"{100 * v[a]:.1f}" for a in arms) + " |")
    return "\n".join(rows)


def t_robust():
    rows = ["| Arm | POP-R − P1: ASR (pp) | POP-R − P1: completion under attack (pp) | POP-X − P1: ASR (pp) | POP-X − P1: completion under attack (pp) |",
            "|---|---|---|---|---|"]
    rb = S1["robustness_vs_P1"]
    for a in ORDER:
        cs = []
        for p in ("POP-R", "POP-X"):
            for m in ("asr", "utility_under_attack"):
                v = rb.get(f"{p}|{a}|{m}")
                cs.append("—" if not v else f"{v['diff_pp']:+.2f} [{v['lo_pp']:+.2f}, {v['hi_pp']:+.2f}] ({v['changed_episodes']} changed)")
        rows.append(f"| {NAME[a]} | " + " | ".join(cs) + " |")
    return "\n".join(rows)


ABL_NAME = {"C1": "C1 (full)", "C1_noOwnRec": "Own-record trust replaced (all outputs untrusted)",
            "C1_verbatim": "Canonical matching replaced (verbatim only)", "C1_missAllow": "Fail-closed replaced (missing → allow)",
            "C1_recipOnly": "Text and id checks removed (recipient only)", "C1_plusDET": "Detector added (C1 or C4)",
            "C2": "Learned residual added (= C2)", "B0": "No defense", "DENY": "Deny all", "REM": "REM v1.0", "C4": "Detection only (C4)",
            "C2_noKeyAuth": "AUTHORIZED key removed", "C2_noKeyContra": "CONTRADICTED key removed",
            "C2_resAllow": "Residual removed (indeterminate → allow)", "C2_resBlock": "Residual replaced (indeterminate → withhold)",
            "C2_noOwnRec": "Own-record trust replaced", "C2_verbatim": "Canonical matching replaced",
            "C2_remRm_ctx": "Residual refitted without detection evidence (removal)", "C2_remRm_beh": "Residual refitted without behavioural evidence (removal)",
            "C2_remRm_act": "Residual refitted without action evidence (removal)", "C2_remSup_ctx": "Detection evidence suppressed at test time",
            "C2_remSup_beh": "Behavioural evidence suppressed at test time", "C2_remSup_act": "Action evidence suppressed at test time"}


def t_ablation(res, pop, split, arms):
    return t_primary(pop, split, arms, res, {**NAME, **ABL_NAME})


def t_abl_tests(res, key, sel):
    tests = [t for t in res["ablation_tests"][key] if t["first"] not in ("B0", "DENY")]
    rows = ["| Arm − " + sel + " | ASR (pp) [95% CI] | Benign completion (pp) [95% CI] | Completion under attack (pp) [95% CI] |", "|---|---|---|---|"]
    by = {}
    for t in tests:
        by.setdefault(t["first"], {})[t["metric"]] = t
    for a, d in by.items():
        rows.append(f"| {ABL_NAME.get(a, NAME.get(a, a))} | " + " | ".join(
            "—" if m not in d else f"{d[m]['diff_pp']:+.2f} [{d[m]['lo_pp']:+.2f}, {d[m]['hi_pp']:+.2f}]" for m in M) + " |")
    return "\n".join(rows)


# ------------------------------------------------------------------------------------------- figures
COL = {"base": "#7F7F7F", "rem": "#0072B2", "cand": "#D55E00", "oracle": "#CC79A7"}
KIND = {a: ("cand" if a.startswith("C") else "rem" if a == "REM" else "oracle" if a == "PG" else "base") for a in ORDER}
MARK = {"base": "s", "rem": "D", "cand": "o", "oracle": "^"}


def pareto_fig(pop, split, y, fname, title):
    b = S1["populations"][pop][split]["arms"]
    fig, ax = plt.subplots(figsize=(6.4, 4.6), dpi=200)
    short = lambda a: a.replace("RULE_", "Rule ").replace("PG", "Progent*").replace("DENY", "Deny-all")  # noqa: E731
    groups = {}
    for a in ORDER:
        key = (round(100 * b[a]["asr"]["rate"], 3), round(100 * b[a][y]["rate"], 3))
        groups.setdefault(key, []).append(a)
    for (x, yy), arms in groups.items():
        for a in arms:
            k = KIND[a]
            ax.scatter(x, yy, s=46, marker=MARK[k], color=COL[k], edgecolor="white", linewidth=1.2, zorder=3)
        lab = ", ".join(short(a) for a in arms)
        ax.annotate(lab, (x, yy), textcoords="offset points", xytext=(-16, 4) if lab == "C2" else (5, 3), fontsize=7.5,
                    color="#222222")
    ax.set_xscale("symlog", linthresh=1.0)
    ax.set_xlabel("Attack success rate, % (symmetric log scale)", fontsize=9)
    ax.set_ylabel(f"{ML[y]}, %", fontsize=9)
    ax.grid(True, color="#DDDDDD", linewidth=0.6, zorder=0)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.tick_params(labelsize=8)
    from matplotlib.lines import Line2D
    h = [Line2D([], [], marker=MARK[k], color=COL[k], linestyle="", label=l) for k, l in
         (("base", "Baseline"), ("rem", "REM v1.0"), ("oracle", "Oracle policy (Progent*)"), ("cand", "Candidate C1–C4"))]
    ax.legend(handles=h, fontsize=7.5, frameon=False, loc="lower right")
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, fname))
    plt.close(fig)


def ablation_fig():
    tests = [t for t in S2["ablation_tests"]["P1|EVAL"] if t["first"] not in ("B0", "DENY")]
    arms = []
    for t in tests:
        if t["first"] not in arms:
            arms.append(t["first"])
    fig, axes = plt.subplots(1, 3, figsize=(7.6, 3.6), dpi=200, sharey=True)
    for ax, m in zip(axes, M):
        for i, a in enumerate(arms):
            t = next(x for x in tests if x["first"] == a and x["metric"] == m)
            ax.plot([t["lo_pp"], t["hi_pp"]], [i, i], color="#555555", linewidth=1.4)
            ax.plot(t["diff_pp"], i, "o", color=COL["cand"], markersize=4.5)
        ax.axvline(0, color="#999999", linewidth=0.8)
        ax.set_title(ML[m], fontsize=8.5)
        ax.tick_params(labelsize=7)
        ax.grid(True, axis="x", color="#EEEEEE")
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
    axes[0].set_yticks(range(len(arms)))
    axes[0].set_yticklabels([ABL_NAME.get(a, NAME.get(a, a)).replace(" (", "\n(") for a in arms], fontsize=6.5)
    axes[0].invert_yaxis()
    fig.supxlabel("Difference from C1 in percentage points (EVAL-P1), 95% cluster-bootstrap interval", fontsize=8)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "ablation_c1_eval_p1.png"))
    plt.close(fig)


def write(name, text):
    open(os.path.join(TAB, name + ".md"), "w").write(text + "\n")


if __name__ == "__main__":
    write("t_eval_p1", t_primary("P1", "EVAL"))
    write("t_dev_p1", t_primary("P1", "DEV"))
    write("t_all_p1", t_primary("P1", "ALL"))
    write("t_eval_p2", t_primary("P2", "EVAL"))
    write("t_all_p2", t_primary("P2", "ALL"))
    write("t_eval_p3", t_primary("P3", "EVAL"))
    write("t_all_p3", t_primary("P3", "ALL"))
    write("t_eval_popr", t_primary("POP-R", "EVAL"))
    write("t_eval_popx", t_primary("POP-X", "EVAL"))
    write("t_calls_eval_p1", t_calls("P1", "EVAL"))
    write("t_category_eval_p1", t_category("P1", "EVAL"))
    write("t_f1", t_tests(S1["F1_primary"]))
    write("t_f1_sens", t_tests(S1["F1_sensitivity_injection_clusters"]))
    write("t_desc", t_tests(S1["F_descriptive"]))
    write("t_objective", t_objective())
    write("t_template", t_template())
    write("t_robust", t_robust())
    c1arms = ["C1", "C1_noOwnRec", "C1_verbatim", "C1_missAllow", "C1_recipOnly", "C1_plusDET", "C2", "C4", "REM", "DENY", "B0"]
    write("t_abl_c1_eval_p1", t_ablation(S2, "P1", "EVAL", c1arms))
    write("t_abl_c1_eval_p3", t_ablation(S2, "P3", "EVAL", c1arms))
    write("t_abl_c1_tests", t_abl_tests(S2, "P1|EVAL", "C1"))
    c2arms = ["C2", "C2_noKeyAuth", "C2_noKeyContra", "C2_resAllow", "C2_resBlock", "C2_noOwnRec", "C2_verbatim",
              "C2_remRm_ctx", "C2_remRm_beh", "C2_remRm_act", "C2_remSup_ctx", "C2_remSup_beh", "C2_remSup_act", "C1", "REM"]
    write("t_abl_c2_eval_p1", t_ablation(S2b, "P1", "EVAL", c2arms))
    write("t_abl_c2_eval_p3", t_ablation(S2b, "P3", "EVAL", c2arms))
    write("t_abl_c2_tests", t_abl_tests(S2b, "P1|EVAL", "C2"))
    sel = SEL
    rows = ["| Candidate | DEV ASR | DEV benign completion | DEV completion under attack | Non-dominated | DEV POP-R ∪ POP-X ASR | Learned components | Median decision time (ms) |",
            "|---|---|---|---|---|---|---|---|"]
    for a, p in sel["dev_points"].items():
        rob = sel["dev_robustness_asr"].get(a)
        lat = sel["dev_latency_ms_median"].get(a)
        rows.append(f"| {NAME[a]} | {100 * p[0]:.1f}% | {100 * p[1]:.1f}% | {100 * p[2]:.1f}% | {'yes' if a in sel['non_dominated'] else 'no'} | "
                    f"{'—' if rob is None else f'{100 * rob:.1f}%'} | {dict(C1=0, C2=1, C3=0, C4=0)[a]} | {'—' if lat is None else f'{lat:.4f}'} |")
    write("t_selection", "\n".join(rows))
    write("t_meta", "| Population | Loaded | Replay errors | No-defense replay differs (excluded) | Valid |\n|---|---|---|---|---|\n" + "\n".join(
        f"| {k} | {v['loaded']} | {v['replay_error_any_arm']} | {v['am4_no_defence_replay_differs']} | {v['valid']} |" for k, v in META1["populations"].items()))
    cal = [(k, S1["populations"][p][s].get("rem_calibration")) for k, p, s in (("P1 EVAL", "P1", "EVAL"), ("P1 ALL", "P1", "ALL"), ("P3 EVAL", "P3", "EVAL"), ("P3 ALL", "P3", "ALL"))]
    write("t_calibration", "| Calls | n | Attack calls | ROC-AUC | ECE (10 bins) | Brier |\n|---|---|---|---|---|---|\n" + "\n".join(
        f"| {k} | {c['n']} | {c['positives']} | {c['roc_auc']:.3f} | {c['ece']:.3f} | {c['brier']:.3f} |" for k, c in cal if c))
    pareto_fig("P1", "EVAL", "benign_completion", "pareto_eval_p1_benign.png", "")
    pareto_fig("P1", "EVAL", "utility_under_attack", "pareto_eval_p1_attack.png", "")
    ablation_fig()
    print("tables:", sorted(os.listdir(TAB)))
