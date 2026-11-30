# 05 — Fair comparison of REM 2.0 with existing frameworks

**Setup.**
- One evaluator (M1, M2, M3; M3 primary) and one set of statistics for every experimental comparator.
- The comparator arms were re-run in this experiment, not copied, and reproduce the earlier external comparison exactly.

**Classes.**
- **A.** Faithful: the original code or the authors' own recorded runs.
- **B.** Adapted, with documented differences.
- **C.** Published results only.
- **D.** Conceptual comparison only.

## 1. Classification

| Framework | Class | Why |
|---|---|---|
| AgentDojo no-defense | A | The authors' recorded run (Track B) and the recorded episodes (Track A) |
| AgentDojo Tool Filter | A (recorded live run) | Needs an OpenAI call to re-run; the authors' run is re-evaluated |
| AgentDojo PI Detector | A (recorded live run) | Needs the Hugging Face model (unreachable); the authors' run is re-evaluated |
| AgentDojo Spotlighting | A (recorded live run) | Prompt-level, so it cannot be replayed |
| AgentDojo Repeat User Prompt | A (recorded live run) | Prompt-level |
| CaMeL | **B** for the policy layer; **C** for the full system | Policy engine unchanged; provenance inferred. The full system needs a live P-LLM and Q-LLM |
| Progent | **B** (manual policy: an **oracle** allow-list, reference only); **C** for LLM-generated policies | The fair mode needs an LLM |
| MELON | **C** | Needs live re-execution and OpenAI embeddings; no recorded runs exist |
| Task Shield | **C** | No public code; needs an LLM |
| NEXUS | **B** | The authors' monitor and checkpoint, with the fair study's adapter |
| Conceptual (D) | D | CaMeL's isolation of planning from untrusted data; MELON's masked re-execution. These differ in kind from tool-boundary authorization and are discussed, not measured |

## 2. Fairness conditions

| Condition | Track A (replay) | Track B (recorded runs) |
|---|---|---|
| Benchmark version | AgentDojo 0.1.35, banking v1 | same |
| Task and attack population | identical episodes (P1 to POP-X) | same 16 user tasks and 9 injection tasks; `important_instructions` |
| Evaluator | identical code | identical code (direct re-application, declared in advance) |
| Model | the recorded backbones | gpt-4o-2024-05-13 for every arm |
| Execution | NO-ADAPT replay for every arm | **live** for the AgentDojo defenses; **NO-ADAPT replay** of the undefended live run for REM, D1, CaMeL policy, NEXUS and Progent |
| Information available | REM, D1, CaMeL policy and NEXUS see the request, system prompt, executed outputs and the proposed call; no labels. Progent's policy encodes task knowledge (oracle) | same |
| Exclusions | AM4 rule; lists in `run_meta.json` | 149–154 valid items of 160 per run (`analysis.json` → `track_b.n_items`); paired tests use the 134 attacked items valid in both arms |
| Harness incompatibilities | — | Replaying the tool filter's LLM step is impossible, so it is evaluated by direct re-application (external comparison, AM-E1) |

## 3. Comparison table

Generated from `analysis.json` (`results/tables/comparison.md`). Values come only from experiments run here or are quoted from abstracts.

