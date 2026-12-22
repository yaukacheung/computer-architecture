"""Assignment 1 Starter Code: Number Systems, Hamming (12,8), and LC-3 Trace.

Complete every function marked with TODO using the conceptual hints provided.
Add your own verification calls inside main() once each function is ready.

Run: python3 a01_number_systems_hamming_lc3.py
"""

from __future__ import annotations


def int_to_base(value: int, base: int) -> str:
    """Convert a non-negative integer to its string representation in `base` (2..16)."""
    digits = "0123456789ABCDEF"
    if value == 0:
        return "0"
    # TODO: Convert `value` to the requested radix.
    # Hint: Repeatedly divide by the base, map each remainder to its character
    #       in `digits`, and reverse the collected characters at the end.
    raise NotImplementedError("Complete int_to_base()")


def dec_fraction_to_binary(num: float, max_frac_bits: int = 12) -> tuple[str, bool]:
    """Convert a non-negative decimal float to binary and flag repeating fractions."""
    integer_part = int(num)
    frac = round(num - integer_part, 10)
    # TODO: Convert the fractional part to binary and detect repeating fractions.
    # Hint: Multiply the fractional remainder by 2 each step; record the whole-number
    #       digit produced and keep the remaining fraction. Track previously seen
    #       remainders to spot cycles, and stop if you reach `max_frac_bits`.
    raise NotImplementedError("Complete dec_fraction_to_binary()")


def twos_complement_8bit(bitstring: str) -> int:
    """Interpret an 8-bit binary string (spaces allowed) as a signed integer (-128..127)."""
    clean = bitstring.replace(" ", "")
    # TODO: Interpret the 8-bit pattern as a signed two's complement integer.
    # Hint: Parse the unsigned value first, then check whether the most significant
    #       bit (sign bit) indicates a negative number and adjust accordingly.
    raise NotImplementedError("Complete twos_complement_8bit()")


def hamming_12_8_encode(data_bits: str) -> list[int]:
    """Encode 8 data bits into 1-indexed even-parity Hamming (12,8) codeword.

    Returns a list of length 13 where index 0 is unused and indices 1..12 hold
    parity bits at powers of two (1, 2, 4, 8) and data bits elsewhere.
    """
    assert len(data_bits) == 8 and set(data_bits) <= {"0", "1"}
    code = [0] * 13
    data_positions = [3, 5, 6, 7, 9, 10, 11, 12]
    for pos, bit in zip(data_positions, data_bits):
        code[pos] = int(bit)

    # TODO: Populate the even-parity bits at power-of-two positions (1, 2, 4, 8).
    # Hint: Each parity position covers every 1-based index whose binary representation
    #       shares that bit position. Choose each parity bit so its group has an even
    #       number of ones.
    raise NotImplementedError("Complete hamming_12_8_encode()")


def hamming_12_8_syndrome(code: list[int]) -> int:
    """Return 1-based error position (0 means no single-bit error detected)."""
    # TODO: Compute the syndrome to locate a single-bit flip.
    # Hint: Check even parity across each power-of-two group (including the parity bit
    #       itself). Add the position weight of every group with odd parity.
    raise NotImplementedError("Complete hamming_12_8_syndrome()")


def sext(val: int, bits: int) -> int:
    """Sign-extend `val` of width `bits` to a Python signed integer."""
    sign = 1 << (bits - 1)
    return (val & (sign - 1)) - (val & sign)


def trace_lc3_program(program: list[int], start_addr: int = 0x3000) -> None:
    """Trace a tiny LC-3 program word-by-word (PC, IR, registers, N/Z/P)."""
    mem = {start_addr + i: word for i, word in enumerate(program)}
    regs = [0] * 8
    pc = start_addr
    cc = "Z"

    def set_cc(v: int) -> str:
        s = sext(v & 0xFFFF, 16)
        return "N" if s < 0 else ("Z" if s == 0 else "P")

    print("\n--- Mini LC-3 Fetch-Decode-Execute Trace ---")
    for step in range(1, 16):
        ir = mem.get(pc, 0)
        old_pc = pc
        pc += 1
        op = (ir >> 12) & 0xF

        # TODO: Decode and execute ADD, AND, NOT, LD, and ST instructions.
        # Hint: Extract destination and source register fields from the instruction word,
        #       distinguish immediate mode from register mode using the mode bit, mask
        #       results to 16 bits, and refresh the condition codes after register writes.
        if op == 0xF and (ir & 0xFF) == 0x25:  # TRAP x25 (HALT)
            print(f"Step {step:2d} | PC=0x{old_pc:04X} | IR=0x{ir:04X} | HALT")
            break
        desc = f"TODO op 0x{op:X}"
        print(
            f"Step {step:2d} | PC=0x{old_pc:04X} | IR=0x{ir:04X} | {desc:<14} "
            f"| R0=0x{regs[0]:04X} R1=0x{regs[1]:04X} R2=0x{regs[2]:04X} | CC={cc}"
        )


def main() -> None:
    print("Assignment 1 Starter Harness")
    print("Add calls here to verify binary/hex/signed conversions, fractional binary,")
    print("base 2..9 conversions, Hamming (12,8) syndrome decoding, and LC-3 tracing.")


if __name__ == "__main__":
    main()
