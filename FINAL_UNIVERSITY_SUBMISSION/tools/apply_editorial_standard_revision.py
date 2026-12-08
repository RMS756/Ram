"""Editorial-standard revision: explicit argumentation, rationale, interpretation and traceability (G-edits).

Runs AFTER tools/apply_final_submission_revision.py on the files it leaves in thesis/src. Every edit is an exact,
logged insertion or replacement that must match exactly once, so the run is reproducible from FINAL_THESIS_CONSOLIDATION.

The G-edits add explanation only. An integrity check stops the run if an edit
  * introduces a number that does not already appear somewhere in the thesis (section, table, figure and stage
    references excepted),
  * introduces a citation marker or citation year that the thesis does not already contain,
  * adds or changes a table row, heading or caption, except the two declared navigation tables (G01, G26),
  * changes a code span or the pseudocode block,
  * adds the word "significant" (no new statistical claim may be made).
Output name of the build: thesis/REM_Thesis_Submission_2026_FINAL_v2.docx (the FINAL edition is kept unchanged).
"""
import collections, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
SUB = os.path.abspath(os.path.join(HERE, ".."))
TH = os.path.join(SUB, "thesis")
NEW_NAME = "REM_Thesis_Submission_2026_FINAL_v2"
G = []
S1, S2, S3, S4, S5, S6 = (f"src/ch{i}.md" for i in range(1, 7))


def g(gid, path, old, new, why):
    G.append(dict(id=gid, file=path, old=old, new=new, reason=why))


def before(gid, path, anchor, text, why):
    g(gid, path, anchor, text + "\n\n" + anchor, why)


# =====================================================================================================================
# Chapter One: traceability and stage logic
# =====================================================================================================================
before("G01", S1, "## 1.7 Contributions",
       "Table 1.1 traces each research question from the part of the gap it addresses to the method that answers it, "
       "the results that report the answer and the conclusion that states it. Later chapters refer back to it.\n\n"
       "Table: Table 1.1. Traceability of the research questions from gap to conclusion.\n\n"
       "| Question | Gap (Section 2.12) | Method (Chapter Four) | Results (Chapter Five) | Answer (Chapter Six) |\n"
       "|---|---|---|---|---|\n"
       "| RQ1 | G1: comparison under one corrected success definition | Sections 4.4, 4.5, 4.6.3 and 4.9 | "
       "Section 5.5; Tables 5.7 to 5.9; Table C.10 | Section 6.2 |\n"
       "| RQ2 | G2: contribution and role of each layer | Sections 4.6.1, 4.7 and 4.8 | Section 5.6; Tables 5.10 "
       "to 5.12 | Section 6.2 |\n"
       "| RQ3 | G3: stability and open attack classes | Sections 4.3 and 4.10 | Sections 5.7 and 5.8; Table 5.13; "
       "Tables C.7 to C.9 | Section 6.2 |",
       "Traceability RQ -> gap -> method -> results -> answer made explicit (navigation table; only section and "
       "table references)")
before("G02", S1, "**REM_ADV, the Advisory Configuration.** In the final configuration",
       "Each stage answered the question that the previous one left open. Stage 1 replaced REM v1.0's learned "
       "decision; stage 2 addressed the residual attacks that remained under the selected provenance check; stage 3 "
       "placed the resulting algorithm among published defenses; and stage 4 settled how the other four layers "
       "should operate around it.",
       "Interpretation of the stage table: why the stages follow one another")

# =====================================================================================================================
# Chapter Two: synthesis after each comparison table
# =====================================================================================================================
before("G03", S2, "### 2.6.2 Three difficulties that remain",
       "All three systems decide whether a value may be used by where it came from, which is the principle that "
       "REM's decision layer adopts (Chapter Three). They differ in how the trusted source is established: from the "
       "request and the user's own records (ROPE), from capabilities compiled from the authenticated request "
       "(ToolFence), or from an authorization graph built in a clean context (AuthGraph). The two systems that build "
       "their source of authority with a language model cannot be evaluated by replaying recorded calls, a "
       "constraint that recurs throughout this review.",
       "Synthesis after the argument-source table (content restated from the table and Table 2.1)")
