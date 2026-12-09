"""Supervisor revision of 6 December 2026 (S-edits): FINAL_v2 -> FINAL_v3.

Runs AFTER tools/apply_editorial_standard_revision.py on the files it leaves in thesis/. It implements the notes of the
supervisor's page-by-page review meeting (notes report on branch claude/rem-thesis-revision-r2-j1px4f, IDs G1-G13,
A1-A3, C1-x ... C6-x, R-1, R-2; resolved in the student's instructions of 9 December 2026).

Two kinds of change are logged to FINAL_UNIVERSITY_SUBMISSION/supervisor_revision_edits.json:
  * explicit S-edits (tools/supervisor_revision/s_*.py): exact replacements that must match exactly `count` times;
  * passes, applied after the explicit edits and logged item by item: bold run-in labels (G2), list-item labels (G2),
    captions and table notes (G5, G6), removal of evidence annotations inside citations (G13), renumbering of tables
    (G5) and of the Chapter Five sections (C5-3), and American spelling (G1).

Integrity guard (explicit edits and abstracts): the run stops if an edit introduces a number that does not already
appear in the thesis (section, table, figure, algorithm, stage, RQ and gap labels excepted), introduces an
(author, year) citation that the thesis does not already contain, adds or changes a code span, changes the pseudocode
body, or adds the word "significant".

usage: python3 tools/apply_supervisor_revision_2026_12_06.py            (main run, before make_appendix_c.py)
       python3 tools/apply_supervisor_revision_2026_12_06.py --post-appendix   (after make_appendix_c.py)
Output name of the build: thesis/REM_Thesis_Submission_2026_FINAL_v3.docx (FINAL and FINAL_v2 are kept unchanged).
"""
import collections, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SUB = os.path.abspath(os.path.join(HERE, ".."))
TH = os.path.join(SUB, "thesis")
NEW_NAME = "REM_Thesis_Submission_2026_FINAL_v3"
LOG = os.path.join(SUB, "supervisor_revision_edits.json")
CHAPS = [f"src/ch{i}.md" for i in range(1, 7)]
APX = "tools/appendices_template.md"

# ------------------------------------------------------------------------------------------------ shared rules
SPELL = {  # G1: British -> American (whole words, case-preserving); exceptions: reference titles, code, "Acknowledgement"
    "analysed": "analyzed", "analyse": "analyze", "analysing": "analyzing",
    "behaviour": "behavior", "behaviours": "behaviors", "behavioural": "behavioral", "behaviourally": "behaviorally",
    "canonicalisation": "canonicalization", "characterised": "characterized", "characterise": "characterize",
    "maximise": "maximize", "minimise": "minimize", "minimises": "minimizes", "minimising": "minimizing",
    "normalised": "normalized", "optimised": "optimized", "organisation": "organization", "organise": "organize",
    "organises": "organizes", "recognise": "recognize", "recognised": "recognized", "recognises": "recognizes",
    "summarise": "summarize", "summarised": "summarized", "summarises": "summarizes", "labelled": "labeled",
    "labelling": "labeling", "labour": "labor", "favour": "favor", "favours": "favors", "catalogue": "catalog",
    "modelled": "modeled", "modelling": "modeling", "towards": "toward", "generalise": "generalize",
    "generalised": "generalized", "prioritise": "prioritize", "formalise": "formalize", "formalises": "formalizes",
    "centre": "center", "colour": "color", "judgement": "judgment", "whilst": "while", "amongst": "among",
}
SPELL_FILES = CHAPS + [APX, "front/abbreviations.md"]
NUM = re.compile(r"(?<![A-Za-z_])\d[\d,.]*\d|(?<![A-Za-z_\d])\d(?![\d])")
LABELS = re.compile(r"\{t:[a-z0-9]+\}|(Sections?|Tables?|Figures?|Algorithm|Appendix|[Ss]tages?|RQ|G|A|Objectives?)"
                    r" ?[A-E]?\d+(\.\d+)*")
