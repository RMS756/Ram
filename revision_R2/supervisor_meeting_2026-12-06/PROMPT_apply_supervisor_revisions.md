# Prompt for Claude Code: apply the supervisor's revisions of 6 December 2026 to the REM thesis

Copy everything below the line into a new Claude Code session on the `RMS756/Ram` repository.

---

You are revising my master's thesis (REM / REM_ADV, Al-Balqa Applied University) to apply the corrections my supervisor gave me in a page-by-page review meeting on 6 December 2026. The thesis must be ready for the external examiner within about one week. Work carefully: this is a thesis, so a faithful, verifiable edit matters more than speed.

Report to me **in Arabic**. Write the thesis text itself in **American English**.

## 0. Ground rules (read first, they override everything else)

1. **Read `CLAUDE.md` on the target branch before touching anything.**
   - Its "SUPERVISOR DECISIONS IN FORCE" section and its hard-stop rules apply.
   - The supervisor's 6 December instructions below are a *later* supervisor decision.
   - Where one conflicts with `CLAUDE.md` (the main case is decision 5, "RQ1–RQ3 retained without rewording"), follow the 6 December instruction.
   - Record it as **decision 6** in that section:
     - date 6 December 2026;
     - source: meeting recording, transcribed automatically and confirmed by the student on 9 December 2026;
     - pointer to the notes report.
2. **Do not change any scientific content.** That means no:
   - number, result, statistical conclusion or test;
   - D1 rule, layer role or protocol;
   - reference entry, except formatting;
   - code under `FINAL_DEFENSE_IN_DEPTH_ARCHITECTURE_REVIEW/` or any experiment code.

   This revision changes wording, structure, headings, captions, cross-references and formatting only. If an instruction seems to need a scientific change, **stop and list it**; do not decide it.
3. **Do not fabricate.**
   - No new numbers, citations or results.
   - No claim that a source was read in full when it was not.
   - No claim that you inspected a page visually unless you rendered it and looked at it.
   - No claim of supervisor approval beyond what is written here.
4. **Keep the limitations honest.** The supervisor asked to remove *self-diminishing phrasing* (item G11). He did **not** ask to hide limitations.
   - Every real limitation must stay, stated neutrally and factually in the limitations sections (§1.8, §3.9 renamed, §5.10.5, §6.3). Examples: replay only; no live agents; no adaptive attackers; development data; not evaluated for deployment.
   - Example: "REM_ADV is not claimed to be robust to adaptive attackers" becomes "Robustness to adaptive attackers was not evaluated (Section 4.2)".
   - Never turn a removed disclaimer into a positive claim of novelty, superiority, robustness or readiness.
5. **Keep the earlier editions untouched.** Do not modify:
   - `FINAL_THESIS_CONSOLIDATION/`;
   - the FINAL (`474a044`) and FINAL_v2 (`ae59972`) DOCX/PDF;
   - the earlier edit layers.

   The output is a new edition, **FINAL_v3**.
6. **Branch and publishing.**
   - Work on a new branch created from `origin/claude/rem-thesis-final-submission` (head `ae59972`). Name it `claude/rem-thesis-supervisor-revision-2026-12-06`, unless your session designates a development branch, in which case use that one.
   - Do not merge into `main`.
   - Do not open a pull request unless I ask.
   - Commit in logical steps and push.

## 1. Sources

| What | Where |
|---|---|
| Edition the supervisor reviewed (his page numbers refer to it) | `FINAL_UNIVERSITY_SUBMISSION/thesis/REM_Thesis_Submission_2026_FINAL.pdf` (commit `474a044`) |
| Edition to revise (newer: FINAL plus 23 editorial "G-edits") | FINAL_v2: `FINAL_UNIVERSITY_SUBMISSION/thesis/src/*.md`, `thesis/front/*`, built by `FINAL_UNIVERSITY_SUBMISSION/tools/rebuild_and_check.sh` |
| Full list of the supervisor's notes, with timestamps, FINAL page numbers and note IDs (G1–G13, A1–A3, C1-1…C6-6, R-1, R-2, P-1, P-2) | `git show origin/claude/rem-thesis-revision-r2-j1px4f:"revision_R2/supervisor_meeting_2026-12-06/ملاحظات_اجتماع_المشرف_2026-12-06.md"` (in Arabic). **Read it in full.** Section 2 below is the authoritative, already-resolved version of those notes. |
| Build pipeline | `rebuild_and_check.sh` applies edit layers in order to `FINAL_THESIS_CONSOLIDATION/thesis`. The layers are `apply_submission_edits.py` → `apply_final_audit_and_humanization.py` → `apply_final_submission_revision.py` → `apply_editorial_standard_revision.py`. It then builds with `thesis/tools/build_thesis.py` and runs the checks in `FINAL_UNIVERSITY_SUBMISSION/tools/`. |

