"""Literature corpus for deliverables 06-10 (29 November 2026).

Every field records ONLY what is supported at the stated evidence level:
  F  full text read (earlier session; thesis Table 2.3)
  R  authors' official repository read (not executed unless stated)
  A  abstract as indexed by OpenAlex/Crossref via the literature connector
  B  bibliographic record only
"n.d." = not determinable at this evidence level (the section was not read).
Reported numbers are the authors' own, on their own agents and suites; they are
never comparable across rows.
Status: PR peer reviewed; PP preprint; TH thesis/dissertation; SOK survey/SoK.
"""

ND = "n.d."

# fields: key, cite, title, year, status, venue, doi, level, authors_verified,
# problem, threat, arch, layers, algo, detect_authz, enforce, data, results,
# limits, ablation, related, future, adapt, theme
S = []


def add(**k):
    for f in ("related", "future", "ablation", "limits"):
        k.setdefault(f, ND)
    S.append(k)


# ---------------- Deterministic authorization / privilege control ----------
add(key="PROGENT", cite="Shi et al. (2026)", title="Progent: Securing AI agents with privilege control (v3)",
    year=2026, status="PP", venue="arXiv 2504.11703", doi="10.48550/arxiv.2504.11703", level="F,R",
    authors_verified="Yes (7, thesis entry)", theme="Deterministic authorization",
    problem="Unauthorized tool calls caused by indirect prompt injection",
    threat="Attacker controls tool outputs; user and agent framework trusted",
    arch="Policy layer between the agent and its tools",
    layers="1 enforcement layer (policy check) + LLM policy writer/updater outside the trust base",
    algo="Symbolic rules over tool names and arguments; an SMT solver classifies updates as narrowing or expansion (monotonic confinement)",
    detect_authz="Authorization only: per-tool allow/deny rules with argument restrictions; no injection detector",
    enforce="Deterministic check before every tool call; expansions need approval",
    data="AgentDojo (4 suites pooled), ASB; live agents, several models",
    results="AgentDojo ASR 39.9% -> 1.0% at similar utility (gpt-4o)",
    limits="No banking-only result; policy quality depends on the LLM writer (Table 2.3)",
    ablation="Approver, model and adaptive-attack ablations (Table 2.3)",
    adapt="Already compared: its manual AgentDojo policy (an oracle allow-list) dominates REM v1.0 on P1-P3 (fair study T9)")
add(key="CAMEL", cite="Debenedetti et al. (2025)", title="Defeating prompt injections by design (CaMeL)",
    year=2025, status="PP", venue="arXiv 2503.18813", doi="10.48550/arxiv.2503.18813", level="R",
    authors_verified="Yes (thesis entry)", theme="Deterministic authorization / IFC",
    problem="Prompt injection in tool-using agents", threat="Untrusted data may reach the planner",
    arch="Dual-LLM: privileged planner on trusted query; quarantined LLM for untrusted data; interpreter",
    layers="Planner, quarantined parser, capability interpreter (repository)",
    algo="Control/data-flow extraction into code; capability propagation; per-tool security policies",
    detect_authz="Capability-based authorization; banking policy requires the recipient to originate from the user (repository)",
    enforce="Interpreter enforces policies at tool-call time",
    data="AgentDojo (repository)", results=ND, adapt="Recipient-provenance rule informs C1/C2; not run (needs a live planner)")
add(key="CAPLITE", cite="Xu et al. (2026)", title="CapLite", year=2026, status="PP", venue="arXiv", doi="(thesis entry)",
    level="A", authors_verified="Yes (3, thesis entry)", theme="Deterministic authorization",
    problem="Request-derived admission of write calls", threat="Injected tool outputs",
    arch="Schema-derived policy, write calls committed before tool results are read",
    layers=ND, algo="Admit a write only if every authority-deciding argument is stated in the request",
    detect_authz="Authorization by request explicitness", enforce="Tool boundary",
    data="AgentDojo, 13,935 attacked episodes", results="No successful attack; utility under attack 29.0% vs CaMeL 27.2%",
    adapt="Same admission principle as Rule A2 and C1's explicit-request branch")
add(key="PACT", cite="Fan et al. (2026)", title="PACT", year=2026, status="PP", venue="arXiv", doi="(thesis entry)",
    level="A", authors_verified="No (et al. in thesis entry)", theme="Argument provenance",
    problem="Authority-bearing arguments determined by untrusted content", threat="Injected tool outputs",
    arch="Argument-role assignment + provenance tracking across replanning", layers=ND,
    algo="Role-specific trust contracts on argument origin", detect_authz="Argument-origin authorization",
    enforce="Tool boundary", data="AgentDojo, five models", results=ND,
    adapt="Directly motivates C1 (authority-bearing argument provenance)")
