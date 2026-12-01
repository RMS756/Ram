# Final Defensibility Matrix

**Edition:** `thesis/REM_Thesis_Submission_2026_HUMANIZED.docx`: 140 pages in total, 123 excluding appendices. Page numbers are the printed labels in its preview PDF.

**Readiness scale:**
- **Strong:** the evidence directly supports the claim.
- **Defensible with disclosure:** the claim holds within a stated limit that the committee will probe.
- **Weak:** the claim must be stated as a limitation.

---

## 1. Chain from problem to conclusion

| Element | Content (thesis wording) | Thesis location | Evidence | Defense readiness |
|---|---|---|---|---|
| Problem | A financial agent must not execute a state-changing call whose authority-bearing arguments came from an attacker, and it must still complete legitimate tasks | §1.3 (p. 4) | Literature, Ch. 2 | Strong |
| Research gap | An *evidence* gap, not a mechanism gap, in three parts: G1 comparative evidence under one corrected success definition; G2 contribution and role of each layer; G3 stability and residual risk | §1.4 (p. 5); §2.12; Table 2.3 (p. 31) | 33 studies at stated evidence levels; every mechanism acknowledged as published | Strong: no novelty-of-mechanism claim to defend |
| Aim and objectives | Design, implement and evaluate a five-layer runtime framework; seven objectives | §1.5 (p. 6) | Each objective maps to a chapter | Strong |
| RQ1 | Comparison with published defenses and transparent baselines | §1.6 (p. 7) | Tables 5.7 (p. 71), 5.8 (p. 72), 5.9 (p. 74), C.3 (p. 117) | Defensible with disclosure: REM_ADV's significant differences are **post hoc**; the pre-specified family tested Full REM |
| RQ2 | Contribution of each layer; the operational configuration | §1.6 | Tables 5.10 (p. 77), 5.11 (p. 79), 5.12 (p. 80); Figure 5.2 (p. 78); Table C.1 | Strong for "L2/L3 add no prevention as voters"; completion differences are numerical only |
| RQ3 | Stability across templates, backbones and transformations; open attack classes | §1.6 | Table 5.13 (p. 82); Tables C.7–C.9 (pp. 122–124); Table 5.3 (p. 67); §5.8 | Strong for the security result in the evaluated scope; utility per backbone is descriptive |
| Methodology | Design science; four stages, each with a committed protocol; NO-ADAPT replay; M3 corrected measure; clustered paired inference; Holm families | Ch. 4 (pp. 48–63) | Frozen protocols and manifests; `corrected_metric.py`; `analyse_final.ci` | Defensible with disclosure: development data, with no held-out population (§4.1, §4.3) |
| Framework (REM_ADV, D1) | L1 evidence; L4 D1 (PA + five TI rules; BLOCK > ESCALATE > ALLOW); L5 enforcement before execution; L2/L3 advisory | Ch. 3; Tables 3.1 (p. 37), 3.3, 3.4 (p. 42); §3.7.4 pseudocode | `did/controls.py` checked against Tables 3.3/3.4 (audit F); 886 tests; 23/27 integration requirements | Strong |
| Main results | Zero M3 attack success for REM_ADV in all five populations and Track B; 147/334 benign completion (44.0%) against 105 (deny-all) and 104 (Full REM); one ambiguous M1/M2 episode | §5.5.1 (p. 71); §5.7; Table 5.7 | `episodes.jsonl.gz`; `verify_audit_claims` 14/14 | Defensible with disclosure: an observed zero, not a guarantee; the ambiguous episode is disclosed |
| Contributions | (1) An integrated five-layer framework; (2) a corrected, attribution-aware evaluation; (3) a controlled comparison; (4) evidence on layers, including negative findings | §1.7; §6.4 (p. 97) | Each tied to a table | Strong: stated as contributions of *evidence* |
| Limitations | Replay; development data; few clusters; one suite; M3 is this project's construction; non-adaptive attacker; post-refusal behaviour unobserved | §6.3 (p. 95); Table 5.16 (p. 90) | — | Fully disclosed |
| Conclusions | Deterministic checks enforced outside the model carried the protection; detection and behavioural analysis should observe | §6.7 (p. 100) | Follows from RQ1/RQ2 | Strong: no new finding |

---

## 2. Claim-level defensibility

| Claim | Evidence strength | Main threat | Prepared answer |
|---|---|---|---|
| REM_ADV let no attributable attack through | Strong in scope: 0 of 2,979 (P1), 681, 2,065, 2,645, 2,979 and 134 attacked episodes | In-sample: the same recordings shaped D1; the attribution rule decides one ambiguous episode | `17_…` R1, R2 |
| REM_ADV completes more benign tasks than deny-all and Full REM | Point estimates. All 16 tasks: +12.87 [+0.30, +26.65] against Full REM, Holm p = 1.0; EVAL tasks: 3.01 [−10.12, +16.67] | Not significant; concentrated in DEV tasks; 2 backbones lower | `17_…` R5 |
| Significantly lower ASR than NEXUS, spotlighting and repeat prompt | Post-hoc family (Holm over 16 tests) | Post hoc | `17_…` R3 |
| No significant difference from CaMeL's policy layer, the PI detector and the tool filter | Post-hoc family | "Not significant" is not equivalence | `17_…` R3 |
| L2/L3 add no prevention as voters | Strong: zero difference in ASR, while L3 alone lets 31 through | Benchmark lacks attacks that only L2/L3 catch (IT12, IT13 are scenarios) | `17_…` R6 |
| Removing L5 raises ASR by 19.27 points | Significant in the pre-specified ablation family | — | Table 5.10 |
| D1 is deterministic and needs no model | Strong (code) | Common-mode dependence on Layer 1's provenance | §5.10.3 |

---

## 3. Overall

**Academic and defense readiness: READY WITH DISCLOSED LIMITATIONS.** Every RQ is answered with traceable evidence, and every limitation that weakens a claim is stated in the thesis where the claim is made. The weakest point is the absence of an independent evaluation population; the thesis now states it in five places (§1.8, §4.1, §4.3, Table 5.16, §6.3).
