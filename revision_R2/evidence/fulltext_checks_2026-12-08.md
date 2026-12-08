# Full-text checks — 8 December 2026 (revision R2, addendum)

## Access

- **arxiv.org:** reachable from this session after it was moved to the environment `ram-thesis-research`, where arxiv.org is allowed.
- **Full texts read:** the PDFs below were downloaded from arxiv.org/pdf/<id> (the version current on 8 Dec 2026) and converted to text with `pdftotext`.
- **Method:** each claim that Chapter 2 (R2) makes about the study was searched in the full text, and the surrounding passage was read.

**Scope.** Only the claims Chapter 2 cites were checked. This is **not**:
- full-text screening;
- a full-text re-appraisal of study quality.

The Q1–Q10 appraisal and the evidence categories remain record-based (see "Not done" below).

**Downloaded files** (not committed; preprints are third-party copyrighted material):
- 2607.19356 (NEXUS)
- 2605.04785 (AgentTrust)
- 2607.01236 (ProvenanceGuard preprint)
- 2605.27333 (FinHarness)
- 2406.13352 (AgentDojo)
- 2606.21399 (C. Zhang et al.)
- 2604.17562 (SafeAgent)
- 2605.25632 (H.-H. Chen)
- 2601.05755 (VIGIL)
- 2401.10019 (R-Judge)
- 2508.03858 (MI9)
- 2601.07853 (FinVault): **PDF returned 404**; the abstract page was read.

## Results

Locations are given as section numbers, or as the line in the text extraction.

### NEXUS (Hossain et al., 2026; arXiv:2607.19356 v1, 25 May 2026)

| Chapter 2 claim (was level U) | Full text | Status |
|---|---|---|
| Platt scaling reduced ECE from 0.085 to 0.013; isotonic also evaluated; Platt preferred as less prone to overfitting on the small calibration split | §4.3: "Platt scaling reduces ECE ≈ 6.5×"; ECE 0.085 raw, 0.013 Platt, 0.012 isotonic (App. C). Isotonic had a lower Brier score (0.038 vs 0.041). Platt was chosen for lowest ECE and stability on the 60-instance calibration split. | **F** (confirmed) |
| Fixed intervention costs (0 allow, 0.1 revise, 0.3 confirm, 1 block) setting loss-optimal thresholds | Eq. 2: L(Π) = E[λ~s~u~s~ + λ~o~u~o~ + λ~c~c(Π(P))], with the costs as stated. A 5×5 (λ~s~, λ~o~) grid; the loss-optimal (τ~b~, τ~c~) = (0.75, 0.70) in all 25 cells. | **F** (confirmed) — see **clarification** below |
| Rule-first cascade; the score decides between block and confirm only in some rule states | Eq. 1 and App. A: n~crit~ ≥ 2 → BLOCK. n~crit~ = 1 → BLOCK if ρ ≥ τ~b~, else CONFIRM. HIGH → CONFIRM; MED → REVISE; ρ ≥ τ~c~ → CONFIRM; else ALLOW. "Cascade order: rules first, scorer second." | **F** (confirmed) |
| Consequence annotations used by rules | Fig. 1: each plan step carries side-effect class, irreversibility flag, sensitivity flag, required permissions and estimated cost. Rules fire on irreversible actions, sensitive access and budget limits. | **F** (confirmed) |
| Session manager | Fig. 1: tracks exposed entities, cumulative permissions, repeated unsafe attempts and cumulative cost. | **F** (confirmed) |
| Level-A results: F1 0.949, accuracy 0.6406, +27.3 pp, R-Judge 0.861 vs 0.849, 0% ASR on IPI, 0.881 stress, 0.205 ms | Abstract and §7 | **F** |

**Clarification relevant to REM.** NEXUS's expected loss is a **workload-level objective used to select two thresholds on a validation split**.
- It is **not** a per-instance minimum-expected-loss decision rule.
- The verdict comes from the rule-first cascade; the score is consulted only in two branches.
- The authors report that the selected thresholds do not move across the (λ~s~, λ~o~) grid on their distribution.

REM differs: it applies a per-step argmin of conditional risk with losses indexed by consequence tier. The thesis may now state this difference at level F.

### AgentTrust (C. Yang, 2026; arXiv:2605.04785)

| Claim (was level U) | Full text | Status |
|---|---|---|
| 42 risk patterns; 170 rules; seven chain detectors | §1 contributions, Algorithm 1, §4 | **F** |
| Worst-case (maximum-severity) aggregation over normalized variants | §4: "combine results using maximum-severity aggregation (Property 4)" | **F** |
| Confidence by a step function | §4: "Confidence is computed by a small step function (Eq. 1) over three boolean signals" | **F** |
| Judge's five dimensions, including reversibility | §4: data exposure, system impact, credential risk, scope creep, reversibility | **F** |
| Latency ≈ 1.72 ms vs ≈ 1.35 s for a zero-shot LLM judge | §6: median 1.72 ms end-to-end. B4 (DeepSeek-V3 zero-shot judge) 1.35 s. | **F** |
| Disabling the session tracker left verdict accuracy unchanged on both benchmarks | §6.7, Table 12; §6.4 text: "disabling the SessionTracker on either benchmark leaves verdict accuracy unchanged" | **F** |

### ProvenanceGuard (She et al.; arXiv:2607.01236; peer-reviewed version ASE 2026)