CITE = re.compile(r"([A-Z][^\s(),;*]+)(?: \*et al\.\*)?(?:, | \()((?:19|20)\d\d[ab]?)\b")

STAGE = {}


def load(p):
    if p not in STAGE:
        STAGE[p] = open(os.path.join(TH, p), encoding="utf-8").read()
    return STAGE[p]


def nums(t):
    t = re.sub(r"^#+ [\d.]+ ", "", t, flags=re.M)          # section numbers of headings are labels
    return {n.replace(",", "") for n in NUM.findall(LABELS.sub(" ", t))}


def spans(t):
    return collections.Counter(re.findall(r"`[^`\n]+`", t))


# ================================================================================================= post-appendix mode
def caption_and_note(cap):
    """Generic G6 rule: 'Title (explanation).' -> ('Title', 'Explanation.'); a trailing period is dropped."""
    cap = cap.strip()
    m = re.match(r"^(.*?) \(([^()]*(?:\([^()]*\)[^()]*)*)\)\.?$", cap)
    if m and len(m.group(2)) > 0:
        note = m.group(2).strip()
        return m.group(1).rstrip("."), note[0].upper() + note[1:] + ("" if note.endswith(".") else ".")
    return cap.rstrip("."), None


def table_end(L, i):
    j = i + 1
    while j < len(L) and not L[j].startswith("|"):
        j += 1
    while j < len(L) and L[j].startswith("|"):
        j += 1
    return j


def normalize_captions(text, spec, log, where):
    L = text.split("\n")
    out, i = [], 0
    pending = {}
    for i, l in enumerate(L):
        m = re.match(r"^Table: Table ((?:[A-E]|\d+)\.\d+|\{t:[a-z0-9]+\})(\.?) (.*)$", l)
        if m and m.group(2) == ".":
            num, rest = m.group(1), m.group(3)
            title, note = spec.get(num, (None, None)) if num in spec else caption_and_note(rest)
            if num in spec and title is None:
                title, note = caption_and_note(rest)
            L[i] = f"Table: Table {num} {title}"
            if note:
                pending[table_end(L, i)] = note
            log.append(dict(pass_="caption", file=where, item=f"Table {num}", old=l, new=L[i], note=note))
    for i, l in enumerate(L):
        if i in pending:
            note = pending[i]
            out.append("")
            out.append("Note: " + note)
        out.append(l)
    if len(L) in pending:
        out += ["", "Note: " + pending[len(L)]]
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out))


if "--post-appendix" in sys.argv:
    p = os.path.join(TH, "src", "appendices.md")
    log = []
    t = normalize_captions(open(p, encoding="utf-8").read(),
                           {"C.4": ("Effect of the corrected success measure on the undefended replay (B0)", None)},
                           log, "src/appendices.md")
    for b, a in SPELL.items():          # G1 on the generated part as well (code spans untouched)
        t = re.sub(r"(`[^`]*`)|\b(%s)\b" % b, lambda m: m.group(1) or (a if m.group(2).islower() else a.capitalize()), t)
        t = re.sub(r"(`[^`]*`)|\b(%s)\b" % b.capitalize(), lambda m: m.group(1) or a.capitalize(), t)
    open(p, "w", encoding="utf-8").write(t)
    d = json.load(open(LOG, encoding="utf-8"))
    d["post_appendix"] = log
    json.dump(d, open(LOG, "w"), indent=1, ensure_ascii=False)
    print(f"post-appendix: {len(log)} captions normalized in src/appendices.md")
    sys.exit(0)

# ================================================================================================= main run
sys.path.insert(0, os.path.join(HERE, "supervisor_revision"))
import sr_core  # noqa: E402
import s_ch1, s_ch2, s_ch3, s_ch4, s_ch5, s_ch6_apx_front  # noqa: E402,F401

corpus = "\n".join(load(p) for p in CHAPS + [APX, "front/abstract_en.md"])
KNOWN_NUMS = nums(corpus)
KNOWN_CITES = set(CITE.findall(corpus))
CODE_BEFORE = re.findall(r"```.*?```", load("src/ch3.md"), re.S)
problems, passlog = [], []

