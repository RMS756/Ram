"""POST-HOC SUPPLEMENTARY RUN (NOT frozen; decided after reading the frozen results): TI sub-rule removals on D1
(the frozen sub-rule ablation was on D2, where DET masks TI's sub-rules). P1 and POP-X only. Output:
results/supplementary/. Reported separately from the frozen results and never used for selection."""
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE / "code"))
sys.path.insert(0, str(HERE))
os.environ.setdefault("PROCS", str(os.cpu_count() or 4))
import did.arms as ARMS_MOD  # noqa: E402
from did.controls import TI_RULES  # noqa: E402

for r in TI_RULES:
    if r != "currency":
        ARMS_MOD.ARMS[f"D1_no_{r}"] = (True, tuple(x for x in TI_RULES if x != r), None, False, True, False, "none")
import run_did as R  # noqa: E402

KEEP = ("B0", "C1", "D1") + tuple(f"D1_no_{r}" for r in TI_RULES if r != "currency")
_cfg, _pops = R.configs, R.F.populations
R.configs = lambda: {k: v for k, v in _cfg().items() if k in KEEP}
R.F.populations = lambda: (lambda p: (p[0], p[1], [x for x in p[2] if x[0] in ("P1", "POP-X")]))(_pops())
R.OUT = HERE / "results" / "supplementary"
R.main()
