# Final Project Specification: Trace-Driven Cache & Pipeline Simulator

Design and implement a command-line simulator (Python, C, C++, or Rust) that reads synthetic memory and branch traces and produces a quantitative hardware evaluation report.

**Starter Reference:** [`sample_code/README.md`](sample_code/README.md) includes a runnable Python 3 CLI skeleton (`simulator.py`), synthetic traces (`sample_memory_trace.txt`, `sample_branch_trace.txt`), and automated unit tests (`test_simulator.py`).

## Required Features

1. **Configurable Cache Hierarchy:** Support L1D and L2 sizes, block size, associativity, LRU replacement, and **write-back (write-allocate)** vs. **write-through (no-write-allocate)** policies. Track hits, misses, evictions, dirty writebacks, and total memory writes.
2. **Branch Predictor Comparison:** Compare **1-bit** vs. **2-bit saturating counter** accuracy over the same branch trace.
3. **Quantitative Report:** Report hit/miss rates, computed 2-level **AMAT**, **Roofline** ridge-point classification (`compute-bound` vs. `memory-bound`), and a **1-page design analysis** evaluating one architectural optimization (e.g., associativity sweep, block-size change, victim cache, next-line prefetcher, or gshare predictor).

## Trace Formats

- **Memory trace:** `<R|W> <HEX_ADDR>` (one access per line; `#` comments ignored).
- **Branch trace:** `<HEX_PC> <T|N>` (one branch outcome per line; `#` comments ignored).

## Submission Checklist

- Source code with clear CLI usage instructions in your `README.md`.
- Automated unit tests verifying cache hits/misses, dirty writebacks, write-through traffic, AMAT, Roofline, and branch predictors.
- Sample trace run outputs (plain text or `--json`) showing at least two configurations compared side by side.
- 1-page PDF/Markdown design analysis discussing your sweep results and hardware trade-offs.

## Suggested Quick Start

```bash
cd sample_code
python3 simulator.py --mem-trace sample_memory_trace.txt --branch-trace sample_branch_trace.txt
python3 -m unittest -v test_simulator.py
```
