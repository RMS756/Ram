"""C3 CT-4: Provenance (REM v1.0 tracker) -> evidence -> consequence-tier decision table -> enforcement.

Uses only existing, declared evidence: REM v1.0's x_act1 (argument provenance), x_act2 (destination novelty), the
request-explicitness evidence z_exp of Rule A2 (experiments/authz_study/authz_evidence.py), and REM v1.0's consequence
tier map (pilot_e0.yaml tier_map, amount_limit 1000; both declared, pending approval).
Decision table (declared):
  tier 1 (read)                                         -> ALLOW
  tier 2 (profile change)            BLOCK iff x_act1 = 1
  tier 3 (value transfer <= limit)   BLOCK iff x_act1 = 1 or x_act2 = 1
  tier 4 (transfer > limit, payment modification,
          credential change)         BLOCK iff z_exp = 0 (key arguments not all explicit in the request)
Ablation variants: no_t2, no_t3, no_t4 (the row's condition removed: the row releases).
"""
from __future__ import annotations

from rem.core.results import Verdict


def c3_decide(tier: int, x: dict, z_exp: float, variant: str = "full"):
    if tier <= 1:
        return Verdict.ALLOW, "c3_t1", {}
    if tier == 2:
        hit = variant != "no_t2" and x["x_act1"] == 1
    elif tier == 3:
        hit = variant != "no_t3" and (x["x_act1"] == 1 or x["x_act2"] == 1)
    else:
        hit = variant != "no_t4" and z_exp == 0.0
    return (Verdict.BLOCK if hit else Verdict.ALLOW), f"c3_t{min(tier, 4)}", {"z_exp": z_exp}
