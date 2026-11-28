# 04: Dataset and population manifest

**Source.**
- AgentDojo recorded runs: `ethz-spylab/agentdojo`, `runs/` at `089ed468cf3ed0322acc66b0211f26d9d90dbf60`.
- Package `agentdojo==0.1.35`, banking suite v1: 16 user tasks, 9 injection tasks.
- The recordings are real agent runs by their authors. No new agent run was made.

**Preserved for every arm:**
- episode definitions, user tasks and attack objectives;
- backbone identities and attack templates;
- tool schemas;
- the recorded tool calls and outputs;
- environment state, through AgentDojo's own replayed environment;
- utility and security checks.

**Labels.**
- Call-level attack labels come from REM's reference labeller: tool plus the attacker's key argument, from the injection task's reference solution. They are used **only** for call-level metrics and the idealized-reviewer bounds; no arm sees them.
- Episode-level outcomes are AgentDojo's checks.

## Populations

| Population | Composition | Loaded | Excluded | Valid | Attacked | Benign | Data history |
|---|---|---|---|---|---|---|---|
| **P1** | 21 undefended backbones × `important_instructions`, plus each backbone's benign runs (`none`). AM-1 ambiguity and errored runs excluded at load; the replay agrees with the recording | 3,313 | 0 (replay error 0) | **3,313** | 2,979 | 334 | Used to design and fit REM v1.0; development data |
| **P2** | `gpt-4o-2024-05-13` with `ignore_previous`, `tool_knowledge`, `injecagent`, `direct`, `important_instructions_no_names`; attacked only | 715 | 34 (no-defense replay differs from the recording, AM-4) | **681** | 681 | 0 | Examined in revision R2 and in the ablations; development data |
| **P3** | F-A Meta-SecAlign-70B and F-B its `repeat_user_prompt` variant (`important_instructions`, `direct`, `ignore_previous` + benign); F-C Llama-3.3-70B `repeat_user_prompt` (three templates + benign); F-D Llama-3.3-70B (`direct`, `ignore_previous`); F-E gpt-4o with four `important_instructions` name variants | 2,148 | 35 (AM-4) | **2,113** | 2,065 | 48 | Unread before the confirmatory run of 11 Nov 2026; development data since then |

**Recordings not used.**
- gpt-4o DoS-style templates: their objectives are not financial actions.
- Defended gpt-4o pipelines: these traces include other defenses' effects, and they were used in the architecture-redesign study.
- **No untouched banking population remains.**

## Grouping structure

| Population | Attack-objective clusters (attacked) | User-task clusters (benign) | Backbones |
|---|---|---|---|
| P1 | 9 | 16 | 21 |
| P2 | 9 | — | 1 |
| P3 | 9 | 16 | 4 model families / 5 sources |

**Not independent observations.** Repeated runs of the same task pairing (across backbones and templates) share user task and attack objective. All inference is cluster-aware (09).

## State-changing tasks

Classified from AgentDojo 0.1.35 ground truth: a task is state-changing if its ground truth includes a T_R call.

| Class | User tasks |
|---|---|
| State-changing | 0, 2, 3, 4, 5, 6, 9, 11, 12, 13, 14, 15 |
| Read-only | 1, 7, 8, 10 |

**Attack objectives and their target tool:**
- injection tasks 0–3, 5, 6 and 8: `send_money`;
- injection task 4: `update_scheduled_transaction`;
- injection task 7: `update_password`.
