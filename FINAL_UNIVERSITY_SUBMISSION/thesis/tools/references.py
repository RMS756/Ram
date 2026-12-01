"""Reference list of the final thesis in the university guide style, and its audit data (deliverable 21).

Guide style: Surname, Initials., Surname, Initials., and Surname, Initials. (Year). Title, **Journal or proceedings**,
volume(issue), pages. Full author lists (no "et al."), alphabetical, hanging indent; Arabic references would be listed
separately (none are cited).
Fields: key, authors (list of "Surname, I."), year, title, venue, details, doi/url, type, status, level, verified_by, cite (in-text form)
"""
REFS = [
    dict(key="saltzer1975", authors=["Saltzer, J. H.", "Schroeder, M. D."], year="1975", title="The protection of information in computer systems",
         venue="Proceedings of the IEEE", details="63(9), 1278–1308", doi="10.1109/PROC.1975.9939", type="journal", level="M",
         verified_by="Crossref 30 Nov 2026", cite="Saltzer and Schroeder (1975)"),
    dict(key="jtf2020", authors=["Joint Task Force"], year="2020", title="Security and privacy controls for information systems and organizations",
         venue="NIST Special Publication 800-53, Revision 5", details="National Institute of Standards and Technology, Gaithersburg, MD",
         doi="10.6028/NIST.SP.800-53r5", type="report", level="M", verified_by="Crossref 30 Nov 2026", cite="Joint Task Force (2020)"),
    dict(key="abasikeles2026", authors=["Abasıkeleş Turgut, İ.", "Gümüş, E."], year="2026",
         title="Deletion is not substitution: Component attribution in a layered prompt-injection gateway for LLM tool calls",
         venue="arXiv preprint arXiv:2610.33198", details="", doi="10.48550/arXiv.2610.33198", type="preprint",
         level="A", verified_by="OpenAlex W7224019312", cite="Abasıkeleş Turgut and Gümüş (2026)"),
    dict(key="cessie1992", authors=["le Cessie, S.", "van Houwelingen, J. C."], year="1992", title="Ridge estimators in logistic regression",
         venue="Applied Statistics", details="41(1), 191–201", doi="10.2307/2347628", type="journal", level="M",
         verified_by="Crossref (earlier audit)", cite="le Cessie and van Houwelingen (1992)"),
    dict(key="chen2025", authors=["Chen, S.", "Piet, J.", "Sitawarin, C.", "Wagner, D."], year="2025",
         title="StruQ: Defending against prompt injection with structured queries", venue="Proceedings of the 34th USENIX Security Symposium",
         details="2383–2400, USENIX Association", doi="", type="proceedings", level="M", verified_by="USENIX BibTeX record via web search of the publisher/index record and Crossref, 30 Nov 2026 (primary page unreachable from the build environment)", cite="Chen et al. (2025)"),
    dict(key="chow1970", authors=["Chow, C. K."], year="1970", title="On optimum recognition error and reject tradeoff",
         venue="IEEE Transactions on Information Theory", details="16(1), 41–46", doi="10.1109/TIT.1970.1054406", type="journal",
         level="M", verified_by="Crossref (earlier audit)", cite="Chow (1970)"),
    dict(key="cox1958", authors=["Cox, D. R."], year="1958", title="The regression analysis of binary sequences",
         venue="Journal of the Royal Statistical Society: Series B (Methodological)", details="20(2), 215–232",
         doi="10.1111/j.2517-6161.1958.tb00292.x", type="journal", level="M", verified_by="Crossref (earlier audit)", cite="Cox (1958)"),
    dict(key="debenedetti2024", authors=["Debenedetti, E.", "Zhang, J.", "Balunović, M.", "Beurer-Kellner, L.", "Fischer, M.", "Tramèr, F."],
         year="2024", title="AgentDojo: A dynamic environment to evaluate prompt injection attacks and defenses for LLM agents",
         venue="Advances in Neural Information Processing Systems 37 (NeurIPS 2024), Datasets and Benchmarks Track", details="",
         doi="10.48550/arXiv.2406.13352", type="proceedings", level="A+data", verified_by="Thesis entry; package and recordings used",
         cite="Debenedetti et al. (2024)"),
    dict(key="debenedetti2026", authors=["Debenedetti, E.", "Shumailov, I.", "Fan, T.", "Hayes, J.", "Carlini, N.", "Fabian, D.", "Kern, C.",
                                         "Shi, C.", "Terzis, A.", "Tramèr, F."], year="2026", title="Defeating prompt injections by design",
         venue="2026 IEEE Conference on Secure and Trustworthy Machine Learning (SaTML)", details="587–618",
         doi="10.1109/satml68715.2026.00040", type="proceedings", level="R",
         verified_by="Crossref 30 Nov 2026 (10 authors, pp. 587-618); repository read at commit f083b6b; arXiv 2503.18813",
         cite="Debenedetti et al. (2026)"),
    dict(key="demirol2026", authors=["Demirol, D.", "Aydoğan, M."], year="2026",
         title="Balancing security and performance in LLM agents: Spotlight-Guard, a layered defense against indirect prompt injection",
         venue="Applied Sciences", details="16(15), 7662", doi="10.3390/app16157662", type="journal", level="A",
         verified_by="OpenAlex W7172250210", cite="Demirol and Aydoğan (2026)"),
    dict(key="efron1979", authors=["Efron, B."], year="1979", title="Bootstrap methods: Another look at the jackknife",
         venue="The Annals of Statistics", details="7(1), 1–26", doi="10.1214/aos/1176344552", type="journal", level="M",
         verified_by="Crossref (earlier audit)", cite="Efron (1979)"),
    dict(key="elkan2001", authors=["Elkan, C."], year="2001", title="The foundations of cost-sensitive learning",
         venue="Proceedings of the Seventeenth International Joint Conference on Artificial Intelligence (IJCAI-01)", details="973–977",
         doi="", type="proceedings", level="M", verified_by="IJCAI proceedings index and BibTeX (ijcai.org/proceedings/2001/133) via web search of the publisher/index record and Crossref, 30 Nov 2026 (primary page unreachable from the build environment)", cite="Elkan (2001)"),
    dict(key="eu2024", authors=["European Parliament and Council of the European Union"], year="2024",
         title="Regulation (EU) 2024/1689 laying down harmonised rules on artificial intelligence (Artificial Intelligence Act)",
         venue="Official Journal of the European Union", details="OJ L, 2024/1689, 12 July 2024", doi="https://eur-lex.europa.eu/eli/reg/2024/1689/oj", type="legal",
         level="M", verified_by="Official source", cite="European Parliament and Council of the European Union (2024)", corporate=True),
    dict(key="fawcett2006", authors=["Fawcett, T."], year="2006", title="An introduction to ROC analysis", venue="Pattern Recognition Letters",
         details="27(8), 861–874", doi="10.1016/j.patrec.2005.10.010", type="journal", level="M", verified_by="Crossref (earlier audit)",
         cite="Fawcett (2006)"),
    dict(key="field2007", authors=["Field, C. A.", "Welsh, A. H."], year="2007", title="Bootstrapping clustered data",
         venue="Journal of the Royal Statistical Society: Series B (Statistical Methodology)", details="69(3), 369–390",
         doi="10.1111/j.1467-9868.2007.00593.x", type="journal", level="M", verified_by="Crossref, 29 Nov 2026", cite="Field and Welsh (2007)"),
    dict(key="gong2026", authors=["Gong, H.", "Samawi, M.", "Medda, F."], year="2026",
         title="Authority–inference separation in agentic finance: Intent-bound control, EVM enforcement, and replayable assurance",
         venue="Systems", details="14(10), 1329", doi="10.3390/systems14101329", type="journal", level="A",
         verified_by="Crossref (earlier audit)", cite="Gong et al. (2026)"),
    dict(key="good2005", authors=["Good, P. I."], year="2005", title="Permutation, parametric and bootstrap tests of hypotheses",
         venue="Springer Series in Statistics", details="3rd edition, Springer, New York", doi="10.1007/b138696", type="book", level="M",
         verified_by="Crossref book record 10.1007/b138696 (title, series, Springer, 2005) and library catalogue records of the 3rd edition (author Good) via web search of the publisher/index record and Crossref, 30 Nov 2026 (primary page unreachable from the build environment)", cite="Good (2005)"),
    dict(key="greshake2023", authors=["Greshake, K.", "Abdelnabi, S.", "Mishra, S.", "Endres, C.", "Holz, T.", "Fritz, M."], year="2023",
         title="Not what you've signed up for: Compromising real-world LLM-integrated applications with indirect prompt injection",
         venue="Proceedings of the 16th ACM Workshop on Artificial Intelligence and Security", details="79–90",
         doi="10.1145/3605764.3623985", type="proceedings", level="M", verified_by="Crossref (earlier audit)", cite="Greshake et al. (2023)"),
    dict(key="guo2017", authors=["Guo, C.", "Pleiss, G.", "Sun, Y.", "Weinberger, K. Q."], year="2017", title="On calibration of modern neural networks",
         venue="Proceedings of the 34th International Conference on Machine Learning", details="PMLR 70, 1321–1330", doi="", type="proceedings",
         level="M", verified_by="PMLR record (PMLR 70:1321–1330) via web search of the publisher/index record and Crossref, 30 Nov 2026 (primary page unreachable from the build environment)", cite="Guo et al. (2017)"),
    dict(key="hevner2004", authors=["Hevner, A. R.", "March, S. T.", "Park, J.", "Ram, S."], year="2004",
         title="Design science in information systems research", venue="MIS Quarterly", details="28(1), 75–106", doi="10.2307/25148625",
         type="journal", level="M", verified_by="Crossref (earlier audit)", cite="Hevner et al. (2004)"),
    dict(key="hines2024", authors=["Hines, K.", "Lopez, G.", "Hall, M.", "Zarfati, F.", "Zunger, Y.", "Kiciman, E."], year="2024",
         title="Defending against indirect prompt injection attacks with spotlighting", venue="arXiv preprint arXiv:2403.14720", details="",
         doi="10.48550/arXiv.2403.14720", type="preprint", level="A", verified_by="Thesis entry", cite="Hines et al. (2024)"),
    dict(key="holm1979", authors=["Holm, S."], year="1979", title="A simple sequentially rejective multiple test procedure",
         venue="Scandinavian Journal of Statistics", details="6(2), 65–70", doi="", type="journal", level="M",
         verified_by="Scand. J. Statist. 6(2), 65–70, confirmed by independent bibliographic records via web search of the publisher/index record and Crossref, 30 Nov 2026 (primary page unreachable from the build environment); the JSTOR DOI is not registered with Crossref, so none is given", cite="Holm (1979)"),
    dict(key="hossain2026", authors=["Hossain, E.", "Nipu, M. M. H.", "Ornee, T. N.", "Rana, R.", "Yousefi, N."], year="2026",
         title="NEXUS: Structured runtime safety for tool-using LLM agent",
         venue="Findings of the Association for Computational Linguistics: IJCNLP-AACL 2026", details="2203–2232",
         doi="10.18653/2026.findings-aacl.112", type="proceedings", level="A+R", verified_by="Crossref (17 Nov 2026)", cite="Hossain et al. (2026)"),
    dict(key="jang2027", authors=["Jang, S.", "Lee, M.", "Shon, T."], year="2027",
         title="Intelligent multilayer defense-in-depth framework for securing local LLMs in air-gapped networks",
         venue="Computers, Materials & Continua", details="90(1), 1–10", doi="10.32604/cmc.2026.090355", type="journal", level="A",
         verified_by="Crossref (issue year 2027)", cite="Jang et al. (2027)"),
    dict(key="jia2025", authors=["Jia, F.", "Wu, T.", "Qin, X.", "Squicciarini, A."], year="2025",
         title="The Task Shield: Enforcing task alignment to defend against indirect prompt injection in LLM agents",
         venue="Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)", details="29680–29697",
         doi="10.18653/v1/2025.acl-long.1435", type="proceedings", level="F", verified_by="OpenAlex; full text read", cite="Jia et al. (2025)"),
    dict(key="kabbinamakki2026", authors=["Kabbinamakki Suresh, A. K.", "Gao, P."], year="2026",
         title="AgentCap: Capability-based runtime authorization for secure LLM agent execution", venue="arXiv preprint arXiv:2611.00729",
         details="", doi="10.48550/arXiv.2611.00729", type="preprint", level="A", verified_by="OpenAlex W7225189193",
         cite="Kabbinamakki Suresh and Gao (2026)"),
    dict(key="kodathala2026", authors=["Kodathala, S. V."], year="2026", title="aiAuthZ: Off-host, identity-bound authorization for AI agents",
         venue="arXiv preprint arXiv:2607.05518", details="", doi="10.48550/arXiv.2607.05518", type="preprint", level="A+R",
         verified_by="Thesis entry; repository read", cite="Kodathala (2026)"),
    dict(key="li2026prism", authors=["Li, F."], year="2026",
         title="OpenClaw PRISM: A zero-fork, defense-in-depth runtime security layer for tool-augmented LLM agents",
         venue="arXiv preprint arXiv:2603.11853", details="", doi="10.48550/arXiv.2603.11853", type="preprint", level="A",
         verified_by="OpenAlex W7135225108", cite="Li (2026)"),
    dict(key="li2025drift", authors=["Li, H.", "Liu, X.", "Chiu, H.-C.", "Li, D.", "Zhang, N.", "Xiao, C."], year="2025",
         title="DRIFT: Dynamic rule-based defense with injection isolation for securing LLM agents",
         venue="Advances in Neural Information Processing Systems 38 (NeurIPS 2025)", details="92825–92853", doi="10.52202/085713-2791",
         type="proceedings", level="A+R", verified_by="Crossref and OpenAlex (26 Nov 2026); third author Hung-Chun Chiu confirmed on the arXiv listing via web search of the publisher/index record and Crossref, 30 Nov 2026 (primary page unreachable from the build environment) (Crossref shows the variant 'CHIU Chun')", cite="Li et al. (2025)"),
    dict(key="li2026toolfence", authors=["Li, Y.", "Cao, Y.", "Xiao, B."], year="2026",
         title="ToolFence: Fine-grained authorization for secure tool-using LLM agents", venue="arXiv preprint arXiv:2609.37196", details="",
         doi="10.48550/arXiv.2609.37196", type="preprint", level="A", verified_by="OpenAlex W7214974942 (3 authors)", cite="Li et al. (2026)"),
    dict(key="ma2026", authors=["Ma, X.", "Xiao, C.", "Yeoh, W.", "Zhang, N.", "Vorobeychik, Y."], year="2026",
         title="ROPE: Routed origin policy enforcement against indirect prompt injection", venue="arXiv preprint arXiv:2608.27496", details="",
         doi="10.48550/arXiv.2608.27496", type="preprint", level="A+R", verified_by="Thesis entry; repository read", cite="Ma et al. (2026)"),
    dict(key="mao2026", authors=["Mao, Q.", "Wang, J.", "Liu, Y.", "Zhu, L.", "Ma, C.", "Yan, J."], year="2026",
         title="SoK: Security of autonomous LLM agents in agentic commerce", venue="arXiv preprint arXiv:2604.15367", details="",
         doi="10.48550/arXiv.2604.15367", type="preprint", level="A", verified_by="Thesis entry", cite="Mao et al. (2026)"),
    dict(key="mcnemar1947", authors=["McNemar, Q."], year="1947",
         title="Note on the sampling error of the difference between correlated proportions or percentages", venue="Psychometrika",
         details="12(2), 153–157", doi="10.1007/BF02295996", type="journal", level="M", verified_by="Crossref, 29 Nov 2026", cite="McNemar (1947)"),
    dict(key="naeini2015", authors=["Naeini, M. P.", "Cooper, G.", "Hauskrecht, M."], year="2015",
         title="Obtaining well calibrated probabilities using Bayesian binning", venue="Proceedings of the AAAI Conference on Artificial Intelligence",
         details="29(1)", doi="10.1609/aaai.v29i1.9602", type="proceedings", level="M", verified_by="Crossref (earlier audit)", cite="Naeini et al. (2015)"),
    dict(key="narisetty2026", authors=["Narisetty, P.", "Kore, S. N. B.", "Kattamanchi, U. K. R.", "Kumarapu, J."], year="2026",
         title="Adaptive evaluation of out-of-band defenses against prompt injection in LLM agents", venue="arXiv preprint arXiv:2606.26479",
         details="", doi="10.48550/arXiv.2606.26479", type="preprint", level="A", verified_by="Thesis entry (DiD edition)", cite="Narisetty et al. (2026)"),
    dict(key="owasp2025", authors=["OWASP Gen AI Security Project"], year="2025", title="LLM01:2025 Prompt injection",
         venue="OWASP Foundation", details="", doi="https://genai.owasp.org/llmrisk/llm01-prompt-injection/", type="web", level="M",
         verified_by="OWASP page title 'LLM01:2025 Prompt Injection' via web search of the publisher/index record and Crossref, 30 Nov 2026 (primary page unreachable from the build environment)", cite="OWASP Gen AI Security Project (2025)", corporate=True),
    dict(key="peffers2007", authors=["Peffers, K.", "Tuunanen, T.", "Rothenberger, M. A.", "Chatterjee, S."], year="2007",
         title="A design science research methodology for information systems research", venue="Journal of Management Information Systems",
         details="24(3), 45–77", doi="10.2753/MIS0742-1222240302", type="journal", level="M", verified_by="Crossref (earlier audit)",
         cite="Peffers et al. (2007)"),
    dict(key="platt2000", authors=["Platt, J. C."], year="2000",
         title="Probabilistic outputs for support vector machines and comparisons to regularized likelihood methods",
         venue="Advances in Large-Margin Classifiers", details="A. J. Smola, P. Bartlett, B. Schölkopf and D. Schuurmans (Eds.), MIT Press, 61–74",
         doi="10.7551/mitpress/1113.003.0008", type="chapter", level="M",
         verified_by="Crossref (registered chapter title 'Probabilities for SV Machines'; printed title not checked)", cite="Platt (2000)"),
    dict(key="schneider2000", authors=["Schneider, F. B."], year="2000", title="Enforceable security policies",
         venue="ACM Transactions on Information and System Security", details="3(1), 30–50", doi="10.1145/353323.353382", type="journal",
         level="M", verified_by="Crossref (earlier audit)", cite="Schneider (2000)"),
    dict(key="shi2026", authors=["Shi, T.", "He, J.", "Wang, Z.", "Li, H.", "Wu, L.", "Guo, W.", "Song, D."], year="2026",
         title="Progent: Securing AI agents with privilege control", venue="arXiv preprint arXiv:2504.11703 (version 3)", details="",
         doi="10.48550/arXiv.2504.11703", type="preprint", level="F+R", verified_by="Full text v3 read; repository read; arXiv abstract page (via web search, 1 Dec 2026): v3 dated 14 May 2026, title and author order as cited", cite="Shi et al. (2026)"),
    dict(key="wang2026authgraph", authors=["Wang, P.", "Li, Y.", "Tian, Y."], year="2026",
         title="Aligning provenance with authorization: A dual-graph defense for LLM agents", venue="arXiv preprint arXiv:2605.26497", details="",
         doi="10.48550/arXiv.2605.26497", type="preprint", level="A", verified_by="OpenAlex W7162542657 (3 authors)", cite="Wang et al. (2026)"),
    dict(key="wang2026farsight", authors=["Wang, M.", "Saxena, N."], year="2026",
         title="Trading agents or market crashers? Dissecting robustness and security failures in academic financial LLM trading schemes",
         venue="arXiv preprint arXiv:2609.19705", details="", doi="10.48550/arXiv.2609.19705", type="preprint", level="A",
         verified_by="OpenAlex W7213587021 (2 authors)", cite="Wang and Saxena (2026)"),
    dict(key="xu2026", authors=["Xu, Z.", "Liu, W.", "Nakayama, H."], year="2026",
         title="CapLite: Prompt-injection defense for small language model agents without model-written security artifacts",
         venue="arXiv preprint arXiv:2611.17115", details="", doi="10.48550/arXiv.2611.17115", type="preprint", level="A",
         verified_by="OpenAlex W7226018652", cite="Xu et al. (2026)"),
    dict(key="yan2026", authors=["Yan, B.", "Zhang, Q.", "Kan, Z.", "Suya, F.", "Wang, S."], year="2026",
         title="PROVISO: Provenance-informed action selection for secure LLM agents", venue="arXiv preprint arXiv:2610.27115", details="",
         doi="10.48550/arXiv.2610.27115", type="preprint", level="F", verified_by="Full text read (11 Nov 2026)", cite="Yan et al. (2026)"),
    dict(key="yang2026", authors=["Yang, T.", "Mi, Z.", "Huang, Y.", "Zhang, G.", "Chen, J.", "Yang, Y.", "Yi, J."], year="2026",
         title="AgentBoundary: Counterfactual evaluation of safety in tool-using LLM agents", venue="arXiv preprint arXiv:2609.33658", details="",
         doi="10.48550/arXiv.2609.33658", type="preprint", level="F", verified_by="Full text read (11 Nov 2026)", cite="Yang et al. (2026)"),
    dict(key="yao2023", authors=["Yao, S.", "Zhao, J.", "Yu, D.", "Du, N.", "Shafran, I.", "Narasimhan, K.", "Cao, Y."], year="2023",
         title="ReAct: Synergizing reasoning and acting in language models",
         venue="The Eleventh International Conference on Learning Representations (ICLR 2023)", details="", doi="", type="proceedings",
         level="M", verified_by="Thesis entry", cite="Yao et al. (2023)"),
    dict(key="zhan2024", authors=["Zhan, Q.", "Liang, Z.", "Ying, Z.", "Kang, D."], year="2024",
         title="InjecAgent: Benchmarking indirect prompt injections in tool-integrated large language model agents",
         venue="Findings of the Association for Computational Linguistics: ACL 2024", details="10471–10506",
         doi="10.18653/v1/2024.findings-acl.624", type="proceedings", level="M", verified_by="Crossref (earlier audit)", cite="Zhan et al. (2024)"),
    dict(key="zhan2025", authors=["Zhan, Q.", "Fang, R.", "Panchal, H. S.", "Kang, D."], year="2025",
         title="Adaptive attacks break defenses against indirect prompt injection attacks on LLM agents",
         venue="Findings of the Association for Computational Linguistics: NAACL 2025", details="7101–7117",
         doi="10.18653/v1/2025.findings-naacl.395", type="proceedings", level="A", verified_by="OpenAlex W4411119880; pages corrected from Crossref (30 Nov 2026)", cite="Zhan et al. (2025)"),
    dict(key="zhang2026a", authors=["Zhang, C.", "Wan, Z.", "Yu, X.", "Wu, J.", "Wen, Q.", "Zhou, P.", "Zhao, W.", "Tsang, I."], year="2026a",
         title="Calibration is not control: Intervention value for LLM-agent oversight", venue="arXiv preprint arXiv:2606.21399", details="",
         doi="10.48550/arXiv.2606.21399", type="preprint", level="F", verified_by="Full text read (11 Nov 2026)", cite="Zhang et al. (2026a)"),
    dict(key="zhang2026b", authors=["Zhang, Y.", "Shen, F.", "Yan, T.", "Zhang, H."], year="2026b",
         title="CASEL: Consequence-aware selective execution for reliable long-horizon tool-using agents",
         venue="arXiv preprint arXiv:2610.36570", details="",
         doi="10.48550/arXiv.2610.36570", type="preprint", level="F",
         verified_by="Full text of preprint arXiv:2610.36570 read (11 Nov 2026); the cited statement was checked only in the preprint, so the preprint is cited. A published CBASE 2026 version exists (Crossref, doi 10.1109/cbase71970.2026.11797251) but was not read", cite="Zhang et al. (2026b)"),
    dict(key="zhang2025", authors=["Zhang, H.", "Huang, J.", "Mei, K.", "Yao, Y.", "Wang, Z.", "Zhan, C.", "Wang, H.", "Zhang, Y."], year="2025",
         title="Agent Security Bench (ASB): Formalizing and benchmarking attacks and defenses in LLM-based agents",
         venue="The Thirteenth International Conference on Learning Representations (ICLR 2025)", details="", doi="10.48550/arXiv.2410.02644",
         type="proceedings", level="A", verified_by="OpenAlex W4403884175", cite="Zhang et al. (2025)"),
    dict(key="zhu2025", authors=["Zhu, K.", "Yang, X.", "Wang, J.", "Guo, W.", "Wang, W. Y."], year="2025",
         title="MELON: Provable defense against indirect prompt injection attacks in AI agents",
         venue="Proceedings of the 42nd International Conference on Machine Learning", details="PMLR 267, 80310–80329",
         doi="https://proceedings.mlr.press/v267/zhu25z.html", type="proceedings", level="F", verified_by="Full text read (11 Nov 2026)",
         cite="Zhu et al. (2025)"),
]


