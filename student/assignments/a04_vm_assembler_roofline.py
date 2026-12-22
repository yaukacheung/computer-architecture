"""Assignment 4 Starter Code: Virtual Memory, Page Replacement, Assembler, & Roofline.

Complete every TODO to verify your calculations for 48-bit paging, page-fault
counts, Pass-1 LC-3 assembly translation, and parallel performance metrics.

Run: python3 a04_vm_assembler_roofline.py
"""

from __future__ import annotations
from collections import deque


def decompose_48bit_va(addr: int) -> dict[str, int]:
    """TODO: Split a 48-bit virtual address into 4-level page indices + offset.

    Hint:
      - Standard 4-level paging with 4 KiB pages uses a 12-bit byte offset at the
        least-significant end, preceded by four 9-bit table indices from most
        significant to least significant (PML4, PDPT, PD, PT).
    """
    raise NotImplementedError("Complete decompose_48bit_va()")


def fifo_faults(refs: list[int], frames: int) -> int:
    """TODO: Return page-fault count using FIFO replacement."""
    q: deque[int] = deque()
    in_mem: set[int] = set()
    faults = 0
    # Hint: Skip hits. On a miss, record a fault; if memory is full, evict the oldest
    #       resident page before inserting the newly referenced page.
    _ = (q, in_mem, faults)
    raise NotImplementedError("Complete fifo_faults()")


def lru_faults(refs: list[int], frames: int) -> int:
    """TODO: Return page-fault count using LRU replacement."""
    # Hint: Keep resident pages ordered from least recently used to most recently used.
    #       Refresh a page's recency on a hit; on a miss when full, evict the least
    #       recently used page before inserting the new one.
    raise NotImplementedError("Complete lru_faults()")


def optimal_faults(refs: list[int], frames: int) -> int:
    """TODO: Return page-fault count using Belady's Optimal replacement."""
    # Hint: On a miss when full, look ahead in the remaining reference string and evict
    #       the resident page whose next use is farthest in the future (or never occurs).
    raise NotImplementedError("Complete optimal_faults()")


def pass1_lc3_symbol_table(lines: list[str]) -> dict[str, int]:
    """TODO: Perform Pass 1 of a two-pass LC-3 assembler and return {label: addr}."""
    # Hint: Strip comments, initialize the instruction location counter from the origin
    #       directive, stop at the end directive, record labels at the current ILC, and
    #       advance the ILC by the exact number of words each line reserves.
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

    Hint:
      - Combine serial and accelerated parallel execution fractions for Amdahl's Law.
      - Nest L2 miss penalty inside the L1 miss rate for two-level AMAT.
      - Divide peak compute throughput by peak memory bandwidth for the ridge point.
    """
    raise NotImplementedError("Complete performance_metrics()")


def main() -> None:
    print("Assignment 4 Starter Harness")
    print("Add calls here to test 48-bit address decomposition, FIFO/LRU/Optimal page")
    print("fault counts, Pass-1 LC-3 symbol table generation, and performance metrics.")


if __name__ == "__main__":
    main()
