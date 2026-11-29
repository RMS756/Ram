# 10: Reference verification report (Phase 2)

## 1. Procedure

- **Bibliographic records.** Retrieved through the scholarly-index connector on 29 November 2026 (OpenAlex record, with Crossref where a Crossref DOI exists). Earlier verifications are carried forward from `REM_FINAL_THESIS_CONSOLIDATION/09` and the thesis reference list (120 entries, all cited).
- **Exact title, year, status and venue.** As indexed. arXiv records carry DataCite DOIs (`10.48550/arxiv.*`); Crossref does not register these, so their DOI check is OpenAlex-only.
- **Complete author list.** The connector returns the first three authors and the author count.
  - A full list is verified only where the thesis entry already carried a verified full list, or the paper has three or fewer authors.
  - **All other rows are marked "No (3 of N)".** Before any of them enters the final reference list, its full author list must be taken from the official page. This is required because the university guide forbids "et al." in the reference list. The rows are carried to `22_UNVERIFIED_AND_UNRESOLVED_CITATIONS.md`.
- **Full text accessed.** Only the six F-level papers (an earlier session). **No full text was accessed in this phase.**
- **Withdrawn or retracted.** No record in the corpus carries a retraction flag in OpenAlex.
- **Whether specific algorithmic claims are supported.** Claims are supported only at the stated level (06 Appendix A). An A-level claim is the abstract's own statement.

## 2. Status categories present

| Category | Count | Examples |
|---|---|---|
| Peer-reviewed (journal or proceedings) | 11 | MELON (ICML 2025), Task Shield (ACL 2025), DRIFT (NeurIPS 2025), NEXUS (Findings AACL 2026), AgentDojo (NeurIPS 2024), ASB (ICLR 2025), Zhan et al. (Findings NAACL 2025), Hermon et al. (ICML 2026), Spotlight-Guard, AIS, Navale and Mandhare |
| Preprints | 37 | Progent v3, CaMeL, ToolFence, AuthGraph, ARGUS, AGATE, … |
| Preprint SoKs | 2 | AgentPI SoK; agentic-commerce SoK |
| Technical reports / repository documentation used | 5 | Progent, CaMeL, NEXUS, aiAuthZ and ROPE repositories (R) |
| Abstract-level evidence (A, possibly with R or B) | 43 of 50 | All rows whose level begins with A; 6 rows are F, 1 is R only (CaMeL) |
| Withdrawn / superseded | 0 withdrawn. Superseded: Progent v1/v2 by v3 (v3 is cited) | — |

## 3. Notes on specific entries

1. **NEXUS.** Cite the published Findings of IJCNLP-AACL 2026 version, DOI 10.18653/2026.findings-aacl.112, not the preprint.
2. **MELON.** Cite ICML 2025 (PMLR 267). OpenAlex lists the arXiv DOI, so cite the proceedings record.
3. **Hermon et al. (2026).** The ICML 2026 record lists an arXiv DOI and a PMLR v306 PDF. Cite it as ICML 2026 (PMLR 306), with the volume and pages taken from PMLR before submission (22).
4. **Navale and Mandhare (2026).** A journal of unverified editorial standing (Iconic Research and Engineering Journals). It is conceptual, with no evaluation. **Cite only as an example of a conceptual gate, or not at all.**
5. **Kulkarni and Kulkarni (2026), CAPE (SSRN).** Found by search, with no abstract indexed. **Not used.**
6. **"Wang et al. (2026b)" (AgentPI SoK) vs "Wang, Li and Tian (2026)" (AuthGraph).** Two distinct papers with overlapping first author P. Wang. The suffixes must be fixed when the reference list is finalised (21).
7. **The CASCADE rule** from consolidation 09 still applies: arXiv 2604.17125 is the audit, not CASCADE.

## 4. Record table (50 studies)