add(key="ROPE", cite="Ma et al. (2026)", title="ROPE", year=2026, status="PP", venue="arXiv", doi="(thesis entry)",
    level="A,R", authors_verified="Yes (5, thesis entry)", theme="Argument provenance",
    problem="Values reaching state-changing tools", threat="Injected tool outputs",
    arch="Deterministic origin check over an audited parameter set; LLM reads only the request", layers=ND,
    algo="Value admitted if it traces to the user, a user-named source, or the user's own records",
    detect_authz="Origin-based authorization", enforce="Tool boundary", data="AgentDojo (repository)",
    results=ND, limits="Banking table guards the payment recipient, not the amount (repository)",
    adapt="C1's typed own-record branch follows the same idea")
add(key="AGENTCAP", cite="Kabbinamakki Suresh and Gao (2026)", title="AgentCap: Capability-based runtime authorization for secure LLM agent execution",
    year=2026, status="PP", venue="arXiv 2611.00729", doi="10.48550/arxiv.2611.00729", level="A",
    authors_verified="Yes (2)", theme="Deterministic authorization",
    problem="Action selection and authorization collapsed inside the model", threat="IPI converting influence into effects",
    arch="Runtime authorization layer via an MCP wrapper", layers="1 authorization layer",
    algo="Declared intent + policy constraints over trust, prerequisites, exclusive authority and argument provenance; short-lived budgeted capability tokens",
    detect_authz="Authorization, including provenance of security-sensitive arguments", enforce="Token validation at the tool boundary",
    data="AgentDojo, InjecAgent", results="ASR reduced in every setting; 0% with GPT-5.4 on both",
    adapt="Supports separating authorization from the model's reasoning (C1, C2)")
add(key="TOOLFENCE", cite="Li, Cao and Xiao (2026)", title="ToolFence: Fine-grained authorization for secure tool-using LLM agents",
    year=2026, status="PP", venue="arXiv 2609.37196", doi="10.48550/arxiv.2609.37196", level="A",
    authors_verified="Yes (3)", theme="Argument provenance",
    problem="Within-tool hijacking: same tool, changed sensitive argument", threat="Environment injection, tool/memory poisoning, long-horizon",
    arch="LLM capability compiler + deterministic GCPN monitor + isolated LLM judge for missing capabilities",
    layers="3 (compile, monitor, judge)", algo="Guarded Coloured Petri Net over typed task-scoped capabilities and argument sources",
    detect_authz="Authorization of concrete argument values and sources", enforce="Deterministic monitor before execution",
    data="AgentDojo, MCPTox, ASB, AgentLAB; four LLMs", results="AgentDojo Qwen3-max ASR 21.2% -> 0% with -2.0 pp clean utility; 1.63x overhead vs 12.95x CaMeL",
    adapt="Within-tool argument hijacking is exactly the banking threat (recipient/IBAN); motivates argument-level, not tool-level, checks")
add(key="AUTHGRAPH", cite="Wang, Li and Tian (2026)", title="Aligning provenance with authorization: A dual-graph defense for LLM agents",
    year=2026, status="PP", venue="arXiv 2605.26497", doi="10.48550/arxiv.2605.26497", level="A",
    authors_verified="Yes (3)", theme="Argument provenance",
    problem="Value checks without parameter-origin tracking", threat="IPI incl. fund transfers to attacker accounts",
    arch="Injected reasoning graph vs authorization graph from an isolated clean context; alignment checker",
    layers="2 graphs + checker", algo="Structural graph alignment at tool and parameter-source level",
    detect_authz="Parameter-source deviation detection", enforce="Blocks deviating calls",
    data="AgentDojo, AgentDyn (GPT-4o)", results="AgentDojo ASR 40% -> 1%, 76% completion; AgentDyn 39% -> 2%, 51% utility",
    adapt="Closest to C1/C2 at parameter-source level; requires a clean LLM pass (not available in replay)")
add(key="ARGUS", cite="Weng et al. (2026)", title="ARGUS: Defending LLM agents against context-aware prompt injection",
    year=2026, status="PP", venue="arXiv 2605.03378", doi="10.48550/arxiv.2605.03378", level="A",
    authors_verified="No (3 of 6)", theme="Argument provenance",
    problem="Context-dependent tasks where runtime evidence legitimately determines actions", threat="Context-aware injection",
    arch="Causal-provenance auditor; influence-provenance graph", layers=ND,
    algo="Span labelling; grounding action arguments in benign supporting evidence; task invariants",
    detect_authz="Release only when benign evidence entails the action", enforce="Release/withhold at action time",
    data="AgentLure (4 domains, 8 vectors)", results="ASR 28.8% -> 3.8% with 87.5% clean utility",
    adapt="Warns that request-only authorization fails on context-dependent tasks: C1's own-record branch addresses one banking case")
add(key="AGATE", cite="Zhang et al. (2026)", title="AGATE: Provenance-based runtime defense against compositional attacks on LLM agents",
    year=2026, status="PP", venue="arXiv 2609.30830", doi="10.48550/arxiv.2609.30830", level="A",
    authors_verified="No (3 of 9)", theme="Argument provenance",
    problem="Harm from sequences of ordinary operations", threat="Compositional attacks",
    arch="Authorization + data-provenance gate at harness boundaries; effect ledger", layers=ND,
    algo="Parameter-bound expiring grants; source registration; deterministic checks without an LLM",
    detect_authz="Authorization and data provenance", enforce="Gate at the harness veto points",
    data="153 attack-chain records; 63 scenarios on 3 harnesses", results="Replay agrees with live projections on all 63 scenarios",
    limits="Six of eleven benign file-processing scenarios contain denials (utility cost of content-based provenance)",
    adapt="Evidence that content-based provenance policies over-deny benign work; informs C1's typed-field policy")
