# Final Exam Study Guide (60 MC)

**Coverage:** Comprehensive (heavier weight on Chapters 6–10)  
**Interactive Practice:** [Kinetic System Forge — Machines 4–7](../book/interactive/computer-architecture-kinetic-forge.html)

## High-Yield Topics

- **Ch. 6 — ISA & LC-3 / RISC-V:** Instruction formats, addressing modes, condition codes, stack frames & calling conventions, LC-3 tracing, RISC-V `RVA23` mandatory extensions (`V`, `H`, vector crypto).
- **Ch. 7 — OS Machine Level:** 4-level paging (`9/9/9/9/12`), TLB reach & EAT, `FIFO`/`LRU`/`Optimal`, thrashing & working-set model, rings/privilege modes, hardware virtualization (`EPT`/`NPT`).
- **Ch. 8 — Assembly & Linking:** Two-pass assembler (Pass 1 ILC & Symbol Table, Pass 2 encoding & forward references), relocatable object files, static vs. dynamic linking, `PIC`, `GOT`/`PLT`, and `ASLR`.
- **Ch. 9 — Parallel Architectures:** Flynn's taxonomy (`SISD`/`SIMD`/`MISD`/`MIMD`), snooping `MESI` cache coherence states & invalidation traffic, false sharing, `NUMA`, memory consistency models, NVIDIA Blackwell dual-die chiplets (`NV-HBI`, `HBM3E`, `NVLink 5`), and `UCIe 3.0`.
- **Ch. 10 — Performance & Hardware Security:** Iron Law (`CPU Time = IC × CPI × CCT`), Amdahl's Law, 2-level `AMAT`, Roofline model (ridge point, compute- vs. memory-bound), and transient-execution attacks (Spectre/Meltdown/Rowhammer mitigations).

## Essential Formulas

- **Iron Law:** `CPU Time = IC × CPI × (1 / Clock Rate)`
- **Amdahl's Law:** `Speedup = 1 / ((1 - f) + f / S)`
- **2-level AMAT:** `AMAT = L1_hit + L1_mr × (L2_hit + L2_mr × Mem_penalty)`
- **Roofline ridge point:** `Peak FLOP/s ÷ Peak Memory Bandwidth (B/s)` in `FLOP/byte`

## Self-Check Strategy

- Trace one LC-3 subroutine, one 4-level virtual address split, and one Pass-1 symbol table with `.BLKW` and `.STRINGZ` directives.
- Practice classifying workloads as **memory-bound** vs. **compute-bound** on a Roofline chart and computing which optimization (`CPI` vs. `L1 miss rate` vs. bandwidth) moves the needle most.
- Work through [Assignment 3](../assignments/assignment-03.md) (Problem 4) and [Assignment 4](../assignments/assignment-04.md) end to end.