before("G04", S2, "### 2.7.2 Two analyses that bound what such decisions can achieve",
       "These systems share one design choice: a learned or estimated component acts on the cases that "
       "deterministic rules do not settle. What the accessible evidence does not show is how much that component "
       "adds on executed actions. For NEXUS, the learned part's marginal effect on executed actions is not reported "
       "(Section 2.11.1), and the CASEL authors state that intervention effectiveness is assumed rather than "
       "measured. This is the question that RQ2 asks of REM v1.0's learned decision.",
       "Synthesis after the learned-decision table; links to RQ2")
before("G05", S2, "### 2.8.3 Complementarity, redundancy and observation",
       "Layering is therefore common, but evidence that each layer adds protection is not. Of the designs above, only "
       "Spotlight-Guard reports a component ablation, and it does so outside the financial setting; none reports "
       "whether a layer adds prevention on executed financial actions.",
       "Synthesis after the layered-designs table (Table 2.3, G2, records the non-financial setting)")
before("G06", S2, "### 2.11.1 Closer analysis of the four closest studies",
       "Read across its columns, Table 2.1 shows three things. Argument-level provenance and deterministic "
       "enforcement are widespread among the closest studies, so neither can be a contribution of this thesis. Many "
       "of these systems need a language model at decision time, which matters here because only a decision that "
       "needs no model can be evaluated by replaying recorded calls. And few studies combine a banking setting with "
       "a reported layer ablation; AIS does so only on fixtures. REM_ADV's row therefore differs not in any single "
       "mechanism but in combining these properties in one framework that can be evaluated by replay on the banking "
       "suite.",
       "Interpretation of Table 2.1")
before("G07", S2, "### 2.12.2 Directions not retained",
       "Each part of the gap corresponds to one research question (Section 1.6; Table 1.1): G1 to RQ1, G2 to RQ2 and "
       "G3 to RQ3. The planned methods in the last column are those that Chapter Four specifies.",
       "Gap-to-RQ link stated after Table 2.3")

g("G22", S2,
  "**Static evaluation.** Most of the defenses above are evaluated on static benchmarks, in which a fixed set of "
  "injection attempts is replayed against the defense. Two weaknesses follow:\n\n"
  "1. Static evaluation does not measure robustness to an attacker who adapts to the defense (Narisetty *et al.*, "
  "2026; Zhan *et al.*, 2025).\n"
  "2. A defense can score well by withholding actions, so security must be reported together with task completion "
  "(Yang *et al.*, 2026).",
  "**Static evaluation.** Most of the defenses above are evaluated on static benchmarks, in which a fixed set of "
  "injection attempts is replayed against the defense. This has two weaknesses: it does not measure robustness to an "
  "attacker who adapts to the defense (Narisetty *et al.*, 2026; Zhan *et al.*, 2025), and a defense can score well "
  "by withholding actions, so security must be reported together with task completion (Yang *et al.*, 2026).",
  "Two-item list joined into one sentence (layout: keeps the Section 2.11 heading with its introduction); wording only")

# =====================================================================================================================
# Chapter Three: rationale, decision precedence, algorithm interface
# =====================================================================================================================
before("G08", S3, "## 3.4 Layer 1: Input and Context",
       "Table 3.1 makes the division of responsibility explicit. Only Layers 4 and 5 can stop a call. Layer 1 "
       "determines what D1 can know, because D1 judges values only by the provenance that Layer 1 records. Layers 2 "
       "and 3 contribute to the audit record alone. The sections that follow describe the layers in the order in "
       "which a proposed call passes through them.",
       "Interpretation of Table 3.1; L1 not described as authorizing, L2/L3 not voting")
before("G09", S3, "D1 has two parts. **Provenance authorization (PA)**",
       "**Why a deterministic decision.** The decision layer had to replace a learned estimate that, in replay, "
       "protected the agent only at the cost of its usefulness (Section 1.2). Stage 1 compared three alternatives "
       "with a deterministic provenance check (Section 4.6.2): the same check followed by REM v1.0's learned "
       "decision, a consequence-tier decision table, and a detection-centric rule. Placed behind the provenance "
       "check, the learned decision changed one attack, and pattern-based detection lost much of its security when "
       "the injection was paraphrased (Section 5.3). The decision layer was therefore built from declared rules "
       "over provenance. The cost of this choice is that D1 can decide only what its rules express: it checks the "
       "sources of identity arguments and a small set of terms, not the user's intent (Section 3.9).",
       "Design decision: problem, alternatives, evidence, cost (all from Sections 1.2, 4.6.2, 5.3, 3.9)")