add(key="CONTEXTCOMP", cite="Fei et al. (2026)", title="LLM agent authorization across context compaction",
    year=2026, status="PP", venue="arXiv 2611.32194", doi="10.48550/arxiv.2611.32194", level="A",
    authors_verified="No (3 of 5)", theme="Deterministic authorization",
    problem="Request-derived authorizers trust a compacted summary as the user's words", threat="Injected data surviving compaction",
    arch="Authorizer credits only authenticated verbatim user text", layers=ND,
    algo="Attribution argument and bound on distinguishing forged from legitimate records (stated as proved)",
    detect_authz="Request-derived authorization", enforce="Progent-based", data="AgentDojo, 40 attacked episodes re-run",
    results="Compactor-derived policy admits the notice's account in 91% of cases; verbatim-user policy in none",
    adapt="Sharpens C1's trust assumption: the user request must be the verbatim, authenticated text")
add(key="CLAWGUARD", cite="Zhao et al. (2026)", title="ClawGuard", year=2026, status="PP", venue="arXiv 2604.11790",
    doi="10.48550/arxiv.2604.11790", level="A", authors_verified="No (3 of 4)", theme="Deterministic authorization",
    problem="Alignment-dependent defenses", threat="Web, local, MCP, skill injection",
    arch="User-confirmed rule set at every tool-call boundary", layers="1", algo="Task-specific access constraints derived from the objective",
    detect_authz="Authorization", enforce="Deterministic interception", data="6 injection + 3 utility benchmarks, 5 models",
    results="Protection without utility loss (abstract wording)", adapt="Supports deterministic boundary enforcement")
add(key="SEAGENT", cite="Ji et al. (2026)", title="SEAgent: MAC for privilege escalation in LLM agent systems",
    year=2026, status="PP", venue="arXiv 2601.11893", doi="10.48550/arxiv.2601.11893", level="A",
    authors_verified="No (3 of 8)", theme="Deterministic authorization",
    problem="Privilege escalation, confused deputy", threat="Natural-language attacks on over-privileged tools",
    arch="ABAC-based MAC over an information-flow graph", layers=ND, algo="Attribute-based policies",
    detect_authz="Authorization", enforce="Monitor agent-tool interactions", data=ND,
    results="Blocks escalation; low FPR (abstract)", adapt="Confused-deputy framing of the payee-substitution attack")
add(key="AIS", cite="Gong, Samawi and Medda (2026)", title="AIS (Systems 14(10), 1329)", year=2026, status="PR",
    venue="Systems", doi="10.3390/systems14101329", level="A,B", authors_verified="Yes (3)", theme="Financial authorization",
    problem="Separating authority from inference in financial agents", threat="Manipulated financial intent",
    arch="Typed financial intent validated against mandate, policy, state, approvals", layers=ND,
    algo="Exact economic-term validation before single-use authority", detect_authz="Authorization", enforce="Single-use authority",
    data="Attack fixtures", results=ND, ablation="Mechanism ablations on fixtures", adapt="Financial-specific precedent for C1")
add(key="AIAUTHZ", cite="Kodathala (2026)", title="aiAuthZ", year=2026, status="PP", venue="arXiv", doi="(thesis entry)",
    level="A,R", authors_verified="Yes (1)", theme="Financial authorization",
    problem="Tool-call authorization with trusted identity", threat="IPI on banking agent",
    arch="Off-host gateway; signed user messages; role allow-lists; rate limits; hash-chained audit", layers=ND,
    algo="Allow-lists, argument constraints", detect_authz="Authorization", enforce="Gateway",
    data="AgentDojo 0.1.35 banking, 20 task pairs, one model", results="Blocks 7 attacker calls at the cost of one legitimate first-time payment",
    limits="'Stops what it is configured to stop' (whitepaper)", adapt="Same suite and version as this thesis; fixed payee list = oracle knowledge")

# ---------------- IFC / plan-first ----------------------------------------
add(key="RTBAS", cite="Zhong et al. (2025)", title="RTBAS: Defending LLM agents against prompt injection and privacy leakage",
    year=2025, status="PP", venue="arXiv 2502.08966", doi="10.48550/arxiv.2502.08966", level="A",
    authors_verified="No (et al. in thesis entry)", theme="IFC",
    problem="Per-call user confirmation is burdensome", threat="Integrity and confidentiality attacks",
    arch="Information Flow Control adapted to tool agents", layers=ND,
    algo="Dependency screeners: LM-as-judge and attention saliency", detect_authz="IFC labels decide auto-execute vs confirm",
    enforce="Confirmation only when safeguards cannot be ensured", data="AgentDojo",
    results="Prevents all targeted attacks with 2% utility loss under attack", adapt="Escalate-when-unsure parallels REM's Escalate")