**How to implement:**
- Study `apply_editorial_standard_revision.py` and follow the same convention.
- Write a new layer, `FINAL_UNIVERSITY_SUBMISSION/tools/apply_supervisor_revision_2026_12_06.py`, that runs **after** the editorial-standard layer.
- Every edit is exact, must match exactly once, has an ID (S001, S002, …), the supervisor note ID it implements, and a reason. Log every edit to `FINAL_UNIVERSITY_SUBMISSION/supervisor_revision_edits.json`.
- Add an integrity guard like the G-layer's:
  - fail if an edit introduces a number not already in the thesis (section, table, figure and algorithm numbers excepted);
  - fail if it introduces a new citation, or changes a code span or the pseudocode body;
  - fail if it adds "significant".
- Formatting changes go into `build_thesis.py` (which is shared). Make sure the frozen editions are not rebuilt.
- Add the new layer to `rebuild_and_check.sh`. Set the output name to `REM_Thesis_Submission_2026_FINAL_v3`.

## 2. The changes to make

FINAL page numbers are given only to help you find the passage; locate everything by its text or heading in the FINAL_v2 sources.

### 2.1 Global rules: apply everywhere

The supervisor said these errors occur throughout and he would not repeat them. Apply them to:
- the front matter;
- both abstracts, where relevant;
- all six chapters;
- the appendices;
- captions;
- the text you add.

**G1. American spelling throughout.**
- Convert every British form, for example:
  - -ise / -isation / -ising → -ize / -ization / -izing;
  - behaviour → behavior; defence → defense; analyse → analyze; labelled/labelling → labeled/labeling; modelling → modeling;
  - favour → favor; colour → color; centre → center; catalogue → catalog; judgement → judgment; fulfil → fulfill; programme → program; whilst → while; amongst → among.
- **Exceptions:** titles of cited works in the reference list and in quotations, proper names, product names and code identifiers.
- Produce the list of forms found and changed.

**G2. Bold run-in labels ending with a period.** Examples: `**Data.**`, `**Integrity.**`, `**Scope.**`, `**What a defense must stop.**`, `**The practical problem.**`. Remove every one, choosing case by case:
- (a) make it a label followed by a colon and its explanation;
- (b) merge it into the sentence;
- (c) delete it when it adds nothing.

No paragraph may begin with a bold phrase that ends in a period. Log the choice for each.

**G3. No questions as openers.** No paragraph may begin with a question. No heading may be a question or a negative ("What X does not do").

**G4. No two headings in a row.** There must be at least one sentence of body text between any heading and its first subheading. Write a short lead-in of one or two sentences that says what the subsections cover, using only content already in the thesis. Cases include 2.5/2.5.1, 2.12/2.12.1, 4.4/4.4.1, 4.5/4.5.1, 4.6/4.6.1, 5.2/5.2.1, 5.5/5.5.1, 5.6/5.6.1 and 5.10/5.10.1. Find them all with a script.

**G5. Every table, figure and algorithm:**
- has a number and a title;
- is introduced and explained in the paragraph **before** it;
- is referred to in the text by number, e.g. "as shown in Table 3.7" or "Table 3.2 lists …".

The explanation belongs in the paragraph, not in the caption. Several tables currently have **no caption at all**; find every pipe table not preceded by a `Table:` line. Known ones:
- the stage table in §1.2;
- the chapter table in §1.10;
- the four study tables in §2.11.1 (Progent, NEXUS, ToolFence, MELON);
- the table before §2.4;
- the "Three terms are used throughout" table and the design-principles table in Chapter 3;
- the Layer 1 field-labeling tables (FINAL pp. 37–38);
- the table at the end of FINAL p. 39;
- the scope/threat-model, assumptions, M1/M2/M3, stage-1 architecture, comparator, selection-rule, sensitivity-analysis and §4.11 tables in Chapter 4;
- the tables at the start of FINAL p. 80, at the end of p. 81 (REM_ADV against Full REM on P1) and at the start of p. 84 (attack categories) in Chapter 5.