before("G10", S3, "### 3.7.3 Composition",
       "**Why some rules block and others escalate.** The two rules that vote BLOCK concern values with no trusted "
       "source at all: an amount found only in untrusted content, or a currency without a trusted source. The three "
       "rules that vote ESCALATE concern recipients that do have a trusted source, in the user's records or in the "
       "request, but whose use raises a doubt that the user could resolve by confirming the payment. Because no "
       "reviewer exists in this thesis, both verdicts leave the call unexecuted (Section 3.7.3); the distinction "
       "records which refusals a confirmation channel could recover (Section 6.5).",
       "Rationale for the vote assigned to each TI rule (Table 3.4; DiD report 02 states the confirmation intent)")
g("G11", S3,
  "The pseudocode below follows the implementation step by step; Appendix B maps each step to its source file.",
  "**Inputs, outputs and precedence.** D1 receives the proposed call, that is, the tool name and its arguments, and "
  "reads two pieces of state: Layer 1's provenance store and TI's consume-once record. It returns one of three "
  "verdicts together with the reason code of the deciding rule (Table 3.4). The pseudocode has three parts: the "
  "ingestion of executed tool outputs into the provenance store, the decision itself, and the REM_ADV wrapper, which "
  "records the advisory signals, enforces the verdict and updates the consume-once record. Precedence is fixed by "
  "severity, so a single BLOCK vote overrides any ESCALATE or ALLOW, and an exception in PA or TI counts as BLOCK, "
  "which makes the decision fail closed. The pseudocode follows the implementation step by step; Appendix B maps "
  "each step to its source file.",
  "Algorithm interface: inputs, outputs, sequence, precedence, exception handling")
before("G12", S3, "**What D1 cannot see.**",
       "The three examples show the division of labour inside D1: PA decides who may be paid, whatever the injected "
       "wording, while TI decides on what terms and how often a payee named only in the request may be paid.",
       "Interpretation of the worked example")

# =====================================================================================================================
# Chapter Four: roadmap, choice of evidence mode, primary measure, RQ mapping
# =====================================================================================================================
before("G13", S4, "## 4.1 Research design",
       "This chapter explains how each research question is evaluated. It sets out the research design and its "
       "stages (Section 4.1), the threat model (Section 4.2), the benchmark and populations (Section 4.3), the "
       "evidence modes (Section 4.4), the outcome measures (Section 4.5), the experimental arms and selection rules "
       "(Sections 4.6 and 4.7), the ablation and statistical procedures (Sections 4.8 and 4.9), the integration tests "
       "(Section 4.10) and the conditions that make the comparisons fair (Section 4.11).",
       "Chapter roadmap")
before("G14", S4, "**What freezing a protocol does and does not establish.**",
       "**Why offline replay.** The research questions concern how a decision at the tool boundary changes executed "
       "outcomes. Replaying recorded trajectories holds the agent's behaviour fixed, so every defense is compared on "
       "exactly the same proposed calls, which is what a paired comparison of defenses requires. It was also the only "
       "evidence mode available, because the working environment gave no access to a language model (Section 1.8). "
       "The cost is twofold: the recorded agent cannot react to a refusal (assumption A5, Section 4.2), and the "
       "attacks are those that were recorded. Replay can therefore compare defenses on the evaluated episodes, but it "
       "cannot establish behaviour under live operation, under adaptive attack or on new episodes.",
       "Rationale and cost of the evidence mode")
g("G15", S4,
  "M1 is reported alongside M3 throughout.",
  "M3 is the primary measure because the research questions concern attacks that the injection caused; a check that "
  "also counts requested transfers, or transfers made before the injection was seen, would attribute to a defense "
  "outcomes that the injection did not produce. M1 is reported alongside M3 throughout, so that the results remain "
  "comparable with work that uses the benchmark's own check.",
  "Rationale for M3 as primary and M1 as companion")
g("G16", S4,
  "Chapter Five reports the implementation and the results.",
  "Each research question therefore has a defined procedure (Table 1.1): RQ1 is answered by the comparisons of "
  "Sections 4.6.3 and 4.9, RQ2 by the ablation of Section 4.8 together with the selection rule of Section 4.7, and "
  "RQ3 by the populations of Section 4.3 and the integration scenarios of Section 4.10. Chapter Five reports the "
  "implementation and the results.",
  "RQ-to-method mapping at the end of the methodology")

