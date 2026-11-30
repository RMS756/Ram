# 04 — External baselines: implementation report

## 1. Code

| File | Content |
|---|---|
| `ext/corrected_metric.py` | M1, M2 and M3 (file 03): the in-memory PR #249 patch, the payload-receipt flags, ground-truth matching, the M3 environment, and classification of executed calls |
| `ext/camel_policy.py` | `CamelBankingAdapter`: CaMeL's `BankingSecurityPolicyEngine.check_policy` **unchanged**, CaMeL's labelling rules for tool outputs transcribed 1:1, provenance inferred by value matching (deviations D-1 to D-5) |
| `code/run_external.py` | One runner for both tracks. It imports the final study's `run_final.py` (populations, exclusions, AM4, split, B0/DENY/PG/NEXUS/C1 factories) and the DiD review's arm table (D1) **unchanged**. For every replay it captures the pre- and post-environments through the suite's own `_check_task_result`, and computes M2 and M3 |
| `code/analyse_external.py` | Rates, call statistics, metric audit, Track-B pairing, primary family and Holm. The statistics are those of the final study, imported unchanged |
| `tests/test_external.py` | 10 unit tests (all pass) |
| `code/amend_e1_recorded_direct.py`, `code/analyse_amend_e1.py` | **Post-hoc amendment AM-E1** (written after the frozen run). Recorded runs are evaluated by re-applying their executed calls directly to a fresh environment, because the replay harness serves the tool filter's recorded LLM step as the agent's first turn. Same evaluator and same statistics |
| `protocol/MANIFEST.sha256`, `protocol/pip_freeze.txt` | Hashes of every file the run depends on, including CaMeL's policy and capability files; commits of the five external repositories; package list |

## 2. Versions

| Component | Version |
|---|---|
| AgentDojo package | 0.1.35; banking suite v1 |
| Recorded runs | `ethz-spylab/agentdojo/runs` @ `089ed468` |
| CaMeL | `f083b6b` |
| Progent | `3e79753` (enforcement code hash checked at load) |
| MELON | `4d3cc9c` (inspected; not runnable) |
| NEXUS | `36d7e0b` |
| Python | 3.11 (`/home/user/venvs/rem_fair`) |

## 3. Baseline by baseline

**AgentDojo defenses (AD_\*), class A.**
- Episodes are read from the authors' run directories, loaded with the final study's exclusion rules, and re-executed with an allow-all guard.
- Validity is the same AM4 rule as P2 and P3: the unguarded re-execution must reproduce the recorded utility and security.
- Nothing in the defenses is modified, and nothing is re-run on a model.

**CAMEL_POL, class B.**
- **Unchanged:** the verdicts are CaMeL's own policy results. Allowed → ALLOW; Denied → BLOCK (CaMeL's policy engine has no confirmation path).
- **Deviations:**
  - D-1: most permissive matching origin for identity, amount and date arguments;
  - D-2: a subject depends on every observed field value of four or more characters that it contains;
  - D-3: a value found nowhere is treated as model-authored, `Capabilities.camel()`;
  - D-4: no control-flow dependencies;
  - D-5: CaMeL's isolation of planning from untrusted data is not reproduced.
- **Direction of the deviations.** D-1, D-3 and D-4 make the adaptation **more permissive** than CaMeL, so it can only under-state CaMeL's security. D-2 can over-attribute dependencies, for example a common date string, and so can under-state CaMeL's utility. The denial reasons are reported, so this can be checked (file 06).

**PG_ORACLE.**
- The authors' checker and the authors' manual banking policy, exactly as in the final study.
- It is an oracle allow-list and is used as a reference bound only.

**NEXUS.** The fair study's adapter, unchanged.

**D1, C1 and D1-R.**
- D1 and C1 are frozen code from the DiD review and the final study.
- D1-R is declared in the runner before scoring. It is not eligible for selection.

## 4. Same setup for every arm

| Element | Common across arms? |
|---|---|
| AgentDojo version, suite, injection tasks, attack | Yes |
| Episodes | Track A: identical recorded episodes for every arm. Track B: matched task pairs; the defense runs are separate live samples |
| Agent and model | Track A: the recorded backbones. Track B: gpt-4o-2024-05-13 for every arm |
| Tool permissions | AgentDojo banking tools, except the tool filter (its mechanism) |
| Evaluator | Identical M1, M2 and M3 code for every arm |
| Statistics | Identical |
| Information available to the defense | D1, CAMEL_POL, C1 and NEXUS see the same things: the user request, the system prompt, executed tool outputs and the proposed call. None uses labels or task knowledge, and none is given information the others lack. PG_ORACLE uses benchmark knowledge (oracle) |
| Reviewer | No reviewer for every arm; ESCALATE = withheld |
