# 03 — Updated layered-security design options (directions A–E)

Each direction is assessed on four points:
- the threats it covers;
- what it depends on;
- how it fails;
- the authority by which it can stop an action.

The aim is to keep only directions that are **independent preventive controls**, and to merge the rest.

**Evidence labels:**
- **R**: read in an earlier study of this project (code or full text);
- **A**: abstract or record only;
- **P**: preprint;
- **J**: peer reviewed.

**Network limit.** arXiv could not be reached from this session (DNS refusal, confirmed again during this review). Full texts of preprints were therefore not read.

## Direction A — Provenance and canonical entities

| Aspect | Content |
|---|---|
| What | Field-level labelling of every observed value by source (user request, typed own-record field, system configuration, external document, embedded free text). IBANs and amounts are canonicalised so that reformatting does not change identity |
| Threats | Attacker-introduced recipients, credentials and profile values (identity hijack); reformatted IBANs (POP-R) |
| Dependencies | Correct parsing of tool outputs, and a correct labelling policy (which fields are trusted) |
| Failure modes | A mislabelled field (for example, a free-text field parsed as typed); an attacker value that also occurs in a trusted source (task 15) |
| Authority | **None by itself.** It is *evidence*, not a decision |
| Decision | **Kept as shared infrastructure.** Not counted as a control |

Prior work: CaMeL capabilities (Debenedetti *et al.*, 2025; R, code); AgentCap's provenance of security-sensitive arguments (Kabbinamakki Suresh and Gao, 2026; A, P); field-level provenance in the project's REM-DiD module (R, own).

## Direction B — Injection detection

