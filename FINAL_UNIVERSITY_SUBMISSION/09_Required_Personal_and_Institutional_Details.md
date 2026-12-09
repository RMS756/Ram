# Required Personal and Institutional Details

Nothing below was invented. "From record" means a repository document supplied by the student gives the value; it still needs confirmation.

| # | Detail | Current value | Status | Who supplies it | Where it goes |
|---|---|---|---|---|---|
| 1 | Student name (English) | Rawan Al-Lahham | From record; confirm | Student | `front.json` → `student` |
| 2 | Student name (Arabic) | «روان اللحام» | From record (N-3); **not changed**; confirm | Student | `tools/abstracts/abstract_ar_submission.md` |
| 3 | Supervisor (English / Arabic) | Prof. Omar Ahmed Alzubi (spelling "Ahmed" given by the supervisor, 6 December 2026; applied in FINAL_v3) / «أ.د. عمر أحمد الزعبي» | From record (N-1, N-3); confirm name and title | Student, from the appointment letter | `front.json` → `supervisor`; Arabic abstract |
| 4 | Co-supervisor (English / Arabic) | Dr. Husam Fakhouri / «د. حسام فاخوري» | From record; **check "Husam" or "Hussam"** | Student | `front.json` → `cosupervisor`; Arabic abstract |
| 5 | Degree title | — | **Missing** | Faculty / student | `front.json` → `degree` |
| 6 | Month and year of submission | — | **Missing** | Student | `front.json` → `month_year` |
| 7 | Defense date | — | **Missing** | Student | `front.json` → `defense_date` |
| 8 | Committee member 3 (name; rank, specialization) | — | **Missing** | Faculty appointment | `front.json` → `committee[2]` |
| 9 | Committee member 4 (name; rank, specialization) | — | **Missing** | Faculty appointment | `front.json` → `committee[3]` |
| 10 | External examiner (name; rank, specialization, university) | — | **Missing** | Faculty appointment | `front.json` → `committee[4]` |
| 11 | Ranks and specializations of the supervisor and co-supervisor | — | **Missing** | Student | `front.json` → `committee[0][2]`, `committee[1][2]` |
| 12 | Acknowledgement text | — | **Missing** | Student | `front.json` → `acknowledgement` |
| 13 | University logo (image file) | — | **Missing** | Faculty | Inserted in Word (cover, English abstract) |
| 14 | Dedication (optional) | omitted | Optional | Student | `front.json` → `dedication` |
| 15 | Signatures (declaration, committee) | — | At submission | Student, committee | Printed copy; scanned for the CD |

**Candidates in older drafts, not used.** `REM_HUMANIZED_THESIS/text_front/front_matter.md` contains "Master of Science in Cybersecurity" and "Faculty of Artificial Intelligence — Department of Intelligent Systems". That file itself states that these "have not been verified against official records", so they were **not** used. Confirm or replace them for item 5.