| Key | Citation | Title (as indexed) | Year | Status | Venue | DOI / id | Full text accessed | Author list complete | Claims used at |
|---|---|---|---|---|---|---|---|---|---|
| PROGENT | Shi et al. (2026) | Progent: Securing AI agents with privilege control (v3) | 2026 | PP | arXiv 2504.11703 | 10.48550/arxiv.2504.11703 | Yes (earlier session) | Yes (7, thesis entry) | F,R |
| CAMEL | Debenedetti et al. (2025) | Defeating prompt injections by design (CaMeL) | 2025 | PP | arXiv 2503.18813 | 10.48550/arxiv.2503.18813 | No | Yes (thesis entry) | R |
| CAPLITE | Xu et al. (2026) | CapLite | 2026 | PP | arXiv | (thesis entry) | No | Yes (3, thesis entry) | A |
| PACT | Fan et al. (2026) | PACT | 2026 | PP | arXiv | (thesis entry) | No | No (et al. in thesis entry) | A |
| ROPE | Ma et al. (2026) | ROPE | 2026 | PP | arXiv | (thesis entry) | No | Yes (5, thesis entry) | A,R |
| AGENTCAP | Kabbinamakki Suresh and Gao (2026) | AgentCap: Capability-based runtime authorization for secure LLM agent execution | 2026 | PP | arXiv 2611.00729 | 10.48550/arxiv.2611.00729 | No | Yes (2) | A |
| TOOLFENCE | Li, Cao and Xiao (2026) | ToolFence: Fine-grained authorization for secure tool-using LLM agents | 2026 | PP | arXiv 2609.37196 | 10.48550/arxiv.2609.37196 | No | Yes (3) | A |
| AUTHGRAPH | Wang, Li and Tian (2026) | Aligning provenance with authorization: A dual-graph defense for LLM agents | 2026 | PP | arXiv 2605.26497 | 10.48550/arxiv.2605.26497 | No | Yes (3) | A |
| ARGUS | Weng et al. (2026) | ARGUS: Defending LLM agents against context-aware prompt injection | 2026 | PP | arXiv 2605.03378 | 10.48550/arxiv.2605.03378 | No | No (3 of 6) | A |
| AGATE | Zhang et al. (2026) | AGATE: Provenance-based runtime defense against compositional attacks on LLM agents | 2026 | PP | arXiv 2609.30830 | 10.48550/arxiv.2609.30830 | No | No (3 of 9) | A |
| CONTEXTCOMP | Fei et al. (2026) | LLM agent authorization across context compaction | 2026 | PP | arXiv 2611.32194 | 10.48550/arxiv.2611.32194 | No | No (3 of 5) | A |
| CLAWGUARD | Zhao et al. (2026) | ClawGuard | 2026 | PP | arXiv 2604.11790 | 10.48550/arxiv.2604.11790 | No | No (3 of 4) | A |
| SEAGENT | Ji et al. (2026) | SEAgent: MAC for privilege escalation in LLM agent systems | 2026 | PP | arXiv 2601.11893 | 10.48550/arxiv.2601.11893 | No | No (3 of 8) | A |
| AIS | Gong, Samawi and Medda (2026) | AIS (Systems 14(10), 1329) | 2026 | PR | Systems | 10.3390/systems14101329 | No | Yes (3) | A,B |
| AIAUTHZ | Kodathala (2026) | aiAuthZ | 2026 | PP | arXiv | (thesis entry) | No | Yes (1) | A,R |
| RTBAS | Zhong et al. (2025) | RTBAS: Defending LLM agents against prompt injection and privacy leakage | 2025 | PP | arXiv 2502.08966 | 10.48550/arxiv.2502.08966 | No | No (et al. in thesis entry) | A |
| SPA | Girrens and Wang (2026) | SPA: Plan-first information-flow control | 2026 | PP | arXiv 2608.27234 | 10.48550/arxiv.2608.27234 | No | Yes (2) | A |
| APPA | Kravchenko et al. (2026) | APPA: Recoverable information-flow control | 2026 | PP | arXiv 2607.24625 | 10.48550/arxiv.2607.24625 | No | No (3 of 5) | A |
| MELON | Zhu et al. (2025) | MELON: Provable defense against indirect prompt injection attacks in AI agents | 2025 | PR | ICML 2025 (PMLR 267) | 10.48550/arxiv.2502.05174 | Yes (earlier session) | Yes (5) | F,R |
| ATTRIGUARD | He et al. (2026) | AttriGuard: Causal attribution of tool invocations | 2026 | PP | arXiv 2603.10749 | 10.48550/arxiv.2603.10749 | No | No (3 of 7) | A |
| TASKSHIELD | Jia et al. (2025) | The Task Shield | 2025 | PR | ACL 2025 | 10.18653/v1/2025.acl-long.1435 | Yes (earlier session) | Yes (4) | F |
| PROMPTARMOR | Shi et al. (2025) | PromptArmor | 2025 | PP | arXiv 2507.15219 | 10.48550/arxiv.2507.15219 | No | No (3 of 16) | A |
| FIREWALLS | Bhagwatkar et al. (2025) | Indirect prompt injections: Are firewalls all you need, or stronger benchmarks? | 2025 | PP | arXiv 2510.05244 | 10.48550/arxiv.2510.05244 | No | No (3 of 8) | A |
| DRIFT | Li et al. (2025) | DRIFT: Dynamic rule-based defense with injection isolation | 2025 | PR | NeurIPS 2025 | 10.52202/085713-2791 | No | Yes (6, thesis entry) | A |
| DEFUSE | Szczepaniak et al. (2026) | Defusing explosive prompts | 2026 | PP | arXiv 2609.22510 | 10.48550/arxiv.2609.22510 | No | No (3 of 4) | A |
| NEXUS | Hossain et al. (2026) | NEXUS: Structured runtime safety for tool-using LLM agents | 2026 | PR | Findings of IJCNLP-AACL 2026 | 10.18653/2026.findings-aacl.112 | No | Yes (5) | A,R |
| PROVISO | Yan et al. (2026) | PROVISO | 2026 | PP | arXiv | (thesis entry) | Yes (earlier session) | Yes (5) | F |
| CASEL | Zhang et al. (2026b) | CASEL | 2026 | PP | arXiv | (thesis entry) | Yes (earlier session) | Yes (thesis entry) | F |
| CALIBCTRL | Zhang et al. (2026a) | Calibration is not control | 2026 | PP | arXiv | (thesis entry) | Yes (earlier session) | Yes (thesis entry) | F |
| RISKGATE | Navale and Mandhare (2026) | Indirect prompt injection in tool-using AI agents: Risk-aware action gating | 2026 | PR | Iconic Research and Engineering Journals | 10.64388/ire1725672 | No | Yes (2) | A |
| SPOTLIGHT | Demirol and Aydoğan (2026) | Spotlight-Guard | 2026 | PR | Applied Sciences 16(15) 7662 | 10.3390/app16157662 | No | Yes (2) | A |
| AGENTSENTRY | Sequeira et al. (2026) | Agent-Sentry | 2026 | PP | arXiv 2603.22868 | 10.48550/arxiv.2603.22868 | No | No (et al. in thesis entry) | A |
| PRISM | Li (2026b) | OpenClaw PRISM | 2026 | PP | arXiv 2603.11853 | 10.48550/arxiv.2603.11853 | No | Yes (1) | A |
| UAV | Homaei et al. (2026) | Defense-in-depth at the perception-reasoning interface of agentic UAV swarms | 2026 | PP | arXiv 2610.03319 | 10.48550/arxiv.2610.03319 | No | No (3 of 7) | A |
| BARBICAN | Abasıkeleş Turgut and Gümüş (2026b) | Deletion is not substitution (BARBICAN) | 2026 | PP | arXiv 2610.33198 | 10.48550/arxiv.2610.33198 | No | Yes (2) | A |
| SECPRIN | Zhang et al. (2025) | LLM agents should employ security principles | 2025 | PP | arXiv 2505.24019 | 10.48550/arxiv.2505.24019 | No | No (et al. in thesis entry) | A |
| DESIGNPAT | Beurer-Kellner et al. (2025) | Design patterns for securing LLM agents against prompt injections | 2025 | PP | arXiv 2506.08837 | 10.48550/arxiv.2506.08837 | No | No (3 of 14) | A |
| OOB | Narisetty et al. (2026) | Adaptive evaluation of out-of-band defenses against prompt injection in LLM agents | 2026 | PP | arXiv 2606.26479 | 10.48550/arxiv.2606.26479 | No | Yes (4, thesis entry) | A |
| AGENTDOJO | Debenedetti et al. (2024) | AgentDojo | 2024 | PR | NeurIPS 2024 D&B | 10.48550/arxiv.2406.13352 | No | Yes (6, thesis entry) | A (+ package and recorded runs used) |
| ADAPTIVE | Zhan et al. (2025) | Adaptive attacks break defenses against indirect prompt injection attacks on LLM agents | 2025 | PR | Findings of NAACL 2025 | 10.18653/v1/2025.findings-naacl.395 | No | Yes (4, thesis entry) | A |
| ATTACKER2 | Nasr et al. (2025) | The attacker moves second | 2025 | PP | arXiv 2510.09023 | 10.48550/arxiv.2510.09023 | No | No (3 of 14) | A |
| AUTODOJO | Ma et al. (2026b) | AutoDojo | 2026 | PP | arXiv 2606.15057 | 10.48550/arxiv.2606.15057 | No | No (3 of 6) | A |
| SECFID | Hermon et al. (2026) | Security-fidelity tradeoffs: The hidden cost of prompt injection defense | 2026 | PR | ICML 2026 | 10.48550/arxiv.2606.30783 | No | No (3 of 5) | A |
| ASB | Zhang et al. (2025b) | Agent Security Bench (ASB) | 2025 | PR | ICLR 2025 | 10.48550/arxiv.2410.02644 | No | Yes (8, thesis entry) | A |
| LEAK | Alizadeh et al. (2025) | Simple prompt injection attacks can leak personal data observed by LLM agents during task execution | 2025 | PP | arXiv 2506.01055 | 10.48550/arxiv.2506.01055 | No | No (3 of 4) | A |
| AGENTPI | Wang et al. (2026b) | The landscape of prompt injection threats in LLM agents (SoK) | 2026 | SOK | arXiv 2602.10453 | 10.48550/arxiv.2602.10453 | No | No (3 of 8) | A |
| COMMERCE | Mao et al. (2026) | SoK: Security of autonomous LLM agents in agentic commerce | 2026 | SOK | arXiv 2604.15367 | 10.48550/arxiv.2604.15367 | No | Yes (6, thesis entry) | A |
| AP2 | Aviv et al. (2026) | Beyond the mandate: A systematic security analysis of AP2 | 2026 | PP | arXiv 2608.23858 | 10.48550/arxiv.2608.23858 | No | No (3 of 4) | A |
| FARSIGHT | Wang and Saxena (2026) | Trading agents or market crashers? (FARSIGHT) | 2026 | PP | arXiv 2609.19705 | 10.48550/arxiv.2609.19705 | No | Yes (2) | A |
| REPAIR | Dubey (2026) | Real-time detection and repair of LLM agent failures | 2026 | PP | arXiv 2608.02464 | 10.48550/arxiv.2608.02464 | No | Yes (1) | A |