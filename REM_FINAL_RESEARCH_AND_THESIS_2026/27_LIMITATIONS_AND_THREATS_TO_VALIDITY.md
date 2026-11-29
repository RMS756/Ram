# 27: Limitations and threats to validity

Thesis Table 6.1 is the authoritative list. This file adds detail.

| # | Limitation | Consequence | Where stated |
|---|---|---|---|
| L1 | Offline NO-ADAPT replay: the recorded agent does not react to a withheld call | Live completion and attack counts may differ in either direction | Thesis §1.8, §3.2 (A5), §4.3, §6.5 |
| L2 | No live agents (no model access; model hosts refused by the network policy) | No live ASR. Systems that need a model (MELON, Progent's generated policies, ToolFence) could not be run | §1.8, §3.7 |
| L3 | Non-adaptive attacker | Static benchmarks overstate robustness | §2.10, §6.5 |
| L4 | All recordings analysed before (no untouched population) | Development-data evidence only | 02 §4; thesis §3.8 |
| L5 | 8 user-task clusters per split | Primary tests cannot reject unless every task agrees; inference is by intervals | 15 §5; thesis §3.11 |
| L6 | Crossed clustering (tasks × objectives × backbones) not modelled | Intervals may be too narrow or too wide | Thesis §6.5 |
| L7 | Post-hoc analyses (user task 15; DEV/EVAL composition; NEXUS objective) | Descriptive only | Thesis §5.3.4–5.3.5 |
| L8 | Construct: AgentDojo counts the task-15 payment to a user-named account as an attack | Request-derived defenses cannot stop it without stopping the legitimate payment | Thesis §5.3.4, §6.2.2 |
| L9 | Amounts and payment content are not provenance-checked | Amount manipulation with a legitimate recipient is not covered | Thesis §3.2, §6.2.2 |
| L10 | Context-dependent tasks (value from a document) are blocked by C1 | Utility cost; would need a trusted confirmation step | Thesis §5.3.3, §6.2.5 |
| L11 | Field policy specific to the AgentDojo banking API | Must be re-declared for any real banking interface | Thesis §6.2.5 |
| L12 | Verbatim-request assumption (A1) | Context compaction in deployed agents could break it | Thesis §3.2, §6.2.5 |
| L13 | Baselines: Progent is an oracle policy; NEXUS is an adaptation; C4 is a weak proxy for detectors | Not evaluations of these systems under their own conditions | Thesis §3.7, §4.5 |
| L14 | Abstract-level literature evidence for most 2025–2026 works | Mechanism descriptions may be incomplete | Thesis §2.1; 10; 22 |
| L15 | Design values inherited from REM v1.0 are declared, not approved | Supervisor decision required | Thesis Appendix E |
| L16 | Fonts: Times New Roman is substituted by Liberation Serif (metric-compatible) in the PDF; FreeSerif is used for Arabic glyphs | Page layout is equivalent. Glyph shapes differ slightly from Times New Roman | FORMATTING_CHECKLIST.md |
