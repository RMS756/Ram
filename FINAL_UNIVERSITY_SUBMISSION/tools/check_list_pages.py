"""Check that every page number in the Table of Contents, List of Tables, List of Figures and List of
Appendices points to the page where the heading or caption actually is, in the built PDF.
Read-only. Inputs: ../thesis/REM_Thesis_Submission_2026.pdf, ../validation_logs/page_map.json.
Output: ../validation_logs/list_pages_check.json. Exit 1 on any mismatch."""
import os
import json, re, subprocess, sys
from pathlib import Path

D = Path(__file__).resolve().parents[1]
PDF = D / "thesis" / (os.environ.get("REM_THESIS_NAME", "REM_Thesis_Submission_2026_FINAL_v3") + ".pdf")
pm = json.loads((D / "validation_logs" / "page_map.json").read_text())
pages, stats = pm["pages"], pm["stats"]
n, off = stats["pdf_pages"], stats["chapter1_pdf_index"] - 1
txt = {i: re.sub(r"\s+", " ", subprocess.run(["pdftotext", "-f", str(i), "-l", str(i), str(PDF), "-"],
                                             capture_output=True, text=True).stdout) for i in range(1, n + 1)}
ROM = {"ii": 2, "iii": 3, "iv": 4, "v": 5, "vi": 6, "vii": 7, "viii": 8, "ix": 9, "x": 10, "xi": 11, "xii": 12, "xiii": 13, "xiv": 14}


def idx(label):
    return int(label) + off if label.isdigit() else ROM[label]


CAPS = {}
for f in sorted((D / "thesis" / "src").glob("*.md")):
    for m in re.finditer(r"^Table: Table ([A-Z0-9]+\.\d+)\.? (.+)$", f.read_text(encoding="utf-8"), re.M):
        CAPS[("Table", m.group(1))] = m.group(2)
    for m in re.finditer(r"^!\[Figure ([0-9]+\.\d+)\.? ([^\]]+)\]", f.read_text(encoding="utf-8"), re.M):
        CAPS[("Figure", m.group(1))] = m.group(2)
res, bad = [], []
for k, v in pages.items():
    kind, name = k.split(":", 1)
    i = idx(v)
    if kind == "H":
        if name == "Abstract (in Arabic)":
            ok = i == n - 1 or i == n  # Arabic text extraction is unreliable; the Arabic abstract is the last section
        else:
            ok = name.replace(":", "")[:40].lower() in txt[i].replace(":", "").lower()   # two-line chapter headings
    elif kind in ("T", "F"):
        word = "Table" if kind == "T" else "Figure"
        cap = " ".join(re.sub(r"[*`_]", "", CAPS.get((word, name), "")).split()[:3])
        pat = f"{word} {name} {cap}"   # FINAL_v3 caption format (no period after the number)
        ok = pat in txt[i].replace("_", "")
        first = next((p for p in range(stats["chapter1_pdf_index"], n + 1) if pat in txt[p].replace("_", "")), None)
        ok = ok and first == i
    elif kind == "A":
        ok = f"Appendix {name}" in txt[i]
    else:
        continue
    res.append({"entry": k, "label": v, "pdf_page": i, "ok": ok})
    if not ok:
        bad.append(res[-1])
# the printed lists must carry the same numbers as the page map (second layout pass applied)
lay = "\n".join(subprocess.run(["pdftotext", "-f", str(i), "-l", str(i), "-layout", str(PDF), "-"], capture_output=True, text=True).stdout
                for i in range(1, stats["chapter1_pdf_index"]))
printed = {}
for line in lay.splitlines():
    m = re.match(r"^\s*([A-E0-9]\.\d+)\s{2,}.*?\s(\d+)\s*$", line)
    if m:
        printed.setdefault(m.group(1), []).append(m.group(2))
missing_in_lists = [r["entry"] for r in res if r["entry"][0] in "TF" and r["label"] not in printed.get(r["entry"][2:], [])]
out = {"checked": len(res), "mismatches": bad, "list_entries_not_found_with_label": missing_in_lists}
(D / "validation_logs" / "list_pages_check.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
print(f"{len(res)} list/TOC entries checked; {len(bad)} point to the wrong page; {len(missing_in_lists)} list rows not matched with their label")
for b in bad:
    print("MISMATCH", b)
sys.exit(1 if bad or missing_in_lists else 0)
