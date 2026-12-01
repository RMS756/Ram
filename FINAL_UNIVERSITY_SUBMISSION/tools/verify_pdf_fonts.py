"""Verify the fonts embedded in the final PDF against the university guide (item 3).

Allowed: Times New Roman (any weight/style) for English text; Simplified Arabic for Arabic text.
Usage: python3 verify_pdf_fonts.py [path/to/thesis.pdf]
Exit code 0 only if every embedded font is an allowed font. The result is also written to
../validation_logs/pdf_font_verification.json. Requires poppler's pdffonts.
"""
import os
import json
import re
import subprocess
import sys
from pathlib import Path

D = Path(__file__).resolve().parents[1]
pdf = Path(sys.argv[1]) if len(sys.argv) > 1 else D / "thesis" / (os.environ.get("REM_THESIS_NAME", "REM_Thesis_Submission_2026_HUMANIZED") + ".pdf")
out = subprocess.run(["pdffonts", str(pdf)], capture_output=True, text=True, check=True).stdout.splitlines()[2:]
fonts = sorted({re.sub(r"^[A-Z]{6}\+", "", line.split()[0]) for line in out if line.strip()})
ALLOWED = re.compile(r"^(TimesNewRoman|Times-New-Roman|Times New Roman|SimplifiedArabic|Simplified-Arabic)", re.I)
SUBST = {"LiberationSerif": "substitute for Times New Roman (metric-compatible; Times New Roman not installed)",
         "DejaVuSans": "substitute for Simplified Arabic (not installed)",
         "FreeSerif": "substitute for Simplified Arabic (not installed)"}
rows = []
for f in fonts:
    ok = bool(ALLOWED.match(f))
    note = "" if ok else next((v for k, v in SUBST.items() if f.startswith(k)), "not allowed by the guide")
    rows.append({"font": f, "allowed": ok, "note": note})
res = {"pdf": str(pdf), "fonts": rows, "compliant": all(r["allowed"] for r in rows)}
(D / "validation_logs" / "pdf_font_verification.json").write_text(json.dumps(res, indent=1))
for r in rows:
    print(("OK   " if r["allowed"] else "FAIL ") + r["font"] + (f"  ({r['note']})" if r["note"] else ""))
print("COMPLIANT" if res["compliant"] else "NOT COMPLIANT: regenerate the PDF on a machine with the fonts (BUILD_INSTRUCTIONS.md)")
sys.exit(0 if res["compliant"] else 1)
