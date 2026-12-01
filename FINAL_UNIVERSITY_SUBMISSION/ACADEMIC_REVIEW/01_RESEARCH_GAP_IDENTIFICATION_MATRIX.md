# Research Gap Identification Matrix

**Thesis:** *Runtime Evaluation and Mitigation (REM): A Security Framework for Financial AI Agents*.
**Baseline:** `FINAL_UNIVERSITY_SUBMISSION/` at commit `ee48b73`.
**Date:** 1 December 2026.

## 0. How to read this matrix

**Evidence level** of each source, as recorded in the project's reference database (`thesis/tools/references.py`, field `level`):

| Code | Meaning | What may be said |
|---|---|---|
| **F** | Full text read (copies supplied by the student, November 2026) | Methods, results and the authors' stated limitations, with section or page |
| **R** | The authors' official code repository read | What the repository contains or states, with file |
| **A** | Abstract only (OpenAlex or Crossref record) | What the authors *report* in the abstract. Absence of a limitation in an abstract is **not** evidence that the paper has none |
| **M** | Bibliographic record only (Crossref or index) | Background statements only; no content-level claim is made from this source here |

**The two limitation columns are kept apart.**
- **Authors' stated limitations** are statements the authors make about their own work. Each is given with its location. Where the full text was not read, the cell says *not determinable at this evidence level*. Nothing is filled in.
- **Analytical observation (this review)** is this thesis's own reading of the study's relation to the banking problem. It is **not** attributed to the authors.

**Gap codes** refer to the thesis's three gaps (§2.12.1, Table 2.3):
- **G1:** comparative evidence under one corrected, attribution-aware success definition, with transparent baselines and oracle policies kept apart.
- **G2:** the contribution, role (enforcing versus observing) and interaction of layers, measured on executed outcomes.
- **G3:** stability across templates, backbones and declared transformations, and the attack classes that remain open.

"Context" marks a source that frames the problem but supports no gap.

**Where the locations come from.**
- Full-text locations are taken from the project's reading notes:
  - `REM_COMPETITIVE_STUDY_2026_11_16/01_PROGENT_READING_NOTE.md` (Progent, arXiv v3, 17 pp.);
  - `REM_Authorization_Generalization_Study/02_PAPER_AND_ALGORITHM_EVIDENCE_MATRIX.md` (PROVISO, AgentBoundary, Zhang *et al.* 2026a, CASEL, Task Shield, MELON).
- Repository locations were read in this round from the local clones:
  - NEXUS at `/home/user/eliashossain001/nexus` @ `36d7e0b`;
  - CaMeL, Progent and others as recorded in `FINAL_EXTERNAL_COMPARISON/01_PUBLISHED_FRAMEWORKS_VERIFICATION.md`.

**Inaccessible full texts (flagged).**
- Every **A**-level study below was examined only at abstract level, because direct access to publisher sites and arXiv was refused by the working environment's network policy (thesis §2.1).
- **CaMeL's paper** was not read in full; only its repository was.
- The **M**-level classics are verified bibliographically only.

## 1. Matrix

### 1.1 Threat, benchmarks and in-model defenses

