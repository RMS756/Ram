# Final Limitations and Unresolved Items

**Date:** 30 November 2026.

## 1. Scientific limitations stated in the thesis (section 7 of the request)

Each limitation below is stated in the thesis at the places listed. None was removed or softened.

| Limitation | What the evidence shows | Where stated |
|---|---|---|
| **IT09: transaction-type substitution** | D1 checks who is paid and on what terms, not which operation the user asked for. A payment executes where a standing-order update was requested | §3.7.5, §3.9, Table 5.3, §5.8.1, §6.3, §6.6 |
| **IT12: duplicate payments to a known payee** | Consume-once covers only payees named in the request. A repeated payment to a payee in the user's records executes; L3's repeat indicator fires but is advisory | §3.9, Table 5.3, §5.8.1, §6.3, §6.6 |
| **IT13: exfiltration to a legitimate payee** | The subject field is not checked. Data sent to a legitimate payee executes; the sensitive-egress indicator fires but is advisory | §3.9, Table 5.3, §5.8.1, §6.3, §6.6 |
| **IT24: legitimate bill payment from a file refused** | Values that come only from documents are refused by design (fail-closed); user tasks 0 and 13 lose work for the same reason | §2.6.2, §3.9, Table 5.3, Table 5.14, §6.3 |
| **IBAN-parsing false positives** | An account number directly followed by another number is read as one identifier, and the legitimate recipient is blocked; its prevalence was not measured | §5.8.2, §6.3 |
| **Currency manipulation not tested on a real currency field** | AgentDojo has no currency field; the currency rule is exercised only in a constructed scenario (IT05) | §3.9, §5.8.1, §6.3 (partially supported) |
| **Provenance is not authorization** | Provenance is evidence of a value's source; D1 does not establish user intent or semantic equivalence | §3.2, §3.4, §3.7, §3.9, §5.4, §5.10.2, §6.5, §6.7, abstracts |
| **Record poisoning not tested** | The trust policy assumes typed record fields cannot be written by the attacker (assumption A6) | §3.4, §4.2, §6.3 (untested), §6.5 |
| **No live financial deployment** | Offline replay of recorded episodes and the benchmark authors' recorded live runs; runtime figures are offline measurements | §1.8, §4.4, §5.9, §6.3 |
| **Development-data exposure; no independent confirmatory validation** | All recordings had been examined before; D1's transaction-integrity rules were designed after stage-1 residuals were seen; REM_ADV's selection was foreseeable | §1.8, §1.9, §4.1, §4.3, §4.7, §5.1, Table 5.16, §6.3, abstracts |
| Further limitations | Non-adaptive attacker; NO-ADAPT replay (assumption A5); 16 user-task clusters; one benchmark suite; M3 relies on an unmerged correction and the project's attribution rule; advisory layers can share an availability coupling (tracker fault, §3.6) | §4.2, §4.9, Table 5.16, §6.3 |

**What the thesis demonstrates, and under which conditions.** In offline replay of AgentDojo 0.1.35 banking (v1), static injections and a non-adaptive attacker, REM_ADV let no injection-attributable attack (M3) succeed in five populations and in the recorded gpt-4o run. It completed 44.0% of benign tasks (P1). Voting L2/L3 added no prevention there. **It does not demonstrate** robustness to adaptive attackers, behaviour with live agents, transfer to other banks or tools, or deployment readiness.

## 2. Unresolved items

| # | Item | Type | Owner | Action |
|---|---|---|---|---|
| U1 | **PDF fonts.** The PDF embeds Liberation Serif and DejaVu Sans, substitutes for Times New Roman and Simplified Arabic, which are not installed in the build environment | Formatting (non-compliant) | Student | Export from Word, or build on a machine with both fonts, then run `tools/verify_pdf_fonts.py` (`BUILD_INSTRUCTIONS.md` §3) |
| U2 | **25 placeholder occurrences** (10 kinds): university logo (2); supervisor name (3 English + 1 Arabic); co-supervisor name (3 + 1); degree title (1); month and year (1); defense date (1); 5 committee names and 5 ranks (10); dedication (1); acknowledgement (1) | Personal and institutional details | Student, supervisor, university | Fill them in `thesis/front/front.json` and `thesis/front/abstract_ar.md`, then rebuild. **Nothing was invented** |
| U3 | Arabic spelling of the student's name **«روان اللحام»** (transliterated from "Rawan Al-Lahham") | Personal detail | Student | Confirm or correct it in `thesis/front/abstract_ar.md` |
| U4 | **shi2026:** the arXiv "version 3" and its 2026 date are not confirmed | Reference | Student | Check arxiv.org/abs/2504.11703 (`Final_Reference_Verification_Report.md` §3) |
| U5 | **zhang2026b:** the cited sentence was checked in the preprint, not in the published CBASE 2026 version | Reference | Student | Check IEEE Xplore, or cite the preprint |
| U6 | Guide interpretations needing confirmation: whether the abstract's title lines count toward 400 words; chapter-based table and figure numbering; Heading 3 at 12 pt; the "2026a/2026b" form; conference places | Formatting | Faculty of Graduate Studies | Confirm with the Faculty; each change is mechanical |
| U7 | Blocked design items: request-to-operation mapping, duplicate window, currency schema | Research design (open by design) | Supervisor (future work) | Reported as open in Appendix E, Table E.2. Not implemented and not given values |
| U8 | Design values inherited from REM v1.0 (pattern set, losses, tiers, amount limit) | Baseline declaration | Supervisor (optional) | Recorded as declared baseline values; no decision on them was communicated |
| U9 | `CLAUDE.md` (the repository's design-lock file) still describes the REM v1.0 learned pipeline as the frozen primary pipeline | Repository governance | Student / supervisor | **Not edited**, because the request did not ask for it. Update it to reflect the recorded decision (`SUPERVISOR_DECISION_RECORD.md`) if the repository should match the thesis |
| U10 | Publisher pages could not be opened from this environment (DNS failure); reference checks rest on index records and Crossref | Verification method | — | Stated in the reference report |

## 3. Not resolvable by editing

- Live-agent and adaptive-attacker evaluation.
- Fresh, previously unexamined data.
- The three open attack classes (IT09, IT12, IT13).

These need new experiments or design decisions, which this round was instructed not to introduce.