# ------------------------------------------------------------------------------- 1. explicit S-edits with the guard
for x in sr_core.EDITS:
    t = load(x["file"])
    if t.count(x["old"]) != x["count"]:
        raise SystemExit(f"{x['id']} ({x['note']}) [{x['file']}] expected {x['count']} occurrence(s), found "
                         f"{t.count(x['old'])}: {x['old'][:90]!r}")
    if x["old"] == x["new"]:
        raise SystemExit(f"{x['id']}: no-op edit")
    new_nums = sorted(nums(x["new"]) - nums(x["old"]) - KNOWN_NUMS)
    new_cites = sorted(set(CITE.findall(x["new"])) - KNOWN_CITES)
    if new_nums:
        problems.append((x["id"], "new number", new_nums))
    if new_cites:
        problems.append((x["id"], "new citation", new_cites))
    if spans(x["new"]) - spans(x["old"]):
        problems.append((x["id"], "code span added or changed", list((spans(x["new"]) - spans(x["old"])).keys())))
    if len(re.findall(r"\bsignificant", x["new"])) > len(re.findall(r"\bsignificant", x["old"])):
        problems.append((x["id"], "significance wording added", ""))
    STAGE[x["file"]] = t.replace(x["old"], x["new"])

# ------------------------------------------------------------------------------- 2. abstracts (whole-file, A2/A3)
ABS = []
for name, draft in [("abstract_en.md", "abstract_en_v3.md"), ("abstract_ar.md", "abstract_ar_v3.md")]:
    old, new = load("front/" + name), open(os.path.join(HERE, "abstracts", draft), encoding="utf-8").read()
    n = sorted(nums(new) - KNOWN_NUMS)
    if n:
        problems.append((name, "new number in abstract", n))
    STAGE["front/" + name] = new
    ABS.append(dict(file="front/" + name, source=f"tools/abstracts/{draft}", old=old, new=new, notes="A2, A3"))

if problems:
    print(json.dumps(problems, indent=1, ensure_ascii=False))
    raise SystemExit("SUPERVISOR-REVISION INTEGRITY GUARD FAILED")

# ------------------------------------------------------------------------------- 3. G2: paragraph run-in labels
RUNIN = {  # label -> 'drop' (option c) | 'plain' (option b: sentence kept, bold removed)
    "The negative evaluation.": "drop", "Search.": "drop", "How evidence levels are used.": "drop",
    "Which works are cited.": "drop", "Origin of the threat.": "drop", "Benchmarks.": "drop",
    "Design principles.": "drop", "Reference monitors.": "drop", "Defense in depth.": "drop",
    "The cost of enforcing a layer.": "drop", "The financial setting.": "drop", "What these studies share.": "drop",
    "Static evaluation.": "drop", "Statistical structure of agent benchmarks.": "drop", "Baselines.": "drop",
    "Success definitions.": "drop", "Other configurations.": "drop", "Canonical matching.": "drop",
    "Layer 1's place on the enforcement path.": "drop", "What Layer 3 is.": "drop", "What the names mean.": "drop",
    "Origin.": "drop", "Request-only payee.": "drop", "State.": "drop", "Faults.": "drop",
    "Verdict semantics.": "drop", "The defect.": "drop", "A second issue concerns attribution.": "plain",
    "Attributable calls.": "drop", "Validity rule.": "drop", "How Track B is evaluated.": "drop", "Caveat.": "drop",
    "Reference arm.": "drop", "Monitoring.": "drop", "Experimental units and clustering.": "drop",
    "Terminology.": "drop", "Resolution.": "drop", "Purpose.": "drop", "REM_ADV run.": "drop", "Benchmark.": "drop",
    "Code.": "drop", "Freeze.": "drop", "What was added.": "drop",
    "First, enforcing L2 and L3 buys no security on this evidence.": "plain",
    "Second, enforcing them is costly in the point estimates.": "plain",
    "Third, keeping them as observers preserves evidence that D1 does not compute.": "plain",
    "No new equations.": "drop", "Further detail.": "drop",
}
RUNIN_RE = re.compile(r"^\*\*([^*\n]+?\.)\*\* ?", re.M)
for p in CHAPS + [APX]:
    t = load(p)

    def fix(m, p=p):
        lab = m.group(1)
        if lab not in RUNIN:
            raise SystemExit(f"G2 pass: no decision recorded for run-in label {lab!r} in {p}")
        act = RUNIN[lab]
        passlog.append(dict(pass_="G2 run-in", file=p, label=lab, action="deleted (option c)" if act == "drop"
                            else "merged as a plain sentence (option b)"))
        return "" if act == "drop" else lab + " "
    STAGE[p] = RUNIN_RE.sub(fix, t)

