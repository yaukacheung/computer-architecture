# Quiz 1 Study Guide

**Coverage:** Chapters 1–3 (Weeks 1–3)  
**Interactive Practice:** [Kinetic System Forge — Machine 1: Hamming ECC](../book/interactive/computer-architecture-kinetic-forge.html)

## Core Topics to Master

- **Chapter 1 — Multilevel Machines & Evolution:** Six-level computer hierarchy (digital logic through problem-oriented languages), translation vs. interpretation, Dennard scaling end, Power Wall, Memory Wall, and ILP Wall.
- **Chapter 2 — Computer Systems Organization:** Von Neumann fetch-decode-execute cycle, registers (`PC`, `IR`, `MAR`, `MDR`), big-endian vs. little-endian byte ordering, alignment, SRAM vs. DRAM, RAID levels, and even-parity Hamming `(12,8)` SEC/DED error correction.
- **Chapter 3 — Number Systems & Arithmetic:** Base conversions (binary, octal, decimal, hexadecimal), terminating vs. repeating binary fractions, unsigned vs. two's complement range (`-2^(n-1)` to `2^(n-1)-1`), overflow rules, and IEEE 754 single-precision fields (`1 / 8 / 23`, bias `127`).

## Key Formulas & Rules

- **Hamming parity positions:** powers of two (`1, 2, 4, 8`); syndrome = sum of odd-parity weights (`0` = no error).
- **8-bit signed overflow:** occurs only when two operands share the same sign bit and the sum's sign bit differs.
- **IEEE 754 value:** `(-1)^s × (1.fraction) × 2^(exponent - 127)` for normalized numbers.

## Self-Check Practice

1. Convert one terminating and one repeating base-10 fraction to binary by hand without a calculator.
2. Encode an 8-bit payload with even-parity Hamming `(12,8)`, flip one bit, and locate it using the 4-bit syndrome.
3. Re-interpret the same 8-bit pattern as unsigned, sign-magnitude, and two's complement.
4. Distinguish big-endian and little-endian memory layouts for a 32-bit word `0x12345678`.
