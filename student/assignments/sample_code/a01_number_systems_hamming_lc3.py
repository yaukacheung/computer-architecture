"""Assignment 1 Sample Code: Number Systems, Hamming (12,8), and LC-3 Trace.

Uses worked example inputs (distinct from graded Assignment 1 values).
Run: python3 a01_number_systems_hamming_lc3.py
"""

from __future__ import annotations


def int_to_base(value: int, base: int) -> str:
    digits = "0123456789ABCDEF"
    if value == 0:
        return "0"
    out = []
    n = value
    while n > 0:
        out.append(digits[n % base])
        n //= base
    return "".join(reversed(out))


def dec_fraction_to_binary(num: float, max_frac_bits: int = 12) -> tuple[str, bool]:
    """Convert a non-negative decimal float to binary and flag repeating fractions."""
    integer_part = int(num)
    frac = round(num - integer_part, 10)
    bits: list[str] = []
    seen: set[float] = set()
    repeating = False

    while frac > 0 and len(bits) < max_frac_bits:
        if frac in seen:
            repeating = True
            break
        seen.add(frac)
        frac *= 2
        if frac >= 1.0:
            bits.append("1")
            frac = round(frac - 1.0, 10)
        else:
            bits.append("0")
            frac = round(frac, 10)

    if frac > 0:
        repeating = True

    int_str = bin(integer_part)[2:]
    return (f"{int_str}.{''.join(bits)}" if bits else int_str), repeating


def twos_complement_8bit(bitstring: str) -> int:
    clean = bitstring.replace(" ", "")
    val = int(clean, 2)
    return val - 256 if val & 0x80 else val


def hamming_12_8_encode(data_bits: str) -> list[int]:
    """Encode 8 data bits into 1-indexed even-parity Hamming (12,8) codeword."""
    assert len(data_bits) == 8 and set(data_bits) <= {"0", "1"}
    # Positions 1..12 (index 0 unused); parity at 1, 2, 4, 8
    code = [0] * 13
    data_positions = [3, 5, 6, 7, 9, 10, 11, 12]
    for pos, bit in zip(data_positions, data_bits):
        code[pos] = int(bit)

    for p in (1, 2, 4, 8):
        covered = [code[i] for i in range(1, 13) if (i & p) and i != p]
        code[p] = sum(covered) % 2
    return code


def hamming_12_8_syndrome(code: list[int]) -> int:
    """Return 1-based error position (0 means no single-bit error detected)."""
    syndrome = 0
    for p in (1, 2, 4, 8):
        parity = sum(code[i] for i in range(1, 13) if (i & p)) % 2
        if parity:
            syndrome += p
    return syndrome


def sext(val: int, bits: int) -> int:
    sign = 1 << (bits - 1)
    return (val & (sign - 1)) - (val & sign)


