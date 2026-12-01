# Final Reference Verification Report

**Date:** 30 November 2026.

**Scope:** the 52 entries of `thesis/tools/references.py`, rendered in `thesis/src/references.md`.

**Base audit:** `FINAL_SCIENTIFIC_CORRECTION_AUDIT/Reference_Verification_Report.md`. That audit verified 40 entries, corrected or updated 3, and left 10 items for manual verification. This report closes or explicitly flags those 10.

## 1. How the ten items were checked, and the limits of the check

| Route | Result |
|---|---|
| Publisher pages (usenix.org, proceedings.mlr.press, jstor.org, eur-lex.europa.eu, genai.owasp.org, arxiv.org, link.springer.com, ijcai.org) | **Not reachable.** Every host failed DNS resolution from this environment, so no primary page was read directly |
| Crossref, through the literature service's `verify_reference` | Used for DOI registration and book metadata |
| Web search (index records and snippets of the publisher pages, library catalogues, bibliographic databases) | Used for authors, pages, venues and versions |

**Consequence.** "Verified" below means that independent records agree, including the publisher's own index record where the search returned it. It does **not** mean that the full text of each source was re-read in this round. Claim support rests on the earlier abstract or full-text reading recorded in the base audit.

## 2. The ten items

| # | Entry | Previous status | Evidence found | Result | Change to the entry |
|---|---|---|---|---|---|
| 1 | **chen2025** StruQ | Manual (no DOI) | USENIX BibTeX record: Sizhe Chen, Julien Piet, Chawin Sitawarin, David Wagner; 34th USENIX Security Symposium (Seattle, WA, August 2025); pp. 2383–2400; USENIX Association | **Verified** | Pages **2383–2400** added |
| 2 | **elkan2001** | Manual (no DOI) | IJCAI proceedings index and BibTeX (ijcai.org/proceedings/2001/133): pages **973–977**. "973–978" occurs only in secondary citations | **Verified; corrected** | Pages 973–978 → **973–977** |
| 3 | **guo2017** | Manual (no DOI) | PMLR record: Guo, Pleiss, Sun, Weinberger; ICML 2017; PMLR 70:1321–1330 | **Verified** | None |
| 4 | **holm1979** | Manual (marked B-unverified) | Independent bibliographic records agree: Holm, S. (1979), *Scandinavian Journal of Statistics*, 6(2), 65–70 (JSTOR stable 4615733). Crossref does **not** register DOI 10.2307/4615733 | **Verified** (bibliographic records) | Status updated; **no DOI added**, because Crossref does not register it |
| 5 | **good2005** | Manual (author) | Crossref book record 10.1007/b138696 (title, Springer Series in Statistics, 2005); library catalogues: author Good, 3rd edition, Springer, New York, ISBN 038720279X | **Verified** | None |
| 6 | **eu2024** | Manual (site blocked) | EUR-Lex record: Regulation (EU) 2024/1689 of 13 June 2024 laying down harmonised rules on artificial intelligence (Artificial Intelligence Act); OJ L, 2024/1689, 12 July 2024 | **Verified** | Publication details **"OJ L, 2024/1689, 12 July 2024"** added |
| 7 | **owasp2025** | Manual (site blocked) | OWASP Gen AI Security Project page "LLM01:2025 Prompt Injection"; LLM01 is the first entry of the 2025 list, which supports "ranks prompt injection as the first risk" | **Verified** | None |
| 8 | **li2025drift** | Manual (third author) | arXiv listing: Hao Li, Xiaogeng Liu, **Hung-Chun Chiu**, Dianqi Li, Ning Zhang, Chaowei Xiao. The Crossref variant "CHIU Chun" is a metadata artefact | **Verified** | None (the thesis entry "Chiu, H.-C." is correct) |
| 9 | **shi2026** Progent | Manual (version) | arXiv 2504.11703: v1 (16 Apr 2025) and v2 (30 Aug 2025) are titled "Progent: Programmable Privilege Control for LLM Agents". The latest arXiv PDF is titled "Progent: Securing AI Agents with Privilege Control", which matches the thesis entry. Authors match the v2 order. **No record confirming "version 3" or its 2026 date was found** | **FLAGGED** | None |
| 10 | **zhang2026b** CASEL, published version | Manual (claim) | Crossref registers the CBASE 2026 paper (pp. 1076–1082; DOI 10.1109/cbase71970.2026.11797251; 4 authors). The cited claim ("intervention effectiveness is assumed, not measured") was verified in the **preprint**. The published full text is not reachable. Web search found only the arXiv version | **FLAGGED** (claim in the published version) | None; the thesis already states that the preprint was read |

## 3. Totals

| Status | Count | Entries |
|---|---|---|
| Verified (metadata and claim support) | **50** | All except the two below |
| Flagged: version not confirmed | 1 | shi2026 (arXiv "version 3", 2026) |
| Flagged: claim checked in preprint only | 1 | zhang2026b (CBASE 2026 published version) |
| Corrected in this round | 1 (+2 details added) | elkan2001 pages corrected; chen2025 pages and eu2024 OJ details added |
| Fabricated or contradicted | **0** | — |

**Unresolved references: 2.** Both are flagged in the reference source (`verified_by` field) and in `Final_Limitations_and_Unresolved_Items.md`.

**Recommended manual actions for the student:**
- **shi2026.** Open arxiv.org/abs/2504.11703 and note the version and date of the copy read. If it is not v3 of 2026, change the venue string and year to the version actually read.
- **zhang2026b.** Open the IEEE Xplore record of the CBASE 2026 paper and confirm that the limitation sentence is still present. If it is not, cite the arXiv preprint instead.

## 4. Citation integrity and the guide's reference rules (rechecked)

| Check | Result |
|---|---|
| Every reference cited, and every citation listed | **Pass:** 52 references, 52 cited, 0 uncited, 0 unmatched (`validation_logs/citation_check.txt`) |
| Alphabetical order of the list; full author lists; "and" before the last author; year in parentheses; venue in bold; hanging indent | Pass (generated by `references.py`) |
| Several citations in one parenthesis ordered alphabetically (guide section 4.1) | **Fixed:** 7 groups reordered (`final_consolidation_applied.json`, category G) |
| Direct quotations carry a page number (guide section 4.2) | **Fixed:** the 4 literature quotations had no page number available and were paraphrased (category C) |
| Conference place (guide section 4.3(d) lists it) | **Not added.** The place is not recorded for most conference entries, and none was invented. Requires the student's decision |
