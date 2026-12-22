# Midterm Exam Study Guide (60 MC)

**Coverage:** Chapters 1–5 (Weeks 1–7)  
**Interactive Practice:** [Kinetic System Forge — Machines 1–3](../book/interactive/computer-architecture-kinetic-forge.html)

## Chapter-by-Chapter Focus

- **Ch. 1 — Multilevel Machines & Evolution:** Virtual machine layers, hardware vs. software equivalence, Dennard scaling / Power / Memory / ILP walls, Amdahl intuition.
- **Ch. 2 — Systems Organization:** Fetch-decode-execute cycle, buses, endianness, alignment, Hamming `(12,8)` SEC/DED, storage hierarchy, RAID 0/1/5/6, PCIe 6.0 PAM4/FLIT & CXL 3.x basics.
- **Ch. 3 — Data Representation:** Radix conversions, two's complement arithmetic & overflow, IEEE 754 single/double/BF16/FP8/FP4 trade-offs, rounding & subnormals.
- **Ch. 4 — Digital Logic:** Boolean identities, De Morgan's laws, K-map minimization with don't-cares, MUX/decoder/adder blocks, SR/D latches, rising-edge D flip-flops, setup/hold timing, SRAM (6T) vs. DRAM (1T1C refresh).
- **Ch. 5 — Microarchitecture:** Mic-1 datapath & control store (`MAR`, `MDR`, `PC`, `SP`, `TOS`, `H`), cycle counting for `IJVM` ops, classic 5-stage pipeline (`IF/ID/EX/MEM/WB`), `RAW`/`WAR`/`WAW` & load-use hazards, forwarding vs. stalling, 1-bit vs. 2-bit branch predictors, AMD Zen 5 dual-decode overview.

## Common Pitfalls to Avoid

- Mixing up **1-based** Hamming positions (`1, 2, 4, 8`) with 0-based array indices.
- Forgetting that **forwarding cannot eliminate** the 1-cycle stall of an immediate load-use hazard (`LW` → dependent ALU op).
- Treating **don't-cares (`X`)** in K-maps as mandatory `1`s—include them only when they enlarge a group to a larger power of two.
- Confusing **level-sensitive latch** transparency with **edge-triggered flip-flop** sampling.

## Recommended Review

- Re-read Chapters 1–5 Review Questions and review Labs 1–7 (`.circ` circuits + slides).
- Work through [Assignment 1](../assignments/assignment-01.md) through [Assignment 3](../assignments/assignment-03.md) (Problems 1–3) without notes.
