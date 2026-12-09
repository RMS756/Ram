"""Read-only consistency scan of the corrected thesis (FINAL_SCIENTIFIC_CORRECTION_AUDIT/thesis).

Checks: residual overclaim phrases; 'significant' near comparator names without a post-hoc label; cross-references
(Section/Table/Figure/Appendix) resolve to a heading or caption; abstract word counts; placeholders.
Output: ../validation_logs/consistency_scan.json and a printed summary.
"""
import json
import re
from pathlib import Path

AUD = Path(__file__).resolve().parents[1]
T = AUD / "thesis"
chap = {f.name: f.read_text(encoding="utf-8") for f in sorted((T / "src").glob("*.md"))}
front = {f.name: f.read_text(encoding="utf-8") for f in sorted((T / "front").glob("*.md"))}
allt = {**{"src/" + k: v for k, v in chap.items()}, **{"front/" + k: v for k, v in front.items()}}

OVERCLAIM = [r"binds? (the )?authority", r"user requested", r"Advanced Configuration", r"outperform",
             r"production[- ]ready", r"deployment[- ]ready(?! ?\.| claim)", r"proves? that", r"guarantee[sd]? (that|security)",
             r"live (financial )?deployment", r"all attacks", r"independent(ly)? confirm", r"confirmatory"]
over = []
for f, t in allt.items():
    for i, line in enumerate(t.splitlines(), 1):
        for p in OVERCLAIM:
            if re.search(p, line, re.I):
                over.append({"file": f, "line": i, "pattern": p, "text": line.strip()[:240]})

sig = []
for f, t in allt.items():
    for i, line in enumerate(t.splitlines(), 1):
        if re.search(r"significant", line, re.I) and re.search(r"NEXUS|spotlight|repeat", line, re.I):
            if not re.search(r"post[- ]hoc|exploratory|sensitivity", line, re.I):
                sig.append({"file": f, "line": i, "text": line.strip()[:240]})

body = "\n".join(chap.values())
heads = set(re.findall(r"^#+\s+(\d+(?:\.\d+)*)\s", body, re.M))
heads |= {m for m in re.findall(r"^#+\s+(?:CHAPTER|Chapter)\s+\w+", body, re.M)}
tables = set(re.findall(r"^Table: Table (\d+\.\d+)\.? ", body, re.M))
figs = set(re.findall(r"^!\[Figure (\d+\.\d+)\.? ", body, re.M))
apps = set(re.findall(r"^#+\s+Appendix ([A-Z])", body, re.M))
bad = []
for f, t in allt.items():
    for kind, pat, pool in (("Section", r"Sections? (\d+\.\d+(?:\.\d+)?)", heads), ("Table", r"Tables? (\d+\.\d+)", tables),
                            ("Figure", r"Figures? (\d+\.\d+)", figs), ("Appendix", r"Appendix ([A-E])\b", apps)):
        for ref in re.findall(pat, t):
            if ref not in pool:
                bad.append({"file": f, "kind": kind, "ref": ref})
# ranges like 'Tables 5.7–5.13'
for f, t in allt.items():
    for a, b in re.findall(r"Tables? (\d+\.\d+)[–-](\d+\.\d+)", t):
        for x in (a, b):
            if x not in tables:
                bad.append({"file": f, "kind": "Table-range", "ref": x})


def words(t):
    t = re.sub(r"\[[^\]]*\]", " ", t)
    t = re.sub(r"[#*_>|]", " ", t)
    return len(t.split())


def abstract_body(t, marker):
    parts = t.split(marker, 1)
    return parts[1] if len(parts) > 1 else t


ph = []
for f, t in allt.items():
    for m in re.finditer(r"\[[^\]\n]{0,120}(name|logo|date|month|committee|insert|author|إسم|اسم|المشرف)[^\]\n]{0,80}\]", t, re.I):
        if not re.match(r"\[@", m.group(0)):
            ph.append({"file": f, "text": m.group(0)})
fj = T / "front" / "front.json"
if fj.exists():
    for k, v in json.loads(fj.read_text(encoding="utf-8")).items():
        if isinstance(v, str) and "[" in v:
            ph.append({"file": "front/front.json", "key": k, "text": v[:120]})
        if isinstance(v, list):
            for x in v:
                if "[" in json.dumps(x, ensure_ascii=False):
                    ph.append({"file": "front/front.json", "key": k, "text": json.dumps(x, ensure_ascii=False)[:120]})

out = {"overclaim_hits": over, "unlabelled_significance": sig, "unresolved_crossrefs": bad,
       "counts": {"section_heads": len(heads), "tables": len(tables), "figures": len(figs), "appendices": sorted(apps)},
       "abstract_words": {k: words(v) for k, v in front.items() if k.startswith("abstract")},
       "placeholders": ph}
(AUD / "validation_logs" / "consistency_scan.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
print(json.dumps({k: (len(v) if isinstance(v, list) else v) for k, v in out.items()}, ensure_ascii=False, indent=1))
