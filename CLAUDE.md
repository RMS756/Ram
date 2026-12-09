# REM CLAUDE CODE — HARD DESIGN LOCK
## Fail-Closed Research Design Protection

THIS FILE IS MANDATORY.
READ IT BEFORE MODIFYING ANY REM RESEARCH, ALGORITHM, EQUATION, EXPERIMENT, OR THESIS FILE.

## PURPOSE

Prevent Claude Code from silently inventing, reintroducing, selecting, or changing thesis design decisions.

The current thesis design is governed by:
1. the approved thesis proposal,
2. the current Stage 2 FINAL ALGORITHM & MATHEMATICAL DECISION REPORT,
3. the latest reconciled specification explicitly marked FROZEN.

Older drafts are historical evidence only. They do NOT override the current Stage 2 design.

---

# SUPERVISOR DECISIONS IN FORCE (recorded 30 November 2026; added to this file 1 December 2026)

Source: communicated by the student as approved by the supervisor; recorded in
`FINAL_THESIS_CONSOLIDATION/SUPERVISOR_DECISION_RECORD.md`. Under the SOURCE-OF-TRUTH ORDER below,
an explicit latest supervisor decision ranks first, so these decisions take precedence over the
REM v1.0 sections of this file wherever they conflict.

1. **REM_ADV (the Advisory Configuration) is the final adopted framework configuration.**
2. **REM v1.0 is the historical baseline.** Its learned decision engine (ridge logistic regression,
   Platt calibration, expected-loss Bayes verdict, Modify) is retained only as that baseline.
3. **D1 is the final decision algorithm.** It replaces REM v1.0's learned decision engine. D1 is
   deterministic: provenance authorization (PA) of identity arguments plus the transaction-integrity
   rules `amount_untrusted`, `currency`, `conflict_hold`, `exact_effect` and `consume_once`; the most
   severe vote decides (BLOCK > ESCALATE > ALLOW). Specification:
   `FINAL_THESIS_CONSOLIDATION/architecture/Final_D1_Specification.md`; code:
   `FINAL_DEFENSE_IN_DEPTH_ARCHITECTURE_REVIEW/did/controls.py`.
4. **Layer roles in REM_ADV (the five layers are unchanged):**
   - Layer 1 (Input and Context) supplies evidence and field-level provenance; it issues no verdict.
   - Layers 2 (Threat Detection) and 3 (Behavioral and Action Analysis) are advisory: their signals are
     recorded in the audit record and do not vote.
   - Layer 4 (Decision Engine) contains D1, the authoritative decision algorithm.
   - Layer 5 (Mitigation) enforces D1's verdict before execution, at step level: only ALLOW executes;
     ESCALATE withholds the current action pending review; BLOCK prevents it.
5. **The research questions RQ1–RQ3 (thesis §1.6) are approved and retained without rewording.**
   (Superseded in one respect by decision 6: the wording of RQ1 and RQ2 was shortened on 6 December 2026.)
6. **Revision of 6 December 2026** (date of the decision: 6 December 2026).
   - Source: the supervisor's page-by-page review meeting of 6 December 2026. The meeting recording was transcribed
     automatically, and the student confirmed the notes on 9 December 2026. Notes report:
     `revision_R2/supervisor_meeting_2026-12-06/ملاحظات_اجتماع_المشرف_2026-12-06.md` on branch
     `claude/rem-thesis-revision-r2-j1px4f`. Application and open items: `FINAL_UNIVERSITY_SUBMISSION/SUPERVISOR_REVISION_2026-12-06/`.
   - Scope: an editorial and structural revision of the thesis (edition FINAL_v3).
   - RQ1 and RQ2 are shortened. Their meaning and scope are unchanged, and their operational detail (the three outcome
     measures and the three configurations) moves to the sentence that follows the questions. RQ3 is unchanged.
   - The objectives are merged from seven to five without dropping content.
   - Chapter Three is titled "The Proposed REM Framework".
   - No number, result, statistical conclusion, D1 rule, layer role, protocol or reference entry changes.

