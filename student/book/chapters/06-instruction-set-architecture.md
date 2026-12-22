# Chapter 6: The Instruction Set Architecture Level and LC-3

## Learning Objectives

After completing this chapter, you will be able to:

- Evaluate instruction format design tradeoffs across fixed vs. variable lengths, opcode expansion, and orthogonality.
- Compare immediate, direct, register, register indirect, indexed, base-plus-offset, PC-relative, and stack addressing modes.
- Disassemble, trace, and write 16-bit LC-3 machine and assembly programs using condition codes (`N`, `Z`, `P`) and trap routines.
- Explain procedure call conventions, stack frames, recursion (Towers of Hanoi), coroutines, and interrupt handling.
- Contrast modern x86-64, ARMv9-A, and RISC-V RVA23 ISA ecosystems and ratified vector/hypervisor extensions.

## 6.1 ISA Design Criteria and Instruction Formats

The **Instruction Set Architecture (ISA)** is the formal contract separating software compilers from hardware microarchitectures. Key design dimensions include:

- **Word size & data types:** 8-, 16-, 32-, and 64-bit signed/unsigned integers, IEEE 754 floats, packed SIMD vectors, and pointers.
- **Instruction length:** Fixed-length encodings (32-bit ARMv9, 32-bit RV64I, 16-bit LC-3) simplify parallel fetch and decode; variable-length encodings (x86-64, 1–15 bytes) maximize code density at the expense of decoder complexity.
- **Expanding opcodes:** When fixed instruction bits are scarce, reserving an escape opcode lets rare zero- or one-operand instructions borrow address field bits for extra opcode capacity.
- **Orthogonality:** An orthogonal ISA allows every instruction opcode to pair cleanly with every addressing mode and register, simplifying compiler code generation.

![Figure 6.1: Instruction Formats Across ISA Families](../diagrams/charts/fig-06-01-isa-formats.svg)

*Figure 6.1:* LC-3 16-bit instruction format alongside x86-64, ARMv9-A, and RISC-V RVA23 architecture profiles.

## 6.2 Addressing Modes

Addressing modes define how an instruction specifies its operand value or memory location:

| Addressing Mode | Effective Operand | Typical Use Case |
| :--- | :--- | :--- |
| Immediate | `val = imm` | Constants, loop bounds, small offsets |
| Register Direct | `val = R[r]` | Fastest arithmetic/logic operations |
| Register Indirect | `val = Mem[R[r]]` | Pointer dereferencing |
| Base + Offset / Indexed | `val = Mem[R[base] + disp]` | Struct fields, array elements, stack locals |
| PC-Relative | `val = Mem[PC + off]` | Position-independent code & branches |
| Memory Indirect | `val = Mem[Mem[PC + off]]` | Accessing distant global addresses |

## 6.3 The LC-3 Educational ISA

The **Little Computer 3 (LC-3)** provides a clean 16-bit load-store ISA widely used to master machine-level execution. It exposes eight general-purpose 16-bit registers (`R0`–`R7`), a 16-bit `PC`, an Instruction Register (`IR`), and three mutually exclusive 1-bit condition codes (`N`, `Z`, `P`) updated whenever a value is written to a general-purpose register by `ADD`, `AND`, `NOT`, `LD`, `LDI`, `LDR`, or `LEA`.

![Figure 6.2: LC-3 Memory Map and Addressing Modes](../diagrams/charts/fig-06-02-lc3-memory-modes.svg)

*Figure 6.2:* LC-3 16-bit memory map regions and core instruction addressing modes.

### 6.3.1 Core LC-3 Opcodes

Bits `[15:12]` hold the 4-bit opcode (15 defined instructions + 1 reserved):