| # | Study (citation) | Level | Research objective | Main contribution | Environment and method | Authors' stated limitations / open questions (location) | Analytical observation (this review) | Gap addressed by this thesis | Source location |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Greshake *et al.* (2023) | M | Show that LLM-integrated applications can be controlled by instructions placed in retrieved content | Defines indirect prompt injection | LLM-integrated applications | Not determinable at this evidence level | Predates tool-using banking agents; supplies the threat definition only | Context | Crossref record; thesis §1.1, §2.2 |
| 2 | Yao *et al.* (2023), ReAct | M | Interleave reasoning and acting in LLM agents | The reason–act loop that tool-using agents follow | Agent benchmarks | Not determinable at this evidence level | Explains why one tool result can steer a later call | Context | Bibliographic record; thesis §1.1, §2.2 |
| 3 | Debenedetti *et al.* (2024), AgentDojo | A + data | A dynamic environment for evaluating attacks on and defenses of LLM agents | Executable suites (banking among them) with user and injection tasks, and recorded runs for many models | Package 0.1.35 installed; authors' recorded runs at commit `089ed468` used as data | Not determinable from the paper at this level. **Externally documented defect (not the authors' paper):** the security checks of injection tasks 0, 1 and 3 count *any* transfer to the attacker (issues 181 and 240; pull requests 182, 196, 206 and 249, none merged when read) | The benchmark's existence does **not** show that banking injection is solved. Its success check needs correction and attribution (13.8% of undefended M1 successes do not achieve the injection goal) | **G1** (corrected measure M3); **G3** (populations derived from it) | Thesis §4.3, §4.5.1, Table C.4; AgentDojo issue tracker |
| 4 | Zhan *et al.* (2024), InjecAgent | M | Benchmark indirect injection in tool-integrated agents | More than 1,000 test cases | Benchmark | Not determinable at this evidence level | Not used; shows that the threat is measurable | Context | Crossref record; thesis §2.2 |
| 5 | Zhang *et al.* (2025), Agent Security Bench | A | Formalize and benchmark attacks and defenses in LLM agents | Ten scenarios, finance among them | Benchmark (abstract) | Not determinable at this evidence level | Not used here; a benchmark is not evidence about a banking tool boundary | Context | OpenAlex W4403884175; thesis §2.2 |
| 6 | Hines *et al.* (2024), Spotlighting | A | Help the model distinguish data from instructions | Delimiting and encoding of untrusted input | In-model defense | Not determinable at this evidence level | Acts inside the model, so it cannot be replayed. Evaluated here only through the AgentDojo authors' live runs (Track B, class A) | **G1** (comparator, Track B) | Thesis §2.3, Table 5.8 |
| 7 | Chen *et al.* (2025), StruQ | M | Defend by structured queries | Training to follow only the structured instruction channel | Model training | Not determinable at this evidence level | Needs model training, so it is not replayable | Context | USENIX record; thesis §2.3 |

### 1.2 Detection and re-execution defenses

| # | Study (citation) | Level | Research objective | Main contribution | Environment and method | Authors' stated limitations / open questions (location) | Analytical observation (this review) | Gap addressed by this thesis | Source location |
|---|---|---|---|---|---|---|---|---|---|
| 8 | Zhu *et al.* (2025), MELON | F | Provable defense against indirect injection | Masked re-execution: an attack is flagged when the masked and original runs propose similar tool calls (embedding similarity) | AgentDojo, GPT-4o, all suites pooled. Benign utility 68.04%, utility under attack 32.91%, ASR 0.95% (Important Messages) | Misses response-based attacks, tool-call redundancy and state hallucination (failure analysis of 66 cases) | Needs a live model at every step; no banking-only figure in the main table | **G1**: literature-only baseline (class C), not comparable in replay | Paper Table 1; failure-analysis section (reading note, file 02 §2); thesis §2.4, Table 4.4 |
| 9 | Jia *et al.* (2025), Task Shield | F | Enforce task alignment against indirect injection | An LLM checks whether each instruction and tool call contributes to the user's goals | AgentDojo, GPT-4o. Banking, Important Instructions (Table 2a): utility 81.25, under attack 82.64, ASR 6.25 (no defense 75.00 / 69.44 / 62.50) | Relies on a powerful LLM for extraction and scoring; extra LLM calls for every message; one model family on one benchmark | No public code found; needs an LLM judge | **G1**: literature only (class C) | Paper Table 2a; limitations section (reading note, file 02 §2); thesis §2.4 |
| 10 | Li *et al.* (2025), DRIFT | A + R | Dynamic rule-based defense with injection isolation | Secure planner, dynamic validator, injection isolator | Abstract and code | Not determinable at this evidence level | Needs a live model to plan | **G1**: literature only | OpenAlex and Crossref; repository; thesis §2.4 |

### 1.3 Deterministic authorization and argument-level provenance

