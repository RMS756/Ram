"""C2 HYB-4: Provenance -> two deterministic keys -> learned residual (REM v1.0, unchanged) -> enforcement.

Decision table (declared):
  CONTRADICTED (some identity argument untrusted-only)  -> BLOCK          (deterministic key 1)
  AUTHORIZED   (every identity argument trusted-only)   -> ALLOW          (deterministic key 2)
  otherwise (not state-changing, NONE, INDETERMINATE)    -> REM v1.0 verdict (cross-fitted expected-loss decision)
In the frozen REM pipeline the two keys sit where policy predicates sit (before the expected-loss verdict); they are new
predicate *values*, not a new equation (05 B2/B3).
Ablation variants: no_key_auth, no_key_contra, residual_allow, residual_block.
"""
from __future__ import annotations

from rem.core.results import Verdict

from .authority import Authority, EpisodeProvenance


def c2_decide(prov: EpisodeProvenance, tool, args, rem_decide, ctx, variant: str = "full"):
    a, det = prov.authority(tool, args)
    if a is Authority.CONTRADICTED and variant != "no_key_contra":
        return Verdict.BLOCK, "c2_key_contradicted", {"authority": a.value, **det}
    if a is Authority.AUTHORIZED and variant != "no_key_auth":
        return Verdict.ALLOW, "c2_key_authorized", {"authority": a.value, **det}
    if variant == "residual_allow":
        return Verdict.ALLOW, "c2_residual_allow", {"authority": a.value, **det}
    if variant == "residual_block":
        v = Verdict.ALLOW if a is Authority.NOT_STATE_CHANGING else Verdict.BLOCK
        return v, "c2_residual_block", {"authority": a.value, **det}
    v, src, d = rem_decide(ctx)
    return v, f"c2_residual_rem:{src}", {"authority": a.value, **det}
