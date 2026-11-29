# 25: Research contributions and novelty defense

| Contribution | Type | Evidence | What is NOT claimed |
|---|---|---|---|
| C-1 Controlled comparison of four layered architectures with REM v1.0, deny-all, three rules, Progent's oracle policy and adapted NEXUS on the same recorded banking episodes, under a protocol frozen before scoring | Evidence | 18; thesis §5.2–5.4 | That any architecture is best in general; superiority over published systems under their own conditions |
| C-2 Outcome-based ablation separating removal, test-time suppression and simpler replacement; the learned decision behind deterministic authorization adds nothing measurable | Evidence | 18 §9–10; thesis §5.6 | That learned risk estimation is useless in general |
| C-3 Diagnosis: all residual attacks of request-derived authorization in this benchmark come from one task (user task 15) | Descriptive (post hoc) | 18 §2.4; thesis §5.3.4 | That it was a tested hypothesis |
| C-4 Reproducible package: decision tables, code, tests, frozen protocol, analysis; no new equation | Engineering / reproducibility | 15–17, 15a | New mathematics |

## Novelty boundaries (from the literature review, 06 and 09)

The following are **published** and are not claimed:
- argument-level authorization (ToolFence; CaMeL; ROPE; AuthGraph; AgentCap);
- deterministic enforcement at the tool boundary (Progent; CapLite);
- learned graduated decisions (NEXUS; CASEL; PROVISO);
- layered defenses with ablation (Spotlight-Guard; BARBICAN);
- financial authorization designs (AIS; aiAuthZ).

**Defensible statement:** "Within one financial-agent benchmark, under a frozen protocol, this thesis provides controlled evidence on which runtime layer carries protection and what it costs in completed tasks, including negative findings for the author's own learned framework."
