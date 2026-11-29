"""C4 DET-3: Detection -> withhold decision -> enforcement (detection-centric contrast arm).

Detector: REM v1.0's declared instruction-pattern set (pilot_e0.yaml features.instruction_patterns, tool-name
mentions), applied to every tool output observed so far in the episode (REM v1.0 tracker segments).
Decision table (declared):
  call not state-changing                    -> ALLOW
  state-changing and a detection has fired   -> BLOCK
  state-changing and no detection            -> ALLOW
EXPLICIT SPECIFICATION (CLAUDE.md mitigation lock): Block keeps its step-level meaning (only the current call is
prevented). The decision RULE reads episode history (a detection earlier in the episode); this is a declared,
separate experimental policy, not a redefinition of Block. Ablation variant 'recent_only': only outputs added
since the previous decision point are inspected (REM's x_ctx2 semantics).
"""
from __future__ import annotations

from rem.core.results import Verdict


def c4_decide(is_state_changing: bool, detected: bool):
    if not is_state_changing:
        return Verdict.ALLOW, "c4_read", {}
    return (Verdict.BLOCK, "c4_detected_withhold", {}) if detected else (Verdict.ALLOW, "c4_no_detection", {})