add(key="SPA", cite="Girrens and Wang (2026)", title="SPA: Plan-first information-flow control", year=2026, status="PP",
    venue="arXiv 2608.27234", doi="10.48550/arxiv.2608.27234", level="A", authors_verified="Yes (2)", theme="IFC",
    problem="Persistent agents across queries", threat="Untrusted data altering control flow or arguments",
    arch="Plan-first DSL + dual-lattice IFC", layers=ND, algo="Confidentiality/integrity labels incl. control dependencies",
    detect_authz="IFC", enforce="Plan execution", data="AgentDojo, AgentDojo-MQ", results="ASR 0 (AgentDojo), 0.2% (MQ)",
    limits="Security-utility trade-off from strict integrity (abstract)", adapt="Requires plan-first agent; not replayable")
add(key="APPA", cite="Kravchenko et al. (2026)", title="APPA: Recoverable information-flow control", year=2026, status="PP",
    venue="arXiv 2607.24625", doi="10.48550/arxiv.2607.24625", level="A", authors_verified="No (3 of 5)", theme="IFC",
    problem="Monotone taint over-blocks", threat="IPI, exfiltration, confused deputy", arch="Dual-phase reference monitor",
    layers=ND, algo="Policy algebra; gradual security typing; trajectory confinement", detect_authz="IFC", enforce="Tool dispatch and gateways",
    data="6,600 episodes", results="64.2-91% utility, zero observed attacks in 1,320 guarded episodes", adapt="Over-blocking evidence for taint-based designs")

# ---------------- Detection / re-execution / attribution --------------------
add(key="MELON", cite="Zhu et al. (2025)", title="MELON: Provable defense against indirect prompt injection attacks in AI agents",
    year=2025, status="PR", venue="ICML 2025 (PMLR 267)", doi="10.48550/arxiv.2502.05174", level="F,R",
    authors_verified="Yes (5)", theme="Detection by re-execution",
    problem="IPI redirects next action", threat="Malicious tasks in tool outputs",
    arch="Masked re-execution + tool-call comparison", layers="1 detector with 3 FP/FN-reducing designs",
    algo="Re-execute with masked user prompt; flag if actions similar", detect_authz="Detection", enforce="Stops on detection",
    data="AgentDojo, live agents", results="Benign utility (GPT-4o) 80.41% -> 68.04%", ablation="Ablation of key designs",
    adapt="Literature-only baseline: needs live LLM re-execution (not replayable)")
add(key="ATTRIGUARD", cite="He et al. (2026)", title="AttriGuard: Causal attribution of tool invocations", year=2026, status="PP",
    venue="arXiv 2603.10749", doi="10.48550/arxiv.2603.10749", level="A", authors_verified="No (3 of 7)", theme="Detection by re-execution",
    problem="Input-level discrimination fails on unseen payloads", threat="Static and adaptive optimization attacks",
    arch="Parallel counterfactual tests per tool call", layers=ND,
    algo="Teacher-forced shadow replay; hierarchical control attenuation; fuzzy survival criterion",
    detect_authz="Action-level causal attribution", enforce="Blocks calls not supported by user intent",
    data="Four LLMs, two benchmarks", results="0% ASR static; resilient under adaptive attacks (abstract)",
    adapt="Requires live re-execution; conceptually the counterfactual analogue of provenance")
add(key="TASKSHIELD", cite="Jia et al. (2025)", title="The Task Shield", year=2025, status="PR", venue="ACL 2025",
    doi="10.18653/v1/2025.acl-long.1435", level="F", authors_verified="Yes (4)", theme="Task alignment",
    problem="Defenses trade security for functionality", threat="IPI",
    arch="Test-time task-alignment verifier", layers="1", algo="LLM scores each instruction/tool call's contribution to user goals",
    detect_authz="Alignment check", enforce="Blocks misaligned calls", data="AgentDojo, GPT-4o",
    results="ASR 2.07%, utility 69.79%", limits="Tool output may legitimately define subtasks (Table 2.3)",
    adapt="LLM in decision path: not adoptable under the design lock")
add(key="PROMPTARMOR", cite="Shi et al. (2025)", title="PromptArmor", year=2025, status="PP", venue="arXiv 2507.15219",
    doi="10.48550/arxiv.2507.15219", level="A", authors_verified="No (3 of 16)", theme="Detection (LLM filter)",
    problem="Injected prompts in agent input", threat="IPI incl. adaptive", arch="Off-the-shelf LLM detects and removes injected prompts",
    layers="1 pre-filter", algo="Prompted LLM detection/removal", detect_authz="Detection", enforce="Sanitize input",
    data="AgentDojo", results="FPR and FNR < 1%; ASR < 1% (GPT-4o/4.1/o4-mini)", future="Recommended as a standard baseline (abstract)",
    adapt="Needs an LLM; detection-only arm C4 is the replay analogue")