| # | Study (citation) | Level | Research objective | Main contribution | Environment and method | Authors' stated limitations / open questions (location) | Analytical observation (this review) | Gap addressed by this thesis | Source location |
|---|---|---|---|---|---|---|---|---|---|
| 11 | Debenedetti *et al.* (2026), CaMeL | R (paper not read) | Defeat prompt injection by design | Program extracted from the trusted query; capabilities on values; per-tool policies before each call | Repository at `f083b6b`. Abstract as recorded in the verification file: "77% of tasks with provable security (compared to 84% …)" | **Not read in the full text, so none asserted** | The banking policy requires the payment recipient to originate from the user. The policy layer is replayable (class B); the full system needs live planner models (class C) | **G1** (policy-layer comparator) | `google-research/camel-prompt-injection` @ `f083b6b`; `FINAL_EXTERNAL_COMPARISON/01_…VERIFICATION.md` row 2; thesis §2.5.2, Table 4.4 |
| 12 | Shi *et al.* (2026), Progent | F + R | Privilege control for AI agents | Policy language over tool arguments; deterministic enforcement (Alg. 2, p. 6); LLM-generated policies; solver check of narrowing versus expansion (§4.3, p. 6) | AgentDojo (four suites pooled) and ASB, live agents (gpt-4o; §8.1, p. 8). ASR 39.9 → 1.0 (Fig. 3, p. 9). Ablations of approver, policy model, agent model and adaptive attacks (§8.2, App. E) | May permit policies exceeding minimal privilege with incorrect approvals or ambiguous tasks (§9, p. 11). Out of scope: attacks within least privilege, text-output attacks, multimodal agents (§3.2, p. 5; §9, pp. 11–12) | No banking-only figure. The repository's manual banking allow-list is task knowledge (an **oracle**), not a configuration of the paper (repository @ `9befb41`). Ablations exist, so no "missing ablation" gap may be claimed | **G1**: oracle reference (class B, oracle), kept apart | arXiv 2504.11703 v3 (14 May 2026), pages as listed; repository `sunblaze-ucb/progent`; thesis §2.5.2, §2.11.1 |
| 13 | Xu *et al.* (2026), CapLite | A | Injection defense for small-model agents without model-written artifacts | A write call is admitted only if its affecting arguments are stated in the request | AgentDojo; reports no successful attack in 13,935 attacked episodes | Not determinable at this evidence level | Same family as D1's provenance check; not evaluated here | **G1**: literature only | OpenAlex W7226018652; thesis §2.5.2 |
| 14 | Kabbinamakki Suresh and Gao (2026), AgentCap | A | Capability-based authorization for agents | Authorization layer checking trust, workflow prerequisites and argument provenance; short-lived tokens | Abstract | Not determinable at this evidence level | Budget-bounded capabilities inform TI's single-use rule | **G1**: literature only; TI origin | OpenAlex W7225189193; thesis §2.5.2, §3.7.2 |
| 15 | Kodathala (2026), aiAuthZ | A + R | Identity-bound authorization gateway | Off-host gateway with role allow-lists and argument constraints | Same AgentDojo banking suite and version as this thesis | Not determinable at this evidence level | Uses a fixed list of five known payees (task knowledge). Blocked attacker calls at the cost of one legitimate first-time payment | **G1**: shows why oracle knowledge must be separated | Repository; thesis §2.5.2, §2.9 |
| 16 | Ma *et al.* (2026), ROPE | A + R | Admit argument values only from authorized origins | Value admitted if it traces to the user, a user-named source or the user's records | Abstract and repository | Not determinable at this evidence level | Its audited banking table guards the recipient, not the amount, which motivates TI's amount rule | **G1**; Layer 1 trust policy | Repository; thesis §2.6.1, Table 2.2 |
| 17 | Li *et al.* (2026), ToolFence | A | Prevent within-tool hijacking | Request compiled into typed capabilities; deterministic Petri-net monitor; isolated judge | Reports AgentDojo ASR 21.2% → 0% with a 2.0-point loss of clean utility | Not determinable at this evidence level (thesis §2.11.1: "unsettled at abstract level") | Names the banking attack form. Its compiler and judge need a live model | **G1**: literature only | OpenAlex W7214974942; thesis §2.6.1, §2.11.1 |
| 18 | Wang *et al.* (2026), AuthGraph | A | Align provenance with authorization | Authorization graph from intent in a clean context, compared with argument provenance | Reports ASR 40% → 1% with 76% completion on AgentDojo | Not determinable at this evidence level | Needs a clean model pass | **G1**: literature only | OpenAlex W7162542657; thesis §2.6.1 |

