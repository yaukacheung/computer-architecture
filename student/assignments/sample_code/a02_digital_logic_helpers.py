"""Assignment 2 Sample Code: Digital Logic Verification Helpers.

Helps students verify 4-bit BCD 7-segment truth tables, exhaustive 2-bit
two's complement addition with overflow detection, and edge-triggered D
flip-flop clock-edge behavior before building Logisim (.circ) circuits.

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
        bits = f"{n:04b}"
        if n in BCD_7SEG:
            segs = " ".join(str(x) for x in BCD_7SEG[n])
        else:
            segs = "X X X X X X X"
        print(f"  {n:3d}  {bits} | {segs}")


def demo_segment_a_sop(w: int, x: int, y: int, z: int) -> int:
    """Example minimal SOP check for segment 'a' using K-map don't-cares:
    a(W,X,Y,Z) = W + Y + X*Z + X'*Z'
    """
    return int(bool(w or y or (x and z) or ((not x) and (not z))))


def verify_2bit_twos_complement_adder() -> None:
    print("\n=== 2. Exhaustive 2-bit Two's Complement Adder Verification (16 Cases) ===")
    print("  A(s1m1) B(s0m0) | DecA DecB | SumBits Overflow | ExpectedDec")
    for a_bits in range(4):
        for b_bits in range(4):
            a_val = a_bits - 4 if (a_bits & 2) else a_bits
            b_val = b_bits - 4 if (b_bits & 2) else b_bits
            raw_sum = a_bits + b_bits
            sum_bits = raw_sum & 0x3
            s1, s0 = (a_bits >> 1) & 1, (b_bits >> 1) & 1
            s_out = (sum_bits >> 1) & 1
            # Signed overflow when both operands share sign, result differs
            overflow = int((s1 == s0) and (s_out != s1))
            print(
                f"  {a_bits:02b}      {b_bits:02b}      | {a_val:4d} {b_val:4d} "
                f"| {sum_bits:02b}      {overflow}        | {a_val + b_val:3d}"
            )


def simulate_rising_edge_dff() -> None:
    print("\n=== 3. Rising-Edge-Triggered D Flip-Flop Waveform ===")
    # Each tuple: (cycle_label, prev_clk, clk, d_input)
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
        edge = "RISING" if (prev_clk == 0 and clk == 1) else "hold"
        if edge == "RISING":
            q = d
        print(f"  {label}: CLK {prev_clk}->{clk} ({edge:<6}) | D={d} -> Q={q}")


def main() -> None:
    print_7seg_truth_table()
    # Verify worked example SOP for segment 'a' against BCD 0..9
    mismatches = [
        n
        for n in range(10)
        if demo_segment_a_sop((n >> 3) & 1, (n >> 2) & 1, (n >> 1) & 1, n & 1)
        != BCD_7SEG[n][0]
    ]
    print(f"  Segment 'a' example SOP mismatches on 0..9: {len(mismatches)}")
    verify_2bit_twos_complement_adder()
    simulate_rising_edge_dff()


if __name__ == "__main__":
    main()