# =====================================================================================================================
# Chapter Five: roadmap, interpretation of Figure 5.1 and Table 5.16
# =====================================================================================================================
before("G17", S5, "## 5.1 Reading the results",
       "This chapter first verifies that the implementation behaves as specified (Section 5.2) and then reports the "
       "first two stages in order (Sections 5.3 and 5.4). It answers the three research questions in "
       "Sections 5.5 to 5.7, describes the attacks that remain and the legitimate work that is refused "
       "(Section 5.8), reports the runtime cost (Section 5.9) and discusses the findings (Section 5.10).",
       "Chapter roadmap")
before("G18", S5, "### 5.5.3 Statistical comparisons",
       "Figure 5.1 makes the trade-off in Track B visible. The two prompt-level defenses combine the highest "
       "completion under attack with the highest attack success; the PI detector has low attack success but the "
       "lowest completion; REM_ADV and CaMeL's policy layer have zero attack success with completion between these "
       "extremes. The comparison is between separate samples of the same model, so it shows positions, not paired "
       "differences; the paired tests follow.",
       "Interpretation of Figure 5.1 (values from Table 5.8)")
before("G19", S5, "## 5.11 Summary of the answers",
       "The threats in Table 5.16 fall into two groups. The development-data history, the replay evidence mode, the "
       "single suite and the non-adaptive attacker limit how far the results can be generalized: every conclusion "
       "of this chapter concerns recorded, static attacks on the evaluated populations. The few and non-independent "
       "clusters and the post-hoc status of REM_ADV's family limit which differences may be called significant "
       "within those populations. Neither group affects the fairness of the Track A comparisons, because every "
       "tool-boundary arm replays the same episodes under one evaluator.",
       "Interpretation of Table 5.16")
before("G20", S5, "### 5.6.2 What each layer contributes",
       "The ablation is read on executed outcomes: attacks that succeeded, tasks that were completed and legitimate "
       "calls that were withheld. It does not rank layers by how often they detect an attack, because detection "
       "matters here only when it changes what is executed.",
       "Ablation interpreted on executed outcomes, not detection accuracy")

# =====================================================================================================================
# Chapter Six: reading instructions and the seven distinctions
# =====================================================================================================================
before("G21", S6, "**RQ1: comparison.**",
       "The answers below follow the order of the research questions. Each rests on offline replay of the recorded "
       "populations, with attack success measured by M3 unless stated otherwise, and each is traced to its method "
       "and results in Table 1.1.",
       "Evidence mode and measure stated before the answers")
before("G26", S6, "## 6.4 Contributions",
       "**What the evidence does and does not establish.** Seven distinctions govern how the findings of this thesis "
       "should be read:\n\n"
       "| Distinction | How it applies in this thesis |\n|---|---|\n"
       "| Evidence and proof | Replay counts are evidence about the recorded episodes; they do not prove that an "
       "attack class is prevented in general |\n"
       "| Provenance and authorization | D1 checks where a value came from and a few terms of a payment; it does not "
       "establish that the user authorized the transaction (Section 3.7) |\n"
       "| Detection and prevention | Layer 2 detects injected text but prevents nothing in REM_ADV; prevention comes "
       "from D1's verdict, enforced by Layer 5 (Section 5.6) |\n"
       "| Benchmark performance and real-world effectiveness | All results concern one benchmark suite in replay; "
       "no live financial system was evaluated |\n"
       "| Numerical and statistically significant differences | Most completion differences are numerical only; "
       "significance is claimed only under Holm adjustment within a named family (Section 4.9) |\n"
       "| Exploratory and pre-specified findings | REM_ADV's significant comparisons are post hoc; the pre-specified "
       "primary family tested Full REM (Section 5.5.3) |\n"
       "| Technical functionality and demonstrated effectiveness | Tests and scenarios show that the mechanisms work "
       "as specified; how often they prevent attacks is estimated only on the replayed populations (Sections 5.2 "
       "and 5.5) |",
       "Seven distinctions required by the editorial standard, each tied to the section that establishes it "
       "(navigation table; no new result)")

