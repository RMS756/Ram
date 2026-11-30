# Reference Verification Report: corrected REM_ADV thesis

**Date:** 30 November 2026.

**Scope.** The 52 entries of `thesis/tools/references.py`, which generates `thesis/src/references.md`.

## How the references were checked

| Step | What was done |
|---|---|
| Metadata | Each identifier (DOI, arXiv DOI or official URL) was checked against Crossref. OpenAlex was queried through the FastTrack literature service, because direct access to `api.openalex.org` is blocked from this environment |
| Claim support | Each claim the thesis makes about a source was compared with that source's abstract. For six papers, the full text read in November 2026 was used instead (column "Basis") |
| Citation integrity | `thesis/tools/check_citations.py`: **52 references, 52 cited, 0 uncited, 0 citations without an entry** |

**Rules.**
- Nothing was invented.
- Where a record could not be confirmed, the entry was left as it was and is listed under **Requires manual verification**.
- A metadata change was made only when the registered record contradicted or completed the thesis entry.

**Status labels.**

| Label | Meaning |
|---|---|
| **Verified** | The identifier resolves and authors, year, title and venue agree |
| **Corrected** | A metadata error was found and fixed in this audit |
| **Updated** | A published version replaced a preprint, or missing pages were added |
| **Verified (minor note)** | Agrees, with a harmless difference in the registered record |
| **Manual** | Could not be machine-verified here; a person must check it |

## 1. Corrections made in this audit

| ID | Issue | Evidence | Change |
|---|---|---|---|
| zhan2025 | Wrong page range: 7116–7132 | Crossref, DOI 10.18653/v1/2025.findings-naacl.395: pages **7101–7117** | Pages corrected |
| jia2025 | Page range missing | Crossref, DOI 10.18653/v1/2025.acl-long.1435: pages **29680–29697** | Pages added |
| zhang2026b (CASEL) | Cited as arXiv preprint 2610.36570, but a published version exists | Crossref, DOI 10.1109/cbase71970.2026.11797251: 2026 5th International Conference on Cloud Computing, Big Data Application and Software Engineering (CBASE), pp. **1076–1082**; authors Yanyan Zhang, Fei Shen, Ting Yan, Hao Zhang (same four authors as the thesis entry) | Entry changed to the published version. Chapter 2 (evidence-level table, Section 2.1) now states that the **preprint** was the version read (correction REF-1). The cited claim "intervention effectiveness is assumed, not measured" was checked in the preprint; **checking it in the published version is a manual item** |

## 2. Reference-by-reference table

**Columns.**
- **Basis:** A = abstract; F = full text; M = metadata only (the claim cited is generic: a method or a definition).
- **Claim support:** whether the source supports what the thesis says about it.