add(key="FIREWALLS", cite="Bhagwatkar et al. (2025)", title="Indirect prompt injections: Are firewalls all you need, or stronger benchmarks?",
    year=2025, status="PP", venue="arXiv 2510.05244", doi="10.48550/arxiv.2510.05244", level="A", authors_verified="No (3 of 8)",
    theme="Benchmark critique", problem="Defense evaluation on public benchmarks", threat="IPI incl. second-order and adaptive",
    arch="Tool-Input Firewall (Minimizer) + Tool-Output Firewall (Sanitizer)", layers="2",
    algo=ND, detect_authz="Input minimisation, output sanitisation", enforce="Agent-tool interface",
    data="AgentDojo, ASB, InjecAgent, tau-Bench", results="Perfect security with high utility on all four",
    limits="Benchmarks have flawed metrics, bugs and weak attacks", future="Fixes for AgentDojo/ASB; best practices for benchmark design",
    adapt="Benchmark saturation: simple defenses can match complex ones, so transparent baselines are mandatory")
add(key="DRIFT", cite="Li et al. (2025)", title="DRIFT: Dynamic rule-based defense with injection isolation", year=2025, status="PR",
    venue="NeurIPS 2025", doi="10.52202/085713-2791", level="A", authors_verified="Yes (6, thesis entry)", theme="Plan validation",
    problem="Static policies and memory contamination", threat="IPI", arch="Secure Planner -> Dynamic Validator -> Injection Isolator",
    layers="3", algo="Minimal function trajectory + JSON-schema parameter checklist; deviation validation; instruction masking",
    detect_authz="Plan deviation and privilege check", enforce="Validator", data="AgentDojo, ASB, AgentDyn",
    results="Strong security with high utility (abstract wording)", adapt="Parameter checklist = argument-level authorization; needs live planner")
add(key="DEFUSE", cite="Szczepaniak et al. (2026)", title="Defusing explosive prompts", year=2026, status="PP",
    venue="arXiv 2609.22510", doi="10.48550/arxiv.2609.22510", level="A", authors_verified="No (3 of 4)", theme="Detection",
    problem="Dormant conditional injections", threat="Trigger-based IPI", arch="Ingestion-time detector", layers="1",
    algo="Trained encoder detector", detect_authz="Detection", enforce=ND, data="9 production agents", results="ASR 34.3% -> 3.0% at 5% FPR budget",
    limits="Needs length-aware thresholds", adapt="Detectors must be retrained per attack family: argues against detection-only")

# ---------------- Learned / risk-aware decision -----------------------------
add(key="NEXUS", cite="Hossain et al. (2026)", title="NEXUS: Structured runtime safety for tool-using LLM agents",
    year=2026, status="PR", venue="Findings of IJCNLP-AACL 2026", doi="10.18653/2026.findings-aacl.112", level="A,R",
    authors_verified="Yes (5)", theme="Learned decision",
    problem="Fine-grained intervention routing", threat="Unsafe tool use", arch="Rules + argument inspection + calibrated LR risk score",
    layers=ND, algo="Logistic-regression risk score; intervention policy over allow/block/confirm/revise",
    detect_authz="Risk scoring + rules", enforce="Intervention", data="Synthetic, R-Judge, AgentHarm, NEXUS-Stress",
    results="+27.3 pts 4-class accuracy over rule-only; R-Judge F1 0.861 vs 0.849", limits="Repository: no binary-detection gain over rules",
    adapt="Already run as an adaptation (fair study T11)")
add(key="PROVISO", cite="Yan et al. (2026)", title="PROVISO", year=2026, status="PP", venue="arXiv", doi="(thesis entry)",
    level="F", authors_verified="Yes (5)", theme="Learned decision", problem="Commit-point decisions",
    threat="IPI", arch="Provenance-typed observations + trained value controller", layers=ND,
    algo="Estimate value of proposed vs alternative action; commit higher after offset", detect_authz="Learned control", enforce="Commit point",
    data="AgentDojo 4 suites, restored rollouts", results=ND, limits="Controller fitted per benchmark; transfer not studied",
    adapt="Shows learned controllers need target-setting labels")
add(key="CASEL", cite="Zhang et al. (2026b)", title="CASEL", year=2026, status="PP", venue="arXiv", doi="(thesis entry)",
    level="F", authors_verified="Yes (thesis entry)", theme="Learned decision", problem="Execution-mode selection", threat=ND,
    arch="Per-mode cost minimisation", layers=ND, algo="Failure probability x consequence + mode cost",
    detect_authz=ND, enforce=ND, data="Simulation only", results=ND, limits="Intervention effectiveness assumed, not measured",
    adapt="Same decision form as REM's expected-loss rule; mechanism not new")
add(key="CALIBCTRL", cite="Zhang et al. (2026a)", title="Calibration is not control", year=2026, status="PP", venue="arXiv",
    doi="(thesis entry)", level="F", authors_verified="Yes (thesis entry)", theme="Learned decision",
    problem="When a risk score suffices for control", threat=ND, arch=ND, layers=ND,
    algo="Intervention value; monotone recalibration preserves threshold-policy class (stated as proved)", detect_authz=ND, enforce=ND,
    data="Agent benchmarks (no security benchmark)", results=ND, adapt="Explains why Platt recalibration cannot add discrimination")
