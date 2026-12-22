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

    Hint:
      - Start from the 3-cycle stack-based addition pattern: decrement the stack
        pointer to read the second operand, latch the top of stack into the holding
        register, then perform the ALU operation and write the result back.
      - Pay close attention to operand order so subtraction yields second minus top,
        and confirm which Mic-1 ALU inputs can perform that direction directly.
    """
    raise NotImplementedError("Complete mic1_isub_steps()")


def analyze_hazards(program: list[Instr], forwarding: bool) -> dict[str, int]:
    """TODO: Detect RAW, WAR, WAW, and load-use stalls on a 5-stage pipeline.

    Hint:
      - RAW occurs when a later instruction reads a register written by an earlier one.
      - WAR occurs when a later instruction writes a register read by an earlier one.
      - WAW occurs when two instructions write the same destination register.
      - Without forwarding, count the full data-hazard stall penalty between producer
        and consumer; with forwarding, stall only for an immediate load-use dependency.
    """
    counts = {"RAW": 0, "WAR": 0, "WAW": 0, "stalls": 0}
    # TODO: Populate the hazard and stall counts across `program`.
    return counts


def simulate_branch_predictors(outcomes: list[bool]) -> tuple[int, int]:
    """TODO: Compare 1-bit vs. 2-bit saturating counter predictors.

    Returns (hits_1bit, hits_2bit).

    Hint:
      - A 1-bit predictor starts predicting Not Taken and switches state immediately
        after every branch outcome.
      - A 2-bit saturating counter moves through four states (Strongly/Weakly Not Taken
        and Weakly/Strongly Taken), saturating at both ends so a single anomalous outcome
        does not flip a strongly biased prediction.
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
    # Hint: Once implemented, call your Mic-1 ISUB helper and branch predictor simulator
    #       on a nested-loop branch trace to compare prediction accuracy.


if __name__ == "__main__":
    main()
