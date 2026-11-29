# 03: Implementation and experiment traceability

**For each major result:**
- the implementation that generated it;
- the data;
- the protocol and configuration;
- its kind (exploratory, confirmatory or reproduction);
- whether its protocol was frozen (protocol commit an ancestor of the results commit);
- whether its data had been inspected before;
- whether it can support a thesis claim.

**Code abbreviations:**
- **v1.0**: `rem/` tree `cd11e32` with `experiments/pilot` `b05d33a` and `configs/exploratory/pilot_e0.yaml` sha256 `8e1aa107…`.
- **AgentDojo**: 0.1.35, banking v1, runs `089ed468`, unless stated.

| # | Result | Implementation | Data | Protocol / config | Kind | Frozen | Data inspected before? | Can support a thesis claim? |
|---|---|---|---|---|---|---|---|---|
| T1 | Held-out-objective ROC-AUC 0.938, ECE 0.044 | v1.0 cross-fitting | P1 steps (6,762) | `48bef90` pilot declaration; `pilot_e0.yaml` | E; reproduced 27 and 28 Nov (R) | Yes | No at the first run; yes since | Yes, as **development** evidence of discrimination on held-out objectives |
| T2 | Replay ASR 22.6% → 0.4%; benign 52% → 31%; under attack 49.2% → 36.4% | v1.0 replay harness | P1 | Pilot; reproduced at `dc8407d`, `93e6630`, `4369f6a` | E + R | Yes | Yes | Yes, as replay **development** evidence |
| T3 | REM v1.1: completion +7.5 pp [1.2, 16.0]; attacks 1 vs 3 | v1.0 code, `no_beh` refit | P3 | `19bd168` | **C** | Yes | **No** (unread before the run) | Yes. The only confirmatory result in the project; the security difference is unresolved |
| T4 | Learned pathway necessary; thresholds 164 vs 11 | v1.0 arms A0–A7 | P1 | `dc8407d` | E | Yes | Yes | Yes (component ablation, development) |
| T5 | Action evidence −9.12 pp [−23.45, −0.74] attack-call withholding (P3); detection and predicates null | v1.0 arms | P1–P3 | `93e6630` | E | Yes | Yes | Yes |
| T6 | Suppression: behavioural 131, action 90, both 669; v1.1 + action suppression 653 | v1.0 with feature suppression | P1 | `2547854` / `e3e7488` | E (post-hoc arm declared) | Yes | Yes | Yes, as an **exploratory, idealized** stress test |
| T7 | REM-DiD 0 attacks; remaining controls stop all attacks when authorization is bypassed | `remdid/` | P1, POP-R, POP-X | `8678add` | E | Yes | Yes | Only as an exploratory result **with oracle authorization**; not deployable |
| T8 | Deployment-simulation parity, 0.19 ms per call | Gateway (`f4ae2f8`; decision code = v1.0) | 3,334 recorded episodes | `adadff4` | Simulation | — | Yes | Yes, for **engineering feasibility** only |
| T9 | Progent's manual policy: 0 attacks, 154/334 benign (P1) | Authors' `secagent` `3e79753` + policy `9befb41` | P1–P3 | `09d49c0`; `4369f6a` | E | Yes | Yes | Yes, with the **oracle allow-list** caveat |
| T10 | Rule P2: 12 attacks, 134/334 benign (P1) | Rule on v1.0 features | P1–P3 | 11 Nov declaration; `4369f6a` | E | Yes | Yes | Yes |
| T11 | NEXUS adapted: 56 attacks (one objective), 129/334 benign | Authors' monitor `36d7e0b` + their R-Judge adapter | P1–P3 | `4369f6a` | E | Yes | Yes | Only as an **adaptation** result |
| T12 | REM benign completions = deny-all's (P1: 105; P3: 18/48) | v1.0; deny-all arm | P1, P3 | `4369f6a` (P1 first seen in the 27 Nov re-analysis) | E | Yes | Yes | Yes |
| T13 | Request-derived permission rule: 0 attacks, 132/334 benign; learned decision behind it adds nothing | `experiments/improve_study`, `competitive_study` | P1, P3 | `9137b03`, `3710267` | E | Yes | Yes | Yes, as exploratory; held-out phrasing **untested** |
| T14 | REM-B variants NO-GO on held-out probes | `architecture_redesign` | Probes v2 | `f74d6e3` | E | Yes | Probes new at the time | Yes, as a **negative** finding |
| T15 | Codex C2 canonical provenance 0/135, 7/15 | Branch `c9851fc` | AgentDojo v1.2.1 Llama cohort | `ab4f865` | E | Yes | Partly | Only as **external corroboration on a different cohort**; not pooled |
| T16 | MELON | — | — | `a1db36a` | N | — | — | **No.** Literature only |

## Claim-to-source traceability

The **claim → code → config → experiment → statistics → literature** matrix for the final thesis is built on these rows. It is in `14_RQ_TO_EXPERIMENT_TRACEABILITY.xlsx` (RQ level) and `23_CITATION_TO_CLAIM_TRACEABILITY.md` (claim and citation level). Results from different versions (v1.0, v1.1, REM-DiD, G-series, codex) are never combined in one table without a version column.
