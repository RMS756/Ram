"""Every in-text citation has a reference entry and every entry is cited (guide: no uncited references)."""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from references import REFS
S = os.path.join(os.path.dirname(__file__), "..", "src")
text = "\n".join(open(os.path.join(S, f), encoding="utf-8").read() for f in sorted(os.listdir(S)) if f.startswith(("ch", "appendices")))
text = text.replace("*et al.*", "et al.")
found = set()
for m in re.finditer(r"([A-Z][A-Za-zıİşŞğĞüÜöÖçÇéèà\-]+(?: [A-Z][A-Za-zıİşŞğĞüÜöÖçÇ\-]+)?(?: et al\.| and [A-Z][A-Za-zıİşŞğĞüÜöÖçÇ\-]+(?: [A-Z][a-z]+)*)?),? \(?((?:19|20)\d\d[ab]?)\)?", text):
    found.add((m.group(1), m.group(2)))
cites = {}
for r in REFS:
    c = r["cite"].replace("*", "")
    name, yr = re.match(r"(.+) \((\d{4}[ab]?)\)", c).groups()
    cites[(name, yr)] = r["key"]
used = {k for k in cites if re.search(re.escape(k[0]) + r",? \(?" + re.escape(k[1]) + r"\b", text)}
unused = sorted(set(cites) - used)
print("references:", len(cites), "cited:", len(used), "uncited:", unused)
# citations that look like author-year but have no entry
known_names = {k[0] for k in cites}
missing = sorted({f for f in found if f[0].split(" et al.")[0].split(" and ")[0] in {n.split(" et al.")[0].split(" and ")[0] for n in known_names} and f not in cites})
print("possible unmatched citations:", missing)
