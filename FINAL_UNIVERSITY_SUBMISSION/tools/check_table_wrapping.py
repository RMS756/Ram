"""Empirical check that no unbreakable word of any table is split across lines in the rendered PDF.

Every word of every table in the build's Markdown (build/thesis.md) that contains a digit or an underscore (numbers,
p-values, intervals, identifiers), no space and no hyphen, and has at least 3 characters, is counted in the English part
of the Markdown and in the PDF's word list (pdftotext, raw order; typographic apostrophes normalised). Prose words are
excluded because LibreOffice hyphenates justified prose, which is permitted; the Arabic abstract is excluded because
its digits are extracted in visual order. A word that the PDF
shows fewer times than the Markdown has been broken somewhere (or rendered differently) and is reported.
Output: ../validation_logs/table_wrapping_check.json. Read-only.
"""
import os
import collections
import json
import re
import subprocess
from pathlib import Path

D = Path(__file__).resolve().parents[1]
MD = (D / "thesis" / "build" / "thesis.md").read_text(encoding="utf-8")
MD = MD[:MD.rfind("الملخص")] if "الملخص" in MD else MD
PDF = D / "thesis" / (os.environ.get("REM_THESIS_NAME", "REM_Thesis_Submission_2026_HUMANIZED") + ".pdf")


def clean(s):
    s = re.sub(r"\*\*|\*|`|\\", "", s)
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    return s


def words(s):
    s = s.replace("\u2019", "'").replace("\u2018", "'")
    return [w.strip(".,;:()[]\"'") for w in s.split()]


table_tokens = set()
for line in MD.splitlines():
    if line.startswith("|") and not re.match(r"^\|(\s*:?-+:?\s*\|)+\s*$", line):
        for cell in line.strip().strip("|").split("|"):
            for w in words(clean(cell)):
                if len(w) >= 3 and not re.search(r"[-–/]", w) and re.search(r"[0-9_]", w):
                    table_tokens.add(w)
md_count = collections.Counter(w for w in words(clean(MD)))
txt = subprocess.run(["pdftotext", "-raw", str(PDF), "-"], capture_output=True, text=True, check=True).stdout
txt = txt[:txt.rfind("الملخص")] if "الملخص" in txt else txt
pdf_count = collections.Counter(words(txt))
broken = sorted((t, md_count[t], pdf_count[t]) for t in table_tokens if pdf_count[t] < md_count[t])
res = {"table_words_checked": len(table_tokens), "possibly_broken": [{"word": t, "markdown": a, "pdf": b} for t, a, b in broken]}
(D / "validation_logs" / "table_wrapping_check.json").write_text(json.dumps(res, indent=1, ensure_ascii=False))
print(res["table_words_checked"], "table words checked;", len(broken), "with fewer occurrences in the PDF")
for t, a, b in broken[:60]:
    print(f"  {t!r}: markdown {a}, pdf {b}")
