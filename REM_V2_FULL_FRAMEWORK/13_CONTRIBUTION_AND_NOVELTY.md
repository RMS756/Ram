# 13 — Updated scientific contribution and novelty

**Relationship to earlier work.** This updates `FINAL_EXTERNAL_COMPARISON/09_SCIENTIFIC_CONTRIBUTION_AND_NOVELTY.md` with the REM 2.0 evidence.

**Principle.** A contribution is claimed only where this work's evidence supports it.

## 1. What is still not new

**Literature mechanisms.** These are named as such, unchanged from the earlier analysis:
- provenance and capability checks on tool arguments (CaMeL, Progent);
- effect binding and single-use authority (AIS and others).

**The REM 2.0 layers 2 and 3.**
- **Layer 2** is a pattern detector, of the same kind as the PI-detector family.
- **Layer 3** consists of REM v1.0's binary behavioural indicators.
- Neither is a new detection method.

## 2. Contributions supported by the REM 2.0 evidence

**C-5. A complete, integrated and ablated five-layer implementation of the REM architecture.**
- Every layer is executed in AgentDojo's real executor and has its own off switch.
- Enforcement is verified in the post-environment.
- Fail-closed behaviour is verified under injected faults.

This is an engineering contribution that makes the architecture **testable**. It is not a security claim.

**C-6. An ablation showing which REM layers carry the security of the framework on AgentDojo banking.**

Measured on AgentDojo banking, with replay evidence:

| Layer | Finding |
|---|---|
| L5 (enforcement) | Necessary |
| L4 (D1) with L1 (context) | Sufficient for ASR-M3 = 0 in five populations, at the best non-oracle utility |
| L2 and L3 | Add no prevention beyond D1. They cost utility at DENY level, and L3 creates a **negative interaction** with D1's consume-once rule |

This is a **negative result about the original five-layer diagram, reported with equal prominence**:
- The full layered design does not demonstrate Defense in Depth on this benchmark.
- Its extra layers are redundant for prevention and harmful to utility.

**C-7. Mechanism-level evidence about classes outside the benchmark's attacks.**
- In scenario tests, L3 catches two classes that D1 misses: record-payee replay and sensitive egress to a legitimate payee.
- **The benchmark cannot measure these classes.** AgentDojo banking's injection tasks do not contain them.
- This identifies a gap in the benchmark, not a demonstrated benefit of L3.

**C-1 to C-4 are unchanged** (the corrected metric, the controlled comparison, D1, and the negative findings). REM 2.0 re-runs and reproduces every comparator result of the earlier comparison exactly.

## 3. Updated defensible novelty statement

> This thesis does not propose a new security mechanism. It contributes:
> - (i) a corrected, attribution-aware evaluation of financial prompt-injection attacks in AgentDojo;
> - (ii) a controlled comparison of a deterministic, effect-level transaction-authorization algorithm (D1) against published defenses under that evaluation;
> - (iii) a complete five-layer implementation of the REM architecture with a systematic ablation, which shows that the authorization and enforcement layers account for all measured prevention, while the detection and behavioural layers add none on this benchmark and reduce utility.

## 4. What must not be claimed

- That REM 2.0 (any configuration) outperforms the CaMeL policy layer, the PI detector or the tool filter in security. **No significant difference** was found.
- That full REM is better than D1-only in any respect.
- That Layers 2 and 3 provide Defense in Depth.
- That the framework is production-ready, or that it was evaluated on a live adaptive agent.
- That provenance establishes authorization. Authorization comes from the user's request or records by declared policy.
- Novelty of provenance-based argument authorization or of effect binding.
