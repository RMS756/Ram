# 01: Complete project history audit (29 November 2026)

## 0. Scope and what could be reviewed

| Source | Reviewed? | Notes |
|---|---|---|
| Git repository `RMS756/Ram`, working branch `claude/rem-algorithm-implementation-3ktvze` | **Yes, full history.** 154 commits, 19 Sep – 28 Nov 2026. The clone was deepened today; earlier audits saw only a shallow history beginning on 17 Nov | Every commit message read; key commits inspected (§2, §3) |
| Other remote branches (24) | **Yes, by ancestry.** 20 are merged into the working branch. Four are **not merged**: `codex/rem-multiple-candidates-v2`, `codex/rem-authorization-generalization-experiment`, `codex/rem-ollama-pilot` and `claude/rem-offline-validation-melon-prep` | §4 |
| Study directories (36 at the repository root) | Yes, through their READMEs, protocols and results documents. Key numbers were re-checked where later analyses depend on them | `02` lists each |
| Thesis editions | Yes (R2 → humanized, DiD edition, consolidated working copy) | `02` §3 |
| Claude conversation history | **Only this session**, through its continuation summaries. **Earlier sessions' conversations are not accessible** from this environment. They are known only through what they committed | Not claimed as reviewed |
| Codex agent sessions | Not accessible. Known only through the commits on the `codex/` branches | §4 |
| Supervisor communications | None in the repository, except documents written *for* the supervisor (`SUPERVISOR_DECISIONS_REQUIRED.md`, Arabic briefs). **No recorded supervisor decision exists** | `05` |

## 1. Phases of the project

| Phase | Dates | Key commits | What was done | Status today |
|---|---|---|---|---|
| **A. Design lock and specification** | 19–25 Sep | `1c18cdf` (frozen REM implemented under `CLAUDE.md`), `f45ac2e` (Stage 2 algorithm and mathematical decision report), `78cb0e3`, `ffa8efc`, `06ee182` (Chapter 2 as a PRISMA review) | Five-layer REM specified; equations fixed (ridge LR, Platt on the logit, expected-loss verdict); design values left **unresolved** (fail-closed) | Authority documents still in force (`CLAUDE.md`) |
| **B. Exploratory pilot** | 27–28 Oct | `48bef90` (pilot declared **before** any run), `7a707a7`, `aa66f22`, `4281468` (results), `ddcfd15` (equation audit), `b28d498` (first six-chapter thesis) | Declared exploratory values used to run REM on recorded AgentDojo banking traces (replay). First thesis | Basis of every later result |
| **C. Revisions R2–R5** | 28 Oct – 6 Nov | `0f45527`, `6fc0952`, `9fddfa7`, `f9c3a5d` (live harness, not executed), `adadff4` → `baffbed` (deployment simulation), `cfb4f40` | Corrections, a five-chapter thesis, an HTTP gateway, a scripted live harness | REM v1.0 code tree `cd11e32` reached at `cfb4f40` and unchanged since |
| **D. Authorization and improvement track** | 8–17 Nov | `4989306` (authorization audit), `cca4968`→`2c915bf` (authorization-generalization), `19bd168`→`907e6d2` (**confirmatory run** on 2,113 unread recordings), `9137b03`→`afc42b4` (improvement study: request-derived permission rule), `3710267`→`8578de1` (competitive study), `c21e584`→`54532ea` (G3 integration), `f81f6b3`→`c51c5bb` (repair study: amount verifier) | REM v1.1 (behavioural evidence removed) confirmed for utility; a deterministic request-derived permission rule developed and repaired repeatedly; learned components behind it added nothing | Exploratory; none adopted |
| **E. Redesign track** | 17–19 Nov | `bdde9d0`→`e876962` (Progent-competitive C1), `e6a20b3`→`ff2399b` (controlled improvement), `56bf600`→`31c146e` (REM-A/B/C redesign; "REM-B selected"), `8a9e6a2`→`bf36381` (REM-B hardening: **all REM-B variants NO-GO**) | Alternative architectures implemented and rejected on held-out probes | Rejected designs; evidence retained |
| **F. Final-thesis evidence** | 19–22 Nov | `dc8407d`→`1643ce9` (ablation A0–A7, external comparison), `a1db36a`→`780c6f8` (MELON: not executed), `93e6630`→`355355a` (component ablation P1–P3), `09d49c0`→`557af37` (Progent policy replay) | Protocol-frozen ablations; Progent comparison; MELON blocked | Core thesis evidence |
| **G. Thesis editions and audits** | 26–27 Nov | `5f9682e` (defence-ready), `f59ff5c` (humanized), `3749f99` (DiD edition), `ad81484` (independent audit), `5d7828c` (reconciliation), `6c52c90` (layered-framework review) | Editions forked; overclaims found and corrected | Superseded by the consolidation |
| **H. Defense-in-depth track** | 27 Nov | `a3e30c1`→`a6d5675` (DiD-1/2/3, REM-DiD with oracle authorization), `1e7dadb`, `e50fbdd` (REM-X design only) | Removal and suppression compared; REM-DiD evaluated with **oracle** authorization | Exploratory; REM-X has no implementation |
| **I. Consolidation and fair comparison** | 28 Nov | `6e050a8` (consolidated working copy), `4369f6a`→`9e603a6` (fair head-to-head) | REM v1.0 dominated by Progent's manual policy, matched by Rule P2, comparable to adapted NEXUS | Latest evidence |

## 2. Freeze-before-scoring claims: verified from git

The deeper history makes the earlier "cannot be verified" statements of `REM_INDEPENDENT_AUDIT_2026_11_27/01` §3 checkable. For each pair, the protocol commit is an **ancestor** of the results commit and has an earlier timestamp:

