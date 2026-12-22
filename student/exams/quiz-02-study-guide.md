# Quiz 2 Study Guide

**Coverage:** Chapters 6–7 (Weeks 10–11)  
**Interactive Practice:** [Kinetic System Forge — Machines 4 (LC-3 ISA) & 5 (Virtual Memory)](../book/interactive/computer-architecture-kinetic-forge.html)

## Core Topics to Master

- **Chapter 6 — Instruction Set Architecture & LC-3:** CISC vs. RISC vs. RISC-V (`RVA23`), fixed-width vs. variable-length instruction encoding, LC-3 16-bit formats, `PC`-relative vs. register vs. base+offset vs. indirect addressing modes, condition codes (`N`, `Z`, `P`), and subroutine/trap linkage (`JSR`, `RET`, `TRAP x25`).
- **Chapter 7 — Operating System Machine Level:** Paging vs. segmentation, 48-bit 4-level page tables (`PML4`, `PDPT`, `PD`, `PT`, `Offset`), TLB hit/miss flow, `FIFO` / `LRU` / `Optimal` page replacement, Belady's anomaly, thrashing, and hardware virtualization (trap-and-emulate, `EPT`/`NPT`).

## Key Formulas & Rules

- **48-bit virtual address split (4 KiB pages):** `9 + 9 + 9 + 9 + 12 = 48` bits; each table holds `2^9 = 512` 8-byte entries (`4 KiB`).
- **Effective Access Time (with TLB):** `EAT = h × (t_TLB + t_mem) + (1 - h) × (t_TLB + levels × t_mem + t_mem)`.
- **LC-3 `PC`-relative effective address:** uses the **incremented** `PC` (`PC + 1 + SEXT(offset)`).

## Self-Check Practice

1. Disassemble a short LC-3 sequence and trace `PC`, `IR`, registers, and `N/Z/P` across each instruction.
2. Decompose a 48-bit virtual address in hex into `(PML4, PDPT, PD, PT, Offset)`.
3. Compute page-fault counts for a 12-page reference string with 3 vs. 4 frames under `FIFO`, `LRU`, and `Optimal`.
4. Explain why `EPT` (two-dimensional page walk) multiplies worst-case TLB-miss memory references in virtualized guests.
