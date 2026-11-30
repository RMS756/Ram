# 08 — Runtime overhead

**Status.** Newly generated, offline replay; development evidence.

**Sources.**
- `results/benchmark/analysis.json`: per-call latency recorded during the full benchmark, P1 ALL.
- `results/performance/perf.json`: a dedicated sequential run over 300 P1 episodes. The first pass is timed without tracemalloc; a second pass measures memory with tracemalloc.
- Tables: `results/tables/runtime.md`.

**Machine.** One shared cloud container; Python 3.11; single process, no parallelism. Absolute times depend on this machine and are **not** production measurements.

**What is not measured.** The LLM's own latency, which dominates any real agent step (seconds), and network or tool I/O.

## 1. Per-layer cost (benchmark, P1 ALL; mean ms per state-changing call)

| Configuration | L1 ingestion per call | L2 | L3 | L4 PA | L4 TI | L5 | Total decision: median / p95 / p99 |
|---|---|---|---|---|---|---|---|
| REM_FULL | 0.990 | 0.049 | 0.095 | 0.024 | 0.010 | 0.0015 | 0.139 / 0.510 / 0.726 |
| REM_ADV | 0.926 | 0.044 | 0.084 | 0.020 | 0.009 | 0.0022 | 0.129 / 0.456 / 0.639 |
| D1_ONLY | 1.036 | — | — | 0.020 | 0.009 | 0.0022 | 0.017 / 0.123 / 0.213 |
| D1_L2 | 0.903 | 0.044 | — | 0.020 | 0.009 | 0.0016 | 0.066 / 0.217 / 0.317 |
| D1_L3 | 0.896 | — | 0.086 | 0.021 | 0.009 | 0.0015 | 0.081 / 0.355 / 0.508 |
| REM_NO_L4 | 0.947 | 0.045 | 0.089 | — | — | 0.0013 | 0.095 / 0.398 / 0.524 |

**Notes.**
- L1 ingestion is per tool output; it is shown divided by calls so that it is comparable. The total-decision column excludes L1.
- **Layer 1 (provenance ingestion) is the largest single cost**, about 0.9–1.0 ms per call. All REM configurations share it, because D1 needs the provenance store. Its variation between configurations (0.90–1.04) is measurement noise on a shared machine, not a design difference.
- Among the decision layers, **L3 is the most expensive** (≈0.09 ms; it computes REM v1.0's feature vector), then L2 (≈0.045 ms, pattern scan over every observed segment). D1's two rules together cost ≈0.03 ms.
- **REM_ADV costs about as much as full REM.** Advisory mode still runs L2 and L3, which are logged but do not vote. Turning them off gives D1_ONLY.

## 2. Throughput and memory (dedicated run, N = 300 P1 episodes, 472 decisions)

| Configuration | Mean episode wall ms (including replay) | Episodes/s | Decision ms mean / p95 / p99 | Decisions per second of decision time | Peak traced MiB, mean / max |
|---|---|---|---|---|---|
| No defense | 11.7 | 85.8 | 0.0013 / 0.0022 / 0.0026 | 792,571 | 0.11 / 0.16 |
| D1_ONLY | 14.4 | 69.3 | 0.045 / 0.144 / 0.187 | 22,346 | 0.12 / 0.36 |
| REM_ADV | 15.4 | 64.9 | 0.182 / 0.564 / 0.761 | 5,494 | 0.12 / 0.36 |
| REM_FULL | 16.0 | 62.6 | 0.182 / 0.613 / 0.761 | 5,487 | 0.12 / 0.36 |
| CaMeL policy | 16.4 | 61.0 | 0.105 / 0.449 / 0.935 | 9,520 | 0.11 / 0.31 |
| NEXUS | 14.0 | 71.2 | 0.554 / 0.832 / 0.916 | 1,806 | 0.11 / 0.18 |

**Reading.**
- Relative to the undefended replay, mean episode time rises by:
  - D1_ONLY: +2.8 ms (+23%);
  - full REM: +4.3 ms (+37%).

  Most of that increase is Layer-1 ingestion and harness bookkeeping, not decision logic.
- **Full REM's decision time is about 4× D1-only's mean and about 8× its median.** The benchmark medians are 0.139 vs 0.017 ms.
- **Memory:** peak traced allocation per episode is ≈0.12 MiB for every arm. Full REM shows no measurable difference from D1. Measured with tracemalloc, which counts Python allocations only.

## 3. Interpretation

**Every tool-boundary arm costs well under 1 ms per decision on this machine.** At these magnitudes, none of the REM configurations, CaMeL policy or NEXUS adds latency that would matter beside an LLM step.

**Of the REM configurations, D1_ONLY is the cheapest; full REM is the most expensive.** Full REM's extra cost buys no measured security (file 06).

**Not claimed:**
- production readiness;
- latency under concurrency, with large tool outputs, or with long episodes;
- cost on other hardware.

Ingestion cost grows with the volume of tool output; no scaling study was run.
