"""Assignment 1 Starter Code: Number Systems, Hamming (12,8), and LC-3 Trace.

Complete every function marked with TODO. Run the driver at the bottom to test
your implementation against the worked checks before solving Assignment 1.

Run: python3 a01_number_systems_hamming_lc3.py
"""

from __future__ import annotations


def int_to_base(value: int, base: int) -> str:
    """Convert a non-negative integer to its string representation in `base` (2..16)."""
    digits = "0123456789ABCDEF"
    if value == 0:
        return "0"
    # TODO: Repeatedly divide `value` by `base`, collect remainders using `digits`,
    #       and return the reversed string.
    # Guide:
    #   n = value
    #   while n > 0:
    #       append digits[n % base]
    #       n //= base
    raise NotImplementedError("Complete int_to_base()")


def dec_fraction_to_binary(num: float, max_frac_bits: int = 12) -> tuple[str, bool]:
    """Convert a non-negative decimal float to binary and flag repeating fractions."""
    integer_part = int(num)
    frac = round(num - integer_part, 10)
    # TODO: Multiply `frac` by 2 in a loop (up to `max_frac_bits`).
    # Guide:
    #   - Keep a `seen` set of previous `frac` values to detect repeating cycles.
    #   - If `frac * 2 >= 1.0`, append "1" and subtract 1.0; else append "0".
    #   - Set `repeating = True` if `frac` repeats or remains > 0 after max_frac_bits.
    #   - Return (f"{bin(integer_part)[2:]}.{bits}", repeating).
    raise NotImplementedError("Complete dec_fraction_to_binary()")


def twos_complement_8bit(bitstring: str) -> int:
    """Interpret an 8-bit binary string (spaces allowed) as a signed integer (-128..127)."""
    clean = bitstring.replace(" ", "")
    # TODO: Parse `clean` as unsigned int `val`.
    # Guide: If the sign bit (0x80) is set, return val - 256; otherwise return val.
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

    # TODO: Compute even-parity bits for positions p in (1, 2, 4, 8).
    # Guide:
    #   - A parity bit `p` covers every position `i` in 1..12 where (i & p) != 0 and i != p.
    #   - Set code[p] = sum(covered bits) % 2 so total 1s in each parity group is even.
    raise NotImplementedError("Complete hamming_12_8_encode()")


def hamming_12_8_syndrome(code: list[int]) -> int:
    """Return 1-based error position (0 means no single-bit error detected)."""
    # TODO: Recompute parity across all positions i in 1..12 where (i & p) != 0.
    # Guide: If parity sum % 2 == 1, add `p` to `syndrome`.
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

        # TODO: Decode and execute ADD (0x1), AND (0x5), NOT (0x9), LD (0x2), ST (0x3).
        # Guide:
        #   - DR  = (ir >> 9) & 0x7, SR1 = (ir >> 6) & 0x7
        #   - Check mode bit (ir >> 5) & 1 for immediate (sext 5-bit) vs register (ir & 0x7).
        #   - Remember to mask results to 16 bits (& 0xFFFF) and update `cc = set_cc(...)`.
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
    print("Uncomment each block below as you complete the corresponding TODO.\n")
    # --- Quick Check 1: Binary/Hex/Unsigned/Signed ---
    # for bits in ("0011 0101", "1001 1010"):
    #     u = int(bits.replace(" ", ""), 2)
    #     print(bits, f"Hex=0x{u:02X}", f"Unsigned={u}", f"Signed={twos_complement_8bit(bits)}")
    #
    # --- Quick Check 2: Fractional Binary ---
    # print(dec_fraction_to_binary(19.625))
    # print(dec_fraction_to_binary(13.3, max_frac_bits=10))
    #
    # --- Quick Check 3: Base Conversions ---
    # for b in range(2, 10):
    #     print(f"base {b}: {int_to_base(42, b)}")
    #
    # --- Quick Check 4: Hamming (12,8) ---
    # cw = hamming_12_8_encode("10011100")
    # cw[3] ^= 1
    # print("Detected error at position:", hamming_12_8_syndrome(cw))
    #
    # --- Quick Check 5: LC-3 Trace ---
    # trace_lc3_program([0x5020, 0x1025, 0x923F, 0x1261, 0x1401, 0xF025])


if __name__ == "__main__":
    main()