### 1.4 Learned and risk-aware decisions

| # | Study (citation) | Level | Research objective | Main contribution | Environment and method | Authors' stated limitations / open questions (location) | Analytical observation (this review) | Gap addressed by this thesis | Source location |
|---|---|---|---|---|---|---|---|---|---|
| 19 | Hossain *et al.* (2026), NEXUS | A + R | Runtime monitor choosing among allow, block, confirm and revise | Rules, argument inspector, Platt-calibrated learned risk score, intervention policy | Synthetic split, IPI sets, R-Judge, AgentHarm, NEXUS-Stress (README "Headline numbers"); not AgentDojo | Repository: "Main gain limited (same binary F₁ as rule-only). Conceded" (`REBUTTAL.md` l. 256). AgentHarm "identical to rule-only baseline" (`README.md` l. 34). R-Judge F1 0.861 against 0.848 rule-only, p = 0.077 (`docs/reports/reviewer_concern_fixes.md` l. 86) | Does not report the learned part's marginal effect on executed actions behind the rules. Adapted here through the authors' adapter, whose keyword mapping leaves recurring-payment hijacks unprotected | **G1** (class B comparator); **G2** (learned layer behind deterministic checks) | Local clone @ `36d7e0b`; thesis §2.7.1, §2.8.2, §2.11.1, §5.7 |
| 20 | Yan *et al.* (2026), PROVISO | F | Provenance-informed action selection | Provenance-typed memory and a trained value controller at the commitment point (§3.1–3.2, Eq. 1–7) | All AgentDojo suites, Gemma 4 31B; benign 87.63, under attack 85.41, ASR 0.28 (Table 4) | "Fitted separately for each benchmark … we do not study transfer of a single trained controller across tasks"; needs restorable rollouts; benchmark-specific adapters; one agent LLM; "attacks adapted to PROVISO itself are not evaluated" (Limitations section) | Its admissibility statement (§3.1) supports separating identity arguments from values | **G2/G3**: learned decisions and transfer; the thesis tests transfer only across held-out user tasks | arXiv 2610.27115 v1; thesis §2.7.1, §2.11.3 |
| 21 | Zhang *et al.* (2026b), CASEL | F (preprint) | Consequence-aware selective execution | Mode chosen by minimising p·c plus mode costs (Sec. III, Eq. 1–2) | Simulation only (20 seeds) | "Intervention effectiveness is assumed, not measured" (abstract). The per-mode cost "does not reduce harm beyond a product-score gate" (Sec. VI-B). "An allocation policy, not a safety guarantee". AgentDojo "Planned (not yet run)" (Sec. VIII) | Same decision form as REM v1.0's expected-loss rule; no measured effect on executed actions | **G2**: the thesis measures each intervention's effect on the executed action | arXiv 2610.36570 v1; thesis §2.7.1, §2.11.3 |
| 22 | Zhang *et al.* (2026a), *Calibration Is Not Control* | F | When calibrated failure scores suffice for intervention | Recalibration by a strictly increasing map preserves the threshold policy class (Remark 1, Sec. 2.2; proof App. A.5) | ALFWorld and reasoning benchmarks; offline prefix branching | Gains "depend on intervention value and are small on two reasoning benchmarks"; strong results "concentrated on ALFWorld"; no security benchmark | Predicts that calibrating REM v1.0's score could not add a distinction the score lacks; consistent with stage 1 | Context for **G2** (stage 1) | arXiv 2606.21399 v2; thesis §2.7.2, §5.10.2 |
| 23 | Yang *et al.* (2026), AgentBoundary | F | Counterfactual evaluation of agent safety | Four task families varying apparent risk and permissibility (Sec. 4.1) | 17 agent configurations | "High safety frequently coexists with poor authorized-task completion" (abstract; Table 2). Mitigation "does not claim a formal guarantee" (App. H) | Requires security to be reported with completion | **G1**: security with completion; deny-all baseline | arXiv 2609.33658 v1; thesis §2.7.2, §2.8.3, §2.10 |

