"""Defense-in-depth review (29 Nov 2026): independent security controls composed by verdict severity.

Controls (each returns its own vote; no shared mutable state between controls):
  PA   provenance authorization of identity arguments (= C1 PA-3's table, imported unchanged)
  TI   transaction integrity / effect authorization (new; literature-grounded rules, no score, no threshold)
  DET  indirect-injection detection with a confirmation response (REM v1.0's declared pattern set)
  ENF  step-level enforcement (REM v1.0's mitigation, unchanged)
No equation, score or threshold is introduced. C1-C4, REM v1.0 and REM_FINAL_RESEARCH_AND_THESIS_2026 are read-only.
"""
