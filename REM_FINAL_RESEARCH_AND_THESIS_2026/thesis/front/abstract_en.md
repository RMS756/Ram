Large language model agents can now carry out banking operations, such as payments, standing orders, password changes and profile updates, by calling tools on a customer's behalf. Indirect prompt injection lets an attacker place instructions in content the agent reads, such as a transaction subject or a document, and so steer those calls. This thesis asks which layered runtime architecture gives defensible protection to such an agent at the tool-call boundary, and what each of its layers contributes.

The study began from REM v1.0, a frozen five-layer framework whose decision engine combines a calibrated logistic-regression risk estimate with an expected-loss rule. A fair replay comparison showed that REM v1.0 completed no more benign tasks than a defense that withholds every state-changing call, and that a transparent rule on its own evidence matched its security. Four alternative architectures were therefore designed without any new equation:

- deterministic authorization of authority-bearing arguments by their provenance;
- the same authorization with REM v1.0's learned decision deciding only the remaining cases;
- a consequence-tier decision table;
- a detection-centric contrast.

They were compared with REM v1.0, deny-all, three transparent rules, the manual policy of Progent and an adaptation of NEXUS. The comparison used recorded AgentDojo banking episodes under a protocol committed before scoring. Selection used development user tasks, and hypotheses were tested on separate evaluation tasks with clustered bootstrap intervals.

The provenance-authorization design was selected. On evaluation data its security was comparable to REM v1.0 and to the transparent rule: 13, 11 and 12 successful attacks in 1,468 attacked episodes. It completed more tasks in its point estimates, but not by a supported margin. A manual allow-list that encodes knowledge of the benchmark tasks did better. Every residual attack of the request-derived defenses occurred in one task in which the user names the attacker's account as a payee.

Ablation showed that the deterministic check of recipients, passwords and profile fields carries the protection. REM v1.0's learned decision placed behind it changed one attack, whether its evidence was removed or suppressed. Provenance authorization kept its security when the attacker's account was reformatted and when the injection was paraphrased; pattern-based detection did not.

The findings are development-data evidence from static replay. They do not establish robustness to adaptive attackers or to live agents.
