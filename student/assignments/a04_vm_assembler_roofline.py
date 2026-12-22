"""Assignment 4 Starter Code: Virtual Memory, Page Replacement, Assembler, & Roofline.

Complete every TODO to verify your calculations for 48-bit paging, page-fault
counts, Pass-1 LC-3 assembly translation, and parallel performance metrics.

Run: python3 a04_vm_assembler_roofline.py
"""

from __future__ import annotations
from collections import deque


def decompose_48bit_va(addr: int) -> dict[str, int]:
    """TODO: Split a 48-bit virtual address into 4-level page indices + offset.

    Guide (bits from MSB to LSB):
      - PML4  : bits 47..39 (9 bits -> (addr >> 39) & 0x1FF)
      - PDPT  : bits 38..30 (9 bits)
      - PD    : bits 29..21 (9 bits)
      - PT    : bits 20..12 (9 bits)
      - Offset: bits 11..0  (12 bits -> 4 KiB page)
    """
    raise NotImplementedError("Complete decompose_48bit_va()")


def fifo_faults(refs: list[int], frames: int) -> int:
    """TODO: Return page-fault count using FIFO replacement."""
    q: deque[int] = deque()
    in_mem: set[int] = set()
    faults = 0
    # Guide: On a miss, increment faults; if full, popleft() from q and remove
    #        from in_mem; append new page to q and add to in_mem.
    _ = (q, in_mem, faults)
    raise NotImplementedError("Complete fifo_faults()")


def lru_faults(refs: list[int], frames: int) -> int:
    """TODO: Return page-fault count using LRU replacement."""
    # Guide: Maintain a list ordered least-recently-used (front) to most (back).
    #        On hit, move page to back. On miss, evict index 0 if full, append page.
    raise NotImplementedError("Complete lru_faults()")


def optimal_faults(refs: list[int], frames: int) -> int:
    """TODO: Return page-fault count using Belady's Optimal replacement."""
    # Guide: On miss when full, look at refs[i+1:] and evict the page whose next
    #        use is farthest away (or never occurs again -> float("inf")).
    raise NotImplementedError("Complete optimal_faults()")


def pass1_lc3_symbol_table(lines: list[str]) -> dict[str, int]:
    """TODO: Perform Pass 1 of a two-pass LC-3 assembler and return {label: addr}."""
    # Guide:
    #   - Strip comments starting with ';'.
    #   - Set ILC from `.ORIG x...` and stop at `.END`.
    #   - If the first token is a label (not an opcode or directive), record sym[label] = ILC.
    #   - Advance ILC by 1 for instructions/.FILL, by N for `.BLKW #N`,
    #     and by len(str)+1 for `.STRINGZ "..."`.
    raise NotImplementedError("Complete pass1_lc3_symbol_table()")


def performance_metrics(
    parallel_frac: float,
    speedup_p: float,
    l1_hit: float,
    l1_mr: float,
    l2_hit: float,
    l2_mr: float,
    mem_pen: float,
    peak_tflops: float,
    mem_bw_tbs: float,
) -> dict[str, float]:
    """TODO: Compute Amdahl's Law speedup, 2-level AMAT, and Roofline ridge point.

    Guide:
      - Amdahl = 1 / ((1 - f) + f / S)
      - AMAT   = L1_hit + L1_mr * (L2_hit + L2_mr * Mem_penalty)
      - Ridge  = Peak_TFLOPS / Mem_BW_TB_s  (FLOP/byte)
    """
    raise NotImplementedError("Complete performance_metrics()")


def main() -> None:
    print("Assignment 4 Starter Harness")
    print("Uncomment each block below as you complete the corresponding TODO.")
    # print(decompose_48bit_va(0x00007FFF_12345678))
    # refs = [2, 3, 2, 1, 5, 2, 4, 5, 3, 2, 5, 2]
    # for f in (3, 4):
    #     print(f, fifo_faults(refs, f), lru_faults(refs, f), optimal_faults(refs, f))
    # print(performance_metrics(0.85, 8.0, 1.0, 0.04, 10.0, 0.15, 180.0, 40.0, 8.0))


if __name__ == "__main__":
    main()
