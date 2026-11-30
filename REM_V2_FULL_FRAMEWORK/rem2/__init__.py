"""REM 2.0 — the five-layer REM framework with D1 as the Layer-4 decision engine (new, separately versioned).

VERSION STATUS. REM v1.0 (rem/, tree cd11e32; ridge LR -> Platt -> expected-loss Bayes) is NOT modified and remains the
frozen historical version. REM 2.0 replaces the Layer-4 decision engine with D1 on the user's explicit direction
(29-30 Nov 2026: "D1 remains the selected primary deterministic decision algorithm inside REM"), which CLAUDE.md change
control classes as a frozen-design change: [SUPERVISOR DECISION REQUIRED] for adoption in the thesis (see
REM_V2_FULL_FRAMEWORK/protocol/DESIGN_DECISIONS.md). No equation, score, threshold or learned parameter is introduced.
"""
VERSION = "REM-2.0"
