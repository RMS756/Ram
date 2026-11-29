# 22: Unverified and unresolved citations

## 1. Cited in the thesis, with an open issue

| Citation | Issue | Action before submission |
|---|---|---|
| Holm (1979) | **Not found in Crossref** (bibliographic match on 29 Nov 2026 returned other papers). The journal and volume are as commonly cited | Check the JSTOR record (stable URL) and add it, or replace the citation as the supervisor decides (thesis Appendix E) |
| Good (2005) | Crossref registers the book (`10.1007/b138696`, Springer Series in Statistics) **without an author field**. The author name is taken from Crossref records of two book reviews | Confirm the author and edition on the publisher page |
| Platt (2000) | Crossref registers the chapter (pp. 61–74) under the title "Probabilities for SV Machines". The thesis uses the commonly cited long title. The printed chapter title was not checked | Check the printed chapter |
| Zhu *et al.* (2025), MELON | Pages 80310–80329 and the PMLR URL come from an earlier external review. The PMLR page was not reachable from the working environment | Re-check on PMLR |
| Shi *et al.* (2026), Progent | Version 3 of an arXiv preprint. A peer-reviewed version was not found | Check for a published version |
| All arXiv preprints (18 entries) | DataCite DOIs; peer-review status "preprint" | Re-check for published versions before submission |
| Abstract-level citations (20) | Only the abstract was read (network policy; 10 §1) | Read the full texts, e.g. in a session environment that allows arXiv, and confirm every statement in 23 |

## 2. Relevant works NOT cited, because the complete author list could not be verified

The university guide forbids "et al." in the reference list. The literature connector returns only the first three authors for arXiv records with more authors, and Consensus also abbreviates the list. These works are analysed in 06 at abstract level but are **not cited in the thesis**:

| Work | Authors shown | Relevance |
|---|---|---|
| Bhagwatkar *et al.* (2025), "Indirect prompt injections: Are firewalls all you need, or stronger benchmarks?" (arXiv 2510.05244) | 3 of 8 | Benchmark saturation by simple defenses |
| Nasr *et al.* (2025), "The attacker moves second" (arXiv 2510.09023) | 3 of 14 | Adaptive attacks bypass 12 defenses |
| Ma *et al.* (2026b), AutoDojo (arXiv 2606.15057) | 3 of 6 | Static benchmarks overestimate defenses |
| Hermon *et al.* (2026), "Security–fidelity tradeoffs" (ICML 2026) | 3 of 5 | Security and fidelity trade-off |
| Fei *et al.* (2026), "LLM agent authorization across context compaction" (arXiv 2611.32194) | 3 of 5 | Verbatim-request assumption (A1) |
| Weng *et al.* (2026), ARGUS (arXiv 2605.03378) | 3 of 6 | Context-dependent tasks |
| X. Zhang *et al.* (2026), AGATE (arXiv 2609.30830) | 3 of 9 | Over-denial by content provenance |
| P. Wang *et al.* (2026), AgentPI SoK (arXiv 2602.10453) | 3 of 8 | Context-dependent evaluation |
| Zhao *et al.* (2026), ClawGuard; He *et al.* (2026), AttriGuard; Shi *et al.* (2025), PromptArmor; Ji *et al.* (2026), SEAgent; Beurer-Kellner *et al.* (2025), design patterns; Alizadeh *et al.* (2025), banking data leakage; Aviv *et al.* (2026), AP2 analysis | Partial | Context |
| Earlier thesis entries with "et al." (Fan; Hempel; X. Jia; Saleem; Sequeira; Storf; Wei; X. Zhang; Y. Zhang 2024; Zhong; K. Zhang) | Partial | Dropped from this thesis |

**To include any of these**, take the full author list from the official page (arXiv or the proceedings), then add the entry to `thesis/tools/references.py`.

## 3. Rules carried forward

1. Never cite arXiv 2604.17125 as "CASCADE".
2. Never cite the unregistered DOI 10.62762/TISC.2026.712476.
3. Cite NEXUS as its Findings of IJCNLP-AACL 2026 version.
4. Word every A-level citation as "reports" or "describes".