| # | ID | Identifier | Status | Metadata issues | Basis | Claim support | Action |
|---|---|---|---|---|---|---|---|
| 1 | abasikeles2026 | 10.48550/arXiv.2610.33198 | Verified | — (2 authors) | A | Supported ("set by its position, not its quality") | None |
| 2 | cessie1992 | 10.2307/2347628 | Verified (minor note) | Crossref lists the first page only ("191"); 191–201 retained | M | Ridge logistic regression: supported | None |
| 3 | chen2025 | USENIX Security 2025 (no DOI) | **Manual** | USENIX proceedings are not in Crossref | M | StruQ as structured-query defense: consistent with the paper's known scope | Check author list and pages against usenix.org |
| 4 | chow1970 | 10.1109/TIT.1970.1054406 | Verified | — | M | Reject option: supported | None |
| 5 | cox1958 | 10.1111/j.2517-6161.1958.tb00292.x | Verified (minor note) | The journal is now registered as "Series B: Statistical Methodology"; the historical title is kept | M | Calibration slope: supported | None |
| 6 | debenedetti2024 | 10.48550/arXiv.2406.13352 | Verified (minor note) | The OpenAlex record is conflated (wrong 14-author list). The thesis entry follows the paper, NeurIPS 2024 Datasets and Benchmarks | A + data | AgentDojo benchmark; its package and recordings were used | Optionally check the author list against the NeurIPS proceedings page |
| 7 | debenedetti2026 | 10.1109/satml68715.2026.00040 | Verified | SaTML 2026, 10 authors, pp. 587–618 (Crossref) | A | CaMeL: supported | None |
| 8 | demirol2026 | 10.3390/app16157662 | Verified (minor note) | Crossref spells the author "Aydogan", the thesis "Aydoğan" | A | Supported | None |
| 9 | efron1979 | 10.1214/aos/1176344552 | Verified | — | M | Bootstrap: supported | None |
| 10 | elkan2001 | IJCAI 2001, pp. 973–978 (no DOI) | **Manual** | IJCAI 2001 is not in Crossref | M | Cost-sensitive decision: consistent with the known paper | Check against ijcai.org |
| 11 | eu2024 | eur-lex.europa.eu/eli/reg/2024/1689/oj | **Manual** | The site is blocked from this environment (proxy refusal, 30 Nov 2026) | M | AI Act cited as regulatory context only | Open the link and confirm the title |
| 12 | fawcett2006 | 10.1016/j.patrec.2005.10.010 | Verified | — | M | ROC analysis: supported | None |
| 13 | field2007 | 10.1111/j.1467-9868.2007.00593.x | Verified | — | M | Cluster bootstrap: supported | None |
| 14 | gong2026 | 10.3390/systems14101329 | Verified | — | A | Supported | None |
| 15 | good2005 | 10.1007/b138696 | **Manual** (partial) | The Crossref book record has no author field. The author (P. Good) comes from the thesis entry | M | Permutation tests: supported | Confirm the author on the book's title page |
| 16 | greshake2023 | 10.1145/3605764.3623985 | Verified | — | A | Indirect prompt injection: supported | None |
| 17 | guo2017 | PMLR 70, pp. 1321–1330 (no DOI) | **Manual** | PMLR is not in Crossref | M | Temperature scaling, cited as a non-adopted calibrator: consistent | Check against proceedings.mlr.press |
| 18 | hevner2004 | 10.2307/25148625 | Verified | — | M | Design science: supported | None |
| 19 | hines2024 | 10.48550/arXiv.2403.14720 | Verified (minor note) | Also published in CEUR Workshop Proceedings Vol-3920 (2025), 6 authors. The thesis cites the arXiv version, which matches the recorded AgentDojo defense | A | Spotlighting: supported | Optional: cite the CEUR version. Venue details were not confirmed here, so the entry was **not changed** |
| 20 | holm1979 | Scand. J. Statist. 6(2), 65–70 (no DOI) | **Manual** | Not found in Crossref (JSTOR-era record). Already marked "B-unverified" in the source file | M | Holm procedure: supported | Confirm on JSTOR |
| 21 | hossain2026 | 10.18653/2026.findings-aacl.112 | Verified | — | A | Supported | None |
| 22 | jang2027 | 10.32604/cmc.2026.090355 | Verified (minor note) | Issue year 2027 in Crossref; DOI carries 2026 | A | Supported | None |
| 23 | jia2025 | 10.18653/v1/2025.acl-long.1435 | **Updated** | Pages 29680–29697 added | F | Task Shield: ASR 2.07% and utility 69.79% on GPT-4o (full text): supported | Done |
| 24 | jtf2020 | 10.6028/NIST.SP.800-53r5 | Verified | — | M | Least privilege and complete mediation: supported | None |
| 25 | kabbinamakki2026 | 10.48550/arXiv.2611.00729 | Verified | 2 authors | A | Supported | None |
| 26 | kodathala2026 | 10.48550/arXiv.2607.05518 | Verified | 1 author | A + repository | Supported | None |
| 27 | li2025drift | 10.52202/085713-2791 | **Manual** (one name) | Crossref gives the third author as "CHIU Chun"; the thesis gives "Chiu, H.-C." | A | Supported | Check the third author's name on the NeurIPS 2025 paper |
| 28 | li2026prism | 10.48550/arXiv.2603.11853 | Verified | 1 author | A | PRISM: supported | None |
| 29 | li2026toolfence | 10.48550/arXiv.2609.37196 | Verified | 3 authors | A | ToolFence: 21.2% → 0% and 2.0 pp: supported | None |
| 30 | ma2026 | 10.48550/arXiv.2608.27496 | Verified | 5 authors | A + repository | Supported | None |
| 31 | mao2026 | 10.48550/arXiv.2604.15367 | Verified | 6 authors | A | Five dimensions, including transaction authorization: supported | None |
| 32 | mcnemar1947 | 10.1007/BF02295996 | Verified | — | M | Supported | None |
| 33 | naeini2015 | 10.1609/aaai.v29i1.9602 | Verified (minor note) | Crossref has no page range; none is given | M | Calibration error: supported | None |
| 34 | narisetty2026 | 10.48550/arXiv.2606.26479 | Verified | 4 authors | A | Quotations: supported | None |
| 35 | owasp2025 | genai.owasp.org/llmrisk/llm01-prompt-injection/ | **Manual** | The site is blocked from this environment (proxy refusal, 30 Nov 2026) | M | LLM01 definition: standard | Open the link and confirm the page title and year |
| 36 | peffers2007 | 10.2753/MIS0742-1222240302 | Verified | — | M | DSRM: supported | None |
| 37 | platt2000 | 10.7551/mitpress/1113.003.0008 | Verified (minor note) | The chapter is registered as "Probabilities for SV Machines". The thesis uses the chapter's printed title | M | Platt scaling: supported | Optionally align the title with the registered one |
| 38 | saltzer1975 | 10.1109/PROC.1975.9939 | Verified | — | M | Design principles: supported | None |
| 39 | schneider2000 | 10.1145/353323.353382 | Verified | — | M | Enforceable security policies: supported | None |
| 40 | shi2026 | 10.48550/arXiv.2504.11703 (v3) | **Manual** (version) | OpenAlex shows a 2025 preprint. "Version 3, 2026" comes from the full text read and could not be confirmed here | F + repository | Progent: 39.9% → 1.0% (full text): supported | Confirm the v3 date on arxiv.org |
| 41 | wang2026authgraph | 10.48550/arXiv.2605.26497 | Verified | 3 authors | A | 40% → 1% and 76%: supported | None |
| 42 | wang2026farsight | 10.48550/arXiv.2609.19705 | Verified | 2 authors | A | No stop-loss outside the LLM: supported | None |
| 43 | xu2026 | 10.48550/arXiv.2611.17115 | Verified | 3 authors | A | Supported | None |
| 44 | yan2026 | 10.48550/arXiv.2610.27115 | Verified | 5 authors | F | PROVISO: supported | None |
| 45 | yang2026 | 10.48550/arXiv.2609.33658 | Verified | 7 authors | F | Supported | None |
| 46 | yao2023 | ICLR 2023 (no DOI) | Verified | ICLR 2023, 7 authors (OpenAlex) | M | ReAct: supported | None |
| 47 | zhan2024 | 10.18653/v1/2024.findings-acl.624 | Verified | — | A | InjecAgent: supported | None |
| 48 | zhan2025 | 10.18653/v1/2025.findings-naacl.395 | **Corrected** | Pages were 7116–7132; now 7101–7117 | A | Adaptive attacks: supported | Done |
| 49 | zhang2025 | 10.48550/arXiv.2410.02644 | Verified | ICLR 2025, 8 authors | A | ASB: supported | None |
| 50 | zhang2026a | 10.48550/arXiv.2606.21399 | Verified | 8 authors | F | Recalibration preserves the threshold-policy class: supported | None |
| 51 | zhang2026b | 10.1109/cbase71970.2026.11797251 | **Updated** | Preprint → CBASE 2026, pp. 1076–1082 | F (preprint) | Supported in the preprint | Check the cited sentence in the published version |
| 52 | zhu2025 | proceedings.mlr.press/v267/zhu25z.html | Verified | ICML 2025, PMLR 267, 5 authors; asset `zhu25z` (OpenAlex). The page range comes from the full text; the PMLR page is blocked here | F | MELON: 80.41% → 68.04% (full text): supported | Optionally confirm the pages on the PMLR page |

**Summary.**

| Outcome | Count |
|---|---|
| Verified, including minor notes | 40 |
| Corrected or updated in this audit | 3 (zhan2025, jia2025, zhang2026b) |
| Status "Manual" | 9 |
| **Manual verification items in total** | **10** (the 9 "Manual" rows plus the follow-up check on zhang2026b) |

The ten manual items:
- **No machine-verifiable identifier** (5): chen2025, elkan2001, guo2017, holm1979, good2005 (author only).
- **Blocked from this environment** (2): eu2024, owasp2025.
- **One-name or version discrepancy** (2): li2025drift, shi2026.
- **Published-version claim check** (1): zhang2026b.

**No reference was found to be fabricated.** No cited claim was found to be contradicted by its source.

## 3. What was not done

- Full texts were not re-read in this audit. Claim support for the 46 entries without a full-text basis rests on abstracts or on the generic nature of the claim.
- Two preprints considered in the previous phase (Santos-Grueiro; Lan *et al.*) remain **uncited**, because their records are incomplete.