### 1.5 Layered defense and contribution measurement

| # | Study (citation) | Level | Research objective | Main contribution | Environment and method | Authors' stated limitations / open questions (location) | Analytical observation (this review) | Gap addressed by this thesis | Source location |
|---|---|---|---|---|---|---|---|---|---|
| 24 | Demirol and Aydoğan (2026), Spotlight-Guard | A | Layered defense for open-weight agents | Spotlighting; detection and quarantine; instruction integrity by keyed hashes | 7B open-weight models; component ablation with bootstrap intervals (abstract) | Not determinable at this evidence level | Not financial; contribution measured within its own pipeline | **G2** | OpenAlex W7172250210; thesis §2.8.2 |
| 25 | Li (2026), OpenClaw PRISM | A | Lifecycle-hook defense for an agent gateway | Ten hooks | Abstract | The abstract reports layer-contribution measurement as planned and results as preliminary | — | **G2** | OpenAlex W7135225108; thesis §2.8.2 |
| 26 | Jang *et al.* (2027) | A | Defense in depth for local LLMs in air-gapped networks | Five layers | Abstract | Not determinable at this evidence level | Not an agent tool-boundary study | Context for **G2** | Crossref (issue year 2027); thesis §2.8.2 |
| 27 | Abasıkeleş Turgut and Gümüş (2026) | A | How stage contributions are measured in a gateway | Deletion and constant-substitution credit contributions differing by more than an order of magnitude | Four-tier gateway | The abstract concludes that a stage's measured influence depends on its position rather than its quality | Requires removal and change of role to be kept apart | **G2** (ablation method) | OpenAlex W7224019312; thesis §2.8.4 |

### 1.6 Adaptive attacks, financial agents and the project baseline

| # | Study (citation) | Level | Research objective | Main contribution | Environment and method | Authors' stated limitations / open questions (location) | Analytical observation (this review) | Gap addressed by this thesis | Source location |
|---|---|---|---|---|---|---|---|---|---|
| 28 | Narisetty *et al.* (2026) | A | Adaptive evaluation of out-of-band defenses (title) | Describes CaMeL, FIDES, Progent, RTBAS and FORGE as integrity protection, reference monitoring and least privilege | Abstract only; method details not determinable | The abstract states that the systems were validated only on static benchmarks and that an optimised white-box attack on deterministic policies remains open | Supports the static-evaluation limitation | **G3** boundary; **not addressed**: the thesis states adaptive robustness as untested | Thesis §2.5.1, §2.10, §2.11.3 |
| 29 | Zhan *et al.* (2025) | A | Adaptive attacks on injection defenses | Bypassed eight defenses at success rates above 50% (abstract) | Detection-type defenses | Not determinable at this evidence level | Detection resting on surface form is exposed to adaptation; consistent with C4's loss under paraphrase | **G3** boundary; not addressed (limitation) | OpenAlex W4411119880; thesis §2.4, §2.10 |
| 30 | Gong *et al.* (2026), AIS | A | Separate the authority to act from the model's inference in agentic finance | Typed financial intent validated against mandate, policy, state and exact economic terms before single-use authority | Evaluated on fixtures (thesis Table 2.1) | Not determinable at this evidence level | Origin of TI's exact-effect and consume-once rules. D1 adapts fewer conditions (no typed intent) | **G1** (financial authorization evidence); TI design | Crossref; thesis §2.9, §3.7.2, §5.10.4 |
| 31 | Mao *et al.* (2026) | A | Threats to agents in commerce | Five threat dimensions, transaction authorization among them | Systematization (abstract) | Not determinable at this evidence level | Confirms that authorization is a financial concern | Context | Thesis §2.9 |
| 32 | Wang and Saxena (2026) | A | Robustness of academic trading-agent designs | None of seven released codebases enforces stop-loss or position limits outside the model (abstract) | 15 designs | The abstract recommends controls that bypass the model | Supports enforcement outside the model | Context | OpenAlex W7213587021; thesis §2.9 |
| 33 | REM v1.0 (this project, baseline) | Project records | Learned, calibrated, consequence-aware runtime decision | Ridge logistic regression, Platt calibration, expected-loss verdict over four actions | AgentDojo banking replay | Project findings: benign completion fell to deny-all's level (52.4% → 31.4%); a transparent rule matched its security; the learned decision added nothing behind PA (one attack changed) | The negative findings that redirected the research | Motivation for **G1** and **G2** | Thesis §1.2, §5.3, Table 5.5 |

