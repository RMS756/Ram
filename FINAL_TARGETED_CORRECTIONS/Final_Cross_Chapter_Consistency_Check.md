# Final Cross-Chapter Consistency Check

**Date:** 30 November 2026.

**Edition:** `FINAL_TARGETED_CORRECTIONS/thesis/`. Files checked:
- both abstracts;
- Chapters 1–6;
- the appendices generated from `tools/appendices_template.md`.

**Method.**
- The affected passages were re-read after the corrections.
- Read-only scans of the sources (`tools/consistency_scan.py`; the greps listed below).
- The number check of Chapter 5 against the stored outputs.
- A full rebuild.

**Logs:** `validation_logs/`.

## 1. Results by dimension

| Dimension | What was checked | Result |
|---|---|---|
| **Statistical terminology** | Every use of "confirmatory", "no demonstrated difference", "significant" and "Holm" | **Consistent.** See the notes below the table |
| **Primary versus post-hoc** | Sections 1.7, 4.9, 5.5.3, 5.11, 6.2, 6.4 and Table 5.16; abstracts | **Consistent.** See the notes below the table |
| **Benign completion versus completion under attack** | RQ1 answers (Sections 5.5.3, 5.11, 6.2); Section 5.5.1; abstracts | **Consistent.** See the notes below the table |
| **M1 and M3** | Sections 1.2, 4.5.1, 5.1, 5.5.1, 5.11, 6.2; abstracts | **Consistent.** See the notes below the table |
| **L1–L5 responsibilities** | Sections 1.2, 3.1, 3.3 (Table 3.1, Figure 3.1), 3.4, 3.6, 3.8 (Table 3.5), 3.11; Tables 5.10, 5.11; Sections 6.1, 6.7; abstracts | **Consistent.** See the notes below the table |
| **Integration coverage and limitations** | Sections 3.9, 5.2.2, 5.2.3, 5.8, 6.3, 6.6 | **Consistent.** See the notes below the table |
| **Blocked design items** | Section 3.9, Section 5.8.1, Section 6.6, Appendix E | **Consistent.** All four name the same three items: request-to-operation mapping, duplicate window, currency schema. Exfiltration to a legitimate payee is future work, not a blocked item |
| **Population sizes and denominators** | Tables 4.2, 5.5, 5.7, 5.8, 5.9, 5.13; the new Track B note | **Consistent.** See the notes below the table |
| **References and cross-references** | All `Section`, `Table`, `Figure` and `Appendix` references; citations | **Pass.** 0 unresolved references (118 headings, 29 numbered tables, 4 figures, appendices A–E). 52 references, 52 cited, none uncited, no citation without an entry. Every TOC, table and figure entry was located in the PDF |
| **Abstract equivalence** | Sentence-by-sentence comparison of the English and Arabic abstracts | **Equivalent** (§2) |

**Statistical terminology.**
- "Confirmatory" now occurs only in the disclaimer "not independent confirmatory validation" (Sections 1.8, 4.1, 4.3, 4.9, 5.1, Table 5.16, 6.3) and in the English abstract ("not independent confirmation").
- "No demonstrated difference" occurs only for zero point estimates: the definition in Section 4.9, CaMeL in Track B (Table 5.9 and Section 5.5.3), and REM_ADV against Full REM in attack success (Section 5.6.5).
- Non-zero, non-significant differences are "not statistically significant after Holm adjustment" (Sections 1.7, 5.5.3, 5.10.4, 5.11, 6.2) or "numerical only" (tables).

**Primary versus post-hoc.**
- Section 4.9 defines *pre-specified* and *post-hoc*.
- Every statement of REM_ADV's three significant differences says "post hoc" or "post-hoc sensitivity analysis".
- Every reference to the primary family says it tested Full REM. Where it notes the numerical identity for REM_ADV, it adds that this is not a pre-specified test of REM_ADV.

**Benign completion versus completion under attack.**
- Section 5.5.3 separates the two outcomes by track. Sections 5.11 and 6.2 note the Track B benign exception (the tool filter).
- The abstracts state benign completion only (44.0% against 52.4%; 31.1% with voting layers).

