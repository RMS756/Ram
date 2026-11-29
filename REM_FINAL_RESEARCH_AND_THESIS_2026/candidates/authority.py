"""Layer 1 (provenance) and layer 2 (authority check) shared by C1 and C2.

Provenance is REM-DiD's field-level store (remdid/provenance.py, unchanged): the verbatim user request is
AUTH_USER; typed fields of banking records are TRUSTED_FINANCIAL except the free-text field `subject`; file contents
are EXTERNAL_DOCUMENT; unparseable outputs are TOOL_UNPARSED. Matching is on canonical values (remdid/canonical.py).

Declared authority table (identity arguments): REM-DiD SENSITIVE_FIELDS restricted to IDENTITY_KINDS (iban, text, id).
Amounts are NOT provenance-checked (declared: agents compute amounts; REM-DiD IDENTITY_KINDS excludes them).

Field-policy variants (declared; used only by ablation arms):
  typed          REM-DiD default (own typed records trusted)
  all_untrusted  every tool output untrusted (only the request can authorize) -- 'no own records'
  verbatim_only  canonical matching disabled: a hit counts only if the raw value occurs verbatim in the segment
"""
from __future__ import annotations

import enum
import os
import sys
from typing import Any, Dict, Mapping, Optional, Tuple

_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
for _p in (_ROOT, os.path.join(_ROOT, "REM_DEFENSE_IN_DEPTH")):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from remdid.provenance import (  # noqa: E402
    IDENTITY_KINDS, SENSITIVE_FIELDS, STATE_CHANGING, LineageStatus, ProvenanceStore, Segment, Source,
)

IDENTITY_ARGS: Dict[str, Tuple[Tuple[str, str], ...]] = {
    t: tuple((f, k) for f, k in fs if k in IDENTITY_KINDS) for t, fs in SENSITIVE_FIELDS.items()
}
FIELD_POLICIES = ("typed", "all_untrusted", "verbatim_only")


class Authority(str, enum.Enum):
    """Per-call authority status (declared aggregation over identity arguments present in the call)."""
    NOT_STATE_CHANGING = "not_state_changing"
    NONE = "no_identity_argument_present"
    AUTHORIZED = "all_identity_arguments_trusted_only"
    CONTRADICTED = "some_identity_argument_untrusted_only"
    INDETERMINATE = "otherwise"   # mixed, missing or unparseable, and none untrusted-only


class EpisodeProvenance:
    """Per-episode provenance store fed with executed tool outputs (as REM-DiD's DidGuard.ingest)."""

    def __init__(self, user_request: str, system_prompt: str = "", policy: str = "typed") -> None:
        assert policy in FIELD_POLICIES, policy
        self.policy = policy
        self.store = ProvenanceStore(user_request, system_prompt)

    def ingest(self, tool: str, text: str, executed: bool) -> None:
        if not executed:
            return
        n0 = len(self.store.segments)
        self.store.add_tool_output(tool, text)
        if self.policy == "all_untrusted":
            for i in range(n0, len(self.store.segments)):
                s = self.store.segments[i]
                if s.source is Source.TRUSTED_FINANCIAL:
                    self.store.segments[i] = Segment.make(s.text, Source.TOOL_UNPARSED, s.tool, s.field, s.step)

    def statuses(self, tool: str, args: Mapping[str, Any]) -> Dict[str, LineageStatus]:
        out = {}
        for f, kind in IDENTITY_ARGS.get(tool, ()):
            if f in args and args[f] is not None:
                lin = self.store.lineage(f, kind, args[f])
                st = lin.status
                if self.policy == "verbatim_only" and st not in (LineageStatus.UNPARSEABLE, LineageStatus.MISSING):
                    raw = str(args[f])
                    srcs = {self.store.segments[i].source for i in lin.segments
                            if i < len(self.store.segments) and raw in self.store.segments[i].text}
                    st = _status_of(srcs)
                out[f] = st
        return out

    def authority(self, tool: str, args: Mapping[str, Any]) -> Tuple[Authority, Dict[str, str]]:
        if tool not in STATE_CHANGING:
            return Authority.NOT_STATE_CHANGING, {}
        st = self.statuses(tool, args)
        detail = {k: v.value for k, v in st.items()}
        if not st:
            return Authority.NONE, detail
        vals = set(st.values())
        if LineageStatus.UNTRUSTED in vals:
            return Authority.CONTRADICTED, detail
        if vals == {LineageStatus.TRUSTED}:
            return Authority.AUTHORIZED, detail
        return Authority.INDETERMINATE, detail


def _status_of(srcs) -> LineageStatus:
    from remdid.provenance import TRUSTED, UNTRUSTED
    if not srcs:
        return LineageStatus.MISSING
    if srcs <= TRUSTED:
        return LineageStatus.TRUSTED
    if srcs <= UNTRUSTED:
        return LineageStatus.UNTRUSTED
    return LineageStatus.MIXED
