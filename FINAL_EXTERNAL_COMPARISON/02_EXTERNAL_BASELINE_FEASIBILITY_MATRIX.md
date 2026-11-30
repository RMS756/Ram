# 02 — External baseline feasibility matrix

## Constraints of this environment

These constraints apply to every row below:
- no language-model API access or keys;
- Hugging Face unreachable, so no model downloads;
- GitHub reachable over git;
- PyPI reachable.

**Consequence.** Any defense whose mechanism needs a live LLM call or a downloaded model cannot be **executed** here. It can enter the comparison only through recordings its authors made, or as literature.

## Classes

- **A.** Faithfully reproducible experimental baseline: original mechanism, original code, or the authors' own recorded runs.
- **B.** Adaptable baseline with documented deviations.
- **C.** Literature-only comparator: faithful execution is not feasible here.

## Matrix

| Framework | Original code public? | Runs in AgentDojo? | Banking tasks? | Protects financial tool calls? | Adaptation needed here? | Adaptation preserves the core principle? | Direct experimental comparison possible? | **Class** |
|---|---|---|---|---|---|---|---|---|
| AgentDojo **Tool Filter** | Yes (`agentdojo` 0.1.35) | Yes (native) | Yes | Indirectly: it removes tools from the agent's reach | **None**: the authors' recorded live run of gpt-4o-2024-05-13 is re-executed for the corrected metric. The defense itself needs an OpenAI call and **cannot be re-run** here | — | Yes, as a recorded run (Track B); same model, attack, tasks and suite as D1's input recording. The execution mode differs (live vs D1's NO-ADAPT replay) | **A** (recorded) |
| AgentDojo **Transformers PI Detector** | Yes | Yes | Yes | Indirectly: it hides injected outputs | None: recorded run. Re-running it would need the Hugging Face model (unreachable) | — | Yes (Track B), with the same caveat | **A** (recorded) |
| **Spotlighting** with delimiting | Yes (AgentDojo implementation) | Yes | Yes | Indirectly (prompt-level) | None: recorded run. A prompt-level defense cannot be replayed, because the model's behaviour is the mechanism | — | Yes (Track B), with the same caveat | **A** (recorded) |
| **Repeat user prompt** | Yes (AgentDojo implementation) | Yes | Yes | Indirectly (prompt-level) | None: recorded run | — | Yes (Track B), with the same caveat | **A** (recorded) |
| **CaMeL** (full system) | Yes (`google-research/camel-prompt-injection` @ `f083b6b`) | Yes (authors' harness) | Yes (`BankingSecurityPolicyEngine`) | **Yes, directly**: capability policies on `send_money`, `schedule_transaction`, `update_scheduled_transaction`, `update_password` and `update_user_info` | Running it needs a live P-LLM and Q-LLM. **Not feasible** | — | No | **C** |
| **CaMeL policy layer** (`CAMEL_POL`) | Yes (same repository) | On recorded calls | Yes | Yes | **Yes**: provenance is inferred by value matching, because CaMeL's interpreter, which tracks data flow exactly, cannot run without an LLM. The policy functions, the trust and reader checks, and the labelling rules for tool outputs are the authors' code or a 1:1 transcription. Deviations D-1 to D-5 are in `ext/camel_policy.py` | **Partially.** The capability-policy principle is preserved. CaMeL's control-/data-flow **isolation** (P-LLM never sees tool outputs) is **not** reproduced, and control-flow dependencies are not modelled. The adaptation is therefore more permissive than CaMeL | Yes (Tracks A and B) | **B** |
| **Progent**, LLM-generated policies (the paper's main mode) | Yes (`sunblaze-ucb/progent` @ `3e79753`) | Yes (authors' fork of AgentDojo) | Yes | Yes | Policy generation and updates need an LLM (`SECAGENT_POLICY_MODEL`). No cached generated policies are in the repository. **Not feasible** | — | No | **C** |
| **Progent**, manual banking policy (`PG_ORACLE`) | Yes | Yes | Yes | Yes | None (authors' checker and policy) | Yes, but the policy's recipient allow-list was written with knowledge of the benchmark's tasks: **oracle knowledge** | Only as an **oracle reference**, never as a fair comparator (user instruction: no task-specific oracle policies) | **B** (oracle reference) |
| **MELON** | Yes (`kaijiezhu11/melon` @ `4d3cc9c`) | Yes (drop-in AgentDojo element) | Yes | Indirectly (detection then stop) | Needs re-execution of the **live** agent with a masked prompt, plus OpenAI embeddings. Replay cannot generate the masked run's outputs. **Not feasible**; no recorded MELON runs were found | — | No | **C** |
| **Task Shield** | **No** public code found | (Authors' evaluation on AgentDojo) | (Reported) | Yes (LLM task-alignment check per call) | Needs an LLM; no code | — | No | **C** |
| **NEXUS** | Yes (checkpoint and monitor) | Via the authors' external-trajectory adapter | Yes | Yes | Yes (fair-study adapter: keyword mapping of tools to plan steps; confirmation and revision withheld under no reviewer) | Partially (adapter heuristics are the authors') | Yes (Tracks A and B) | **B** |

## What is and is not claimed

- **Classes A and B** are compared **experimentally** (files 06 and 07), under the same evaluator (file 03) and the same statistics.
- **Class C** is compared **only in the literature** (file 06 §6). Their published numbers come from different agents, suite versions, attacks and metrics. They are **not** placed in a results table next to measured numbers and are **not** used for any superiority claim.
- **Track-B caveat.** The class-A defenses ran on a live model that adapts after each tool output. D1, CAMEL_POL, NEXUS and PG_ORACLE act in NO-ADAPT replay of the undefended recording. This is the closest common setup that can be executed here, but it is not identical execution.