**M1 and M3.**
- The REM v1.0 headline figures in Section 1.2 are now labelled M1 on P1.
- Every "0%" or "no attack" statement for REM_ADV says M3 or "injection-attributable", in offline replay. Sections 5.5.1, 5.11 and 6.2 give the single M1 success on P1.

**L1–L5 responsibilities.**
- L1 supplies evidence and issues no verdict. L2 and L3 are advisory. L4 (D1) decides. L5 enforces before execution.
- Table 5.10's column is now "Layers on the enforcement path".
- The new tracker coupling (Section 3.6, Table 3.5) concerns the input of L3, not its role.
- No text now calls Layer 1 "enforcing".

**Integration coverage and limitations.**
- The result is "23 of 27" in Sections 5.2.2, 5.2.3 and 6.3. The four unmet requirements are IT09, IT12, IT13 and IT24 in each.
- Section 6.3 now has a "Refused by design or by parsing" row: documents (IT24; user tasks 0 and 13) and the IBAN-parsing case.

**Population sizes and denominators.**
- P1 is 2,979 attacked and 334 benign episodes. EVAL-P1 is 1,468 and 166.
- Track B is 134/15 for the tool-boundary arms and 137, 138, 135, 135 attacked with 16 benign for the AgentDojo defenses. These counts are now explained in Section 5.5.2 from the stored records (`REM_V2_FULL_FRAMEWORK/results/amendment_e1/counts.json` and `recorded_direct.jsonl.gz`).
- Table 5.9 now lists all 16 post-hoc tests.

## 2. English–Arabic abstract equivalence after the corrections

| Change | English | Arabic | Equivalent |
|---|---|---|---|
| M2 | "differences from CaMeL's policy layer, the prompt-injection detector and the tool filter were non-significant after Holm adjustment." | «ولم تكن الفروق بينها وبين طبقة السياسات في CaMeL وكاشف حقن الأوامر ومرشّح الأدوات دالة إحصائياً بعد تصحيح Holm.» | Yes |
| Length only | "now" and "placed" removed; no content change | No change needed | Yes |

**All other sentences are unchanged** and were found equivalent in the previous review:
- D1 checks; provenance as evidence, not proof; no semantic equivalence;
- Advisory Configuration and the layer roles;
- 11,731 episodes; the post-hoc label;
- 44.0% against 52.4%; 31.1%;
- the residual gaps;
- development-data evidence.

**Word counts (body):** English 400; Arabic 389. Both are within the 400-word limit.

## 3. Quality gate

| Check | Result |
|---|---|
| Rebuild | DOCX and PDF built; two identical layout passes; all TOC, table and figure entries located |
| Pages | **131 PDF pages in total; 119 excluding appendices** (12 appendix pages; 15 preliminary pages included). Measured from the rendered PDF by the build's page map (`validation_logs/page_map.json`) and `pdfinfo` |
| Chapter 5 numbers against stored outputs | **95 checks, 0 mismatches**. Previously 92; the three restored Table 5.9 rows add three checks |
| Test suites (no code changed) | 886 passed, 26 skipped, 1 expected failure (`validation_logs/test_log.txt`) |
| Citations | 52 references, all cited |
| Scope of changes | `git status`: no file outside `FINAL_TARGETED_CORRECTIONS/` changed. The audited edition (`FINAL_SCIENTIFIC_CORRECTION_AUDIT/`, commit `c38aa25`) is preserved |
| Visual check | Figure 3.1 and its caption together on page 35. Tables 3.5, 5.9 and 5.10 render with the new rows and header |

**Observed but not corrected (outside the review's scope).** In Table 5.9 the narrow "Holm p" column wraps short values, for example "0.001" as "0.00 / 1". The same wrap is present in the audited edition, so it is a layout issue, not a content error. It is recorded for the formatting pass (`Remaining_Supervisor_Decisions.md` §3).