- **Operate:** `ADD` (`0001`), `AND` (`0101`), `NOT` (`1001`). Bit `[5]` selects register (`0`) vs. sign-extended 5-bit immediate (`1`).
- **Data Movement:** `LD` (`0010`), `LDI` (`1010`), `LDR` (`0110`), `LEA` (`1110`), `ST` (`0011`), `STI` (`1011`), `STR` (`0111`).
- **Control Flow:** `BR[nzp]` (`0000`), `JMP`/`RET` (`1100`), `JSR`/`JSRR` (`0100`), `TRAP` (`1111`), `RTI` (`1000`).

### 6.3.2 Disassembly and Fetch-Decode-Execute Trace Example

Suppose memory holds these LC-3 instructions starting at `0x3000`:

```text
0x3000: 0x20FF   ; 0010 000 011111111 -> LD R0, PC + 0xFF (loads M[0x3100])
0x3001: 0x22FF   ; 0010 001 011111111 -> LD R1, PC + 0xFF (loads M[0x3101])
0x3002: 0x1401   ; 0001 010 000 000 001 -> ADD R2, R0, R1
0x3003: 0xF025   ; 1111 0000 00100101 -> TRAP x25 (HALT)
```

Remember that LC-3 increments `PC` **during fetch** before evaluating PC-relative offsets: when executing `0x3000`, `PC` is already `0x3001`, so `0x3001 + 0xFF = 0x3100`!

## 6.4 Flow of Control, Procedures, Coroutines, and Interrupts

- **Condition codes & branching:** High-level `if/else` and `while` loops lower to arithmetic comparisons followed by conditional branch instructions (`BRn`, `BRz`, `BRp`, or x86 `JE`/`JNE`/`JL`).
- **Procedures & stack frames:** Calling a function pushes a return address (or saves link register `LR`/`R7`/`ra`), caller/callee-saved registers, and local variables into an activation record (stack frame). Recursive algorithms such as **Towers of Hanoi** rely directly on independent stack frames for every activation depth.
- **Coroutines:** Unlike strict caller-callee subroutines, coroutines preserve execution context and `yield` control symmetrically—the conceptual precursor to modern `async`/`await` tasks.
- **Interrupts & Traps:** Asynchronous hardware events (timers, keyboards, NVMe completion) suspend normal flow, save `PC` and `PSW`, vector into a kernel handler, and restore exact state via `RTI`/`IRET`.

## 6.5 Modern ISA Comparison: x86-64, ARMv9, and RISC-V RVA23

In October 2024, RISC-V International ratified the **RVA23 Profile** (`RVA23U64` / `RVA23S64`), aligning 64-bit Linux and Android application processors around a guaranteed binary baseline—and in December 2026, RISC-V ISA manuals were ratified as **ISO/IEC 26791** international standards.

| Feature | x86-64 | ARMv9-A | RISC-V RVA23 |
| :--- | :--- | :--- | :--- |
| Licensing | Proprietary (Intel/AMD cross-license) | Proprietary ISA / architectural license | Open, royalty-free standard |
| Register File | 16 GPRs (+ APX expansion) | 31 GPRs + SP/ZR | 31 GPRs + hardwired zero `x0` |
| Mandatory Vector SIMD | SSE/AVX2 (AVX-512 varies) | NEON / SVE2 | Mandatory Vector (`V`) & Vector Crypto |
| Virtualization | Intel VT-x / AMD-V | Virtualization Extensions (`EL2`) | Mandatory Hypervisor (`H`) extension |

## Review Questions

1. Decode the LC-3 instruction `0x1680` into binary, identify the opcode and operand fields, and write its assembly mnemonic.
2. Explain why PC-relative addressing in LC-3 computes `target = (PC + 1) + sext(offset9)` rather than `PC + sext(offset9)`.
3. What distinguishes a coroutine from a standard nested subroutine call in terms of stack lifetime and control transfer?
4. Why does `RVA23` mandate both the Vector (`V`) extension and vector cryptography rather than keeping scalar crypto extensions as optional?
5. Contrast the strengths of fixed-length 32-bit encodings against variable-length encodings for both superscalar decoder complexity and instruction-cache footprint.