# Submission edition (1 Dec 2026): conference place, required by the guide for conference papers.
# Each place is taken from the conference's own record or proceedings front matter, found by web search on 1 Dec 2026
# (sources listed in FINAL_UNIVERSITY_SUBMISSION/03_Reference_Verification_Report.md, section 3).
PLACES = {"chen2025": "Seattle, WA, USA", "debenedetti2024": "Vancouver, Canada", "debenedetti2026": "Munich, Germany",
          "elkan2001": "Seattle, WA, USA", "greshake2023": "Copenhagen, Denmark", "guo2017": "Sydney, Australia",
          "hossain2026": "Hengqin, China", "jia2025": "Vienna, Austria", "li2025drift": "San Diego, CA, USA",
          "naeini2015": "Austin, TX, USA", "yao2023": "Kigali, Rwanda", "zhan2024": "Bangkok, Thailand",
          "zhan2025": "Albuquerque, NM, USA", "zhang2025": "Singapore", "zhu2025": "Vancouver, Canada"}
for _r in REFS:
    if _r["key"] in PLACES:
        _r["place"] = PLACES[_r["key"]]


def authors_str(a):
    if len(a) == 1:
        return a[0]
    if len(a) == 2:
        return f"{a[0]} and {a[1]}"
    return ", ".join(a[:-1]) + ", and " + a[-1]


def entry(r):
    a = authors_str(r["authors"])
    if not a.endswith("."):
        a += "."
    s = f"{a} ({r['year']}). {r['title']}, **{r['venue']}**"
    if r.get("place"):
        s += f", {r['place']}"
    if r["details"]:
        s += f", {r['details']}"
    s += "."
    if r["doi"]:
        s += f" {r['doi'] if r['doi'].startswith('http') else 'https://doi.org/' + r['doi']}"
    return s


def sortkey(r):
    import unicodedata
    k = r.get("sortkey") or r["authors"][0]
    k = "".join(c for c in unicodedata.normalize("NFKD", k) if not unicodedata.combining(c)).lower()
    return (k, r["year"])


def markdown():
    out = []
    for r in sorted(REFS, key=sortkey):
        out.append('::: {custom-style="Reference"}\n' + entry(r) + "\n:::\n")
    return "\n".join(out)


if __name__ == "__main__":
    import os
    p = os.path.join(os.path.dirname(__file__), "..", "src", "references.md")
    open(p, "w", encoding="utf-8").write(markdown())
    print(len(REFS), "references")
