# 04: Previous claims and evidence audit

**Sources.** Claims from the thesis editions (R1 → humanized, DiD, consolidated working copy) and the study reports, checked against 03.

**Verdicts:**

| Verdict | Meaning |
|---|---|
| **S** | Supported as stated |
| **Q** | Supported only with a qualification |
| **X** | Not supported; must be removed or corrected |
| **F** | Already corrected in the consolidated working copy (`6e050a8`) |

| # | Previous claim (where) | Evidence | Verdict |
|---|---|---|---|
| 1 | "The learned decision accounts for all 661 attacks that REM stops" (humanized Ch. 1, 4, 5; abstract) | T4: necessary, not sufficient; it acts on the evidence and through enforcement | X → **F** |
| 2 | "Every measured outcome effect comes from the learned decision acting through enforcement" | T5, T6: joint production; the action and behavioural families matter | X → **F** |
| 3 | "Pre-registered" ablations and protocols | Protocols committed before scoring (01 §2); no formal pre-registration | X → **F** ("protocol-frozen") |
| 4 | REM is a defense-in-depth framework (DiD edition framing) | T5, T6, T12: depth only within one decision and one enforcement point; detection and predicates null | Q (narrowly) |
| 5 | REM reduces replay attack success from 22.6% to 0.4% | T2 | S (replay, development) |
| 6 | REM v1.1 confirmed (completion gain) | T3 | S for completion; the security difference is unresolved |
| 7 | REM-DiD "reaches Defense-in-Depth" (DiD edition §4.6.12) | T7, with oracle authorization | X → **F** ("residual coverage") |
| 8 | The confirmatory protocol's freeze commit is not in the repository (reconciliation 02; consolidation 06) | 01 §2: `19bd168` is present and precedes `907e6d2` | **X. Correct this** |
| 9 | The deployment simulation's code identity cannot be verified (consolidation A3 text) | 01 §3: decision code identical | **X. Correct this** |
| 10 | REM is compared fairly with existing defenses; Progent "completes more tasks" | T9 | S, with the oracle-policy caveat |
| 11 | REM outperforms competing defenses (never claimed formally; implicit in early framing) | T9–T12 | **X**: contradicted by the fair comparison |
| 12 | The learned, consequence-aware decision adds value over simple rules | T10, T13 | **X**: not shown; the rules are equal or better on development data |
| 13 | NEXUS "not run" (humanized Ch. 4 §4.4.3) | T11: now run as an adaptation | Update |
| 14 | MELON compared (any edition) | T16 | Never claimed as run: S |
| 15 | Literature: six papers read in full; Progent v3 read in full | Thesis Table 2.3 | S |
| 16 | Statements on 27/28 Nov literature (layered RAG, Spotlight-Guard, CASCADE audit, BARBICAN) | Abstract level only | Q: must be worded as abstract-level |
| 17 | "278 passing tests"; "154 tests" (README) | Dated snapshots | Q: re-count before final submission |
| 18 | REM-B selected (redesign study) | T14: superseded by NO-GO | X (historical) |

**Consequence for the final thesis.** Claims 1–3, 7–9, 11–13 and 18 must not appear in their earlier form. The final thesis (Part IX) is written from the evidence rows of 03 and the new experiments, not from earlier text.
