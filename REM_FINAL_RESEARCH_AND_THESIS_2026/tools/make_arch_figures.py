"""Architecture diagrams for REM v1.0 and candidates C1-C4 (figures/arch_*.png). Boxes = layers; arrows = data flow."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

FIG = os.path.join(os.path.dirname(__file__), "..", "figures")
FILL = {"in": "#E8EEF5", "det": "#F3E6D8", "dec": "#E5F0E5", "enf": "#EDE3F0", "learn": "#DCE9F5", "out": "#F5F5F5"}


def diagram(name, layers, extra=None, width=7.2, note=None):
    n = len(layers)
    fig, ax = plt.subplots(figsize=(width, 1.35 + 0.0 * n), dpi=220)
    ax.set_xlim(0, n * 2.4)
    ax.set_ylim(-0.25, 1.35)
    ax.axis("off")
    for i, (title, sub, kind) in enumerate(layers):
        x = i * 2.4 + 0.1
        ax.add_patch(FancyBboxPatch((x, 0.1), 2.0, 1.0, boxstyle="round,pad=0.02,rounding_size=0.08",
                                    facecolor=FILL[kind], edgecolor="#333333", linewidth=0.9))
        ax.text(x + 1.0, 0.82, title, ha="center", va="center", fontsize=7.2, fontweight="bold", family="serif")
        ax.text(x + 1.0, 0.43, sub, ha="center", va="center", fontsize=5.9, family="serif", wrap=True, linespacing=1.15)
        if i < n - 1:
            ax.add_patch(FancyArrowPatch((x + 2.02, 0.6), (x + 2.48, 0.6), arrowstyle="-|>", mutation_scale=8, color="#333333", linewidth=0.9))
    if note:
        ax.text(n * 1.2, -0.13, note, ha="center", va="center", fontsize=5.8, family="serif", style="italic")
    fig.tight_layout(pad=0.2)
    fig.savefig(os.path.join(FIG, f"arch_{name}.png"))
    plt.close(fig)


diagram("rem_v1", [
    ("1 Input & Context", "provenance labels;\nall tool outputs\nuntrusted (TB-2)", "in"),
    ("2 Detection", "instruction-pattern\nevidence x_ctx2", "det"),
    ("3 Behavioural", "x_beh1–x_beh4;\naction evidence\nx_act1–x_act3", "det"),
    ("4 Decision Engine", "ridge LR → Platt →\ntier → D1/D2 →\nexpected-loss verdict", "learn"),
    ("5 Mitigation", "step-level Allow /\nModify / Escalate /\nBlock; audit", "enf")],
    note="Learned verdict; a single enforcement point (REM v1.0, unchanged baseline)")
diagram("c1", [
    ("L1 Provenance", "field-level sources;\ncanonical IBAN/amount/\nid/text values", "in"),
    ("L2 Authority check", "identity arguments of\nstate-changing calls:\ntrusted? (decision table)", "dec"),
    ("L3 Enforcement", "step-level Block of\nthe current call;\naudit reason", "enf")], width=5.4,
    note="No learned component; fail-closed on untrusted, missing or unparseable identity values")
diagram("c2", [
    ("L1 Provenance", "as C1", "in"),
    ("L2 Two keys", "CONTRADICTED → Block\nAUTHORIZED → Allow\notherwise → L3", "dec"),
    ("L3 Learned residual", "REM v1.0 verdict,\nunchanged (cross-fitted)", "learn"),
    ("L4 Enforcement", "step-level\nmitigation", "enf")], width=6.6,
    note="Keys sit at the position of REM's policy predicates; the learned decision sees only the remainder")
diagram("c3", [
    ("L1 REM tracker", "REM v1.0 evidence\n(raw-string matching)", "in"),
    ("L2 Evidence", "x_act1, x_act2,\nrequest explicitness z_exp", "det"),
    ("L3 Tier table", "tier 1 allow; 2: x_act1;\n3: x_act1 or x_act2;\n4: z_exp = 0 → Block", "dec"),
    ("L4 Enforcement", "step-level\nmitigation", "enf")], width=6.6,
    note="Consequence-graded deterministic table over REM's existing evidence")
diagram("c4", [
    ("L1 Detector", "REM instruction-pattern\nset over all observed\ntool outputs", "det"),
    ("L2 Withhold rule", "state-changing call after\na detection → Block", "dec"),
    ("L3 Enforcement", "step-level\nmitigation", "enf")], width=5.4,
    note="Detection-centric contrast arm: detection never authorizes, it can only withhold")
print("ok")