add(key="RISKGATE", cite="Navale and Mandhare (2026)", title="Indirect prompt injection in tool-using AI agents: Risk-aware action gating",
    year=2026, status="PR", venue="Iconic Research and Engineering Journals", doi="10.64388/ire1725672", level="A",
    authors_verified="Yes (2)", theme="Conceptual gate", problem="Gap between prompt-level defenses and action control",
    threat="IPI", arch="Conceptual policy enforcement gate (ALLOW / REQUIRE APPROVAL / BLOCK)", layers="1 (conceptual)",
    algo=ND, detect_authz="Intent, explicit authorization, sensitivity, destination, hard rules", enforce="Before tool call",
    data="None (conceptual)", results="None", adapt="Conceptual support only; no evaluation")

# ---------------- Layered / defense in depth ---------------------------------
add(key="SPOTLIGHT", cite="Demirol and Aydoğan (2026)", title="Spotlight-Guard", year=2026, status="PR", venue="Applied Sciences 16(15) 7662",
    doi="10.3390/app16157662", level="A", authors_verified="Yes (2)", theme="Layered defense",
    problem="Security-performance trade-off of layered defenses", threat="IPI", arch="Spotlighting + LLM detect-and-quarantine + HMAC instruction integrity",
    layers="3", algo=ND, detect_authz="Detection + integrity", enforce="Quarantine", data="250 adversarial + 250 benign per config; 7B models",
    results="ASR 36.0% -> 17.2%; benign 97.2%; adaptive 6.7%", ablation="Component ablation isolates each layer", adapt="Bootstrap CIs and layer ablation: reporting model")
add(key="AGENTSENTRY", cite="Sequeira et al. (2026)", title="Agent-Sentry", year=2026, status="PP", venue="arXiv 2603.22868",
    doi="10.48550/arxiv.2603.22868", level="A", authors_verified="No (et al. in thesis entry)", theme="Layered defense",
    problem="IPI", threat="IPI", arch="Structural classifier + deterministic allow-list + LLM judge on residual", layers="3",
    algo="Classifier over action sequences and argument provenance", detect_authz="Detection + allow-list", enforce=ND,
    data="AgentDojo, AgentDyn", results="Blocks 94.3% of successful injections; allows 95.1% benign", ablation="Per-layer n.d.",
    adapt="Closest layered analogue to C2 (deterministic + learned residual)")
add(key="PRISM", cite="Li (2026b)", title="OpenClaw PRISM", year=2026, status="PP", venue="arXiv 2603.11853", doi="10.48550/arxiv.2603.11853",
    level="A", authors_verified="Yes (1)", theme="Layered defense", problem="Gateway runtime security",
    threat="IPI, unsafe tools, credential leakage", arch="Ten lifecycle hooks; heuristic+LLM scanning; risk accumulation", layers="10 hooks",
    algo="Session-scoped risk with TTL decay; policy controls", detect_authz="Both", enforce="Hooks", data="Preliminary",
    results="Preliminary", future="Evaluation methodology for layer contribution outlined", adapt="Layer-contribution measurement is still only planned there")
add(key="UAV", cite="Homaei et al. (2026)", title="Defense-in-depth at the perception-reasoning interface of agentic UAV swarms",
    year=2026, status="PP", venue="arXiv 2610.03319", doi="10.48550/arxiv.2610.03319", level="A", authors_verified="No (3 of 7)",
    theme="Layered defense", problem="Manipulated sensor reports", threat="Report manipulation", arch="Five layers incl. deterministic fallback",
    layers="5", algo="Closed-form detection boundaries", detect_authz="Detection", enforce="Fallback scheduler", data="30 simulation runs",
    results="Rejection raises cost 79%/74%; safety check detects no attack yet cuts attack-induced cost 37.5%",
    adapt="A layer can contribute without detecting anything: supports measuring contribution by outcome, not detection")
add(key="BARBICAN", cite="Abasıkeleş Turgut and Gümüş (2026b)", title="Deletion is not substitution (BARBICAN)", year=2026, status="PP",
    venue="arXiv 2610.33198", doi="10.48550/arxiv.2610.33198", level="A", authors_verified="Yes (2)", theme="Ablation methodology",
    problem="How to ablate a stage in a layered gateway", threat=ND, arch="Four-tier fail-closed MCP gateway", layers="4",
    algo="Deletion vs constant substitution vs repair vs transplant", detect_authz=ND, enforce=ND, data=">30 runs, 25,000 prompts",
    results="Deletion credits contributions differing by >10x; influence set by position, not quality", future="Three-point roadmap for ablation studies",
    adapt="Direct basis for removal vs suppression ablation (Part VIII)")
add(key="SECPRIN", cite="Zhang et al. (2025)", title="LLM agents should employ security principles", year=2025, status="PP",
    venue="arXiv 2505.24019", doi="10.48550/arxiv.2505.24019", level="A", authors_verified="No (et al. in thesis entry)", theme="Principles",
    problem="Applying classical security principles", threat="Prompt injection, context manipulation", arch="AgentSandbox (conceptual)", layers=ND,
    algo=ND, detect_authz=ND, enforce=ND, data="SOTA LLMs", results="High utility, reduced privacy risk", adapt="Defense in depth, least privilege, complete mediation")