# ------------------------------------------------------------------------------- 4. G2: list-item labels "**X.**"
LIST_RE = re.compile(r"^(\s*(?:[-*]|\d+\.)\s+)\*\*([^*\n]+?)\.\*\*(.*)$", re.M)
for p in CHAPS + [APX]:
    def lfix(m, p=p):
        lead, lab, rest = m.groups()
        if rest.strip():
            passlog.append(dict(pass_="G2 list label", file=p, label=lab + ".", action="label with colon (option a)"))
            return f"{lead}**{lab}:**{rest}"
        passlog.append(dict(pass_="G2 list label", file=p, label=lab + ".", action="bold removed, sentence kept"))
        return f"{lead}{lab}."
    STAGE[p] = LIST_RE.sub(lfix, load(p))

# ------------------------------------------------------------------------------- 5. G6: captions and table notes
CAPS = {  # old number -> (title, note); note None = no note. Titles are short; explanations go to the note.
    "2.1": ("Mechanisms of related studies", None),            # note taken from the parenthetical (generic rule)
    "2.3": ("Research gap summary", None),
    "3.2": ("The four indicators of Layer 3", "The indicators and their conditions are those defined in REM v1.0."),
    "3.3": ("State-changing tools", None),
    "3.5": ("Enforcement semantics of Layer 5", "Enforcement is step-level: each verdict applies to the current call "
            "only."),
    "5.3": ("Integration scenarios under REM_ADV", "Execution is checked in the post-execution environment."),
    "5.5": ("Stage 1 on EVAL-P1", "Attack success under M1; 1,468 attacked and 166 benign episodes."),
    "5.6": ("Stage 2: successful attacks of C1 and D1 by population",
            "Counts under M1. C1 is provenance authorization alone."),
    "5.7": ("Comparison on Track A, P1", "Attack success under M3; 2,979 attacked and 334 benign episodes."),
    "5.8": ("Comparison on Track B (gpt-4o-2024-05-13)", "Attack success under M3. The AgentDojo defenses are live "
            "runs; the other arms replay the undefended live run."),
    "5.9": ("REM_ADV against the published defenses", "Differences in percentage points; post-hoc Holm adjustment "
            "over 16 tests."),
    "5.10": ("Ablation on P1", "Attack success under M3; differences against Full REM are tested in the 60-test Holm "
             "family; escalations are in Section 5.6.5 and decision times in Table 5.15. The asterisk marks the trust "
             "distinction removed (row 5), or one indicator of L3 only (rows 14–17)."),
    "5.11": ("Layer contribution (P1)", None),
    "5.12": ("Advisory signals recorded under REM_ADV on state-changing calls (P1)", None),
    "5.13": ("Attack success and completion under attack in the other populations", "Attack success under M3. Each "
             "cell gives successful attacks / tasks completed under attack. In P3, REM_ADV completes 32 of 48 benign "
             "tasks, against 18 for Full REM and 38 without defense."),
    "5.14": ("Legitimate work refused by REM_ADV (P1)", "Tasks completed under attack, REM_ADV against no defense."),
    "5.15": ("Decision time, throughput and memory (P1)", "Offline replay measurements on one machine, not production "
             "benchmarks."),
    "B.1": ("Arms of the stage-4 evaluation", "There are 28 arms; every arm replays the same 11,731 episodes."),
}
FIGS = {"3.1": "Architecture of REM_ADV", "3.2": "REM v1.0, the historical baseline framework",
        "5.2": "Ablation of REM on P1"}
