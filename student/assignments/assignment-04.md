# Assignment 4: Virtual Memory, Assembly Translation, and Parallel Performance

**Coverage:** Chapters 7–10  
**Starter Code:** [`a04_vm_assembler_roofline.py`](a04_vm_assembler_roofline.py) (complete every `# TODO:` block and uncomment the checks in `main()` to verify your calculations).

1. Decompose three 48-bit virtual addresses into `(PML4, PDPT, PD, PT, Offset)` indices and compute page-table size.
2. Compare FIFO, LRU, and Optimal page-fault counts for a given 12-page reference string across 3 and 4 physical frames.
3. Perform Pass 1 of a two-pass assembler on a 10-line LC-3 snippet and produce the complete Symbol Table and ILC values.
4. Compute Amdahl's Law speedup, 2-level AMAT, and the Roofline ridge point for a dual-die HBM3E accelerator workload.

## Starter Verification

```bash
python3 a04_vm_assembler_roofline.py
```
