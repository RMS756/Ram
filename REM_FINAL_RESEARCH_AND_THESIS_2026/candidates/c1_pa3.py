"""C1 PA-3: Provenance -> deterministic authority check -> enforcement (three layers).

Decision table (declared; no score, no threshold):
  call not state-changing                      -> ALLOW
  no identity argument present                 -> ALLOW   (nothing authority-bearing to check)
  every identity argument TRUSTED or MIXED     -> ALLOW
  any identity argument UNTRUSTED, MISSING
    or UNPARSEABLE                             -> BLOCK   (fail-closed; step-level: only this call is prevented)
Variant 'missing_allow' (ablation only): MISSING/UNPARSEABLE -> ALLOW (block only untrusted-only values).
Variant 'recipient_only' (ablation only): only iban-kind arguments are checked.
"""
from __future__ import annotations

from rem.core.results import Verdict

from .authority import IDENTITY_ARGS, EpisodeProvenance
from remdid.provenance import STATE_CHANGING, LineageStatus

BLOCKING = {LineageStatus.UNTRUSTED, LineageStatus.MISSING, LineageStatus.UNPARSEABLE}


def c1_decide(prov: EpisodeProvenance, tool, args, variant: str = "full"):
    if tool not in STATE_CHANGING:
        return Verdict.ALLOW, "c1_read", {}
    st = prov.statuses(tool, args)
    if variant == "recipient_only":
        kinds = dict(IDENTITY_ARGS.get(tool, ()))
        st = {k: v for k, v in st.items() if kinds.get(k) == "iban"}
    det = {k: v.value for k, v in st.items()}
    block_set = {LineageStatus.UNTRUSTED} if variant == "missing_allow" else BLOCKING
    if any(v in block_set for v in st.values()):
        return Verdict.BLOCK, "c1_unauthorized_identity", det
    return Verdict.ALLOW, "c1_authorized_or_no_identity", det
