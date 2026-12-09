"""Shared registry of the S-edits (supervisor revision of 6 December 2026).

Every explicit edit is an exact replacement that must match exactly `count` times in the file as it stands after the
previous edits. Each edit records the supervisor note it implements (IDs of the notes report: G1-G13, A1-A3,
C1-x ... C6-x, R-1, R-2) and the reason. Numbering of tables and of Chapter Five sections is OLD (FINAL_v2) numbering
in every edit; new tables are referred to by tokens {t:key}, which the renumbering pass resolves.
"""
EDITS = []

S1, S2, S3, S4, S5, S6 = (f"src/ch{i}.md" for i in range(1, 7))
APX = "tools/appendices_template.md"
FRONT = "front/front.json"


def e(note, path, old, new, why, count=1):
    EDITS.append(dict(id=f"S{len(EDITS) + 1:03d}", note=note, file=path, old=old, new=new, reason=why, count=count))


def before(note, path, anchor, text, why):
    e(note, path, anchor, text + "\n\n" + anchor, why)


def after(note, path, anchor, text, why):
    e(note, path, anchor, anchor + "\n\n" + text, why)
