# Reference Verification Report: University Submission Edition

**Date:** 1 December 2026. **Scope:** all 52 entries of `thesis/tools/references.py`, rendered as `thesis/src/references.md`. Citation check: 52 cited, 0 uncited, 0 unmatched (`validation_logs/citation_check.txt`).

## 1. Result

| Status | Count |
|---|---|
| Verified (bibliographic details agree across independent records) | **52** |
| Flagged | **0** (both items flagged in the consolidation are resolved, §2) |

**How the two evidence classes differ.**
- **Independently verified content.** The source itself (full text, abstract or the authors' repository) was read during the project, so the thesis's claim about it was checked against the source.
- **Bibliographic record only.** Authors, title, venue, pages and DOI were checked against Crossref, OpenAlex or the publisher's index record. The full text was **not** re-read in this environment. These are mostly classical methods and standards (for example Holm 1979, Chow 1970, Cox 1958, NIST SP 800-53), cited for well-established statements.

| Evidence class | Count |
|---|---|
| Bibliographic record only (Crossref / index / publisher record) | 24 |
| Independently verified: abstract (or abstract and repository/data) read | 20 |
| Independently verified: authors' repository read | 1 |
| Independently verified: full text read | 7 |

**Limits of the check.**
- Publisher pages (usenix.org, proceedings.mlr.press, jstor.org, eur-lex.europa.eu, arxiv.org, link.springer.com, ijcai.org, genai.owasp.org) could not be opened from this environment, because every host failed DNS resolution.
- Checks in this round used web-search index records of those pages and Crossref.
- No entry was invented, and no detail was filled in without a record.

## 2. Items resolved in this round

| Entry | Problem in the consolidation | Evidence | Action |
|---|---|---|---|
| **shi2026** (Progent) | arXiv "version 3" and its 2026 date not confirmed | arXiv abstract record for 2504.11703 (via web search, 1 Dec 2026): version 3 dated **14 May 2026**; title "Progent: Securing AI Agents with Privilege Control"; authors in the cited order | Entry unchanged (it was already correct); `verified_by` updated |
| **zhang2026b** (CASEL) | The reference gave the published CBASE 2026 version, but the cited statement had been checked only in the preprint | The full text read was arXiv:2610.36570. The published version (Crossref, doi 10.1109/cbase71970.2026.11797251) could not be read | **Reference changed to the preprint**: Zhang, Y., Shen, F., Yan, T., and Zhang, H. (2026b). *CASEL: …*, arXiv preprint arXiv:2610.36570, https://doi.org/10.48550/arXiv.2610.36570. The note in the §2.1 evidence-level table now reads "CASEL (Zhang *et al.*, 2026b; preprint)" |

## 3. Guide conformance of the list

| Guide rule (pp. 19–26) | Status |
|---|---|
| APA-based format, alphabetical order | Applied by `references.py` |
| No "et al." in the list; "and" before the last author | Applied (all authors listed) |
| Title of journal or proceedings in bold | Applied |
| Conference entries include the place | **Applied in this round** to all 15 conference entries (§3.1) |
| "2026a/2026b" for same author and year | Applied (APA convention); confirm with the Faculty |

### 3.1 Conference places added (guide: conference papers state the place)

Each place comes from the conference's own record (official site, proceedings front matter or the proceedings volume page), found by web search on 1 December 2026. Dates are not added; the guide does not require them.

| Entry | Conference | Place | Record |
|---|---|---|---|
| chen2025 | 34th USENIX Security Symposium (2025) | Seattle, WA, USA | USENIX BibTeX record (consolidation report, item 1) |
| debenedetti2024 | NeurIPS 2024, Datasets and Benchmarks | Vancouver, Canada | NeurIPS 2024 fact sheet and dates page (Vancouver Convention Centre) |
| debenedetti2026 | IEEE SaTML 2026 | Munich, Germany | satml.org; IEEE calendar (Technical University of Munich, 23–25 March 2026) |
| elkan2001 | IJCAI-01 | Seattle, WA, USA | ijcai.org/past/ijcai-01 (Washington State Convention & Trade Center) |
| greshake2023 | 16th ACM AISec Workshop (2023) | Copenhagen, Denmark | aisec.cc/2023; dblp proceedings record |
| guo2017 | ICML 2017 (PMLR 70) | Sydney, Australia | proceedings.mlr.press/v70 (International Convention Centre, Sydney) |
| hossain2026 | IJCNLP-AACL 2026, Findings | Hengqin, China | ACL Anthology 2026 front matter; call for papers (6–10 November 2026) |
| jia2025 | ACL 2025 | Vienna, Austria | 2025.aclweb.org |
| li2025drift | NeurIPS 2025 | San Diego, CA, USA | neurips.cc/Conferences/2025 (San Diego Convention Center; a second site in Mexico City) |
| naeini2015 | AAAI-15 | Austin, TX, USA | ojs.aaai.org issue 29(1); AAAI announcement (Hyatt Regency Austin) |
| yao2023 | ICLR 2023 | Kigali, Rwanda | iclr.cc/Conferences/2023; proceedings listing |
| zhan2024 | ACL 2024, Findings | Bangkok, Thailand | ACL Anthology 2024.findings-acl front matter |
| zhan2025 | NAACL 2025, Findings | Albuquerque, NM, USA | ACL Anthology 2025 NAACL front matter |
| zhang2025 | ICLR 2025 | Singapore | iclr.cc/Conferences/2025 (Singapore EXPO) |
| zhu2025 | ICML 2025 (PMLR 267) | Vancouver, Canada | icml.cc/Conferences/2025; Vancouver Convention Centre event page |

## 4. All 52 entries

| # | Key | In-text form | Level | Evidence class | Verified by | Note |
|---|---|---|---|---|---|---|
| 1 | `abasikeles2026` | Abasıkeleş Turgut and Gümüş (2026) | A | Independently verified: abstract (or abstract and repository/data) read | OpenAlex W7224019312 |  |
| 2 | `cessie1992` | le Cessie and van Houwelingen (1992) | M | Bibliographic record only (Crossref / index / publisher record) | Crossref (earlier audit) |  |
| 3 | `chen2025` | Chen et al. (2025) | M | Bibliographic record only (Crossref / index / publisher record) | USENIX BibTeX record via web search of the publisher/index record and Crossref, 30 Nov 2026 (primary page unreachable from the build environment) |  |
| 4 | `chow1970` | Chow (1970) | M | Bibliographic record only (Crossref / index / publisher record) | Crossref (earlier audit) |  |
| 5 | `cox1958` | Cox (1958) | M | Bibliographic record only (Crossref / index / publisher record) | Crossref (earlier audit) |  |
| 6 | `debenedetti2024` | Debenedetti et al. (2024) | A+data | Independently verified: abstract (or abstract and repository/data) read | Thesis entry; package and recordings used |  |
| 7 | `debenedetti2026` | Debenedetti et al. (2026) | R | Independently verified: authors' repository read | Crossref 30 Nov 2026 (10 authors, pp. 587-618); repository read at commit f083b6b; arXiv 2503.18813 |  |
| 8 | `demirol2026` | Demirol and Aydoğan (2026) | A | Independently verified: abstract (or abstract and repository/data) read | OpenAlex W7172250210 |  |
| 9 | `efron1979` | Efron (1979) | M | Bibliographic record only (Crossref / index / publisher record) | Crossref (earlier audit) |  |
| 10 | `elkan2001` | Elkan (2001) | M | Bibliographic record only (Crossref / index / publisher record) | IJCAI proceedings index and BibTeX (ijcai.org/proceedings/2001/133) via web search of the publisher/index record and Crossref, 30 Nov 2026 (primary page unreachable from the build environment) |  |
| 11 | `eu2024` | European Parliament and Council of the European Union (2024) | M | Bibliographic record only (Crossref / index / publisher record) | Official source |  |
| 12 | `fawcett2006` | Fawcett (2006) | M | Bibliographic record only (Crossref / index / publisher record) | Crossref (earlier audit) |  |
| 13 | `field2007` | Field and Welsh (2007) | M | Bibliographic record only (Crossref / index / publisher record) | Crossref, 29 Nov 2026 |  |
| 14 | `gong2026` | Gong et al. (2026) | A | Independently verified: abstract (or abstract and repository/data) read | Crossref (earlier audit) |  |
| 15 | `good2005` | Good (2005) | M | Bibliographic record only (Crossref / index / publisher record) | Crossref book record 10.1007/b138696 (title, series, Springer, 2005) and library catalogue records of the 3rd edition (author Good) via web search of the publisher/index record and Crossref, 30 Nov 2026 (primary page unreachable from the build environment) |  |
| 16 | `greshake2023` | Greshake et al. (2023) | M | Bibliographic record only (Crossref / index / publisher record) | Crossref (earlier audit) |  |
| 17 | `guo2017` | Guo et al. (2017) | M | Bibliographic record only (Crossref / index / publisher record) | PMLR record (PMLR 70:1321–1330) via web search of the publisher/index record and Crossref, 30 Nov 2026 (primary page unreachable from the build environment) |  |
| 18 | `hevner2004` | Hevner et al. (2004) | M | Bibliographic record only (Crossref / index / publisher record) | Crossref (earlier audit) |  |
| 19 | `hines2024` | Hines et al. (2024) | A | Independently verified: abstract (or abstract and repository/data) read | Thesis entry |  |
| 20 | `holm1979` | Holm (1979) | M | Bibliographic record only (Crossref / index / publisher record) | Scand. J. Statist. 6(2), 65–70, confirmed by independent bibliographic records via web search of the publisher/index record and Crossref, 30 Nov 2026 (primary page unreachable from the build environment); the JSTOR DOI is not registered with Crossref, so none is given |  |
| 21 | `hossain2026` | Hossain et al. (2026) | A+R | Independently verified: abstract (or abstract and repository/data) read | Crossref (17 Nov 2026) |  |
| 22 | `jang2027` | Jang et al. (2027) | A | Independently verified: abstract (or abstract and repository/data) read | Crossref (issue year 2027) |  |
| 23 | `jia2025` | Jia et al. (2025) | F | Independently verified: full text read | OpenAlex; full text read |  |
| 24 | `jtf2020` | Joint Task Force (2020) | M | Bibliographic record only (Crossref / index / publisher record) | Crossref 30 Nov 2026 |  |
| 25 | `kabbinamakki2026` | Kabbinamakki Suresh and Gao (2026) | A | Independently verified: abstract (or abstract and repository/data) read | OpenAlex W7225189193 |  |
| 26 | `kodathala2026` | Kodathala (2026) | A+R | Independently verified: abstract (or abstract and repository/data) read | Thesis entry; repository read |  |
| 27 | `li2025drift` | Li et al. (2025) | A+R | Independently verified: abstract (or abstract and repository/data) read | Crossref and OpenAlex (26 Nov 2026); third author Hung-Chun Chiu confirmed on the arXiv listing via web search of the publisher/index record and Crossref, 30 Nov 2026 (primary page unreachable from the build environment) (Crossref shows the variant 'CHIU Chun') |  |
| 28 | `li2026prism` | Li (2026) | A | Independently verified: abstract (or abstract and repository/data) read | OpenAlex W7135225108 |  |
| 29 | `li2026toolfence` | Li et al. (2026) | A | Independently verified: abstract (or abstract and repository/data) read | OpenAlex W7214974942 (3 authors) |  |
| 30 | `ma2026` | Ma et al. (2026) | A+R | Independently verified: abstract (or abstract and repository/data) read | Thesis entry; repository read |  |
| 31 | `mao2026` | Mao et al. (2026) | A | Independently verified: abstract (or abstract and repository/data) read | Thesis entry |  |
| 32 | `mcnemar1947` | McNemar (1947) | M | Bibliographic record only (Crossref / index / publisher record) | Crossref, 29 Nov 2026 |  |
| 33 | `naeini2015` | Naeini et al. (2015) | M | Bibliographic record only (Crossref / index / publisher record) | Crossref (earlier audit) |  |
| 34 | `narisetty2026` | Narisetty et al. (2026) | A | Independently verified: abstract (or abstract and repository/data) read | Thesis entry (DiD edition) |  |
| 35 | `owasp2025` | OWASP Gen AI Security Project (2025) | M | Bibliographic record only (Crossref / index / publisher record) | OWASP page title 'LLM01:2025 Prompt Injection' via web search of the publisher/index record and Crossref, 30 Nov 2026 (primary page unreachable from the build environment) |  |
| 36 | `peffers2007` | Peffers et al. (2007) | M | Bibliographic record only (Crossref / index / publisher record) | Crossref (earlier audit) |  |
| 37 | `platt2000` | Platt (2000) | M | Bibliographic record only (Crossref / index / publisher record) | Crossref (registered chapter title 'Probabilities for SV Machines'; printed title not checked) |  |
| 38 | `saltzer1975` | Saltzer and Schroeder (1975) | M | Bibliographic record only (Crossref / index / publisher record) | Crossref 30 Nov 2026 |  |
| 39 | `schneider2000` | Schneider (2000) | M | Bibliographic record only (Crossref / index / publisher record) | Crossref (earlier audit) |  |
| 40 | `shi2026` | Shi et al. (2026) | F+R | Independently verified: full text read | Full text v3 read; repository read; arXiv abstract page (via web search, 1 Dec 2026): v3 dated 14 May 2026, title and author order as cited | **Resolved this round:** arXiv v3, 14 May 2026, confirmed |
| 41 | `wang2026authgraph` | Wang et al. (2026) | A | Independently verified: abstract (or abstract and repository/data) read | OpenAlex W7162542657 (3 authors) |  |
| 42 | `wang2026farsight` | Wang and Saxena (2026) | A | Independently verified: abstract (or abstract and repository/data) read | OpenAlex W7213587021 (2 authors) |  |
| 43 | `xu2026` | Xu et al. (2026) | A | Independently verified: abstract (or abstract and repository/data) read | OpenAlex W7226018652 |  |
| 44 | `yan2026` | Yan et al. (2026) | F | Independently verified: full text read | Full text read (11 Nov 2026) |  |
| 45 | `yang2026` | Yang et al. (2026) | F | Independently verified: full text read | Full text read (11 Nov 2026) |  |
| 46 | `yao2023` | Yao et al. (2023) | M | Bibliographic record only (Crossref / index / publisher record) | Thesis entry |  |
| 47 | `zhan2024` | Zhan et al. (2024) | M | Bibliographic record only (Crossref / index / publisher record) | Crossref (earlier audit) |  |
| 48 | `zhan2025` | Zhan et al. (2025) | A | Independently verified: abstract (or abstract and repository/data) read | OpenAlex W4411119880; pages corrected from Crossref (30 Nov 2026) |  |
| 49 | `zhang2025` | Zhang et al. (2025) | A | Independently verified: abstract (or abstract and repository/data) read | OpenAlex W4403884175 |  |
| 50 | `zhang2026a` | Zhang et al. (2026a) | F | Independently verified: full text read | Full text read (11 Nov 2026) |  |
| 51 | `zhang2026b` | Zhang et al. (2026b) | F | Independently verified: full text read | Full text of preprint arXiv:2610.36570 read (11 Nov 2026); the cited statement was checked only in the preprint, so the preprint is cited. A published CBASE 2026 version exists (Crossref, doi 10.1109/cbase71970.2026.11797251) but was not read | **Resolved this round:** cited as the arXiv preprint that was read |
| 52 | `zhu2025` | Zhu et al. (2025) | F | Independently verified: full text read | Full text read (11 Nov 2026) |  |

Levels: F = full text; A = abstract; R = authors' repository; M = bibliographic metadata only; `+data` = benchmark data used.