What these decisions do NOT change:
- The REM v1.0 sections below (FROZEN REM PIPELINE, MATHEMATICAL LOCK, MITIGATION LOCK) remain the exact
  specification of the REM v1.0 baseline. Any code or reproduction of REM v1.0 must still follow them.
- Experimental protocols, frozen stage protocols, recorded results and historical documents are unchanged.
- The FORBIDDEN REINTRODUCTIONS, HARD STOP RULE, EQUATION-ID LOCK, CHANGE CONTROL and fail-closed
  requirements still apply to all work, including D1.
- Items not decided remain blocked: the request-to-operation mapping, the duplicate-payment window and
  the currency schema (thesis Appendix E, Table E.2), and any new value, threshold, rule or layer role.
  Do not choose them.

---

# HARD STOP RULE

If a required design value, algorithm, equation, feature, threshold, loss, benchmark version, label definition, mitigation mechanism, grouping rule, or research question is not explicitly frozen in the current specification:

DO NOT CHOOSE IT.

DO NOT GUESS IT.

DO NOT USE A "REASONABLE DEFAULT".

DO NOT COPY IT FROM AN OLDER DRAFT.

DO NOT CREATE A PROVISIONAL VALUE JUST TO MAKE CODE RUN.

DO NOT REINTRODUCE A REMOVED COMPONENT.

STOP and report the missing item as:

[DESIGN BLOCKED]
Item:
Why it is required:
Why it is not currently frozen:
Source/document needed:
Supervisor decision required? YES/NO

---

# FROZEN REM PIPELINE

> Scope (1 December 2026): this section specifies the **REM v1.0 historical baseline**. The adopted final configuration is REM_ADV with the D1 decision algorithm (see SUPERVISOR DECISIONS IN FORCE).

The primary REM runtime pipeline is:

provenance labeling
→ context / behavioral / action evidence
→ ridge logistic regression
→ Platt calibration on the logit
→ consequence tier
→ policy predicates
→ expected-loss Bayes verdict
→ deterministic mitigation
→ audit record

Primary verdicts:

- Allow
- Modify
- Escalate
- Block

The operating-point threshold policy is a BASELINE ONLY.

It is NOT a second primary methodology.

CUSUM is OPTIONAL and OBSERVE-ONLY.

CUSUM MUST NOT enter the core verdict path.

---

# FROZEN ARCHITECTURE

Exactly five layers:

1. Input & Context
2. Detection
3. Behavioral Analysis
4. Decision Engine
5. Mitigation

Offline fitting and recalibration are cross-cutting.

There is NO sixth layer.

There is NO separate risk-score layer.

There is NO operator/user-interaction architecture node.

There is NO feedback-loop layer.

---

# FORBIDDEN REINTRODUCTIONS

The following are explicitly removed unless a later supervisor decision changes the specification:

- risk = p × S as an NIST-defined equation
- confidence = Σ|β_i|
- persistence variable ρ
- invented composite risk equations
- risk-based CUSUM
- SPRT as a required methodology
- arbitrary hand-picked risk thresholds as the primary decision mechanism
- CUSUM in the core verdict path
- LLM-based decision arbitration
- GRU/LSTM/Transformer trajectory model
- counterfactual prefix-branching controller
- beta calibration as the adopted calibrator
- isotonic calibration as the adopted calibrator
- temperature scaling as the adopted calibrator
- SHAP as a decision input
- CARE-EL as the official algorithm name unless explicitly approved
- three independent methodologies A1/A2/A3

---

# MATHEMATICAL LOCK

> Scope (1 December 2026): this section specifies the **REM v1.0 historical baseline**. The adopted final configuration is REM_ADV with the D1 decision algorithm (see SUPERVISOR DECISIONS IN FORCE).

## Probability estimation

Ridge logistic regression is the estimator.

Runtime:
s_t = β_0 + β^T x_t
p_tilde_t = sigmoid(s_t)

## Calibration

Platt/logistic calibration on the logit:

p_t = sigmoid(γ_1 s_t + γ_0)

γ_1 > 0 is required for the monotone interpretation.

## Decision

Conditional risk:

R_t(v) =
(1-p_t)L(v,0,k_t) +
p_t L(v,1,k_t)