| Claim | Full text (preprint) | Status |
|---|---|---|
| Error on misaligned traces 44.3% → 2.1% (Agent-SafetyBench), 32.4% → 18.7% (WorkBench); 11 backbones | Abstract; §1 | **F** (preprint) |
| Intervention rate on aligned traces 14.5% vs 10.9% | RQ2.1: 10.9% baseline, 12.0% ProvePrompt, 14.5% ProvenanceGuard. Higher on 8 of 11 LLMs, but **not statistically significant** (Table 3). | **F** (preprint) |
| Extra cost | About 3.6 LLM calls and 3,979 input tokens per case on average, more than twice the baseline | **F** (preprint) |
| Additional abstract result | Interventions on task-successful traces fell from 31.2% to 13.0% | **F** (preprint) |

The ASE 2026 published version was not accessed. Figures are verified against the preprint.

### FinHarness (H. Jia et al., 2026; arXiv:2605.27333)

| Claim | Full text | Status |
|---|---|---|
| Query monitor, tool monitor, cascade between lightweight and advanced LLM judges; ASR 38.3% → 15.0%; Approve 41.1% → 39.3%; 4.7× fewer advanced-judge calls | Abstract; §1; §5 | **F** |
| "All of these figures were measured on FinVault" | **Correction.** The main table is on FinVault. The paper also reports two supplementary sets: FinVault's all-attack synthesis set, and an out-of-distribution check on the **financial subset of Agent-SafetyBench** (27 attack + 26 benign). There, ASR fell from 40.7% to 22.2%. Benign utility on that subset is noisy (16 of 26 benign cases contain injected instructions). | **F — claim corrected** |
| Escalation goes to an advanced LLM judge, not a human | The cascade routes to an advanced LLM judge. For an UNCERTAIN verdict, evidence is injected so that the **agent itself** may refuse, re-plan, escalate to a human, or continue. | **F — refined** |

### FinVault (Z. Yang et al., 2026; arXiv:2601.07853)

- **History:** v1 9 Jan 2026; **v2 30 Jul 2026, "withdrawn"**. The PDF now returns 404.
- **Withdrawal comment** (arXiv abstract page): "After further review of the current submission, we have identified potential legal and intellectual property concerns associated with keeping the manuscript publicly available as a preprint. In particular, there are ongoing considerations regarding institutional affiliation information, intellectual property ownership, and related compliance matters …"
- **Status:** withdrawal and stated reasons **confirmed (F, from the arXiv record)**. The benchmark's own content could not be read.

### C. Zhang et al. (2026; arXiv:2606.21399 v2, 6 Oct 2026; comment "NeurIPS 2026")

| Claim | Full text | Status |
|---|---|---|
| Platt scaling reduced a confidence score's ECE from 0.463 to 0.006; control regret stayed at 0.318 | §1; §5.3 | **F** |
| Evaluation by replaying agent prefixes and executing alternative actions from the same state | Abstract; §3 ("prefix branching … in a replayable environment") | **F** |
| — | The paper **also** reports an online evaluation (300 unseen tasks with a real handoff model). Replay is used for supervision and offline evaluation, complemented by a live test. | Relevant to decision D-1 |

The arXiv comment says "NeurIPS 2026". Whether to cite the proceedings version depends on its availability.

### SafeAgent (H. Liu et al., 2026; arXiv:2604.17562)

| Claim (was level U) | Full text | Status |
|---|---|---|
| "Operators realized through LLM reasoning" | §IV-A:<br>• Risk encoding uses "parallel specialist encoders"; their implementation is not specified in that section.<br>• Advantage–cost modelling uses a "structured representation of expected utility and operational cost".<br>• **World-model simulation** "leverag[es] the reasoning capability of the underlying model".<br>• Policy arbitration is a constrained optimization with hard exclusion of actions that violate critical safety conditions. | **F — partly supported.** Only the consequence (world-model) operator is stated to rely on the model's reasoning. Chapter 2 is reworded accordingly. |

### H.-H. Chen (2026; arXiv:2605.25632)

- **Supported (F):**
  - a deterministic contract pricing each side-effect-bearing action against a fixed safe default;
  - gating against a per-boundary reserve capital budget;
  - no estimate of induction probability.
- **Threat model (§3.7):** the framework "partially mitigates prompt-injection attacks only when the injected behaviour still passes through the AAI quote–bind–commit pipeline".

### AgentDojo (Debenedetti et al., 2024; arXiv:2406.13352)

- **Supported (F):** 97 user tasks; 629 security test cases; four environments including e-banking; 70 tools; 27 injection targets (abstract; §3).

### VIGIL (J. Lin et al., 2026; arXiv:2601.05755)

- **Supported (F):** SIREN benchmark of 959 tool-stream injection cases; attack success reduced by over 22% relative to dynamic defenses; utility under attack more than doubled relative to static baselines (abstract; §1).
- **Status change:** previously PARTLY UNVERIFIED because its abstract came from a search engine. Now confirmed.

### R-Judge (Yuan et al., 2024; arXiv:2401.10019)

- **Supported (F):** 569 multi-turn agent interaction records (abstract; §1).

### MI9 (C. L. Wang et al., 2025; arXiv:2508.03858, current v4)

- **Supported (F):**
  - finite-state conformance engines;
  - goal-conditioned drift detection;
  - 99.81% detection over 1,033 synthetic agent scenarios (§5).

### Jackson (2025)

- **Not checked.** A working paper with no arXiv record found. It remains PARTLY UNVERIFIED.

## Not done

- **Quality appraisal (Q1–Q10) and evidence categories** were **not** re-done from the full texts. A full-text re-appraisal could change the items Q4, Q7 and Q8, which are mostly "Not Verified".
- **PRISMA counts:** unchanged, because these full texts were retrieved after the review to verify cited claims, not to assess eligibility.
- **Other included studies:** the remaining 59 RECORD-VERIFIED studies were not checked against full texts.
