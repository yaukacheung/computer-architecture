# Final Project Sample Code: Trace-Driven Cache & Branch Simulator

This Python 3 reference starter (standard library only) implements all core building blocks required by the CSCI 450 final project specification:

- Configurable **L1D / L2 cache hierarchy** (size, block size, associativity, LRU replacement, **write-back** vs. **write-through**)
- **1-bit vs. 2-bit saturating counter** branch predictor comparison
- **Quantitative report** with hit/miss rates, write traffic, 2-level **AMAT**, **Roofline** ridge point classification, and optional JSON export
- Automated `unittest` suite (`test_simulator.py`)

## Quick Start

```bash
# Run with default configuration (write-back)
python3 simulator.py --mem-trace sample_memory_trace.txt --branch-trace sample_branch_trace.txt

# Compare write-through policy and larger L1D associativity
python3 simulator.py \
  --mem-trace sample_memory_trace.txt \
  --branch-trace sample_branch_trace.txt \
  --policy write-through \
  --l1-size 1024 --l1-assoc 4 --l2-size 4096 --l2-assoc 8 \
  --arithmetic-intensity 2.5

# Run automated unit tests
python3 -m unittest -v test_simulator.py
```

## Extension Ideas for Your Submission

1. Add **victim cache**, **hardware next-line prefetcher**, or **pseudo-LRU / FIFO** replacement and compare AMAT.
2. Add **gshare** or **tournament** branch prediction alongside 1-bit and 2-bit saturating counters.
3. Sweep L1D associativity (1, 2, 4, 8-way) and block size (16B, 32B, 64B) to generate a trade-off chart for your 1-page design analysis.
