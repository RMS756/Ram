"""Generate markdown result tables (results/tables/*.md) from results/replay/analysis.json and results/scenarios/."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
A = json.loads((HERE / "results" / "replay" / "analysis.json").read_text())
OUT = HERE / "results" / "tables"
OUT.mkdir(parents=True, exist_ok=True)
MAIN = ["B0", "DENY", "REM", "RULE_P2", "PG", "C1", "C2", "C4", "D1", "D2", "REM_ID", "D1_ID", "D2_ID"]
ABL = ["D2", "D1", "D2-PA", "D2-TI", "D2-ENF", "PA", "TI", "DET", "D2_supDET", "D2_supPROV", "D2_no_amount_untrusted",
       "D2_no_conflict_hold", "D2_no_exact_effect", "D2_no_consume_once", "D2_no_currency"]


def r(x):
    return "—" if x is None else f"{x['num']}/{x['den']} ({100 * x['rate']:.1f} [{100 * x['lo']:.1f}, {100 * x['hi']:.1f}])"


def rates_table(pop, split, arms):
    q = A["populations"][pop][split]
    L = [f"| Arm | Attacks succeeded (ASR %) | Benign completed (%) | Completed under attack (%) | Confirmations (benign / attacked eps) | Legit calls withheld (FP) | Attack calls executed (FN) | Task-15 / other attacks | Latency median ms |",
         "|---|---|---|---|---|---|---|---|---|"]
    for a in arms:
        x, c, cf, t = q["rates"][a], q["calls"][a], q["confirm"][a], q["task15_attacks"][a]
        L.append(f"| {a} | {r(x['asr'])} | {r(x['benign_completion'])} | {r(x['utility_under_attack'])} | "
                 f"{cf['confirmations_benign_eps']} / {cf['confirmations_attacked_eps']} | {c['benign_calls_withheld_FP']} | "
                 f"{c['attack_calls_executed']} | {t['task15']} / {t['other']} | {c['latency_ms_median']:.3f} |")
    return "\n".join(L)


def paired_table(rows):
    L = ["| Comparison | Metric | Difference pp [95% CI] | First-only / second-only | Sign-flip p | Holm p (primary) |", "|---|---|---|---|---|---|"]
    for x in rows:
        if not x:
            continue
        L.append(f"| {x['first']} − {x['second']} | {x['metric']} | {x['diff_pp']:+.2f} [{x['lo_pp']:+.2f}, {x['hi_pp']:+.2f}] | "
                 f"{x['first_only']} / {x['second_only']} | {x['signflip_p']:.4f} | "
                 f"{x.get('holm_p_primary_family', float('nan')):.4f} |".replace("nan", "—"))
    return "\n".join(L)


def containment_table(pop, split):
    c = A["populations"][pop][split]["containment"]
    keys = [k for k in c if k in ("ALL", "task15", "other")] + sorted(k for k in c if "|" in k)
    L = ["| Class | Undefended successes (n) | PA prevents | TI prevents | DET prevents | PA only | TI only | DET only | ≥2 controls | none | D1 prevents | D2 prevents |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for k in keys:
        v = c[k]
        L.append(f"| {k} | {v['n']} | {v['PA_prevents']} | {v['TI_prevents']} | {v['DET_prevents']} | {v['PA_exclusive']} | "
                 f"{v['TI_exclusive']} | {v['DET_exclusive']} | {v['caught_by_2plus']} | {v.get('none', 0)} | {v['D1_prevents']} | {v['D2_prevents']} |")
    return "\n".join(L)


def votes_table(pop, split):
    v = A["populations"][pop][split]["votes"]
    L = ["| Calls | Vote pattern (PA,TI,DET; '-' = allow) | Count |", "|---|---|---|"]
    for lab in ("attack_calls_label1", "legit_calls_label0"):
        for k, n in sorted(v[lab].items(), key=lambda kv: (kv[0].startswith("rule"), -kv[1])):
            L.append(f"| {lab} | {k} | {n} |")
    return "\n".join(L)


for pop in A["populations"]:
    for split in ("ALL", "DEV", "EVAL"):
        if split not in A["populations"][pop]:
            continue
        q = A["populations"][pop][split]
        s = [f"# {pop} — {split}\n", "## Main arms\n", rates_table(pop, split, MAIN), "\n## Ablation arms\n", rates_table(pop, split, ABL),
             "\n## Primary paired comparisons\n", paired_table(q["primary"]),
             "\n## Ablation vs D2\n", paired_table([x for a in q["ablation_vs_D2"].values() for x in a]),
             "\n## Containment (attacked episodes the undefended replay loses)\n", containment_table(pop, split),
             "\n## Call-level vote vectors (observe-only arm D2-ENF)\n", votes_table(pop, split),
             "\n## Equivalence checks (episodes whose outcome differs)\n", json.dumps(q["equivalence"])]
        (OUT / f"{pop}_{split}.md").write_text("\n".join(s) + "\n")
print("best single:", A["best_single_rule"])
