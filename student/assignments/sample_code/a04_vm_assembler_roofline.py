"""Assignment 4 Sample Code: Virtual Memory, Page Replacement, Assembler, & Roofline.

Uses worked sample inputs so you can verify your calculations and methods.
Run: python3 a04_vm_assembler_roofline.py
"""

from __future__ import annotations
from collections import deque


def decompose_48bit_va(addr: int) -> dict[str, int]:
    return {
        "PML4": (addr >> 39) & 0x1FF,
        "PDPT": (addr >> 30) & 0x1FF,
        "PD": (addr >> 21) & 0x1FF,
        "PT": (addr >> 12) & 0x1FF,
        "Offset": addr & 0xFFF,
    }


def fifo_faults(refs: list[int], frames: int) -> int:
    q: deque[int] = deque()
    in_mem: set[int] = set()
    faults = 0
    for p in refs:
        if p in in_mem:
            continue
        faults += 1
        if len(q) == frames:
            in_mem.remove(q.popleft())
        q.append(p)
        in_mem.add(p)
    return faults


def lru_faults(refs: list[int], frames: int) -> int:
    order: list[int] = []
    faults = 0
    for p in refs:
        if p in order:
            order.remove(p)
            order.append(p)
            continue
        faults += 1
        if len(order) == frames:
            order.pop(0)
        order.append(p)
    return faults


def optimal_faults(refs: list[int], frames: int) -> int:
    mem: list[int] = []
    faults = 0
    for i, p in enumerate(refs):
        if p in mem:
            continue
        faults += 1
        if len(mem) == frames:
            future = refs[i + 1 :]
            # Evict page whose next use is farthest away (or never used again)
            victim = max(
                mem,
                key=lambda x: future.index(x) if x in future else float("inf"),
            )
            mem.remove(victim)
        mem.append(p)
    return faults


def pass1_lc3_symbol_table(lines: list[str]) -> dict[str, int]:
    """Minimal Pass-1 LC-3 symbol table generator."""
    sym: dict[str, int] = {}
    ilc = 0
    opcodes = {"ADD", "AND", "NOT", "LD", "LDI", "LDR", "LEA", "ST", "STI", "STR", "BR", "BRz", "BRnzp", "JMP", "JSR", "TRAP", "HALT"}
    for raw in lines:
        code = raw.split(";")[0].strip()
        if not code:
            continue
        tokens = code.replace(",", " ").split()
        if tokens[0].upper() == ".ORIG":
            ilc = int(tokens[1].lstrip("xX"), 16)
            continue
        if tokens[0].upper() == ".END":
            break
        if tokens[0].upper() not in opcodes and not tokens[0].startswith("."):
            label = tokens.pop(0)
            sym[label] = ilc
        if not tokens:
            continue
        directive = tokens[0].upper()
        if directive == ".BLKW":
            ilc += int(tokens[1].lstrip("#"))
        elif directive == ".STRINGZ":
            s = code.split('"')[1]
            ilc += len(s) + 1
        else:
            ilc += 1
    return sym


def main() -> None:
    print("=== 1. 48-bit Virtual Address Decomposition (Sample) ===")
    for va in (0x00007FFF_12345678, 0xFFFF8800_00012040):
        print(f"  0x{va:012X} -> {decompose_48bit_va(va)}")

    print("\n=== 2. Page Replacement Comparison (Sample Reference String) ===")
    refs = [2, 3, 2, 1, 5, 2, 4, 5, 3, 2, 5, 2]
    print(f"  Refs: {refs}")
    for f in (3, 4):
        print(
            f"  Frames={f} | FIFO={fifo_faults(refs, f)} "
            f"| LRU={lru_faults(refs, f)} | Optimal={optimal_faults(refs, f)}"
        )

    print("\n=== 3. Pass-1 Two-Pass Assembler Symbol Table (Sample) ===")
    snippet = [
        ".ORIG x3000",
        "START   LD R0, VAL",
        "        ADD R0, R0, #1",
        "LOOP    BRz DONE",
        "        HALT",
        "VAL     .FILL x000A",
        "BUF     .BLKW #4",
        "DONE    .FILL x0000",
        ".END",
    ]
    for label, addr in pass1_lc3_symbol_table(snippet).items():
        print(f"  {label:<8} -> 0x{addr:04X}")

    print("\n=== 4. Amdahl, 2-Level AMAT & Roofline Ridge Point (Sample) ===")
    parallel_frac, speedup_p = 0.85, 8.0
    amdahl = 1.0 / ((1.0 - parallel_frac) + (parallel_frac / speedup_p))
    l1_hit, l1_mr, l2_hit, l2_mr, mem_pen = 1.0, 0.04, 10.0, 0.15, 180.0
    amat = l1_hit + l1_mr * (l2_hit + l2_mr * mem_pen)
    peak_tflops, mem_bw_tbs = 40.0, 8.0
    ridge = peak_tflops / mem_bw_tbs  # FLOP / byte
    print(f"  Amdahl speedup (f=0.85, S=8): {amdahl:.2f}x")
    print(f"  2-level AMAT                : {amat:.2f} cycles")
    print(f"  Roofline ridge point        : {ridge:.2f} FLOP/byte")


if __name__ == "__main__":
    main()