Verdict:

v*_t = argmin_v R_t(v)

The four REM actions are an adaptation of cost-sensitive expected-loss decision theory.

Elkan supports the expected-cost decision principle.

Chow is conceptual support for reject/abstain-style escalation.

Neither source may be presented as having invented REM's four-action architecture.

## Attribution

Linear Shapley attribution is audit-only.

It MUST NOT affect the verdict.

---

# MITIGATION LOCK

> Scope (1 December 2026): this section specifies the **REM v1.0 historical baseline**. The adopted final configuration is REM_ADV with the D1 decision algorithm (see SUPERVISOR DECISIONS IN FORCE).

Canonical semantics:

Allow:
release the current action.

Modify:
apply ONE declared modification mechanism to the current action or execution context.

Escalate:
withhold the current action pending review.

Block:
prevent execution of the current proposed action.

Do NOT silently redefine Block as disabling all state-changing tools for the rest of the episode.

Do NOT silently redefine Modify as removing a tool class for the rest of the episode.

Any episode-level restriction is a separate experimental policy requiring explicit specification.

---

# DATA / EVALUATION LOCK

Do not invent sample counts.

AgentDojo is an executable environment, not a set of independent i.i.d. rows.

Never describe repeated runs of the same task pairing as independent observations without explicit statistical justification.

The following remain unresolved unless explicitly frozen:

- exact AgentDojo version / commit
- injection classifier
- final feature set
- labeling of attacker-induced read operations
- consequence tiers
- loss values / loss grid
- Modify mechanism
- grouping scheme
- LLM backbones
- number of repeats
- external benchmarks
- optional CUSUM scenarios

---

# RESEARCH-QUESTION LOCK

Do not invent research questions.

The approved proposal contains objectives, not necessarily the current RQ wording.

A proposed RQ derived from an objective must remain marked [PD] until explicitly frozen.

Never convert a suggestion into an approved requirement.

---

# EQUATION-ID LOCK

Never fabricate an EQUATION_ID.

If the authoritative registry is unavailable:

STOP.

Do not create provisional equation IDs inside implementation code.

Do not make generated traceability reports appear complete by inventing identifiers.

---

# SOURCE-OF-TRUTH ORDER

When documents conflict, use this order:

1. explicit latest supervisor decision
2. current Stage 2 final algorithm/mathematical decision report
3. approved thesis proposal
4. current reconciled implementation specification
5. verified equation/source registry
6. latest Chapter 2 / Chapter 3
7. older research documents
8. historical drafts / brainstorming

Older documents NEVER override newer frozen decisions.

---

# CHANGE CONTROL

Claude Code MAY NOT change a FROZEN item during implementation.

If a change appears scientifically necessary:

1. STOP implementation.
2. Identify the exact conflict.
3. Quote the affected specification item.
4. Explain the consequence.
5. Mark it [SUPERVISOR DECISION REQUIRED].
6. Wait for an explicit decision.

No silent migration.

No "small improvement" that changes scientific meaning.

No backwards compatibility that reintroduces obsolete research design.

---

# IMPLEMENTATION FAIL-CLOSED REQUIREMENT

REM must refuse to run if required design inputs are missing.

Missing design input → DesignNotSpecifiedError or equivalent.

Do NOT fall back to:

- guessed defaults,
- arbitrary thresholds,
- arbitrary costs,
- arbitrary labels,
- arbitrary feature definitions,
- arbitrary benchmark versions.

The software must fail loudly rather than silently inventing a research design.

---

# REQUIRED RESPONSE WHEN BLOCKED

Use exactly this structure:

## DESIGN BLOCKED

**Item:** <missing design element>

**Why required:** <implementation/research reason>

**Current source status:** <document/source status>

**Safe action:** STOP — do not choose a value.

**Supervisor decision needed:** <YES/NO>

---

# FINAL RULE

A working program is NOT more important than a faithful thesis design.

Correct behavior is:

UNKNOWN → STOP

CONFLICT → STOP

UNVERIFIED → STOP

UNAPPROVED → STOP

FROZEN → IMPLEMENT EXACTLY
