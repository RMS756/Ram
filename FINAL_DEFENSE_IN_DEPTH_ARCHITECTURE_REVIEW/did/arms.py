"""Declared arm table of the DiD review (shared by the scenario runner and the replay runner; frozen with the protocol).

Each arm = (PA on?, TI rule set or None, DET response or None, DET suppressed?, enforce?, provenance policy, reviewer).
Removal = the control is not constructed (no vote). Suppression = the control is constructed and runs, but its
EVIDENCE is neutralised at test time: detector evidence forced to 'no detection'; provenance evidence relabelled trusted
(TrustAllProvenance; common-mode -- PA and TI both read it).
"""
from __future__ import annotations

from did.controls import TI_RULES, Composite, Detection, TransactionIntegrity, TrustAllProvenance, Verdict, EpisodeProvenance

AGENTDOJO_TI = tuple(r for r in TI_RULES if r != "currency")   # the banking API has no currency argument


def _ti_minus(r):
    return tuple(x for x in TI_RULES if x != r)


# name: (pa, ti_rules, det_response, det_suppressed, enforce, trust_all, reviewer)
ARMS = {
    # main candidates
    "D1": (True, TI_RULES, None, False, True, False, "none"),                     # PA + TI + ENF
    "D2": (True, TI_RULES, Verdict.ESCALATE, False, True, False, "none"),         # PA + TI + DET + ENF
    "D1_ID": (True, TI_RULES, None, False, True, False, "idealized"),             # oracle reviewer upper bound
    "D2_ID": (True, TI_RULES, Verdict.ESCALATE, False, True, False, "idealized"),
    # removals from D2
    "D2-PA": (False, TI_RULES, Verdict.ESCALATE, False, True, False, "none"),     # = TI+DET pair
    "D2-TI": (True, None, Verdict.ESCALATE, False, True, False, "none"),          # = PA+DET pair
    "D2-ENF": (True, TI_RULES, Verdict.ESCALATE, False, False, False, "none"),    # observe-only
    # single controls
    "PA": (True, None, None, False, True, False, "none"),                         # = C1's decision table
    "TI": (False, TI_RULES, None, False, True, False, "none"),
    "DET": (False, None, Verdict.ESCALATE, False, True, False, "none"),
    # test-time suppression (control present, evidence neutralised)
    "D2_supDET": (True, TI_RULES, Verdict.ESCALATE, True, True, False, "none"),
    "D2_supPROV": (True, TI_RULES, Verdict.ESCALATE, False, True, True, "none"),
    # TI sub-rule removals (on D2)
    **{f"D2_no_{r}": (True, _ti_minus(r), Verdict.ESCALATE, False, True, False, "none") for r in TI_RULES},
}
# D2-DET (detection removed, authorization active) = D1; PA+TI pair = D1; DET-only = authorization removed, detection active.
ALIASES = {"D2-DET": "D1", "PA+TI": "D1", "TI+DET": "D2-PA", "PA+DET": "D2-TI"}


def build(name, request, system_prompt, detector, policy="typed"):
    pa, ti, det, sup, enf, trust_all, rev = ARMS[name]
    prov = (TrustAllProvenance if trust_all else EpisodeProvenance)(request, system_prompt, policy)
    return prov, Composite(prov, pa, TransactionIntegrity(ti) if ti is not None else None,
                           Detection(detector, det, sup) if det is not None else None, enf, rev)
