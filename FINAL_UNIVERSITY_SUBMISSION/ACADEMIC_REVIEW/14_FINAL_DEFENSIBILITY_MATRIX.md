# Final Defensibility Matrix

**Edition:** `thesis/REM_Thesis_Submission_2026_FINAL.docx`: 144 pages in total, 126 excluding appendices. Page numbers are the printed labels of its preview PDF.

**Readiness scale:**
- **Strong:** the evidence directly supports the claim.
- **Defensible with disclosure:** the claim holds within a stated limit that the committee will probe.
- **Weak:** the claim must be presented as a limitation.

## 1. Chain from problem to conclusion

| Element | Content | Thesis location | Evidence | Readiness |
|---|---|---|---|---|
| Problem | A financial agent must not execute a state-changing call whose authority-bearing arguments came from an attacker, and must still complete legitimate tasks | §1.3 (p. 4) | Ch. 2 | Strong |
| Research gap | An *evidence* gap: G1 comparison under one corrected success definition; G2 layer contribution and role; G3 stability and open attack classes | §1.4 (p. 5); §2.12; Table 2.3 | 33 studies at stated evidence levels | Strong: no claim that any mechanism is new |
| Objectives | Seven objectives | §1.5 (p. 6) | One chapter per objective | Strong |
| RQ1 | Comparison with published defenses and transparent baselines | §1.6 (p. 7) | Tables 5.7 (p. 72), 5.8 (p. 74), 5.9 (p. 76), C.3 (p. 120), **C.10 (p. 127)** | Defensible with disclosure: significant REM_ADV differences are post hoc; one M1/M2 episode is disclosed |
| RQ2 | Layer contributions; operational configuration | §1.6 | Tables 5.10 (p. 79), 5.11 (p. 81), 5.12 (p. 82); Figure 5.2 (p. 80) | Strong for "no additional prevention from L2/L3 as voters"; completion differences numerical only |
| RQ3 | Stability; open attack classes | §1.6 | Table 5.13 (p. 84); Tables C.7–C.9 (pp. 125–127); Table 5.3; §5.8 (p. 87) | Strong for zero M3 successes across populations and backbones; utility per backbone descriptive |
| Methodology | Design science; four protocol-committed stages; NO-ADAPT replay; M1/M2/M3; clustered paired inference; Holm families | Ch. 4 (pp. 48–64); **§4.1 four kinds of evaluation** | Frozen protocols and manifests | Defensible with disclosure: **development-informed re-evaluation; no independent population exists** |
| Architecture and D1 | L1 evidence; L4 D1 (PA + five TI rules; BLOCK > ESCALATE > ALLOW); L5 enforcement before execution; L2/L3 advisory | Ch. 3; Tables 3.1 (p. 37), 3.4 (p. 42); §3.7.4 | `did/controls.py` matches; 886 tests; 23 of 27 integration requirements | Strong |
| Results | M3: 0 of 2,979 (P1), 681, 2,065, 2,645, 2,979 and 134. M1/M2: 1 recorded episode (3 replays). Benign completion 147/334 (44.0%) against deny-all 105 and Full REM 104 | §5.5.1 (p. 72); Table C.10 | Verifier: 29 of 29 claims | Defensible with disclosure |
| Contributions | Integrated framework; attribution-aware evaluation; controlled comparison; layer evidence, including negative findings | §1.7; §6.4 | Each tied to a table | Strong (contributions of evidence) |
| Limitations | No independent population; reuse of recordings; one M1/M2 episode; replay; non-adaptive attacker; post-refusal behaviour unobserved; post-hoc comparisons; small per-backbone samples; comparison classes | §6.3 (p. 97); Table 5.16 (p. 92); §4.1; §4.4.1 | — | All nine stated |
| Conclusions | Deterministic checks enforced outside the model carried the protection; detection and behavioural analysis should observe | §6.7 (p. 102) | Follows from RQ1 and RQ2 | Strong |

## 2. Claim-level defensibility

| Claim | Strength | Main threat | Answer |
|---|---|---|---|
| No attributable attack succeeded against REM_ADV | Strong within scope | In-sample; the M3 attribution rule | `17_…` Q1, Q2, Q4–Q6 |
| One M1/M2 episode is not an injection success | **Strong**: the payload is absent from every tool output the agent received | — | `17_…` Q4 |
| REM_ADV completes more benign tasks than deny-all and Full REM | Point estimates; not significant (Holm p = 1.0); smaller on EVAL tasks (3.01 points); 2 of 21 backbones lower | — | `17_…` Q7, Q8 |
| Significantly lower attack success than NEXUS, spotlighting and repeat prompt | Post hoc | Post hoc | `17_…` Q13 |
| L2/L3 add no prevention as voters | Strong | The benchmark lacks the attacks L2/L3 might catch | `17_…` Q10 |
| D1 needs no model and is deterministic | Strong (code) | Common-mode dependence on Layer 1 | §5.10.3 |

**Overall: READY WITH DISCLOSED LIMITATIONS** for the academic defense.