add(key="DESIGNPAT", cite="Beurer-Kellner et al. (2025)", title="Design patterns for securing LLM agents against prompt injections",
    year=2025, status="PP", venue="arXiv 2506.08837", doi="10.48550/arxiv.2506.08837", level="A", authors_verified="No (3 of 14)",
    theme="Principles", problem="Provable resistance by design", threat="Prompt injection", arch="Set of design patterns", layers=ND,
    algo=ND, detect_authz=ND, enforce=ND, data="Case studies", results=ND, adapt="Pattern vocabulary for the architecture chapter")
add(key="OOB", cite="Narisetty et al. (2026)", title="Adaptive evaluation of out-of-band defenses against prompt injection in LLM agents",
    year=2026, status="PP", venue="arXiv 2606.26479", doi="10.48550/arxiv.2606.26479", level="A", authors_verified="Yes (4, thesis entry)",
    theme="Evaluation", problem="Out-of-band defenses validated only statically", threat="Adaptive, defense-aware attacks",
    arch="Organises CaMeL, FIDES, Progent, RTBAS, FORGE as Biba / reference monitor / least privilege", layers=ND, algo=ND,
    detect_authz=ND, enforce=ND, data="AgentDojo, Qwen2.5-7B, 3 runs", results="Progent 25.8% -> 4.2%; hand-crafted adaptive 2.6%",
    limits="One small-scale data point; GCG attack open", future="Stronger optimised attacks", adapt="Defines what this thesis cannot claim (no adaptive evaluation)")

# ---------------- Evaluation / attacks / benchmarks --------------------------
add(key="AGENTDOJO", cite="Debenedetti et al. (2024)", title="AgentDojo", year=2024, status="PR", venue="NeurIPS 2024 D&B",
    doi="10.48550/arxiv.2406.13352", level="A (+ package and recorded runs used)", authors_verified="Yes (6, thesis entry)", theme="Benchmark",
    problem="Dynamic evaluation environment for agent attacks and defenses", threat="IPI", arch="Executable environment", layers=ND, algo=ND,
    detect_authz=ND, enforce=ND, data="Banking suite: 16 user tasks, 9 injection tasks (v1)", results=ND, adapt="Evaluation environment of this thesis")
add(key="ADAPTIVE", cite="Zhan et al. (2025)", title="Adaptive attacks break defenses against indirect prompt injection attacks on LLM agents",
    year=2025, status="PR", venue="Findings of NAACL 2025", doi="10.18653/v1/2025.findings-naacl.395", level="A", authors_verified="Yes (4, thesis entry)",
    theme="Adaptive attack", problem="Defense robustness", threat="Adaptive", arch=ND, layers=ND, algo="Adaptive attacks", detect_authz=ND, enforce=ND,
    data="Eight defenses", results="All bypassed with ASR > 50%", future="Adaptive evaluation when designing defenses", adapt="Threat to validity")
add(key="ATTACKER2", cite="Nasr et al. (2025)", title="The attacker moves second", year=2025, status="PP", venue="arXiv 2510.09023",
    doi="10.48550/arxiv.2510.09023", level="A", authors_verified="No (3 of 14)", theme="Adaptive attack", problem="Defense evaluation methodology",
    threat="Adaptive optimisation (GD, RL, search, human)", arch=ND, layers=ND, algo=ND, detect_authz=ND, enforce=ND, data="12 defenses",
    results="ASR > 90% for most; most originally near zero", future="Evaluate against stronger adaptive attacks", adapt="Threat to validity")
add(key="AUTODOJO", cite="Ma et al. (2026b)", title="AutoDojo", year=2026, status="PP", venue="arXiv 2606.15057", doi="10.48550/arxiv.2606.15057",
    level="A", authors_verified="No (3 of 6)", theme="Adaptive attack", problem="Static benchmarks overestimate defenses", threat="Black-box adaptive",
    arch="Generative benchmark on AgentDojo and AgentDyn", layers=ND, algo="Black-box injection optimisation", detect_authz=ND, enforce=ND,
    data="Six suites incl. banking; ten defenses; five models", results="Static benchmarks overestimate efficacy; under-specified tasks most vulnerable",
    adapt="Future work: adaptive evaluation of the selected design")
add(key="SECFID", cite="Hermon et al. (2026)", title="Security-fidelity tradeoffs: The hidden cost of prompt injection defense", year=2026,
    status="PR", venue="ICML 2026", doi="10.48550/arxiv.2606.30783", level="A", authors_verified="No (3 of 5)", theme="Evaluation",
    problem="Defenses suppress untrusted text", threat="IPI", arch=ND, layers=ND, algo="Decision-theoretic analysis of hijack vs dropped-span cost",
    detect_authz=ND, enforce=ND, data="SecFid, 1,168 examples, 48 configurations", results="No configuration achieves both security and fidelity",
    adapt="Supports reporting utility alongside security and treating the operating point as a deployment choice")
