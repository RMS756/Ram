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
