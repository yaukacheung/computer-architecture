"""Assignment 3 Starter Code: Mic-1, Pipeline Hazards, & Branch Predictors.

Complete every TODO to verify your Mic-1 ISUB sequence, 5-stage pipeline hazard
table (with and without forwarding), and 1-bit vs. 2-bit branch predictors.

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


def mic1_isub_steps() -> list[str]:
    """TODO: Return your Mic-1 register-transfer steps for stack-based ISUB.

    Reference example (IADD, 3 cycles):
      Cycle 1: MAR = SP = SP - 1; rd
      Cycle 2: H = TOS
      Cycle 3: MDR = TOS = MDR + H; wr; goto Main1

    Guide for ISUB:
      - Pop second operand (MDR) and subtract top-of-stack (TOS): result = MDR - TOS.
      - Watch operand order! Check Mic-1 ALU inputs (H vs. MDR/TOS).
    """
    raise NotImplementedError("Complete mic1_isub_steps()")


def analyze_hazards(program: list[Instr], forwarding: bool) -> dict[str, int]:
    """TODO: Detect RAW, WAR, WAW, and load-use stalls on a 5-stage pipeline.

    Guide:
      - RAW: earlier instruction writes `rd` that a later instruction reads in `rs`.
      - WAR: earlier instruction reads a register that a later instruction writes.
      - WAW: two instructions write the same `rd`.
      - Stalls (simplified model):
          * Without forwarding: add 2 stall cycles per adjacent RAW hazard.
          * With forwarding: add 1 stall cycle only when `prev.is_load` (load-use).
    """
    counts = {"RAW": 0, "WAR": 0, "WAW": 0, "stalls": 0}
    # TODO: Implement hazard checks across `program`.
    return counts


def simulate_branch_predictors(outcomes: list[bool]) -> tuple[int, int]:
    """TODO: Compare 1-bit vs. 2-bit saturating counter predictors.

    Returns (hits_1bit, hits_2bit).

    Guide:
      - 1-bit predictor: initialize False (Not Taken). Predict current state;
        then update state = actual.
      - 2-bit saturating counter: states 0=SN, 1=WN, 2=WT, 3=ST (init 1).
        Predict Taken if counter >= 2. Update: min(3, ctr + 1) if actual else max(0, ctr - 1).
    """
    raise NotImplementedError("Complete simulate_branch_predictors()")


def main() -> None:
    sample_loop = [
        Instr("LW", "R1", ("R2",), is_load=True),
        Instr("ADD", "R3", ("R1", "R4")),
        Instr("SUB", "R5", ("R3", "R6")),
        Instr("AND", "R3", ("R5", "R7")),
    ]
    print("Without forwarding:", analyze_hazards(sample_loop, forwarding=False))
    print("With forwarding   :", analyze_hazards(sample_loop, forwarding=True))
    # Uncomment once completed:
    # print("Mic-1 ISUB:", mic1_isub_steps())
    # nested = [True, True, True, True, False] * 4
    # print("Branch hits (1-bit, 2-bit):", simulate_branch_predictors(nested))


if __name__ == "__main__":
    main()