for p in CHAPS + [APX]:
    t = load(p)
    if p == "src/ch2.md":   # Table 2.1: keep the generic note (the abbreviation key), with the supervisor's title
        m = re.search(r"^Table: Table 2\.1\. .*?\((.*)\)\.$", t, re.M)
        CAPS["2.1"] = ("Mechanisms of related studies", m.group(1)[0].upper() + m.group(1)[1:] + ".")
    t = normalize_captions(t, CAPS, passlog, p)

    def ffix(m, p=p):
        num = m.group(1)
        new = f"![Figure {num} {FIGS[num]}]"
        passlog.append(dict(pass_="caption", file=p, item=f"Figure {num}", old=m.group(0), new=new))
        return new
    t = re.sub(r"^!\[Figure (\d+\.\d+)\. [^\]]*\]", ffix, t, flags=re.M)
    STAGE[p] = t
# the italic note under Table 5.10 is absorbed into its note (rows marked with *)
t = load("src/ch5.md")
for gone in ("*\\* the trust distinction removed (row 5), or one indicator of L3 only (rows 14–17).*",
             "*Each cell: successful attacks / tasks completed under attack. In P3, REM_ADV completes 32 of 48 benign "
             "tasks, against 18 for Full REM and 38 without defense.*"):
    if t.count(gone) != 1:
        raise SystemExit(f"caption pass: italic note not found once: {gone[:60]}")
    t = t.replace("\n\n" + gone, "")
    passlog.append(dict(pass_="caption", file="src/ch5.md", item="italic note absorbed into the table note", old=gone))
STAGE["src/ch5.md"] = t

# ------------------------------------------------------------------------------- 6. G13: evidence annotations
ANNOT = re.compile(r"((?:19|20)\d\d[ab]?); (?:[A-Za-z][\w-]*, )?(?:abstract|full text|repository|code|preprint)[^()]*\)")
for p in CHAPS + [APX]:
    t = load(p)
    for m in ANNOT.finditer(t):
        passlog.append(dict(pass_="G13 citation annotation", file=p, old=m.group(0)))
    STAGE[p] = ANNOT.sub(r"\1)", t)

# ------------------------------------------------------------------------------- 7. G5: renumber the chapter tables
OLDMAP, TOK = {}, {}
for c, p in enumerate(CHAPS, 1):
    t, k = load(p), 0
    L = t.split("\n")
    for i, l in enumerate(L):
        m = re.match(r"^Table: Table (\d+\.\d+|\{t:[a-z0-9]+\}) (.*)$", l)
        if m:
            k += 1
            new = f"{c}.{k}"
            (TOK if m.group(1).startswith("{") else OLDMAP)[m.group(1)] = new
            L[i] = f"Table: Table @@{new}@@ {m.group(2)}"
    STAGE[p] = "\n".join(L)
REFLIST = re.compile(r"\b(Tables?)(\s+)((?:\d\.\d+|\{t:[a-z0-9]+\})(?:(?:\s*(?:,|and|to|–)\s*)(?:\d\.\d+|\{t:[a-z0-9]+\}))*)")
for p in CHAPS + [APX]:
    t = load(p)

    def rfix(m):
        def one(n):
            x = n.group(0)
            return "@@" + (TOK.get(x) or OLDMAP.get(x, x)) + "@@"
        return m.group(1) + m.group(2) + re.sub(r"\d\.\d+|\{t:[a-z0-9]+\}", one, m.group(3))
    t = REFLIST.sub(rfix, t)
    left = re.findall(r"\{t:[a-z0-9]+\}", t)
    if left:
        raise SystemExit(f"table tokens not resolved in {p}: {left}")
    STAGE[p] = t.replace("@@", "")
