# 20: Algorithm selection and justification

## 1. Declared rule and its application (DEV-P1 only; 15 §7)

| Candidate | DEV ASR | DEV benign completion | DEV completion under attack | Non-dominated | DEV POP-R ∪ POP-X ASR | Learned components | Median decision time (ms) |
|---|---|---|---|---|---|---|---|
| C1 PA-3 | 0.0% | 47.0% | 45.4% | yes | 0.0% | 0 | 0.0023 |
| C2 HYB-4 | 0.0% | 47.0% | 45.4% | yes | 0.0% | 1 | 0.0296 |
| C3 CT-4 | 0.0% | 35.1% | 34.9% | no | — | 0 | — |
| C4 DET-3 | 0.0% | 54.2% | 23.3% | yes | 14.6% | 0 | 0.0539 |

**Selection steps.**
1. **Pareto set.** C1, C2 and C4 are non-dominated among the candidates on DEV-P1. C3 is dominated by C1 and C2.
2. **Criterion (a), robustness.** C1 and C2 both have 0.0% ASR on DEV POP-R ∪ POP-X, against 14.6% for C4. C4 ranks last.
3. **Criterion (b), oracle knowledge.** No candidate uses any. The criterion does not separate them.
4. **Criterion (c), learned components.** C1 has none and C2 has one, so **C1 PA-3 is selected**.

Criterion (d), latency, was not needed: C1 has a median of 0.0023 ms and C2 0.0296 ms.

## 2. Is the selected candidate dominated by a baseline?

**On DEV-P1.** C1 is non-dominated over **all** arms. Progent's oracle policy has lower completion under attack there.

**On EVAL-P1 (point estimates).** C1 is dominated by **Progent's oracle policy**:

| Arm | Attacks | Benign completion | Completion under attack |
|---|---|---|---|
| C1 | 13 | 68/166 | 656 |
| Progent policy (oracle) | 0 | 81 | 760 |

C4 has a lower ASR and higher benign completion than C1, but completes fewer attacked tasks, so neither dominates the other.

**On ALL-P1.** C1 is non-dominated.

**Disclosure.** As required (no manufactured winner), **the thesis reports C1 as the best non-oracle candidate under the declared rule, not as the best defense**. The only arm that beats it on EVAL depends on task-specific oracle knowledge.

## 3. Selection against the instruction's criteria

| Criterion (Part V §9.2) | C1 PA-3 | Evidence |
|---|---|---|
| Literature support | Argument-level provenance authorization: CaMeL banking policy, PACT, ROPE, ToolFence, AgentCap, AuthGraph | 06 §2.2 |
| Threat coverage | Recipient, credential and profile hijacking. **Not** amount manipulation. **Not** a user-authorized recipient that is also the attacker (user task 15) | 13 §2; 18 §2.4 |
| Experimental results | EVAL: security comparable to REM v1.0 and Rule P2. Benign and under-attack completion point estimates higher, CIs include 0 | 19 §1 |
| Ablation findings | Text/id checks necessary. Learned residual adds nothing measurable. Detector trades completion for 6 attacks | 19 §5 |
| Security–utility | Pareto-optimal among non-oracle arms on DEV and ALL; dominated by the oracle policy on EVAL | 18 |
| Complexity | 3 layers, two declared tables, no learned component | 17 §4 |
| Latency | Median 0.0025 ms per call (EVAL-P1), lowest of all non-trivial arms | 18 §2.1 |
| Feasibility | Pure Python over recorded tool outputs. No model | 17 |
| Explainability | Each withhold names the argument and its source status | `c1_pa3.py` |
| Deployment relevance | Needs the verbatim user request and typed bank-record fields (13 A1–A2) | 13 |

## 4. What the selection means for the thesis framework

**REM v1.0 stays unchanged as the baseline.**

**Recorded as [SUPERVISOR DECISION REQUIRED] (05 B2).** C1 departs from the frozen five-layer architecture and its learned verdict. Presenting C1 as *the* thesis framework requires the supervisor's approval. The thesis therefore presents:
- REM v1.0 as the original framework;
- the redesign study as its evaluation;
- C1 as the selected redesign, together with the explicit statement that adopting it is pending approval.

**C2 is the lock-compatible alternative.** It keeps REM v1.0's five-layer pipeline (the two keys act at the predicate position), with results close to C1 on every population: at most 1 attack and at most 17 completions under attack apart (18).
