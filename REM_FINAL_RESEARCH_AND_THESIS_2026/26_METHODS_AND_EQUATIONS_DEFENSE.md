# 26: Methods and equations defense

## 1. Equations

Every equation is listed in thesis Appendix A (Table A.1) and in 17 §9, with:
- its source;
- its location;
- its variables;
- its assumptions;
- its adaptation;
- its implementation;
- its verification status.

**No candidate introduces an equation.**

## 2. Points a committee may probe

| Point | Answer |
|---|---|
| Ridge scale (λ versus λ/2) | Documented in REM v1.0's Chapter 3 and the earlier mathematical audit. The grid is converted, and both scales are reported |
| Platt calibration "on the logit" | p = σ(γ₁s + γ₀) with γ₁ > 0, fitted by negative log-likelihood on out-of-fold labels. Platt's smoothed targets were a sensitivity analysis in REM's own evaluation |
| Expected-loss verdict | Elkan's (2001) expected-cost principle, adapted to four actions. Chow (1970) supports the reject option conceptually only. Neither source is presented as having designed REM's four actions |
| Tie rule | No tie occurred in any run that counted ties. The frozen core module raises an error on ties; the evaluated policy applies the declared order (supervisor decision) |
| Why no new risk score in the candidates | The instruction of 27 Nov 2026 and the CLAUDE.md design lock forbid invented scores. Decision tables are transparent and testable |
| Cluster bootstrap | Field and Welsh (2007): whole user tasks are resampled; 2,000 resamples; fixed seed |
| Sign-flip test | Exact randomization over the signs of cluster totals (Good, 2005); with 8 clusters, the minimum p is 0.0078 |
| Holm | Step-down adjustment within declared families. The citation record is unverified in Crossref (22) |
| McNemar | Descriptive only, because it ignores clustering |
| ROC-AUC and ECE | Rank-sum AUC (Fawcett, 2006); ECE with 10 declared equal-width bins (Naeini et al., 2015). Reported only for REM's probability |

## 3. Removal versus suppression

| Operation | Definition |
|---|---|
| **Removal** | Refit REM's estimator without an evidence group, using the frozen nested cross-fitting procedure (existing pilot fits `no_ctx`, `no_beh`, `no_act`) |
| **Suppression** | Keep the fitted estimator and set the group's features to their non-evidence values at decision time (`candidates/suppress.py`) |

The two operations answer different questions. Removal asks what a model would learn without the evidence. Suppression asks how much the trained model relies on that evidence. They are never pooled.
