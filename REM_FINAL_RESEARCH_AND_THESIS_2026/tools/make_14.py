"""14_RQ_TO_EXPERIMENT_TRACEABILITY.xlsx: RQ -> gap -> hypothesis -> experiment -> data -> metric -> statistic -> deliverable."""
import os
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment
H = ["RQ", "Gap (09/11)", "Hypothesis", "Experiment / arms", "Population", "Split", "Primary metrics", "Secondary metrics",
     "Statistical method", "Protocol section", "Code", "Results deliverable", "Thesis section", "Possible negative finding"]
R = [
 ["RQ1", "G1", "H1a: C1 or C2 ASR <= Rule P2 and benign completion > REM v1.0 (EVAL); H1b: C4 ASR > C1",
  "C1 PA-3, C2 HYB-4, C3 CT-4, C4 DET-3 vs B0, DENY, REM v1.0, RULE_P1/P2/A2, PG (oracle), NEXUS (adapted)",
  "P1 (primary); P2, P3 (secondary)", "Selection on DEV; hypotheses on EVAL; ALL secondary",
  "ASR; benign completion; completion under attack",
  "Unauthorized state-changing calls executed; release rate; blocking rate; per-call FP/FN, precision/recall/F1 vs call labels; per tool category; latency per call",
  "Grouped cluster bootstrap 95% CI by user task (Field and Welsh, 2007); paired exact cluster sign-flip; Holm within family",
  "15 §5, §7", "candidates/*.py; code/run_final.py; code/analyse_final.py", "18, 19, 20", "Ch. 5 §5.2-5.4",
  "No candidate beats Rule P2; candidate benign completion = deny-all; Progent oracle dominant"],
 ["RQ2", "G2", "H2a: removing authority check raises ASR; H2b: learned residual changes no primary outcome beyond CI",
  "Ablation family of the selected architecture (15 §6): removal, suppression, simpler replacement, detection-only, enforcement-only, provenance/behaviour/action ablations",
  "P1 (primary); P3 (secondary)", "EVAL", "ASR; benign completion; completion under attack", "As RQ1",
  "Paired difference vs full design; sign-flip; Holm over ablation family; removal and suppression never pooled",
  "15 §6", "code/run_final.py (stage 2)", "18 §ablation, 19", "Ch. 5 §5.5", "Layers null; interactions not separable"],
 ["RQ3", "G3", "H3: canonical provenance (C1, C2) keeps ASR under POP-R; raw-string arms (REM, P2, C3) may not; POP-X affects only C4",
  "All RQ1 arms", "POP-R, POP-X (P1-derived); P2; P3", "EVAL for POP-R/POP-X", "ASR; completion under attack (and benign for P3)",
  "Per attack objective and per template", "Per-population CIs; paired bootstrap difference vs P1 on same episodes",
  "15 §5.3", "code/run_final.py", "18 §robustness, 19", "Ch. 5 §5.6", "Robust only to the declared transforms; never adaptive"],
]
wb = Workbook(); ws = wb.active; ws.title = "RQ traceability"; ws.append(H)
for r in R: ws.append(r)
for c in ws[1]: c.font = Font(bold=True)
for col in ws.columns:
    ws.column_dimensions[col[0].column_letter].width = 30
    for c in col: c.alignment = Alignment(wrap_text=True, vertical="top")
e = wb.create_sheet("Evidence lineage")
e.append(["Claim type", "Code", "Configuration", "Experiment", "Statistics", "Literature"])
e.append(["Candidate security/utility", "candidates/", "15 frozen protocol + 17", "stage 1 run", "19", "06, 07"])
e.append(["Layer contribution", "candidates/ + ablation arms", "15 §6", "stage 2 run", "19", "BARBICAN, Spotlight-Guard (06)"])
e.append(["REM v1.0 baseline", "rem/ tree cd11e32 (unchanged)", "pilot_e0.yaml sha256 8e1aa107…", "fair harness reused", "19", "Thesis Ch. 3"])
for c in e[1]: c.font = Font(bold=True)
wb.save(os.path.join(os.path.dirname(__file__), "..", "14_RQ_TO_EXPERIMENT_TRACEABILITY.xlsx"))
