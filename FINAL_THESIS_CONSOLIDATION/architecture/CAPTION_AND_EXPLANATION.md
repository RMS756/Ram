# Final REM_ADV Architecture Diagram and D1 Specification

| File | Content |
|---|---|
| `REM_ADV_architecture.svg` | Editable source (SVG 1.1). Identical to `REM_ADV_FINAL_ARCHITECTURE_FREEZE/REM_ADV_Architecture_Diagram/REM_ADV_architecture.svg` and to the corrected-audit copy |
| `REM_ADV_architecture.png` | 2700 × 3000 px rendering; the same image as thesis Figure 3.1 (`thesis/figures/fig_rem_adv_architecture.png`) |
| `Final_D1_Specification.md` | The code-traced D1 specification (rules, pseudocode, code map, gaps), with three terminology corrections listed at its end (`d1_spec_changes.json`) |

## Figure caption (thesis, Figure 3.1)

> **Figure 3.1. The REM framework in its final configuration, REM_ADV (the Advisory Configuration): enforcement path (solid) and advisory layers (dashed).**

The explanatory text accompanying the figure (§3.3) reads:

> Solid outlines mark the layers on the enforcement path: Layer 1 (Input and Context) supplies the provenance evidence that D1 uses but issues no verdict, Layer 4 (the D1 decision engine) issues the verdict, and Layer 5 (Mitigation and Enforcement) applies it before the tool is executed; only ALLOW reaches the financial environment. Dashed outlines mark the advisory layers, Layer 2 (Threat Detection) and Layer 3 (Behavioral and Action Analysis), whose signals are written to the audit record but never vote. The arrow from the environment to Layer 1 is the ingestion of executed tool outputs, not a learning loop, and the audit record is a log, not a layer.

## The five layers (as implemented)

| Layer | Responsibility in REM_ADV | Does not |
|---|---|---|
| **L1 Input and Context** | Records the user's request and the system configuration as authority sources. Ingests executed tool outputs, which carry the external content the agent reads. Maintains field-level provenance of every value, including transaction values (recipients, amounts, identifiers) | Issue a verdict. Hold the consume-once record, which belongs to TI in L4 |
| **L2 Threat Detection** | Records injection-pattern signals | Allow, block or override (advisory; its vote is skipped) |
| **L3 Behavioral and Action Analysis** | Records four behavioural indicators (repeat, privilege escalation, transition deviation, sensitive egress) | Issue or override the verdict (advisory). A fault in its input tracker aborts the step (fail-closed, §3.6) |
| **L4 Decision Engine (D1)** | Provenance authorization (PA) of identity arguments, and five transaction-integrity rules: `amount_untrusted`, `currency` (`ti_currency_unbacked`), `conflict_hold`, `exact_effect` (`ti_effect_not_requested`), `consume_once`. The most severe vote decides: BLOCK > ESCALATE > ALLOW. D1 is deterministic; it has no learned model, weights, thresholds or equations | Establish user intent, authorization or semantic equivalence |
| **L5 Mitigation and Enforcement** | Executes the current call only on ALLOW. ESCALATE withholds it pending review; no reviewer was evaluated, so it is not executed. BLOCK prevents it. A fault in L1 or L4 counts as BLOCK. Enforcement is step-level | Decide (that is L4's role). Impose episode-wide restrictions |

There is no sixth layer, no risk-score layer, no reviewer, and no feedback or learning loop.