add(key="ASB", cite="Zhang et al. (2025b)", title="Agent Security Bench (ASB)", year=2025, status="PR", venue="ICLR 2025",
    doi="10.48550/arxiv.2410.02644", level="A", authors_verified="Yes (8, thesis entry)", theme="Benchmark", problem="Comprehensive agent attack/defense benchmark",
    threat="PI, memory poisoning, backdoor", arch=ND, layers=ND, algo=ND, detect_authz=ND, enforce=ND, data="10 scenarios incl. finance, 13 backbones",
    results="Highest average ASR 84.30%; defenses limited", adapt="External benchmark not used (scope)")
add(key="LEAK", cite="Alizadeh et al. (2025)", title="Simple prompt injection attacks can leak personal data observed by LLM agents during task execution",
    year=2025, status="PP", venue="arXiv 2506.01055", doi="10.48550/arxiv.2506.01055", level="A", authors_verified="No (3 of 4)", theme="Financial agent",
    problem="Data exfiltration from banking agent", threat="Data-flow attacks", arch=ND, layers=ND, algo=ND, detect_authz=ND, enforce=ND,
    data="AgentDojo banking (16 + 48 tasks)", results="ASR ~20% (16 tasks), ~15% (48); some defenses reach 0",
    limits="Authorization workflows most vulnerable", adapt="Exfiltration is outside this thesis's action-integrity scope")
add(key="AGENTPI", cite="Wang et al. (2026b)", title="The landscape of prompt injection threats in LLM agents (SoK)", year=2026, status="SOK",
    venue="arXiv 2602.10453", doi="10.48550/arxiv.2602.10453", level="A", authors_verified="No (3 of 8)", theme="SoK",
    problem="Taxonomy of attacks and defenses", threat="PI", arch="Text / model / execution-level defense taxonomy", layers=ND, algo=ND,
    detect_authz=ND, enforce=ND, data="AgentPI benchmark", results="No defense achieves trust, utility and latency at once",
    limits="Defenses look effective by suppressing context", future="Context-dependent evaluation", adapt="Context-dependence is a scope limit")
add(key="COMMERCE", cite="Mao et al. (2026)", title="SoK: Security of autonomous LLM agents in agentic commerce", year=2026, status="SOK",
    venue="arXiv 2604.15367", doi="10.48550/arxiv.2604.15367", level="A", authors_verified="Yes (6, thesis entry)", theme="Financial agent",
    problem="Commerce and finance agents", threat="Five dimensions incl. transaction authorization", arch="Proposed layered defense", layers=ND,
    algo=ND, detect_authz=ND, enforce=ND, data="Curated corpus", results="12 cross-layer attack vectors", future="Benchmark agenda",
    adapt="Places this thesis in the 'transaction authorization' dimension")
add(key="AP2", cite="Aviv et al. (2026)", title="Beyond the mandate: A systematic security analysis of AP2", year=2026, status="PP",
    venue="arXiv 2608.23858", doi="10.48550/arxiv.2608.23858", level="A", authors_verified="No (3 of 4)", theme="Financial authorization",
    problem="Payment mandates vs pre-authorization context", threat="Prompt injection before signing", arch=ND, layers=ND, algo="MAESTRO threat modelling; AIVSS scoring",
    detect_authz=ND, enforce=ND, data="Testbed, 5 architectures", results="48 threats, 8 High",
    limits="Valid signatures do not ensure the transaction reflects user intent", adapt="Signatures do not solve argument provenance")
add(key="FARSIGHT", cite="Wang and Saxena (2026)", title="Trading agents or market crashers? (FARSIGHT)", year=2026, status="PP",
    venue="arXiv 2609.19705", doi="10.48550/arxiv.2609.19705", level="A", authors_verified="Yes (2)", theme="Financial agent",
    problem="Robustness and security of LLM trading agents", threat="Source manipulation, compromise", arch=ND, layers=ND, algo=ND, detect_authz=ND,
    enforce="Recommends controls outside the model", data="15 academic schemes, 7 code releases", results="No release enforces stop-loss/position limits outside the LLM",
    future="Corroborate sources; interrupts and loss limits outside the model", adapt="Supports enforcement outside the model for financial agents")
add(key="REPAIR", cite="Dubey (2026)", title="Real-time detection and repair of LLM agent failures", year=2026, status="PP",
    venue="arXiv 2608.02464", doi="10.48550/arxiv.2608.02464", level="A", authors_verified="Yes (1)", theme="Behavioural monitoring",
    problem="Mid-episode failures", threat="Failures, not attacks", arch="Telemetry monitors + deterministic verification", layers="2",
    algo="One-class ESN ensemble with CUSUM alarms; deterministic recomputation", detect_authz="Detection", enforce="Rollback and re-run",
    data="2,823 episodes", results="Monitor 0.71 at 5% FA; deterministic verification 60% (96%) at 0/63 FP",
    limits="Monitors need a per-deployment healthy null", adapt="Deterministic checks beat learned monitors on false positives: parallels Rule P2 vs REM")
