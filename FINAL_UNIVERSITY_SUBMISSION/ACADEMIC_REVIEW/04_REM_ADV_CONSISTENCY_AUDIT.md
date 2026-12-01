# REM_ADV Consistency Audit

**Baseline:** commit `ee48b73`.

**Approved design checked:**
- L1: evidence and provenance;
- L2: advisory threat detection;
- L3: advisory behavioural and action analysis;
- L4: the deterministic D1 decision engine;
- L5: mitigation and pre-execution enforcement;
- REM v1.0: historical baseline;
- no sixth layer and no feedback-loop layer.

**Method.**
- Chapters 1–6, the appendices, both abstracts and the list of abbreviations were read in full.
- Targeted searches were run for layer roles, "advisory", "enforc*", "sixth", "feedback", "learning loop", "risk score", "Modify", "historical" and "final/adopted".
- All four figures were inspected in the rendered PDF.
- The automated term inventory (`validation_logs/term_inventory.json`, 632 occurrences) was carried over from the submission build.

## 1. Layer roles across the document

| Requirement | Abstract (EN/AR) | Ch. 1 | Ch. 3 | Ch. 4 | Ch. 5 | Ch. 6 | Appendices / abbreviations | Status |
|---|---|---|---|---|---|---|---|---|
| **L1 supplies evidence and provenance; issues no verdict** | "D1 decides from context-layer evidence" | §1.2: "supplies the provenance evidence that D1 uses; it does not itself authorize or block a call" | §3.1 terms table; §3.3 and Figure 3.1 text; Table 3.1 ("supplies evidence to D1; issues no verdict"); §3.4 "Layer 1's place on the enforcement path" | Table 4.3 | Table 5.11 ("Enforcement path (evidence only)"; "no independent prevention") | §6.1; §6.7 ("one layer supplies the evidence") | Table E.1; REM_ADV abbreviation entry | Consistent |
| **L2 advisory threat detection** | "only record advisory signals" | §1.2 | §3.5 "Role in REM_ADV: advisory"; Table 3.1 | Table 4.3 ("L2 and L3 advisory") | Tables 5.4, 5.10, 5.11; §5.6.5 | §6.1; §6.5 (3) | Table B.1; Table E.1 | Consistent |
| **L3 advisory behavioural and action analysis** | as above | §1.2 | §3.6; Table 3.1. Availability coupling of its input tracker disclosed: a tracker fault aborts the step; fail-closed | Table 4.3 | Tables 5.10–5.12; §5.6.4 | §6.1 | Table B.1 | Consistent (coupling disclosed) |
| **L4 deterministic D1** | "D1, a deterministic algorithm" | §1.2 (stage 2), §1.7 | §3.7 (PA, TI, composition, pseudocode); §3.2 (6) "no score, weight, threshold or learned parameter"; Table 3.6 "Learned components: None" | §4.6.2 | Tables 5.1, 5.11 | §6.1 | Table A.1 (no D1 equation); Table B.2 (code map) | Consistent |
| **L5 enforces before execution, step-level** | "the mitigation layer enforces its verdict before execution" | §1.2 | §3.8, Table 3.5 ("Step-level … does not disable tools for the rest of the episode") | §4.2 boundaries table | Table 5.3 (IT18: observe mode executes the attack); Table 5.10 (without L5: 574 attacks) | §6.1 | Table E.1 | Consistent; matches the design lock's mitigation semantics (BLOCK = current call only) |
| **REM v1.0 = historical baseline** | "The initial design, REM v1.0, used a learned decision engine … D1 … replaced it" | §1.2 "retained as the historical baseline, and its learned decision engine is not part of REM_ADV" | §3.10; Figure 3.2 caption ("historical baseline … not the proposed architecture"); Table 3.6 | §4.1 ("The baseline is fixed") | Tables 5.5, 5.6 (baseline rows) | §6.1 "Starting point" | Table E.1 | Consistent |
| **No sixth layer, no risk-score layer, no feedback or learning loop** | — | — | §3.1 ("neither a sixth layer nor a separate framework"); §3.3 ("not a learning loop … the audit record is a log, not a layer"); §3.9 (first bullet) | — | — | — | — | Consistent. No contrary statement found anywhere |
| **No Modify verdict in D1** | — | — | §3.7.3; §3.9; Table 3.6 | — | — | — | Table E.1 | Consistent |
| **REM_ADV ≡ D1-only in verdicts** | — | — | §3.1 (configurations) | §4.9 (post-hoc analysis rests on this) | Table 5.4; §5.5.3 | — | Table B.1 | Consistent |

## 2. Figures, tables, captions and algorithms

| Item | Checked | Status |
|---|---|---|
| Figure 3.1 (architecture) | Solid outlines for L1, L4 and L5 (enforcement path); dashed for L2 and L3 (advisory); audit record drawn as a log; environment-to-L1 arrow explained as ingestion, not learning | Consistent |
| Figure 3.2 (REM v1.0) | Caption: historical baseline, not the proposed architecture | Consistent |
| Figure 5.1 (Track B) | Labels "Full REM" and "REM_ADV (= D1-only)" since the submission build. The earlier labels "REM 2.0 full" and "D1 only" were corrected; data unchanged | Consistent |
| Figure 5.2 (ablation) | Title "Ablation of REM"; arm codes as defined in Table B.1 | Consistent |
| Pseudocode §3.7.4 | `REM_ADV(call)` records the L2 and L3 signals as "advisory: no vote"; only D1 returns the verdict; execution only on ALLOW; ingestion only of executed outputs | Consistent with Table 3.5 and the code map (Table B.2) |
| Table 3.1 / Table 5.10 column "Layers on the enforcement path" | REM_ADV: "1, 4, 5 (2, 3 advisory)" | Consistent |
| List of Abbreviations | REM_ADV, D1, PA, TI, Full REM, L1–L5 defined consistently with Chapter 3 | Consistent |

## 3. Minor terminology variations (no change needed)

| Variation | Where | Assessment |
|---|---|---|
| §1.2 lists REM v1.0's layers as "input and context; detection; behavioural analysis; a decision engine; mitigation"; Chapter 3 names them "Threat Detection", "Behavioral and Action Analysis", "Mitigation and Enforcement" | §1.2 against Table 3.1 | The §1.2 list describes REM v1.0, and the layers are the same five. Acceptable |
| "behavioural" (British, running text) against "Behavioral" (layer names in Figure 3.1 and Table 3.1) | Throughout | Proper names of layers keep the spelling of the figure. Optional: unify the spelling if the Faculty requires one variety of English |

## 4. Result

- No inconsistency with the approved REM_ADV design was found in any chapter, algorithm, figure, table, caption, abstract or conclusion.
- No sixth layer and no feedback-loop layer is introduced anywhere.
- REM v1.0 is identified as the historical baseline wherever its status is stated.

## 5. Re-check in the final-closure round (against `9c7c2f3`)

**Edits checked:** B1–B7, covering §4.3, §4.4.1, §5.6.5, §5.7, §5.10.4, Table 5.11, §6.2, §6.6 and Appendix C.6. None introduces a layer, a vote, a rule or a role change. "REM_ADV" is used only for the approved configuration, and Tables C.7–C.9 state that REM_ADV and D1-only are identical on every backbone.

**Documents re-read for consistency:**
- the gap matrix;
- the RQ traceability matrix (RQ3 status updated);
- the claim audit;
- the defense preparation (page labels and Q8 updated);
- the final-closure documents 08–11.

**Result:** no inconsistency with the approved design.
