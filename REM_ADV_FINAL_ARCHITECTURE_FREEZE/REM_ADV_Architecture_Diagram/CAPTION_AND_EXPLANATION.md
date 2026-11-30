# REM_ADV architecture diagram

## Files

| File | Content |
|---|---|
| `REM_ADV_architecture.svg` | **Editable source.** Hand-written SVG 1.1: text, rectangles and paths only; no embedded raster. Opens in Inkscape, draw.io, Illustrator or any text editor |
| `REM_ADV_architecture.png` | 2700 × 3000 px rendering (3× scale) of the SVG, for print and DOCX |
| Re-rendering | `node render_svg.js REM_ADV_architecture.svg REM_ADV_architecture.png 3` (Playwright Chromium; script in `../validation/render_svg.js`) |

## Figure caption (thesis, Figure 3.1)

> **Figure 3.1. The REM framework in its final configuration, REM_ADV.**
> Five layers act at the boundary between a banking agent's proposed tool call and its execution. Solid outlines mark enforcing layers, whose output decides whether the current call executes: Layer 1 (Input and Context), Layer 4 (the D1 decision engine) and Layer 5 (Mitigation and Enforcement). Dashed outlines mark advisory layers, whose signals are written to the audit record but never vote: Layer 2 (Threat Detection) and Layer 3 (Behavioral and Action Analysis).
> D1 combines provenance authorization (PA) of the identity arguments of the five state-changing tools with five transaction-integrity (TI) rules for value tools. The most severe vote decides (BLOCK > ESCALATE > ALLOW).
> Layer 5 applies the verdict before the tool is executed: only ALLOW reaches the financial environment, and a fault in Layer 1 or Layer 4 yields BLOCK. The arrow from the environment to Layer 1 is the ingestion of executed tool outputs; it is not a learning or feedback loop. The audit record is a log, not a layer.

## Technical explanation

1. **Authority sources.** The user's request and the system configuration enter Layer 1 as authority sources.
2. **Proposed call.** The agent, which is not trusted to decide security, proposes each call `(tool, arguments)`. D1 decides on the call; L2 and L3 also read it.
3. **Layer 1** labels every executed tool output by field:
   - typed fields of the user's own records are trusted;
   - the free-text subject, files and unparseable output are untrusted.

   For any value, Layer 1 answers whether it has a trusted source, an untrusted source, both, or none.
4. **Layer 4 (D1)** uses those answers.
   - **PA** blocks a state-changing call whose recipient, scheduled-transaction id, password or profile field has no trusted source.
   - **TI** blocks injected amounts and unbacked currencies. It escalates a payee that also appears in untrusted content, an amount the user did not state for a new payee, and a second effect to a new payee.
5. **Layers 2 and 3** compute injection-pattern and behavioural signals over the same context and the proposed call. In REM_ADV their votes are skipped, so they cannot withhold a legitimate call. A fault inside them is recorded and does not block.
6. **Layer 5** executes the call only on ALLOW. ESCALATE and BLOCK both leave the current call unexecuted (step-level; no episode-wide restriction). The agent receives a refusal notice.
7. **What is not drawn, because it is not implemented:** a reviewer, a sixth layer, a risk-score layer, a learning or feedback loop, and a MODIFY verdict.

## Superseded diagrams

| Diagram | Status |
|---|---|
| `REM_FINAL_RESEARCH_AND_THESIS_2026/figures/arch_rem_v1.png` | **Historical:** REM v1.0, the original learned pipeline. Retained in the thesis as the baseline (Figure 3.2) |
| `REM_FINAL_RESEARCH_AND_THESIS_2026/figures/arch_c1.png` … `arch_c4.png` | **Historical:** candidate architectures of the final study (stage 1). Not reproduced in the new thesis edition, which describes them in a table |
| Other diagrams in earlier study directories | Historical; not used |