def trace_lc3_program(program: list[int], start_addr: int = 0x3000) -> None:
    """Trace a tiny LC-3 program supporting ADD, AND, NOT, LD, ST, BR, HALT."""
    mem = {start_addr + i: word for i, word in enumerate(program)}
    regs = [0] * 8
    pc = start_addr
    cc = "Z"

    def set_cc(v: int) -> str:
        s = sext(v & 0xFFFF, 16)
        return "N" if s < 0 else ("Z" if s == 0 else "P")

    print("\n--- Mini LC-3 Fetch-Decode-Execute Trace (Sample Program) ---")
    for step in range(1, 16):
        ir = mem.get(pc, 0)
        old_pc = pc
        pc += 1
        op = (ir >> 12) & 0xF

        if op == 0x1:  # ADD
            dr = (ir >> 9) & 0x7
            sr1 = (ir >> 6) & 0x7
            if (ir >> 5) & 1:
                regs[dr] = (regs[sr1] + sext(ir & 0x1F, 5)) & 0xFFFF
            else:
                sr2 = ir & 0x7
                regs[dr] = (regs[sr1] + regs[sr2]) & 0xFFFF
            cc = set_cc(regs[dr])
            desc = f"ADD R{dr}, R{sr1}, ..."
        elif op == 0x5:  # AND
            dr = (ir >> 9) & 0x7
            sr1 = (ir >> 6) & 0x7
            if (ir >> 5) & 1:
                regs[dr] = regs[sr1] & (sext(ir & 0x1F, 5) & 0xFFFF)
            else:
                regs[dr] = regs[sr1] & regs[ir & 0x7]
            cc = set_cc(regs[dr])
            desc = f"AND R{dr}, R{sr1}, ..."
        elif op == 0x9:  # NOT
            dr = (ir >> 9) & 0x7
            sr = (ir >> 6) & 0x7
            regs[dr] = (~regs[sr]) & 0xFFFF
            cc = set_cc(regs[dr])
            desc = f"NOT R{dr}, R{sr}"
        elif op == 0x2:  # LD
            dr = (ir >> 9) & 0x7
            addr = pc + sext(ir & 0x1FF, 9)
            regs[dr] = mem.get(addr, 0)
            cc = set_cc(regs[dr])
            desc = f"LD R{dr}, 0x{addr:04X}"
        elif op == 0x3:  # ST
            sr = (ir >> 9) & 0x7
            addr = pc + sext(ir & 0x1FF, 9)
            mem[addr] = regs[sr]
            desc = f"ST R{sr}, 0x{addr:04X}"
        elif op == 0xF and (ir & 0xFF) == 0x25:  # TRAP x25 (HALT)
            print(f"Step {step:2d} | PC=0x{old_pc:04X} | IR=0x{ir:04X} | HALT")
            break
        else:
            desc = f"OP 0x{op:X}"

        print(
            f"Step {step:2d} | PC=0x{old_pc:04X} | IR=0x{ir:04X} | {desc:<18} "
            f"| R0=0x{regs[0]:04X} R1=0x{regs[1]:04X} R2=0x{regs[2]:04X} | CC={cc}"
        )


def main() -> None:
    print("=== 1. Binary -> Hex / Unsigned / 8-bit Two's Complement (Sample) ===")
    for bits in ("0011 0101", "1001 1010", "0110 0011"):
        clean = bits.replace(" ", "")
        u = int(clean, 2)
        s = twos_complement_8bit(clean)
        print(f"  {bits} -> Hex=0x{u:02X}, Unsigned={u:3d}, Signed={s:4d}")

    print("\n=== 2. Decimal Fractions -> Binary (Sample) ===")
    for val in (19.625, 13.3):
        b, rep = dec_fraction_to_binary(val, max_frac_bits=10)
        tag = "repeating" if rep else "terminating"
        print(f"  {val:7.3f}_10 -> {b}_2 ({tag})")

    print("\n=== 3. Decimal 42 in Bases 2..9 (Sample) ===")
    for base in range(2, 10):
        print(f"  base {base}: {int_to_base(42, base)}")

    print("\n=== 4. Even-Parity Hamming (12,8) Demo (Sample: 10011100) ===")
    sample_byte = "10011100"
    cw = hamming_12_8_encode(sample_byte)
    print("  Encoded (pos 1..12):", "".join(str(cw[i]) for i in range(1, 13)))
    corrupted = cw[:]
    corrupted[3] ^= 1
    print("  Flip pos 3         :", "".join(str(corrupted[i]) for i in range(1, 13)))
    syn = hamming_12_8_syndrome(corrupted)
    print(f"  Syndrome detected  : position {syn}")
    corrupted[syn] ^= 1
    print("  Corrected matches? :", corrupted == cw)

    # Sample 6-word LC-3 program:
    # 0x3000: AND R0, R0, #0   (0x5020)
    # 0x3001: ADD R0, R0, #5   (0x1025)
    # 0x3002: NOT R1, R0       (0x923F)
    # 0x3003: ADD R1, R1, #1   (0x1261)  -> R1 = -5
    # 0x3004: ADD R2, R0, R1   (0x1401)  -> R2 = 0 (CC=Z)
    # 0x3005: HALT             (0xF025)
    trace_lc3_program([0x5020, 0x1025, 0x923F, 0x1261, 0x1401, 0xF025])


if __name__ == "__main__":
    main()