Renumber all tables and figures sequentially within each chapter, and update every cross-reference, including those in the appendices, Table 1.1 and the lists of tables and figures.

**G6. Caption format.**
- Captions are **not bold** and have **no period after the number**, e.g. "Table 2.1 Mechanisms of related studies", not "Table 2.1. …".
- Captions are short titles. Any explanatory or legend text now in a caption (abbreviation keys, evidence levels, population sizes, measure notes) moves to a **table note** placed directly below the table.
- Table notes: 10 pt, justified, with a bottom border on the table above them, so they read as a note to the table rather than part of it.
- Figure captions stay below the figure, also not bold. Long explanatory text moves into the paragraph above the figure.

**Conflict to record, not resolve.** The university formatting guide, as recorded in `01_Formatting_Compliance_Report.md` row 17, says captions are bold. The supervisor said not bold. Follow the supervisor. Record the deviation in the compliance report, and list it in the open items for me to confirm with the faculty.

**G7. Interpret results tables.** For every results table (Chapter 5 in particular), the paragraph must say:
- what the numbers mean;
- how the rows differ;
- why values rise or fall;

so that a reader understands the finding without reading the table. Use only numbers already in that table or in the thesis. Do not add any new statistical claim.

**G8. Chapter headings.**
- "Chapter One" (Two, …) on its own line, then the chapter title on the next line, centered.
- The title is in Title Case: capitalize the first letter of each major word, with small function words (and, of, the, for, in), not all capitals. Example: "Chapter Three" / "The Proposed REM Framework".
- Acronyms (REM, REM_ADV, D1) stay in capitals.
- Make sure the TOC, the PDF outline and the page-map scripts still work after the change.

