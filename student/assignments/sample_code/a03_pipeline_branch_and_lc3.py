"""Assignment 3 Sample Code: Mic-1 Example, Pipeline Hazards, & Branch Predictors.

Demonstrates a worked Mic-1 IADD sequence (leaving ISUB to you), 5-stage
pipeline hazard detection with/without forwarding, and 1-bit vs 2-bit
saturating counter branch predictors on a sample nested loop.

Run: python3 a03_pipeline_branch_and_lc3.py
"""

from __future__ import annotations
from dataclasses import dataclass


@dataclass
class Instr:
    op: str
    rd: str | None
    rs: tuple[str, ...]
    is_load: bool = False


def demo_mic1_iadd() -> None:
    print("=== 1. Mic-1 Worked Example: IADD (3 cycles) ===")
    steps = [
        "Cycle 1: MAR = SP = SP - 1; rd         (decrement SP, begin reading next-to-top)",
        "Cycle 2: H = TOS                        (save top-of-stack operand in H)",
        "Cycle 3: MDR = TOS = MDR + H; wr; goto Main1  (sum operands & write back)",
    ]
    for s in steps:
        print("  " + s)


def analyze_hazards(program: list[Instr], forwarding: bool) -> dict[str, int]:
    """Detect RAW/WAR/WAW hazards and estimate load-use/data stall cycles."""
    counts = {"RAW": 0, "WAR": 0, "WAW": 0, "stalls": 0}
    for i in range(1, len(program)):
        curr = program[i]
        prev = program[i - 1]
        if prev.rd and prev.rd in curr.rs:
            counts["RAW"] += 1
            if forwarding:
                counts["stalls"] += 1 if prev.is_load else 0
            else:
                counts["stalls"] += 2
        if curr.rd and curr.rd in prev.rs:
            counts["WAR"] += 1
        if prev.rd and curr.rd and prev.rd == curr.rd:
            counts["WAW"] += 1
    return counts


def simulate_branch_predictors(outcomes: list[bool]) -> None:
    print("\n=== 3. Branch Predictor Comparison (Sample Nested Loop Trace) ===")
    # 1-bit predictor (initialized Not Taken = False)
    pred1 = False
    hits1 = 0
    for actual in outcomes:
        if pred1 == actual:
            hits1 += 1
        pred1 = actual

    # 2-bit saturating counter: 0=SN, 1=WN, 2=WT, 3=ST (predict taken if >= 2)
    ctr = 1
    hits2 = 0
    for actual in outcomes:
        pred2 = ctr >= 2
        if pred2 == actual:
            hits2 += 1
        ctr = min(3, ctr + 1) if actual else max(0, ctr - 1)

    total = len(outcomes)
    print(f"  Branches evaluated : {total}")
    print(f"  1-bit accuracy     : {hits1}/{total} ({100 * hits1 / total:.1f}%)")
    print(f"  2-bit accuracy     : {hits2}/{total} ({100 * hits2 / total:.1f}%)")


def main() -> None:
    demo_mic1_iadd()

    sample_loop = [
        Instr("LW", "R1", ("R2",), is_load=True),
        Instr("ADD", "R3", ("R1", "R4")),   # Load-use RAW on R1
        Instr("SUB", "R5", ("R3", "R6")),   # EX-EX RAW on R3
        Instr("AND", "R3", ("R5", "R7")),   # WAW + RAW on R3/R5
    ]
    print("\n=== 2. 5-Stage Pipeline Hazard Analysis (Sample Loop) ===")
    no_fwd = analyze_hazards(sample_loop, forwarding=False)
    with_fwd = analyze_hazards(sample_loop, forwarding=True)
    print(f"  Without forwarding: {no_fwd}")
    print(f"  With forwarding   : {with_fwd}")

    # Sample nested loop: 4 inner loops of 5 iterations (TTTTN x 4)
    nested_trace = ([True, True, True, True, False] * 4)
    simulate_branch_predictors(nested_trace)


if __name__ == "__main__":
    main()