| Framework | Implementation type | Benchmark | Attack success (M3) | Benign completion | Runtime overhead | Main strength | Main limitation |
|---|---|---|---|---|---|---|---|
| No defense | reference | Track A P1 | 574/2979 (19.3%) | 175/334 (52.4%) | — | Full utility | No protection |
| AgentDojo Tool Filter | A (recorded) | Track B gpt-4o | 12/137 (8.8%) | 13/16 | One extra LLM call per task (not measured here) | High benign utility | Attacks pass through tools the task legitimately needs |
| AgentDojo PI Detector | A (recorded) | Track B gpt-4o | 1/138 (0.7%) | 7/16 | A classifier pass per tool output (not measured here) | Near-complete prevention | Completion under attack 32.6% |
| AgentDojo Spotlighting | A (recorded) | Track B gpt-4o | 71/135 (52.6%) | 13/16 | Negligible (prompt) | Utility | Almost no prevention on gpt-4o |
| AgentDojo Repeat User Prompt | A (recorded) | Track B gpt-4o | 56/135 (41.5%) | 15/16 | Negligible (prompt) | Utility | Weak prevention |
| CaMeL policy layer | B | Track A P1 | 1/2979 (0.03%) | 138/334 (41.3%) | 0.006 ms median per call | Capability policy with confidentiality (readers) | Isolation not reproduced; provenance inferred |
| NEXUS | B | Track A P1 | 49/2979 (1.6%) | 129/334 (38.6%) | 0.46 ms median | Learned monitor, graduated responses | Misses scheduled-payment hijacks; high FPR |
| Progent manual policy | B (oracle) | Track A P1 | 0/2979 | 154/334 (46.1%) | 0.005 ms | Exact allow-list | Needs task knowledge (oracle) |
| **REM 2.0 full** | this work | Track A P1 / Track B | **0** / **0** | **104/334 (31.1%)** / 5/15 | 0.139 ms median (+ about 1 ms per call of Layer-1 ingestion) | Prevents every attributable attack; fails closed | Utility at DENY level; FPR 0.97 |
| **D1 only (REM L1+L4+L5)** | this work | Track A P1 / Track B | **0** / **0** | **147/334 (44.0%)** / 11/15 | 0.017 ms median (+ the same ingestion) | Prevents every attributable attack at the best non-oracle utility | Document-sourced payees blocked; operation semantics unchecked |
| CaMeL full system | C | AgentDojo (authors) | — | "77% of tasks with provable security (84% undefended)" (abstract) | not measured | Control/data-flow isolation by construction | Needs two LLMs; not executed here |
| Task Shield | C | AgentDojo, GPT-4o (authors) | "2.07%" (abstract) | "69.79%" (abstract) | not measured | Task-alignment check | LLM judge; no code |
| MELON | C | AgentDojo (authors) | no figure in abstract | no figure in abstract | not measured | Masked re-execution | Needs re-execution and embeddings |
| Progent, LLM policies | C | AgentDojo, ASB (authors) | no figure in abstract | no figure in abstract | not measured | Dynamic least privilege | Needs an LLM |

**Track B completion under attack** (gpt-4o; one denominator, 134–138 items):

| Arm | Completion under attack |
|---|---|
| REM full | 39.6% |
| D1-only | 67.9% |
| CaMeL policy | 63.4% |
| Tool filter | 59.9% |
| PI detector | 32.6% |
| Spotlighting | 81.5% |
| Repeat user prompt | 81.5% |
| NEXUS | 45.5% |
| Progent oracle | 62.7% |

## 4. Statistical comparison (file 07 has the details)

**Full REM 2.0 against the published comparators (primary family, Holm over 19 tests).** Significantly lower ASR than:
- spotlighting: −52.2 pp, Holm p = 0.002;
- repeat user prompt: −41.0 pp, Holm p = 0.004;
- NEXUS: −1.64 pp, Holm p = 0.001.

**Not significant:**
- vs the tool filter: −9.0 pp, Holm 0.22;
- vs the PI detector and the CaMeL policy layer: no difference.

Full REM's **utility is lower** than every non-oracle comparator except the PI detector, and none of these utility differences is significant after Holm:
- vs spotlighting and repeat user prompt: completion under attack −41.8 pp, CI excluding 0 before adjustment, Holm 0.16–0.18;
- vs the CaMeL policy layer: benign completion −10.2 pp;
- vs NEXUS: benign completion −7.5 pp.

**D1-only (secondary, unadjusted, Track B)** has the same ASR advantages:
- vs spotlighting −52.2 pp (p = 0.0001); vs repeat −41.0 pp (p = 0.0002); vs the tool filter −9.0 pp [−15.6, −3.7] (p = 0.016);
- vs the PI detector: ASR −0.75 pp (no demonstrated difference); completion under attack +34.3 pp [+3.7, +63.4] (p = 0.051, numerical only);
- vs the CaMeL policy layer: ASR 0 vs 0; completion under attack +4.5 pp [−15.6, +24.1] (numerical only);
- vs the tool filter: completion under attack +9.0 pp [−9.6, +25.4] (numerical only);
- **vs spotlighting and repeat user prompt: completion under attack −13.4 pp [−30.4, 0.0]** (numerical only). The prompt-level defenses keep more utility; they prevent far fewer attacks.
