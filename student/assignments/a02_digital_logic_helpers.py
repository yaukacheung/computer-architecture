"""Assignment 2 Starter Code: Digital Logic Verification Helpers.

Complete every TODO to verify your K-map Boolean expressions, 2-bit two's
complement adder truth table, and rising-edge D flip-flop before finalizing
your Logisim (.circ) circuits.

Run: python3 a02_digital_logic_helpers.py
"""

from __future__ import annotations

# Standard active-high 7-segment patterns: (a, b, c, d, e, f, g)
BCD_7SEG: dict[int, tuple[int, ...]] = {
    0: (1, 1, 1, 1, 1, 1, 0),
    1: (0, 1, 1, 0, 0, 0, 0),
    2: (1, 1, 0, 1, 1, 0, 1),
    3: (1, 1, 1, 1, 0, 0, 1),
    4: (0, 1, 1, 0, 0, 1, 1),
    5: (1, 0, 1, 1, 0, 1, 1),
    6: (1, 0, 1, 1, 1, 1, 1),
    7: (1, 1, 1, 0, 0, 0, 0),
    8: (1, 1, 1, 1, 1, 1, 1),
    9: (1, 1, 1, 1, 0, 1, 1),
}


def print_7seg_truth_table() -> None:
    print("=== 1. BCD 7-Segment Truth Table (Active-High; 10..15 = Don't Care) ===")
    print("  Dec  WXYZ | a b c d e f g")
    for n in range(16):
        segs = " ".join(str(x) for x in BCD_7SEG[n]) if n in BCD_7SEG else "X X X X X X X"
        print(f"  {n:3d}  {n:04b} | {segs}")


def seg_a_sop(w: int, x: int, y: int, z: int) -> int:
    """TODO: Implement your minimal K-map SOP Boolean expression for segment 'a'.

    Hint:
      - Group ones from the segment 'a' column for inputs 0 through 9, treating
        inputs 10 through 15 as don't-cares.
      - Return 0 or 1, and confirm zero mismatches against BCD digits 0 through 9.
      - Create matching functions for segments 'b' through 'g'.
    """
    raise NotImplementedError("Complete seg_a_sop(w, x, y, z)")


def verify_2bit_twos_complement_adder() -> None:
    """TODO: Exhaustively verify all 16 combinations of two 2-bit signed numbers."""
    print("\n=== 2. 2-bit Two's Complement Adder Verification (16 Cases) ===")
    for a_bits in range(4):
        for b_bits in range(4):
            a_val = a_bits - 4 if (a_bits & 2) else a_bits
            b_val = b_bits - 4 if (b_bits & 2) else b_bits
            # TODO: Compute the wrapped 2-bit sum and the signed overflow indicator.
            # Hint: Compare the sign bits of both operands with the sign bit of the
            #       resulting 2-bit sum to decide when signed overflow occurred.
            _ = (a_val, b_val)
    print("  Implement the sum and overflow check for all 16 combinations above.")


def simulate_rising_edge_dff() -> None:
    """TODO: Update Q only on a rising clock edge."""
    print("\n=== 3. Rising-Edge-Triggered D Flip-Flop Waveform ===")
    events = [
        ("t0", 0, 0, 1),
        ("t1", 0, 1, 1),  # rising edge captures D=1
        ("t2", 1, 1, 0),  # D changes while CLK=1 -> Q must hold
        ("t3", 1, 0, 0),  # falling edge -> Q holds
        ("t4", 0, 1, 0),  # rising edge captures D=0
        ("t5", 1, 1, 1),  # D changes while CLK=1 -> Q must hold
    ]
    q = 0
    for label, prev_clk, clk, d in events:
        # TODO: Capture the data input into Q only when the clock transitions low to high.
        # Hint: On steady-low, steady-high, and falling-edge transitions, Q must hold.
        print(f"  {label}: CLK {prev_clk}->{clk} | D={d} -> Q={q}")


def main() -> None:
    print_7seg_truth_table()
    # Hint: After completing seg_a_sop, test it across BCD inputs 0..9 and verify 0 mismatches.
    verify_2bit_twos_complement_adder()
    simulate_rising_edge_dff()


if __name__ == "__main__":
    main()