**G9. Chapter opening.** Every chapter begins with a short unnumbered overview paragraph, two or three sentences long, before section x.1, saying what the chapter covers. Where a chapter already has one (Chapter Three's §3.1 Overview may stay), keep it.

**G10. Remove "establish" and all its forms.** This covers establish, established, establishes, establishing, establishment and Established, everywhere in the thesis, including headings such as "What is (not) established" and §2.12.1. The student confirmed this word on 9 December.
- Rephrase each sentence with a precise, plain alternative that keeps the meaning. Example: "What prior work has shown" / "What prior work has not yet shown"; or name the specific finding.
- Also remove other vague, empty labels the supervisor objected to.
- At the end, `grep -i establish` over the sources and the rendered text must return nothing, except inside titles of cited works (currently none).

**G11. Remove self-diminishing phrasing.** Remove these, subject to rule 0.4:
- "These are contributions of evidence";
- "The thesis does not claim that any mechanism is new, that REM_ADV is the best defense in general, … or that it is ready for deployment" (§1.7);
- "The contributions of this thesis are contributions of evidence; no mechanism is …" (§6.4);
- "The answer the evidence supports is modest" (§6.7, which is deleted; see C6-6);
- any similar phrasing.

In §1.4, "An evidence gap, not a mechanism gap. Every mechanism used in this thesis is published…" becomes a neutral, accurate statement. For example: REM_ADV integrates published mechanisms into a five-layer framework, and the contribution lies in the framework's implementation, the controlled comparison and the layer analysis. Attribution to the original authors must remain.

**G12. No research-question labels in Chapter Five headings.** Remove "RQ1:", "RQ2:" and "RQ3:" from the section headings. The answer to each question is given in a paragraph that begins along the lines of "Based on these results, the answer to the first research question is …".

**G13. References.**
- Format the reference list consistently: justified, with a hanging indent.
- Check every in-text citation against the reference list, both ways, using `thesis/tools/check_citations.py`. Also check that each citation sits next to the claim it supports.
- The supervisor specifically flagged "(Abasıkeleş Turgut and Gümüş, 2026; abstract)" in §2.8.4 (FINAL p. 22) and a citation on FINAL p. 29. Check every citation on those two pages against its reference entry (authors, year, title).
- **Remove the evidence-level annotations from inside citation parentheses**: "; abstract" and "; ToolFence, abstract". In-text citations follow the thesis's standard (Author, Year) style.
- Keep the evidence-level disclosure honest elsewhere. Use the evidence-level column of the comparison table, or one sentence in §2.1 stating that some studies were read at abstract level only and where they are listed.
- If arXiv is reachable and you read a full text, you may record it as full-text checked, with the arXiv ID. Never upgrade a level you did not check.

### 2.2 Specific changes, by location

**Front matter and abstracts**
- **A1.** The supervisor's name is **Prof. Omar Ahmed Alzubi** (not "Ahmad"). Fix it in:
  - `front/front.json` (supervisor and committee);
  - the declaration ("under the supervision of …");
  - the English abstract header;
  - `09_Required_Personal_and_Institutional_Details.md`;
  - anywhere else it appears.

  Leave the Arabic spelling أحمد as it is.
- **A2.** The abstract's length is fine. Rewrite it so that it states, concisely, **what the thesis contributes and what it found**: "the essence of the thesis", so that a reader knows the work from the abstract alone. Use only claims and numbers already in the thesis.
- **A3.** In the abstract, the sentence "completed 44.0% of benign tasks, against 52.4% without defense" must make clear:
  - that these are this thesis's own measurements, on the same recorded episodes;
  - that 52.4% is the no-defense baseline;
  - what "benign tasks" are.

  Any comparison with published defenses (CaMeL, NEXUS, the AgentDojo defenses) is presented explicitly as a comparison. Apply the same clarity to the preceding paragraph.
- Update the Arabic abstract to match the English one in content.

**Chapter One**
- **C1-3.** §1.3, "The practical problem": rewrite the three points as three questions, each ending with "?", introduced by a full sentence.
- **C1-2.** Check the "three points" sentences in §1.3 and §1.4 (FINAL pp. 4–5) for singular/plural agreement errors, and fix any you find.
- **C1-5.** §1.4 Research gap:
  - replace the bold labels with one short paragraph of two or three sentences explaining how the gap was derived (from the REM v1.0 evaluation and from the literature in Chapter Two);
  - the section must be understandable without reading Chapter Two;
  - keep the three gap points (G1–G3), because Table 1.1 refers to them;
  - no "established" (G10).
- **C1-7, C1-8.** §1.5 Objectives: reduce from **seven to five** by **merging, not deleting**.
  - Objectives 1 and 2 become one objective. Its wording starts "Audit the previous studies …", not "Audit the project's earlier studies". It still contains the literature review and the derivation of the gap.
  - Objectives 5 and 6 become one objective: compare, measure each layer's contribution, and select the configuration by declared rules.
  - Renumber the objectives and update every reference to an objective number.
  - Save the before/after text in the change log.
- **C1-9.** §1.6: delete the sentence "The supervisor has approved all three (Appendix E)." Keep the statement that the questions can be answered with recorded replay, worded so that it is clear why live or adaptive testing was not possible.
- **C1-10.** §1.6:
  - shorten **RQ1** and **RQ2** so that each is direct and specific, about two lines;
  - move operational detail (the three outcome measures, the three configurations) into a sentence right after the questions, so nothing is lost;
  - **RQ3 stays as it is**;
  - the meaning and scope of each question must not change;
  - save the before/after text for me to show the supervisor.
- **C1-11.** §1.7: delete "The contributions are bounded by the evidence reported in Chapter Five". Do not tie the contributions to a chapter. Open with one or two lines introducing the four contributions.
- **C1-12.** Remove the end of §1.7 ("These are contributions of evidence. The thesis does not claim …"), per G11 and rule 0.4.
- **C1-13.** At the first mention of REM_ADV in §1.7, state plainly that it is the framework developed in this thesis: its final configuration.
- **C1-14.** §1.8:
  - separate **Scope** from **Limitations** clearly, each item labeled as one or the other and briefly explained;
  - "Evidence mode" and "Data history" are limitations; "Not covered" is a limitation;
  - move into this section the paragraphs from Chapter Two that state limitations of *this thesis* (C2-3, C2-4).
- **C1-15.** §1.9: resolve "Data.", "Code." and "Integrity." per G2, and add one sentence before the three Integrity bullets introducing them.
- **C1-16.** Rename §1.10 to "Organization of the Thesis" or "Thesis Organization" (American spelling), in section-heading case consistent with the other sections. Caption its table (G5).
- **C1-1, C1-4.** No change: the linking sentences in §1.2, and in-text "Chapter Two" references.

**Chapter Two: "Literature Review"**
- **C2-1, C2-2.** Remove the "What a defense must stop." run-in before §2.3. In §2.3, describe each defense in a sentence (what it does) instead of using bold labels.
- **C2-3, C2-4.** The sentence "Both are limitations of the thesis (Section 6.3)", and the paragraph before §2.4 that discusses limitations of this thesis, move to §1.8. Limitations of *other* studies stay in Chapter Two.
- **C2-5.** After the table before §2.4, add a sentence of the form "Based on the table above, …" stating what the table shows.
- **C2-6.** §2.5, §2.5.3 and §2.6.1: resolve the bold labels (G2), and give the numbered points 1 and 2 a lead sentence.
- **C2-7.** Table 2.1 caption becomes "Mechanisms of related studies" (the supervisor: not "closest"). The level legend moves to a table note (G6).
- **C2-8.** §2.11.1, the four study tables (Progent, NEXUS, ToolFence, MELON):
  - give each a number and a title;
  - delete the question that opens the paragraph ("What the four studies share and what they lack");
  - write a paragraph that introduces and explains the four tables.
- **C2-9.** Table 2.2: caption per G6.
- **C2-10, C2-12.** §2.12 Research gap:
  - no consecutive headings;
  - rewrite the "What is not established" part without that word (G10);
  - remove the heading of §2.12.2 ("Directions not retained") and keep its text, after Table 2.3 or at the end of §2.12;
  - if only one subsection remains, merge it into §2.12.
- **C2-11.** Table 2.3 caption becomes "Research gap summary".
- **C2-13.** §2.13 is renamed "Chapter Summary". Use the same name for the closing section of every chapter: 3.11, 4.12, 5.11.

**Chapter Three: title becomes "The Proposed REM Framework"**
- **C3-1.** Drop "and the D1 Algorithm" from the chapter title. D1 is composed of published mechanisms and remains fully described in the chapter.
- **C3-2.** The "Three terms are used throughout:" table:
  - give it a number and a title, e.g. "Terms used in this thesis";
  - replace the colon-ended lead-in with a sentence that introduces it.
  - **Fix the layout defect:** "REM_ADV" wraps to "REM_AD" / "V" in the first column, which the supervisor misread as "REM_AD". Widen the column or prevent breaking.
  - Then scan the whole PDF for other identifiers broken across lines.
- **C3-3.** §3.1 Overview: give the full name first, then the abbreviation ("… Runtime Evaluation and Mitigation (REM)."). Follow with "It has five layers …". Italics, if any, only on the name.
- **C3-4.** Explain "Advisory Configuration" at its first use in the chapter, not only later.
- **C3-5.** Design-principles table: number, title and introduction.
- **C3-6.** Figure 3.1:
  - a short caption stating that it shows REM_ADV, e.g. "Figure 3.1 Architecture of REM_ADV";
  - the explanation moves into the paragraph above the figure;
  - caption per G6.
- **C3-7.** Layer 1 field-labeling tables: number, title and explanation. Complete the sentence "… labeled field by field as trusted or untrusted, as shown in Table 3.x".
- **C3-8, C3-9, C3-11, C3-15.** Tables 3.2, 3.4 and 3.6, and the table at the end of FINAL p. 39: captions per G6; each tied to its paragraph, e.g. "Table 3.2 lists …".
- **C3-10.** Table 3.3 caption shortened to "State-changing tools". The detail ("their identity arguments and the checks that apply") moves into the paragraph before the table.
- **C3-12.** §3.7.4/§3.7.5:
  - give the pseudocode a number and name: "Algorithm 1 …", with a title naming what D1 does;
  - refer to it in the text and in the code map in Appendix B;
  - in the worked example, explain that `send_money` is a function of the AgentDojo banking suite (see Table 3.3).
- **C3-13.** Worked example: the run-in labels (injected payment, etc.) follow G2.
- **C3-14.** §3.9 "What REM_ADV does not do" becomes "Limitations of REM_ADV", with neutral limitation statements (rule 0.4).

**Chapter Four: title becomes "Framework Methodology"**
- **C4-3.** Chapter title "Framework Methodology". Rename §4.1 "Research design" to "Framework Design". The supervisor's words in the recording were "Chapter 4 is Framework Methodology … then 4.1 Framework Design". **List both in the open items for confirmation**, because §4.1's content is about research stages.
- **C4-4.** §4.2: resolve the "Agent." and other run-ins (G2).
- **C4-5.** Add a lead-in paragraph for the boundary/monitoring/design table. Before the list of assumptions, add one or two sentences saying what they are and why they are stated here.
- **C4-6.** §4.3: caption and explain its table.
- **C4-7.** Consecutive headings (G4).
- **C4-8.** The M1/M2/M3 tables (FINAL pp. 55–56): number, title, and a link to the outcome definitions.
- **C4-9.** §4.6.2: before "Stage 1", explain what the stages are and what they are part of. Caption and introduce the stage-1 architecture table.
- **C4-10.** Write in the text what the student explained orally: D1 = provenance authorization + transaction-integrity rules; D2 = D1 + detection. Use the thesis's own definitions; check them against Appendix B and the D1 specification.
- **C4-11.** The separate comparator table below Table 4.4 (no defense, deny-all, …), and the selection-rule table: number, title, a link to Table 4.4, and an explanation.
- **C4-12.** The ablation design content is fine; fix the run-ins only. The sensitivity-analysis and §4.11 tables need a number, title and explanation.

**Chapter Five**
- **C5-1.** Keep the chapter title, formatted per G8. Add the overview paragraph (G9).
- **C5-2.** "Reading the results" is not a thesis section name. Its content becomes the chapter's unnumbered introduction.
- **C5-3.** §5.2 "Implementation and its verification" becomes §5.1, titled "Experiment Implementation and Verification". All later sections shift up by one.
  - Build an explicit old→new section-number map.
  - Update **every** "Section 5.x" reference across the thesis, including Table 1.1, the appendices, Chapter Six and the G-edits.
  - Verify the update with a script.
- **C5-5, C5-7.** Remove the RQ labels from the headings (G12). Use descriptive result headings, e.g.:
  - "Results: Comparison with Published Defenses";
  - "Results: Layer Contributions and Operational Configuration";
  - "Results: Robustness Across Populations and Attack Categories".
- **C5-6.** Between the comparison heading and its "Track A" subsection, add a paragraph explaining what Track A and Track B are and why there are two tracks.
- **C5-8.** Figure 5.1: shorten the caption. Everything after "… under attack." moves into the paragraph, which refers to the figure by number. Do the same for any other long figure caption.
- **C5-9.** "Answer to RQ1" and "Answer to RQ2": rewrite as paragraphs beginning "Based on these results, …" (G12).
- **C5-11.** Table 5.11 caption: "Layer contribution (P1)". Give it a fuller explanation (G7).
- **C5-12.** Table 5.12 (advisory signals): the title is fine. The one-line explanation must become a real interpretation of the numbers (G7).
- **C5-13.** Caption, number and explain the tables at the start of FINAL p. 80 and at the end of p. 81 (REM_ADV against Full REM on P1).
- **C5-14.** In the robustness section, expand "Table 5.13 gives the results in the other four populations" into an explanation. The Table 5.13 caption is fine; remove "RQ3:" from it.
- **C5-15.** Caption the attack-category table (FINAL p. 84). "Answer to RQ3" becomes a concise paragraph of two or three sentences. A heading must never be followed directly by a table: put a paragraph before it.
- **C5-16.** Give Table 5.14 a clearer title, e.g. "Legitimate work refused by REM_ADV (P1)", and an explanation.
- **C5-17.** §5.9 Runtime and memory (Table 5.15): add an explanation.
- **C5-18.** Threats to validity (Table 5.16): add a short summary before the table saying what it shows.
- **C5-19.** §5.11 "Summary of the answers" becomes "Chapter Summary", written as prose. It does not start with "RQ1." bullets.
- **C5-10.** No change (unclear in the recording); list it.

**Chapter Six: "Conclusions and Future Work"**
- **C6-1.** Heading format per G8.
- **C6-3.** §6.4: remove "The contributions of this thesis are contributions of evidence; no mechanism is …" (G11). State the contributions positively and accurately.
- **C6-4.** §6.5 is renamed "Practical Recommendations".
- **C6-5.** §6.6 Future work:
  - introduce it as work that could not be completed within the available time, tools and resources, and that a researcher continuing this work could carry out;
  - keep the existing items' substance, more concisely;
  - keep the blocked design items exactly as blocked: do not specify them.
- **C6-6.** **Delete §6.7 "Concluding remarks" entirely**, and update any references to it. Make sure the chapter still ends properly, with §6.6 or a short closing sentence that adds no claims.
- **C6-2.** §6.2: no change.

**Appendices**
- Apply G1, G5, G6 and G10.
- Update all cross-references after renumbering.
- Appendix E ("Decisions confirmed by the supervisor"): add the 6 December 2026 revision decisions as a dated entry. Describe them factually: source, the meeting recording, confirmed by the student.

## 3. Verification: all must pass before you report

Write the checks as scripts in `FINAL_UNIVERSITY_SUBMISSION/tools/`. Save their outputs in `validation_logs/`.

1. `grep -i establish` finds nothing in the sources (front matter, chapters, appendices) or in the text extracted from the FINAL_v3 PDF.
2. No British forms remain from your G1 list, apart from the documented exceptions.
3. Captions:
   - every pipe table has a `Table:` caption;
   - every figure is captioned;
   - the pseudocode is captioned "Algorithm 1 …";
   - no caption is bold;
   - no caption has a period right after its number.
4. Every table, figure and algorithm number is referred to in the body text before (or at) its position.
5. No heading is followed directly by another heading, and no heading is followed directly by a table or figure.
6. No paragraph starts with a bold phrase ending in a period. No paragraph or heading starts with a question.
7. No Chapter Five heading contains "RQ".
8. Every "Section x.y", "Table x.y", "Figure x.y" and "Algorithm n" reference resolves to an existing target.
9. Numbers:
   - the thesis's existing number checks pass: `check_thesis_numbers_final.py`, `final_numeric_trace`, `consistency_scan`, `term_inventory`, `verify_audit_claims.py`;
   - any number removed by a deletion (e.g. §6.7) is listed with its reason;
   - no number is new.
10. Citations: `check_citations.py` passes, and the set of cited works is unchanged.
11. The integrity guard of your edit layer passed.
12. `rebuild_and_check.sh` runs end to end and produces `REM_Thesis_Submission_2026_FINAL_v3.docx` and `.pdf`. The lists of tables, figures and the TOC are correct.
13. **Visual check.** Render these PDF pages to PNG and look at them yourself:
    - the cover and declaration (name);
    - the abstract;
    - one chapter opening page;
    - Table 2.1 with its note;
    - the terms table in Chapter Three;
    - Figure 3.1;
    - Algorithm 1;
    - one Chapter Five results table with its note;
    - the end of Chapter Six;
    - the first reference page.

    Report only what you actually viewed.

The PDF fonts problem (Liberation/DejaVu instead of Times New Roman) is a known, separate blocker. Do not claim it is solved unless `verify_pdf_fonts.py` passes.

## 4. Deliverables (reports in Arabic)

In `FINAL_UNIVERSITY_SUBMISSION/SUPERVISOR_REVISION_2026-12-06/`:

1. `01_سجل_التعديلات.md`: every supervisor note ID, its status, the S-edit IDs that implement it, and its location in FINAL_v3. Status is one of: done / partly done / not done (why) / needs confirmation.
2. `02_قبل_وبعد.md`: before/after text for the abstract (EN and AR), the objectives, RQ1 and RQ2, §1.4, §1.7, §1.8 and the removed §6.7. This is what I will show the supervisor.
3. `03_بنود_مفتوحة.md`: everything that needs my or the supervisor's confirmation. At least:
   - bold vs. non-bold captions against the university guide;
   - the Chapter Four and §4.1 titles;
   - the Table 2.1 and 2.3 titles;
   - the Chapter Five section names;
   - C1-1, C1-4, C5-10, C6-2;
   - anything you stopped on.
4. `04_نتائج_التحقق.md`: the result of every check in Section 3, with log paths.

Also:
- update `FINAL_UNIVERSITY_SUBMISSION/README.md` (new edition row, verdicts unchanged unless a check changes them);
- update `07_Change_Log.md`;
- update `INTEGRITY_MANIFEST.sha256`;
- update `CLAUDE.md` (decision 6).

When you finish, send me a short summary in Arabic covering:
- what was done;
- what failed or was skipped;
- the open items;
- the path of the FINAL_v3 DOCX/PDF.
