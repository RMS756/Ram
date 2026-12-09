"""Inventory every occurrence of the review terms in the thesis sources, with its section, for classification.

Read-only. Input: FINAL_UNIVERSITY_SUBMISSION/thesis (front/*.md, src/ch*.md, tools/appendices_template.md).
Output: ../validation_logs/term_inventory.json (one row per line and term).

Classification classes:
  1 historical description (REM v1.0, earlier stages, literature)
  2 experimental configuration (Full REM, D1-only, ablation arms, comparators)
  3 description of the final REM_ADV framework
  4 outdated or contradictory - requires correction
The automatic class comes from the section in which the line occurs (rules below). Lines whose automatic class is
uncertain, and every line containing a sensitive term, are marked for manual review; the manual decisions are recorded
in FINAL_UNIVERSITY_SUBMISSION/Final_Cross_Chapter_Consistency_Report.md.
"""
import json
import re
from pathlib import Path

D = Path(__file__).resolve().parents[1]
T = D / "thesis"
FILES = [T / "front" / "abstract_en.md", T / "front" / "abstract_ar.md", T / "front" / "abbreviations.md"] + \
        sorted((T / "src").glob("ch*.md")) + [T / "tools" / "appendices_template.md"]

TERMS = {
    "REM v1.0": r"REM v1\.0",
    "REM_ADV": r"REM_ADV",
    "D1": r"\bD1\b",
    "learned decision engine": r"learned[^.|]{0,40}decision|learned decision",
    "machine-learning decision engine": r"machine[- ]learning",
    "L2/L3 decision authority": r"(L2|L3|Layers? 2|Layers? 3|detection|behavioural analysis)[^.|]{0,60}\b(vote|votes|voting|decide|decides|block|withhold)",
    "decision engine": r"decision engine",
    "five-layer architecture": r"five[- ]layer",
    "Allow/Block/Escalate/Modify": r"\b(Modify|MODIFY)\b",
    "advisory configuration": r"[Aa]dvisory [Cc]onfiguration",
    "enforcement": r"\benforc",
    "provenance": r"provenance",
    "authorization": r"authori[sz]",
    "transaction integrity": r"transaction[- ]integrity|\bTI\b",
}
SENSITIVE = {"learned decision engine", "machine-learning decision engine", "L2/L3 decision authority",
             "Allow/Block/Escalate/Modify", "decision engine", "authorization"}

HIST = [r"^1\.2", r"^2\.", r"^3\.10", r"^4\.6\.2", r"^5\.3", r"^5\.4", r"^Appendix A", r"^C\.5", r"^2 "]
EXPER = [r"^4\.", r"^5\.(2|5|6|7|8|9)", r"^5\.10\.5", r"^Appendix B", r"^Appendix C", r"^C\."]
FINAL = [r"^3\.", r"^6\.", r"^1\.(1|3|4|5|6|7|8)", r"^5\.10\.(1|2|3|4)", r"^5\.11", r"^Abstract", r"^Appendix E"]


def section_of(lines, i, default):
    for j in range(i, -1, -1):
        m = re.match(r"^#+\s+(.*)", lines[j])
        if m:
            return m.group(1).strip()
    return default


def auto_class(sec):
    s = re.sub(r"^(?:CHAPTER|Chapter) \w+: ", "", sec)
    for pats, c in ((HIST, 1), (EXPER, 2), (FINAL, 3)):
        if any(re.match(p, s) for p in pats):
            return c
    return None


rows = []
for f in FILES:
    lines = f.read_text(encoding="utf-8").splitlines()
    default = "Abstract" if f.name.startswith("abstract") else ("Abbreviations" if f.name.startswith("abbr") else f.stem)
    for i, line in enumerate(lines):
        for term, pat in TERMS.items():
            if re.search(pat, line):
                sec = section_of(lines, i, default)
                c = auto_class(sec)
                rows.append(dict(file=str(f.relative_to(D)), line=i + 1, section=sec, term=term,
                                 auto_class=c, review=(c is None or term in SENSITIVE),
                                 text=line.strip()[:300]))
out = D / "validation_logs" / "term_inventory.json"
out.write_text(json.dumps(rows, indent=1, ensure_ascii=False), encoding="utf-8")
from collections import Counter
print(len(rows), "occurrences;", sum(r["review"] for r in rows), "marked for manual review")
print(dict(Counter(r["term"] for r in rows)))
print("auto classes:", dict(Counter(r["auto_class"] for r in rows)))