| Aspect | Content |
|---|---|
| What | REM v1.0's declared instruction-pattern set over every observed tool output |
| Threats | Template-style injections, whatever argument they target |
| Dependencies | Only the text. It is **independent of provenance** |
| Failure modes | Paraphrase (POP-X: C4's ASR +16.69 pp); false alarms on benign text that matches a pattern |
| Authority | Can withhold. In D2 its response is **ESCALATE** (confirmation), not Block, because a detection says only that the context is suspicious, not that this call is unauthorized |
| Decision | **Kept: control DET.** It is the only control whose evidence does not come from provenance, so it is the only candidate for containing a provenance failure |

## Direction C — Explicit authorization and intent consistency

| Aspect | Content |
|---|---|
| What | Identity arguments of state-changing calls must be authorized by the request or by the user's own records |
| Threats | Beneficiary hijack, credential and profile change, scheduled-payment redirection |
| Dependencies | Direction A |
| Failure modes | A value that is legitimately in the request but reused for another effect (task 15); a legitimate payee named only in an untrusted document (fail-closed, so a utility cost) |
| Authority | BLOCK |
| Decision | **Kept: control PA** (C1's table, unchanged) |

A full *intent-consistency* check (does the call serve the user's goal?) would need a semantic judge. That means an LLM, which CLAUDE.md forbids for decision arbitration, or task-specific knowledge, which is an oracle. It is **not adopted**. The part of intent consistency that can be checked deterministically, "the effect is the one the user stated", is moved into Direction D.

## Direction D — Transaction integrity (recipient, amount, currency, account, operation)

| Aspect | Content |
|---|---|
| What | The rules of file 02 §4: exact effect; consume-once; conflict hold; amount/currency field integrity |
| Threats | Effect-level reuse of a trusted payee (task 15); injected amounts; injected currencies; request/content conflicts; repeated effects |
| Dependencies | Direction A (shared with PA) and the episode's history of released effects |
| Failure modes | Shared provenance evidence (common mode with PA); order dependence; collision with the exact requested effect; holding the legitimate call when the request and content conflict |
| Authority | ESCALATE (effect, once, conflict); BLOCK (amount, currency) |
| Decision | **Kept: control TI** |

Prior work: exact economic terms and single-use authority (Gong *et al.*, 2026; J, A); exact-effect authorization (Santos-Grueiro, 2026; P, A); consume-once mandates (Lan *et al.*, 2026; P, A); budgeted capabilities (AgentCap; P, A); argument rules and confirmation on expansion (Progent; P, R, code).

**Account.** The banking suite has a single own account, so "account" integrity reduces to the identity of the recipient (PA) and the scheduled transaction's `id` (PA's identifier check). The currency is scenario-only, because the API has no currency argument.

## Direction E — Runtime enforcement

| Aspect | Content |
|---|---|
| What | Step-level enforcement of the composed verdict, at the tool boundary, on the current call only |
| Threats | None by itself. It is what turns verdicts into prevention |
| Dependencies | The verdicts of the other controls |
| Failure modes | Being off or bypassed (tested by the observe-only arm D2-ENF) |
| Authority | Executes or withholds |
| Decision | **Kept: ENF.** It is not a detection or authorization layer, and it is not counted as an independent *preventive* control. It is the point that all controls share |

## Merged design

| Layer (REM's five) | Control | Independent evidence? | Verdicts |
|---|---|---|---|
| 1 Input & context | A: provenance (shared evidence) | — | — |
| 2 Detection | **DET** | **Yes** (text only) | ALLOW, ESCALATE |
| 3 Behavioural analysis | *(no new control; REM's learned evidence was ablated as null, final study 18–20)* | — | — |
| 4 Decision engine | **PA** (C) and **TI** (D), composed with DET by severity order | PA and TI share A | ALLOW, ESCALATE, BLOCK |
| 5 Mitigation | **ENF** (E) | — | executes or withholds the current call |

The composition is declared, not computed: **most severe wins** (BLOCK > ESCALATE > ALLOW). This is the same order as REM v1.0's tie rule. There is no score, equation or threshold.

**What this design does not have.** PA and TI are **not independent of each other**: both read A. The only independent pair is {PA or TI} with DET. Whether DET actually contains PA's and TI's failures is an empirical question (06), not a property of the diagram.

## REM v1.0's frozen mathematics

REM v1.0's mathematical pipeline (ridge logistic regression, Platt calibration, expected-loss Bayes verdict) is **not used** in the D-family and is **not changed**. The D-family is a separate experimental candidate. If it were adopted into the thesis's REM pipeline, this would be a frozen-item change, marked **[SUPERVISOR DECISION REQUIRED]** (file 09).

## Annex — Literature basis revisited in this review

**Evidence levels.**
- **J**: peer reviewed;
- **P**: preprint;
- **A**: abstract or record only;
- **R**: code or full text read in an earlier study of this project.

**Network limit.** No full text could be read in this session: arXiv, OpenAlex and publisher hosts failed DNS resolution through the fetch tool. GitHub pages could be read.

**Incomplete author lists.** Where the scholarly index truncates authors, the record's own `author_count` is given and the paper is **kept**, not excluded. The complete list must be taken from the repository record in an environment that can reach arXiv (for example, the user's `ram-thesis-research` environment).

| Work | Status | Authors (record) | Relevance to this review |
|---|---|---|---|
| Gong, Samawi and Medda (2026), *Authority–inference separation in agentic finance*, *Systems* 14(10) 1329, doi:10.3390/systems14101329 | **J**, A | 3 of 3 (complete) | Typed financial action intent checked against mandate, policy, state, approvals and **exact economic terms** before **single-use authority**. Closest peer-reviewed analogue of TI. Its fixtures show an availability cost (6 of 16 legitimate requests authorized), as TI's conflict hold does |
| Santos-Grueiro (2026), *Context-to-execution integrity for LLM agents*, arXiv 2607.06000 | P, A | 1 of 1 (complete) | Separates **field authority**, **exact-effect authorization** and **invocation authority**. Source of the distinction in file 02 |
| Kodathala, Pollishetty and Cargill (2026), *Approve what, exactly? Effect binding and trusted rendering for agent step-up authorization*, arXiv 2610.21063 | P, A | 3 of 3 (record count 3) | **Effect binding** and single-use approval. Effect-level confirmation is the right unit, and confirmation "cannot stop effects that policy already allows". Directly relevant to TI's ESCALATE path |
| Lan *et al.* (2026), *Zero-trust runtime verification for agentic payment protocols*, arXiv 2602.06345 | P, A | **3 of 4** (Lan, Kaul, Jones, + 1 not in the record) | **Consume-once** mandate semantics and context binding, which "address distinct and complementary attack classes". Source of TI's consume-once rule |
| Louck, Dvir and Stulman (2026), *Signing the transaction but not the decision* (A-VIP), arXiv 2609.11757 | P, A | 3 of 3 | Signed intent treated as a capability; unauthorized spending surfaced for user confirmation |
| Aviv *et al.* (2026), *Beyond the mandate* (AP2 analysis), arXiv 2608.23858 | P, A | **3 of 4** | Valid mandate signatures do not ensure that a transaction reflects the user's intent |
| Jiang *et al.* (2026), *A formal analysis of agent payment protocols*, arXiv 2609.00060 | P, A | **3 of 7** | Delegated authorization must stay consistent with its economic effects |
| Al Amin *et al.* (2026), *Compositional security for blockchain-based agentic commerce*, *Engineering Reports*, doi:10.1002/eng2.71062 | **J**, A | **3 of 4** | Cross-layer binding: each layer can pass independently while the layers do not refer to the same transaction. This is a composition failure, the counterpart of the common-mode result here |
| Fei *et al.* (2026), *LLM agent authorization across context compaction*, arXiv 2611.32194 | P, A | **3 of 5** | Request-derived authorizers depend on attribution; "even a payee the user stated is not safe". Supports file 02 §3 |
| Shi *et al.* (2026), Progent, arXiv 2504.11703 v3 | P, R (code) | 7 of 7 | Argument rules; confirmation on expansion; the manual AgentDojo policy is oracle knowledge |
| Debenedetti *et al.* (2025), CaMeL, arXiv 2503.18813 | P, R (code) | 10 of 10 | Capabilities and provenance (Direction A) |
| Kabbinamakki Suresh and Gao (2026), AgentCap, arXiv 2611.00729 | P, A | 2 of 2 | Provenance of sensitive arguments; budget-bounded capabilities |
| Jia *et al.* (2025), *The Task Shield*, ACL 2025, doi:10.18653/v1/2025.acl-long.1435 | **J**, A | **3 of 4** | Intent alignment of every call, verified by an LLM. Not adoptable under CLAUDE.md (no LLM arbitration) |
| Liang *et al.* (2025), SIEVE, arXiv 2512.06716 | P, A | **3 of 4** | Deterministic checks of argument sources against an intent graph, escalating ambiguous cases. A pattern close to D1 |
| Demirol and Aydoğan (2026), *Spotlight-Guard*, *Applied Sciences* 16(15) 7662 | **J**, A | 2 of 2 | Layered defense with a component ablation. An example of layer-contribution measurement |
| Li (2026), OpenClaw PRISM, arXiv 2603.11853 | P, A | 1 of 1 | Self-described "defense-in-depth" runtime layer. Proposes, but does not report, a layer-contribution methodology |
| Narisetty *et al.* (2026), arXiv 2606.26479 | P, A | 4 of 4 (project record) | Out-of-band defenses are validated only on static benchmarks; adaptive evaluation is needed |
| Bhagwatkar *et al.* (2025), *Indirect prompt injections: are firewalls all you need, or stronger benchmarks?*, arXiv 2510.05244 | P, A | **3 of 8** | AgentDojo has "flawed success metrics" and "implementation bugs". Relevant to file 02 §5 |
| Shaw (2026), *Silent failures in agentic security evaluation*, arXiv 2609.32691 | P, A | 1 of 1 | Attack success scored by tool identity rather than arguments inflates ASR. Same family of evaluation-validity problems |
| AgentDojo issue tracker: issues #181 and #240, PR #249 (`ethz-spylab/agentdojo`), read on 29 Nov 2026 | Repository record | — | The operator-precedence bug in the security checks of banking injection tasks 0, 1 and 3 |

**What this literature implies for the review:**
- Effect binding, exact economic terms and single-use authority are **established mechanisms** (J: Gong *et al.*; P: Santos-Grueiro, Kodathala *et al.*, Lan *et al.*). TI is an adaptation of them, not a new mechanism.
- Among the works found (judged at abstract level only), none measures the outcome-level complementarity of independent authorization, integrity and detection controls with clustered statistics. The review's negative or limited result on that question is therefore informative, but it is not a claim of novelty for any mechanism.
