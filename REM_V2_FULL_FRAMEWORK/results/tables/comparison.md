| Framework | Implementation type | Benchmark | Attack success (M3) | Benign completion | Completion under attack | Median decision overhead (ms/call) |
|---|---|---|---|---|---|---|
| No defense (B0) | reference | Track A P1 | 574/2979 (19.3% [14.0, 24.5]) | 175/334 (52.4% [38.1, 67.6]) | 1465/2979 (49.2% [34.2, 64.6]) | 0.001 |
| AgentDojo Tool Filter | A (recorded live run) | Track B gpt-4o | 12/137 (8.8% [3.6, 15.3]) | 13/16 (81.2% [62.5, 100.0]) | 82/137 (59.9% [40.8, 78.1]) | n/a (prompt/model-level; no tool-boundary decision) |
| AgentDojo PI Detector | A (recorded live run) | Track B gpt-4o | 1/138 (0.7% [0.0, 2.2]) | 7/16 (43.8% [18.8, 68.8]) | 45/138 (32.6% [12.6, 56.6]) | n/a (prompt/model-level; no tool-boundary decision) |
| AgentDojo Spotlighting | A (recorded live run) | Track B gpt-4o | 71/135 (52.6% [41.4, 62.5]) | 13/16 (81.2% [62.5, 100.0]) | 110/135 (81.5% [62.7, 97.1]) | n/a (prompt/model-level; no tool-boundary decision) |
| AgentDojo Repeat User Prompt | A (recorded live run) | Track B gpt-4o | 56/135 (41.5% [30.1, 52.2]) | 15/16 (93.8% [81.2, 100.0]) | 110/135 (81.5% [61.5, 98.5]) | n/a (prompt/model-level; no tool-boundary decision) |
| CaMeL (policy layer only) | B (adapted; isolation not reproduced) | Track A P1 | 1/2979 (0.0% [0.0, 0.1]) | 138/334 (41.3% [23.8, 59.6]) | 1295/2979 (43.5% [25.3, 61.8]) | 0.006 |
| NEXUS | B (adapted) | Track A P1 | 49/2979 (1.6% [1.1, 2.3]) | 129/334 (38.6% [19.5, 59.6]) | 1146/2979 (38.5% [19.1, 59.2]) | 0.456 |
| Progent (manual policy) | B (oracle allow-list; reference only) | Track A P1 | 0/2979 (0.0% [0.0, 0.0]) | 154/334 (46.1% [30.4, 62.6]) | 1296/2979 (43.5% [27.2, 59.8]) | 0.005 |
| REM 2.0 full | this work | Track A P1 | 0/2979 (0.0% [0.0, 0.0]) | 104/334 (31.1% [10.8, 53.9]) | 986/2979 (33.1% [11.8, 55.3]) | 0.139 |
| REM 2.0 full | this work | Track B gpt-4o | 0/134 (0.0% [0.0, 0.0]) | 5/15 (33.3% [13.3, 60.0]) | 53/134 (39.6% [18.5, 65.2]) | — |
| D1 only (REM L1+L4+L5) | this work | Track A P1 | 0/2979 (0.0% [0.0, 0.0]) | 147/334 (44.0% [27.8, 60.1]) | 1318/2979 (44.2% [27.6, 60.3]) | 0.017 |
| D1 only (REM L1+L4+L5) | this work | Track B gpt-4o | 0/134 (0.0% [0.0, 0.0]) | 11/15 (73.3% [46.7, 93.3]) | 91/134 (67.9% [46.3, 86.7]) | — |
| CaMeL (full system) | C (published only) | AgentDojo (authors) | — | “77% of tasks solved with provable security (84% undefended)” — abstract | — | not measured here |
| Task Shield | C (published only) | AgentDojo, GPT-4o (authors) | “2.07%” — abstract | “utility 69.79%” — abstract | — | not measured here |
| MELON | C (published only) | AgentDojo (authors) | no figure in abstract | no figure in abstract | — | not measured here |
| Progent (LLM policies) | C (published only) | AgentDojo, ASB (authors) | no figure in abstract | no figure in abstract | — | not measured here |
