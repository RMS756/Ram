# Placeholder Closure Report and Missing-Information Register

**Date:** 1 December 2026. **Edition:** `thesis/REM_Thesis_Submission_2026_FINAL.docx` (final-submission edition, branch `claude/rem-thesis-final-submission`: 144 pages; 126 excluding appendices). **15 placeholders remain**: the 14 below plus a logo placeholder added to the Arabic abstract page (p. 130), because guide item 11 requires the logo on the abstract pages of both models 5 and 6. The current register is `ACADEMIC_REVIEW/15_FINAL_SUBMISSION_BLOCKERS.md` §3.

**Rule followed:** no personal or institutional detail was invented. A value was filled only where a repository record supplied by the student gives it. Each filled value is listed for the student to confirm.

## 1. Summary

| | Occurrences |
|---|---|
| Placeholders in the consolidation edition (`FINAL_THESIS_CONSOLIDATION`) | 25 (10 kinds) |
| Filled from a student-supplied repository record (**confirmation still needed**) | 10 |
| Closed by omitting an optional page (Dedication) | 1 |
| **Remaining placeholders** | **15** (7 kinds; logo ×3 since the final-submission round) |

## 2. Closed items

| # | Item | Where (PDF page) | Old text | New text | Basis |
|---|---|---|---|---|---|
| C1 | Supervisor name (cover) | 1 | [Supervisor name, as approved] | Prof. Omar Ahmed Alzubi (FINAL_v3; "Ahmad" in earlier editions) | `REM_FINAL_THESIS/final_five_chapters/audit/UNRESOLVED_SUPERVISOR_DECISIONS.md`, item N-1: "The latest instruction names Prof. Omar Ahmad Alzubi as Supervisor and Dr. Husam Fakhouri as Co-Supervisor" |
| C2 | Supervisor name (declaration) | iii | same | same | same |
| C3 | Supervisor name (English abstract page) | xii | same | same | same |
| C4 | Supervisor name (Arabic abstract) | 125 | [اسم المشرف كما هو معتمد] | أ.د. عمر أحمد الزعبي | same record, item N-3 (Arabic spellings) |
| C5–C8 | Co-supervisor name (cover, declaration, English abstract, Arabic abstract) | 1, iii, xii, 125 | [Co-supervisor name, if any, as approved] / [اسم المشرف المشارك، إن وجد] | Dr. Husam Fakhouri / د. حسام فاخوري | same record, items N-1 and N-3 |
| C9 | Committee row 1 (Chairman) name | ii | [Name of Supervisor] | Prof. Omar Ahmed Alzubi (FINAL_v3; "Ahmad" in earlier editions) | The committee model lists the supervisor as Chairman; name from C1 |
| C10 | Committee row 2 (Co-chairman) name | ii | [Name of Co-supervisor] | Dr. Husam Fakhouri | As C9 |
| C11 | Dedication | (page removed) | [Dedication: optional; …] | Page and its table-of-contents entry omitted | Guide, table-of-contents model (p. 13): "Dedication (if available)". To add one, put the text in `front.json` → `dedication` and rebuild; the page and TOC entry return automatically |

**Confirmation needed for C1–C10.**
- The record says: "Confirm roles and exact names/titles against the official appointment record."
- Crossref spells the co-supervisor's first name **"Hussam"** in one publication (Kanaker *et al.*, 2026). The thesis uses **"Husam"**, as in the record. Confirm which spelling the appointment letter uses.
- Confirm the titles "Prof." and "Dr." and the Arabic forms «أ.د.» and «د.».

## 3. Remaining placeholders (register)

| # | Exact text in the document | File to edit | PDF page | Replacement needed | Mandatory? | Owner |
|---|---|---|---|---|---|---|
| R1 | `[University logo — to be inserted by the author]` (cover) | Insert in Word, or replace the line in `thesis/tools/build_thesis.py` (cover) | 1 | Official university logo image | **Yes** (guide, cover model 2) | Student (logo from the Faculty) |
| R2 | `[University logo — to be inserted by the author]` (English abstract page) | as R1 (abstract head) | xii | Official university logo image | **Yes** (guide, abstract model 6) | Student |
| R3 | `[degree title as approved by the Faculty of Graduate Studies]` | `thesis/front/front.json` → `degree` | 1 | Exact degree and specialization title, e.g. "…Master's Degree in ⟨programme⟩" | **Yes** | Student / Faculty |
| R4 | `[Month, Year]` | `front.json` → `month_year` | 1 | Month and year of submission | **Yes** | Student |
| R5 | `[date]` | `front.json` → `defense_date` | ii | Defense date | **Yes** | Student (after the defense) |
| R6 | `[Name of Committee Member]` (row 3) | `front.json` → `committee[2][0]` | ii | Name | **Yes** | Faculty appointment |
| R7 | `[Name of Committee Member]` (row 4) | `front.json` → `committee[3][0]` | ii | Name | **Yes** | Faculty appointment |
| R8 | `[Name of External Examiner]` (row 5) | `front.json` → `committee[4][0]` | ii | Name | **Yes** | Faculty appointment |
| R9–R12 | `[Academic Rank, Specialization]` (rows 1–4) | `front.json` → `committee[i][2]` | ii | e.g. "Professor, Computer Science" | **Yes** | Student / committee |
| R13 | `[Academic Rank, Specialization, University]` (row 5) | `front.json` → `committee[4][2]` | ii | Rank, specialization, university | **Yes** | Student / committee |
| R14 | `[Acknowledgement: to be written by the author. …]` | `front.json` → `acknowledgement` | iv | The student's own text, limited to the supervision and examination committees and those who helped (guide p. 12, item 5) | **Yes** (listed in the TOC model without "if available"). If the Faculty confirms it is optional, delete the page as was done for the Dedication | Student |

## 4. Details that are filled but must be confirmed by the student

| Item | Current value | Source | Action |
|---|---|---|---|
| Student's name (English) | Rawan Al-Lahham | Repository records | Confirm the spelling used in university records |
| **Student's name (Arabic)** | **«روان اللحام»** | Repository records (item N-3); **not changed** | Confirm or correct it in `tools/abstracts/abstract_ar_submission.md`, then rerun `tools/rebuild_and_check.sh` |
| Supervisor and co-supervisor names and titles | See §2 | Item N-1 | Confirm against the appointment letter |
| Committee roles | Chairman = supervisor; Co-chairman = co-supervisor | Guide committee model | Confirm with the Faculty |

## 5. How to fill the remaining items

1. Edit `FINAL_UNIVERSITY_SUBMISSION/thesis/front/front.json`, or change `tools/apply_submission_edits.py` so the values are logged.
2. Run `FINAL_UNIVERSITY_SUBMISSION/tools/rebuild_and_check.sh` from the repository root.
   - **Note:** that script re-applies the logged edits from the consolidation, so direct edits to `front.json` are overwritten.
   - For a manual edit, run only the build step (`BUILD_INSTRUCTIONS` in `10_Word_Export_Instructions.md`).
3. Insert the logo in Word on the cover and the English abstract page, then export the PDF (`10_Word_Export_Instructions.md`).
