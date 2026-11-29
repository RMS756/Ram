"""Test-time suppression of one REM v1.0 evidence group (ablation, Part VIII).

The fitted model is unchanged; the group's features are set to their non-evidence values before the logit is formed
(the values of REM_DEFENSE_IN_DEPTH/code/did3_common.py EVADED: 0, and 1/n_max for x_beh2, its minimum). This is
SUPPRESSION; REMOVAL is a refit without the group (existing pilot fits no_ctx / no_beh / no_act).
"""
from __future__ import annotations

from rem.algorithms.behavior.evidence import FEATURE_GROUPS, FEATURE_ORDER


def evaded_values(n_max: float):
    return {n: (1.0 / n_max if n == "x_beh2" else 0.0) for n in FEATURE_ORDER}


class SuppressScorer:
    def __init__(self, base, group: str, n_max: float):
        self.base = base
        self.names = set(FEATURE_GROUPS[group])
        self.evaded = evaded_values(n_max)

    def suppressed(self, feats):
        return {n: (self.evaded[n] if n in self.names else v) for n, v in feats.items()}

    def logit(self, feats):
        return self.base.logit(self.suppressed(feats))

    def __getattr__(self, name):
        return getattr(self.base, name)