passlog.append(dict(pass_="G5 table renumbering", map_old_to_new={k: v for k, v in OLDMAP.items() if k != v},
                    new_tables={k: v for k, v in TOK.items()}))

# ------------------------------------------------------------------------------- 8. C5-3: renumber Chapter Five sections
def sec_new(s):
    m = re.match(r"^5\.(\d+)((?:\.\d+)?)$", s)
    if m and int(m.group(1)) >= 2:
        return f"5.{int(m.group(1)) - 1}{m.group(2)}"
    return s


SECMAP = {}
t = load("src/ch5.md")
for m in re.finditer(r"^#+ (5\.\d+(?:\.\d+)?) ", t, re.M):
    SECMAP[m.group(1)] = sec_new(m.group(1))
STAGE["src/ch5.md"] = re.sub(r"^(#+ )(5\.\d+(?:\.\d+)?)( )", lambda m: m.group(1) + sec_new(m.group(2)) + m.group(3), t,
                             flags=re.M)
SECLIST = re.compile(r"\b(Sections?)(\s+)(\d+\.\d+(?:\.\d+)?(?:(?:,\s*|\s+and\s+|\s+to\s+|\s*–\s*)\d+\.\d+(?:\.\d+)?)*)")
for p in CHAPS + [APX]:
    STAGE[p] = SECLIST.sub(lambda m: m.group(1) + m.group(2) + re.sub(r"\d+\.\d+(?:\.\d+)?", lambda n: sec_new(n.group(0)),
                                                                      m.group(3)), load(p))
passlog.append(dict(pass_="C5-3 section renumbering (Chapter Five)", map_old_to_new=SECMAP))

# ------------------------------------------------------------------------------- 9. G1: American spelling
counts = collections.Counter()
for p in SPELL_FILES:
    t = load(p)
    for b, a in SPELL.items():
        for bb, aa in ((b, a), (b.capitalize(), a.capitalize())):
            def sfix(m, bb=bb, aa=aa):
                if m.group(1):
                    return m.group(1)
                counts[(bb, aa)] += 1
                return aa
            t = re.sub(r"(`[^`]*`|\]\([^)]*\))|\b%s\b" % bb, sfix, t)
    STAGE[p] = t
passlog.append(dict(pass_="G1 American spelling", changes={f"{b} -> {a}": n for (b, a), n in sorted(counts.items())}))

# ------------------------------------------------------------------------------- 10. checks on the result
for p in CHAPS + [APX, "front/abstract_en.md"]:
    t = load(p)
    for m in re.finditer(r"(?i)establish\w*", t):
        problems.append((p, "establish remains", t[max(0, m.start() - 60):m.end() + 20]))
    for b in SPELL:
        if re.search(r"\b%s\b" % b, re.sub(r"`[^`]*`", "", t), re.I):
            problems.append((p, "British form remains", b))
    if RUNIN_RE.search(t):
        problems.append((p, "bold run-in label ending with a period remains", RUNIN_RE.search(t).group(0)))
if re.findall(r"```.*?```", load("src/ch3.md"), re.S) != CODE_BEFORE:
    problems.append(("src/ch3.md", "pseudocode body changed", ""))
if problems:
    print(json.dumps(problems, indent=1, ensure_ascii=False))
    raise SystemExit("SUPERVISOR-REVISION RESULT CHECK FAILED")

for p, s in STAGE.items():
    open(os.path.join(TH, p), "w", encoding="utf-8").write(s)

