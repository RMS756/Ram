"""Reference metadata updates from the final verification (audit trail; re-runnable).

Source: FINAL_TARGETED_CORRECTIONS/thesis/tools/references.py. Target: FINAL_THESIS_CONSOLIDATION/thesis/tools/references.py.
Evidence for each change is in FINAL_THESIS_CONSOLIDATION/Final_Reference_Verification_Report.md. Nothing is added that
the records did not show; no DOI is added that Crossref does not register.
Output: ../reference_updates_applied.json.
"""
import json
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.dirname(HERE)
SRC = os.path.join(os.path.dirname(D), "FINAL_TARGETED_CORRECTIONS", "thesis", "tools", "references.py")
DST = os.path.join(D, "thesis", "tools", "references.py")
V = "web search of the publisher/index record and Crossref, 30 Nov 2026 (primary page unreachable from the build environment)"
E = [
 ("chen2025", 'details="USENIX Association", doi="", type="proceedings", level="M", verified_by="Thesis entry (earlier audit)"',
  f'details="2383–2400, USENIX Association", doi="", type="proceedings", level="M", verified_by="USENIX BibTeX record via {V}"',
  "Page range 2383–2400 added from the USENIX record; authors and venue confirmed."),
 ("elkan2001", 'details="973–978",\n         doi="", type="proceedings", level="M", verified_by="Thesis entry (earlier audit)"',
  f'details="973–977",\n         doi="", type="proceedings", level="M", verified_by="IJCAI proceedings index and BibTeX (ijcai.org/proceedings/2001/133) via {V}"',
  "Pages corrected from 973–978 to 973–977, the range in IJCAI's own record (973–978 occurs only in secondary citations)."),
 ("guo2017", 'level="M", verified_by="Thesis entry (earlier audit)", cite="Guo et al. (2017)"',
  f'level="M", verified_by="PMLR record (PMLR 70:1321–1330) via {V}", cite="Guo et al. (2017)"',
  "Verified; no change to the entry."),
 ("holm1979", 'level="B-unverified",\n         verified_by="NOT found in Crossref (29 Nov 2026); journal record to be checked on JSTOR"',
  f'level="M",\n         verified_by="Scand. J. Statist. 6(2), 65–70, confirmed by independent bibliographic records via {V}; the JSTOR DOI is not registered with Crossref, so none is given"',
  "Verified against independent bibliographic records; no DOI added because Crossref does not register 10.2307/4615733."),
 ("good2005", 'verified_by="Crossref, 29 Nov 2026 (book record; author from the reviews\' records)"',
  f'verified_by="Crossref book record 10.1007/b138696 (title, series, Springer, 2005) and library catalogue records of the 3rd edition (author Good) via {V}"',
  "Author confirmed from library catalogue records; no change to the entry."),
 ("eu2024", 'venue="Official Journal of the European Union", details="",',
  'venue="Official Journal of the European Union", details="OJ L, 2024/1689, 12 July 2024",',
  "Publication details added from the EUR-Lex record (Regulation of 13 June 2024, OJ L 2024/1689, 12.7.2024)."),
 ("owasp2025", 'level="M",\n         verified_by="Official source"',
  f'level="M",\n         verified_by="OWASP page title \'LLM01:2025 Prompt Injection\' via {V}"',
  "Verified; no change to the entry."),
 ("li2025drift", 'verified_by="Crossref and OpenAlex (26 Nov 2026)"',
  f'verified_by="Crossref and OpenAlex (26 Nov 2026); third author Hung-Chun Chiu confirmed on the arXiv listing via {V} (Crossref shows the variant \'CHIU Chun\')"',
  "Author name confirmed; no change to the entry."),
]


def main():
    shutil.copyfile(SRC, DST)
    t = open(DST, encoding="utf-8").read()
    log = []
    for key, old, new, reason in E:
        if t.count(old) != 1:
            raise SystemExit(f"{key}: expected one match, found {t.count(old)}")
        t = t.replace(old, new)
        log.append(dict(key=key, original=old, revised=new, reason=reason))
    open(DST, "w", encoding="utf-8").write(t)
    json.dump(log, open(os.path.join(D, "reference_updates_applied.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(len(log), "reference updates")


if __name__ == "__main__":
    main()