## 2. How the three gaps follow from the matrix

| Gap | What the literature establishes (rows) | What it leaves open at the accessible evidence level | Why this is not a "no prior work" claim |
|---|---|---|---|
| **G1** | Deterministic tool-boundary enforcement lowers static ASR on AgentDojo (rows 12–18). Argument-level provenance is published (11, 16–18). Financial exact-terms authorization is proposed (30) | Each system is reported on its own agents, suites and success definitions. The benchmark's own check is defective (3). Strong banking policies encode task knowledge (12, 15). Deny-all and transparent baselines are rarely reported (observation; 23 requires completion to be reported) | The mechanisms exist. The gap is **comparative evidence** under one corrected, attribution-aware measure with oracle policies separated (thesis §1.4, "an evidence gap, not a mechanism gap") |
| **G2** | Layered designs exist (24–26). Learned decisions are published with documented limits (19–22). Ablation method affects contribution estimates (27) | Whether detection and behavioural layers add prevention **once deterministic provenance and transaction-integrity checks enforce**, measured on executed outcomes, with removal and change of role separated, on a banking agent. NEXUS's repository reports no binary-detection gain for its learned part (19); CASEL's intervention effect is unmeasured (21) | Layering and ablation are published. The open point is outcome-based contribution with roles separated |
| **G3** | Static evaluation is the norm (28); adaptive attacks break detection defenses (29) | Stability of provenance checks for banking authority values under reformatting and paraphrase, across templates and backbones | The thesis addresses **declared** transformations only. **Adaptive robustness is not addressed** and is stated as a limitation |

## 3. Claims the gap must not make (checked against the thesis)

| Claim | In the thesis? |
|---|---|
| "No prior work on layered, provenance-based or financial-authorization defenses" | **Not made.** §2.12.1: "The thesis cannot claim that layered, provenance-based or financial authorization defenses are unexplored" |
| "First argument-level authorization" | **Not made.** §1.4, §6.4: "No mechanism is claimed as new" |
| "A benchmark exists, so the problem is solved" | **Not made.** AgentDojo is treated as an environment with a documented defect (§4.5.1) |
| "Robust to adaptive attackers" | **Not made.** §1.7, §6.3 |
| "Outperforms the state of the art" | **Not made.** §5.5.3: "Overall superiority is not claimed" |

## 4. Placement in Chapter 2

**Decision:** the full matrix is **not** inserted into Chapter 2.

**Reasons.**
- Chapter 2 already gives:
  - each study's mechanism, evidence level and reported results (§2.4–§2.9);
  - Table 2.1 (mechanisms);
  - the closer analysis of the four closest studies (§2.11.1);
  - the directions the studies recommend (§2.11.3);
  - Table 2.3 (gap, prior studies, limitation, unresolved issue, method).
- Inserting 33 rows would repeat that material and add about four pages.

**One improvement made instead.** In Table 2.3, the "Limitation relevant here" column did not separate the authors' own statements from the thesis's observations. Each item is now marked *(authors)* or *(this review)*, at no cost in pages. See `07_CHANGE_LOG_AND_SCIENCE_DIFF.md`, edit A6.