| Study | Protocol | Results | Gap |
|---|---|---|---|
| Pilot E0 | `48bef90` 16:40 | `aa66f22` 17:16 / `4281468` 17:28 (27 Oct) | 36–48 min |
| Authorization generalization | `cca4968` 04:51 | `2c915bf` 10:41 (11 Nov) | ~6 h |
| **Confirmatory run (REM v1.1)** | `19bd168` 17:04 | `907e6d2` 17:11 (11 Nov) | 7 min |
| Improvement study | `9137b03` | `2ffdcfb` (13 Nov) | 13 min |
| Competitive study | `3710267` | `11de6a4` (16 Nov) | 1.6 h |
| Repair study | `f81f6b3` | `324d5f3` (17 Nov) | 5 min |
| Controlled improvement | `7f57865` | `ff2399b` (18 Nov) | 13 min |
| Redesign | `6705c07` | `31c146e` (18 Nov) | 28 min |
| REM-B hardening | `f74d6e3` | `bf36381` (19 Nov) | 13 min |
| Final ablation | `dc8407d` | `1643ce9` (19 Nov) | 5 min |
| MELON | `a1db36a` | `780c6f8` (19 Nov) | 5 min |
| Component ablation | `93e6630` | `355355a` (21 Nov) | 15 min |
| Comparative phase | `09d49c0` | `557af37` (22 Nov) | 8 min |
| DiD-3 | `8678add` | `a6d5675` (27 Nov) | 21 min |
| Fair head-to-head | `4369f6a` | `9e603a6` (28 Nov) | 13 min |

**Limit of this evidence.** Commit order shows that the protocol text existed before the results were committed. It cannot show that no outcome was looked at before the protocol was committed. Every study after the pilot reused recordings that earlier studies had analysed (03 §4).

**Correction to earlier documents.** `REM_FINAL_SCIENTIFIC_RECONCILIATION_2026_11_28/02` §5 and `REM_FINAL_THESIS_CONSOLIDATION/06` state that the confirmatory run's freeze commit is "not in this repository's history". **It is:** `19bd168` precedes `907e6d2`.

## 3. Code identity of key results

| Result | Commit | `rem/` tree | Same as REM v1.0 (`cd11e32`)? |
|---|---|---|---|
| Pilot results (thesis R1) | `4281468` | `b6979dc` | **No** (earlier code). The thesis numbers were later reproduced with v1.0 |
| R2 / R4 / five-chapter results | `0f45527`, `6fc0952`, `9fddfa7` | Various | No. Superseded by v1.0 reproductions |
| **Deployment simulation** | `baffbed` | `f4ae2f8` | **Decision code identical.** The only difference from v1.0 is three comment/constant lines in `rem/integration/melon_rem.py` (`git diff c30ad8a cfb4f40 -- rem`). This resolves the caveat left open in `REM_FINAL_THESIS_CONSOLIDATION/02` (A3) |
| Confirmatory run | `907e6d2` | `cd11e32` | Yes |
| Final ablation, component ablation, DiD-3, fair comparison | `dc8407d`, `93e6630`, `8678add`, `4369f6a` | `cd11e32` | Yes |
| Reproductions | 27 Nov audit; 28 Nov fair comparison | `cd11e32` | Yes. P1: 11 / 2,979 attacks; 105 / 334 benign; 1,083 / 2,979 completed under attack; ROC-AUC 0.938 |

## 4. Unmerged work found on other branches

| Branch | Content | Relevance |
|---|---|---|
| `codex/rem-ollama-pilot` (`fca0319`, 3 Nov) | A local Ollama feasibility pilot | Its own report on the descendant branch, `experiments/live/LIVE_EXPERIMENT_RESULTS.md`, says **NOT EXECUTED**: model hosts were refused by the network policy. No live result exists anywhere in the project |
| `codex/rem-authorization-generalization-experiment` (`e8fade5`, 11 Nov) | An authorization candidate | "Negative utility result", per its commit message |
| `codex/rem-multiple-candidates-v2` (`c9851fc`, 11 Nov) | Four candidates: C1 action-only learned REM; C2 canonical provenance rule; C3 target-only; C4 verified refund. Evaluated on a **different cohort**: AgentDojo **v1.2.1**, one Llama-3.3-70B pipeline, 135 attacked + 15 benign, user task 15 excluded | **C2 (canonical provenance rule): 0/135 attacks and 7/15 benign, against REM 5/135 and 6/15.** The authors call it "a promising observed point …, not a demonstrated generalizable improvement". This corroborates the 28 Nov finding that a provenance rule matches or beats REM |
| `claude/rem-offline-validation-melon-prep` (`d8799f9`) | A squash of the MELON extension | Content merged through `claude/melon-rem-extension` |

These branches were **not merged and are not reproduced here**. Their results are cited as recorded by their own documents, on their own cohort, and are never pooled with the P1–P3 results.

## 5. What the history establishes

1. **REM v1.0** has been stable since 6 Nov (`cd11e32`). Every recent result can be attributed to it exactly.
2. **Alternatives already explored, with results:**
   - learned refinements (REM-A, C1);
   - deterministic request-derived authorization (improvement study, G3, REM-B, REM-B3, C2/C4 on the codex branch);
   - oracle-authorized defense in depth (REM-DiD);
   - a design-only architecture (REM-X).

   **Consistent result:**
   - deterministic provenance and authorization rules reach REM's security with more task completion on development data;
   - learned components behind them add nothing measurable;
   - request-derived authorization fails on held-out phrasing (REM-B hardening NO-GO).
3. **The data history is a binding constraint.** Every AgentDojo banking recording in `runs/` at `089ed468` has been analysed by at least one study. No untouched population remains (03 §4).
4. **No live-agent or adaptive-attack result exists**, and no supervisor decision is recorded.