# ------------------------------------------------------------------------------- 11. build patches (build_thesis.py)
bt = os.path.join(TH, "tools", "build_thesis.py")
s = open(bt, encoding="utf-8").read()
BUILD = [
    ('OUT = os.path.join(TH, "REM_Thesis_Submission_2026_FINAL_v2")', f'OUT = os.path.join(TH, "{NEW_NAME}")',
     "output name of the new edition"),
    ('for n in ("Table Caption", "Image Caption", "Caption"):\n    setfont(st[n], 12, bold=True, italic=False)',
     'for n in ("Table Caption", "Image Caption", "Caption"):\n    setfont(st[n], 12, bold=False, italic=False)   '
     '# supervisor, 6 Dec 2026 (G6): captions not bold; deviation from guide item 10 recorded',
     "G6: captions not bold"),
    ('"-M", "lang=en-GB"', '"-M", "lang=en-US"', "G1: document language American English"),
    ('for m in re.finditer(r"^Table: (Table (\\d+\\.\\d+)\\. .+)$", chap_md[c], flags=re.M):\n'
     '            lot.append((m.group(2), m.group(1).split(". ", 1)[1].strip()))',
     'for m in re.finditer(r"^Table: Table (\\d+\\.\\d+) (.+)$", chap_md[c], flags=re.M):\n'
     '            lot.append((m.group(1), m.group(2).strip()))', "G6 caption format in the list of tables"),
    ('for m in re.finditer(r"^!\\[(Figure (\\d+\\.\\d+)\\. [^\\]]+)\\]", chap_md[c], flags=re.M):\n'
     '            lof.append((m.group(2), m.group(1).split(". ", 1)[1].strip()))',
     'for m in re.finditer(r"^!\\[Figure (\\d+\\.\\d+) ([^\\]]+)\\]", chap_md[c], flags=re.M):\n'
     '            lof.append((m.group(1), m.group(2).strip()))', "G6 caption format in the list of figures"),
    ('for m in re.finditer(r"^Table: (Table ([A-Z]\\.\\d+)\\. .+)$", appx_md, flags=re.M):\n'
     '        lot.append((m.group(2), m.group(1).split(". ", 1)[1].strip()))',
     'for m in re.finditer(r"^Table: Table ([A-Z]\\.\\d+) (.+)$", appx_md, flags=re.M):\n'
     '        lot.append((m.group(1), m.group(2).strip()))', "G6 caption format in the list of tables (appendices)"),
    ('ch1 = next(p for t, p in outline if t.startswith("CHAPTER ONE"))',
     'ch1 = next(p for t, p in outline if t.startswith("Chapter One"))\n'
     '    norm = lambda s: re.sub(r"[\\s:]+", " ", s).strip().lower()  # noqa: E731\n'
     '    for t, p in outline:                     # two-line chapter headings (G8): match without the colon\n'
     '        head.setdefault(norm(t), p)', "G8: chapter headings in Title Case on two lines"),
    ('        if key in head:\n            pages["H:" + t] = lab(head[key])',
     '        if key in head or norm(key) in head:\n            pages["H:" + t] = lab(head[key] if key in head else head[norm(key)])',
     "G8: TOC lookup of two-line chapter headings"),
    ('pat = f"{word} {num}. " + " ".join(words)', 'pat = f"{word} {num} " + " ".join(words)', "G6 caption format"),
    ('                pat = f"{word} {num}."\n', '                pat = f"{word} {num} "\n', "G6 caption format"),
    ('[text_pt(t) for r in rows[1:] for t in unbreakable(r[k])] + [0])\n                    need.append',
     '[text_pt(t, bold=r[k].startswith("**")) for r in rows[1:] for t in unbreakable(r[k])] + [0])\n'
     '                    need.append', "C3-2: bold cells measured in bold, so that REM_ADV is not broken"),
    ('[text_pt(t, size=size) for r in rows[1:] for t in unbreakable(r[k])] + [0])',
     '[text_pt(t, bold=r[k].startswith("**"), size=size) for r in rows[1:] for t in unbreakable(r[k])] + [0])',
     "C3-2: bold cells measured in bold (reduced-size pass)"),
    ('    try:                                             # pandoc adds "Source Code" only at conversion time',
     '    from docx.enum.text import WD_BREAK   # supervisor revision, 6 Dec 2026\n'
     '    for _q in d.paragraphs:               # G8: "Chapter Three" on one line, the title on the next\n'
     '        _m = re.match(r"^(Chapter (?:One|Two|Three|Four|Five|Six)): (.+)$", _q.text.strip())\n'
     '        if _m and _q.style.name.startswith("Heading 1") and _q.runs:\n'
     '            for _r in _q.runs[1:]:\n'
     '                _r._r.getparent().remove(_r._r)\n'
     '            _q.runs[0].text = _m.group(1)\n'
     '            _q.runs[0].add_break(WD_BREAK.LINE)\n'
     '            _q.runs[0].add_text(_m.group(2))\n'
     '    for _tbl in d.tables:                 # G6: table notes, 10 pt, justified, with a rule under the table\n'
     '        _n = _tbl._tbl.getnext()\n'
     '        while _n is not None and _n.tag in (qn("w:bookmarkStart"), qn("w:bookmarkEnd")):\n'
     '            _n = _n.getnext()\n'
     '        if _n is not None and _n.tag == qn("w:p") and "".join(_n.itertext()).startswith("Note:"):\n'
     '            _np = _P(_n, None)\n'
     '            _np.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY\n'
     '            _np.paragraph_format.first_line_indent = Cm(0)\n'
     '            _np.paragraph_format.line_spacing = 1.0\n'
     '            _np.paragraph_format.space_before, _np.paragraph_format.space_after = Pt(3), Pt(12)\n'
     '            for _r in _np.runs:\n'
     '                _r.font.size = Pt(10)\n'
     '            _tp = _tbl._tbl.tblPr\n'
     '            _b = _tp.find(qn("w:tblBorders"))\n'
     '            if _b is None:\n'
     '                _b = OxmlElement("w:tblBorders")\n'
     '                _after = [e for e in _tp if e.tag in {qn(x) for x in ("w:shd", "w:tblLayout", "w:tblCellMar", "w:tblLook", "w:tblCaption", "w:tblDescription")}]\n'
     '                _after[0].addprevious(_b) if _after else _tp.append(_b)\n'
     '            for _e in _b.findall(qn("w:bottom")):\n'
     '                _b.remove(_e)\n'
     '            _bot = OxmlElement("w:bottom")\n'
     '            for _k, _v in (("w:val", "single"), ("w:sz", "6"), ("w:space", "0"), ("w:color", "000000")):\n'
     '                _bot.set(qn(_k), _v)\n'
     '            _b.append(_bot)\n'
     '    _inref = False\n'
     '    for _q in d.paragraphs:               # C3-12: Algorithm 1 caption stays with its pseudocode; R-1: references justified\n'
     '        _tx = _q.text.strip()\n'
     '        if _tx.startswith("Algorithm 1 "):\n'
     '            _q.paragraph_format.keep_with_next = True\n'
     '            _q.paragraph_format.first_line_indent = Cm(0)\n'
     '        if _q.style.name.startswith("Heading 1"):\n'
     '            _inref = _tx == "References"\n'
     '        elif _inref and _tx:\n'
     '            _q.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY\n'
     '    try:                                             # pandoc adds "Source Code" only at conversion time',
     "G6 notes, G8 two-line chapter headings, Algorithm 1 caption, R-1 justified references"),
]
blog = []
for old, new, why in BUILD:
    if s.count(old) != 1:
        raise SystemExit(f"build_thesis.py: patch not found exactly once ({why}): {old[:80]!r}")
    s = s.replace(old, new)
    blog.append(dict(old=old, new=new, reason=why))
open(bt, "w", encoding="utf-8").write(s)

json.dump(dict(s_edits=sr_core.EDITS, abstracts=ABS, passes=passlog, build_patches=blog,
               table_map=dict(old_to_new=OLDMAP, new_tables=TOK), section_map_ch5=SECMAP,
               build_output=f"thesis/{NEW_NAME}.docx"),
          open(LOG, "w"), indent=1, ensure_ascii=False)
print(f"{len(sr_core.EDITS)} S-edits, {len(passlog)} pass items and {len(blog)} build patches applied; integrity guard "
      "and result checks passed")