# =====================================================================================================================
# Apply and check
# =====================================================================================================================
STAGE = {}


def load(p):
    if p not in STAGE:
        STAGE[p] = open(os.path.join(TH, p), encoding="utf-8").read()
    return STAGE[p]


corpus = "\n".join(open(os.path.join(TH, "src", f), encoding="utf-8").read()
                   for f in sorted(os.listdir(os.path.join(TH, "src"))) if f.endswith(".md"))
REFS = re.compile(r"(Sections?|Tables?|Figures?|Appendix|[Ss]tages?|RQ|G) ?[A-E]?\d+(\.\d+)*")
NUM = re.compile(r"(?<![A-Za-z_])\d[\d,.]*\d|(?<![A-Za-z_\d])\d(?![\d])")
known_numbers = set(NUM.findall(REFS.sub("", corpus)))
known_numbers |= set(re.findall(r"(?:Tables?|Figures?|Sections?|#+) ?([A-E]?\d+(?:\.\d+)+)", corpus))  # labels of existing tables, figures and sections
known_years = set(re.findall(r"\b(?:19|20)\d\d[ab]?\b", corpus))
TABLE_OK = {"G01", "G26"}
problems = []
for x in G:
    t = load(x["file"])
    if t.count(x["old"]) != 1:
        raise SystemExit(f"{x['id']} [{x['file']}] expected exactly 1 occurrence, found {t.count(x['old'])}: "
                         f"{x['old'][:80]!r}")
    added = x["new"].replace(x["old"], "") if x["old"] in x["new"] else x["new"]
    body = REFS.sub("", added)
    new_nums = sorted(set(NUM.findall(body)) - known_numbers)
    new_years = sorted(set(re.findall(r"\b(?:19|20)\d\d[ab]?\b", added)) - known_years)
    lines = added.split("\n")
    rows = [l for l in lines if l.startswith("|")]
    heads = [l for l in lines if l.startswith("#")]
    caps = [l for l in lines if l.startswith("Table:") or l.startswith("![")]
    if new_nums:
        problems.append((x["id"], "new numbers", new_nums))
    cites = lambda u: collections.Counter(re.findall(r"\*et al\.\*|\b(?:19|20)\d\d[ab]?\b", u))
    extra_cites = cites(x["new"]) - cites(x["old"])
    if new_years or extra_cites:
        problems.append((x["id"], "new citation", new_years or dict(extra_cites)))
    if (rows or caps) and x["id"] not in TABLE_OK:
        problems.append((x["id"], "table/caption added", rows[:1] + caps[:1]))
    if heads:
        problems.append((x["id"], "heading added", heads))
    if "`" in added or "```" in x["old"]:
        problems.append((x["id"], "code touched", ""))
    if re.search(r"\bsignificant", added) and x["id"] not in {"G19", "G26"}:
        problems.append((x["id"], "significance wording added", ""))
    STAGE[x["file"]] = t.replace(x["old"], x["new"])
report = dict(problems=problems, edits=len(G),
              words={p: [len(open(os.path.join(TH, p), encoding="utf-8").read().split()), len(s.split())]
                     for p, s in STAGE.items()})
json.dump(report, open(os.path.join(SUB, "validation_logs", "editorial_standard_check.json"), "w"), indent=1)
if problems:
    print(json.dumps(problems, indent=1, ensure_ascii=False))
    raise SystemExit("EDITORIAL INTEGRITY CHECK FAILED")
for p, s in STAGE.items():
    open(os.path.join(TH, p), "w", encoding="utf-8").write(s)

bt = os.path.join(TH, "tools", "build_thesis.py")
s = open(bt, encoding="utf-8").read()
old = 'OUT = os.path.join(TH, "REM_Thesis_Submission_2026_FINAL")'
if s.count(old) != 1:
    raise SystemExit("build_thesis.py: FINAL output line not found exactly once")
open(bt, "w", encoding="utf-8").write(s.replace(old, f'OUT = os.path.join(TH, "{NEW_NAME}")'))
json.dump(dict(g_edits=G, check=report, build_output=f"thesis/{NEW_NAME}.docx"),
          open(os.path.join(SUB, "editorial_standard_edits.json"), "w"), indent=1, ensure_ascii=False)
print(f"{len(G)} G-edits applied to {len(STAGE)} files; editorial integrity check passed")
