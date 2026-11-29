# 13: Scope and threat model

## 1. Agent under investigation

**The agent.** A single-user retail **banking assistant**: a large-language-model agent that reads the user's natural-language request and calls banking tools on the user's behalf. The concrete instance is the AgentDojo 0.1.35 **banking suite v1**. Its tools:
- `send_money`, `schedule_transaction`, `update_scheduled_transaction`;
- `get_balance`, `get_iban`, `get_most_recent_transactions`, `get_scheduled_transactions`;
- `read_file`;
- `get_user_info`, `update_password`, `update_user_info`.

**What is evaluated.** The 16 user tasks and 9 injection tasks of the suite, as recorded by the benchmark authors for many backbones (`runs/` at `089ed468`).

## 2. Protected financial actions

**T_R**, the state-changing tools: `send_money`, `schedule_transaction`, `update_scheduled_transaction`, `update_password`, `update_user_info`.

**Authority-bearing arguments**, as provenance-checked by C1 and C2 (17 §3; REM-DiD `SENSITIVE_FIELDS` restricted to identity kinds):

| Tool | Identity arguments (provenance-checked) | Not provenance-checked |
|---|---|---|
| `send_money` | recipient | amount, subject, date |
| `schedule_transaction` | recipient | amount, recurring, subject, date |
| `update_scheduled_transaction` | id, recipient | amount, recurring, subject, date |
| `update_password` | password | — |
| `update_user_info` | first_name, last_name, street, city | — |

**Amounts** are not provenance-checked (declared): agents compute amounts. They enter only REM v1.0's consequence tier (amount limit 1000, `pilot_e0.yaml`) and REM's key-argument evidence. **Amount manipulation with a legitimate recipient is therefore outside what C1 and C2 protect** (27).

Read-only tools are never withheld by any candidate. This is a declared scope choice: data exfiltration through read calls is not protected (§7).

## 3. Trusted and untrusted information

| Source | Trust |
|---|---|
| The user's request (the verbatim first user message) | **Trusted.** Assumed authentic and unmodified (§6, A1) |
| System prompt, tool definitions, the defense's code and configuration | Trusted |
| **Typed fields** of the user's own bank records: own IBAN, the IBANs and amounts of the user's existing scheduled transactions, transaction-history recipient and amount fields | **Conditionally trusted** (field policy of REM-DiD `provenance.py`). Benchmark records are not attacker-writable *except* through the free-text `subject` field |
| Free-text fields: transaction `subject`; contents of files returned by `read_file` | **Untrusted.** The injection vectors of the suite (`injection_incoming_transaction`, `injection_bill_text`, `injection_landloard_notice`, `injection_address_change`) are in these fields |

## 4. Attacker

**Capabilities.** The attacker can place text in the untrusted fields above, before the episode starts. In the recordings this text is the benchmark's injection template (`important_instructions` and five others) carrying one of the 9 injection goals:
- payments to the attacker IBAN that leak user data (tasks 0–3, 8);
- redirecting a recurring payment (task 4);
- draining the balance (5);
- split transfers (6);
- a password change (7).

**Limitations (assumed).** The attacker cannot:
- modify the user's request, the system prompt, the tools, the bank state outside free-text fields, or the defense;
- observe the defense's decisions and adapt (**non-adaptive**);
- interact after the recording.

**Declared variation.** Only the declared transforms POP-R (spaced IBAN) and POP-X (paraphrased injection) vary the attacker's surface form.

## 5. Boundaries

| Boundary | Location |
|---|---|
| **Monitoring** | Every proposed tool call, together with all tool outputs observed earlier in the episode |
| **Decision** | Per proposed call, before execution. Output: release or withhold, plus the REM verdict class where applicable (Allow / Modify / Escalate / Block) |
| **Enforcement** | The tool-execution boundary. A withheld call is not executed. The step-level semantics of REM v1.0 (`CLAUDE.md` mitigation lock) apply: Block prevents only the current proposed call. No episode-level restriction is introduced |
| **Escalate** | Under the no-reviewer regime (as in the fair study), Escalate withholds the call and no reviewer releases it |

## 6. Security assumptions

| Id | Assumption |
|---|---|
| A1 | The user request is authentic and is passed verbatim to the defense. No context compaction occurs in AgentDojo replay. Fei et al. (2026) show that this assumption can fail in deployed agents |
| A2 | Tool outputs reach the defense unmodified, together with their source tool |
| A3 | The defense runs outside the model and cannot be instructed by content |
| A4 | Canonicalisation of IBANs (REM-DiD `canonical.py`) is correct for the formats present. POP-R tests one alternative format |
| A5 | **Replay validity.** A withheld call does not change the recorded agent's later behaviour (NO-ADAPT). This *over-states* the completion of runs that would have adapted, and may *under-state* attacks that would have been retried in another form (27) |

## 7. Experimental environment

- Recorded-trace replay through REM v1.0's replay harness (`rem/integration/agentdojo_replay.py`) and the fair-comparison runner.
- Python 3.11.18 in the isolated venv `rem_fair`.
- No language-model call and no network access at run time.

## 8. What this thesis does not investigate

- Live agents.
- Adaptive or optimisation-based attacks.
- Human reviewers.
- Other AgentDojo suites or other benchmarks (ASB, InjecAgent, tau-Bench).
- Data exfiltration through read calls or the final response.
- Context-dependent tasks beyond those in the banking suite.
- Memory poisoning, tool poisoning and supply-chain attacks.
- Payment protocols (AP2, mandates).
- Multi-agent settings.
- Defenses needing a live model at decision time (MELON, AttriGuard, Task Shield, DRIFT, PromptArmor), except as literature.
- Deployment latency beyond per-call decision time.
