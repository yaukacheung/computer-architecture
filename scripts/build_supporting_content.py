#!/usr/bin/env python3
"""Create appendices, 5 standalone labs, 14 weekly labs, student portal, and instructor keys/exams."""
import os, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def write(rel, content):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")

# --- 3 Appendices ---
write("appendices/appendix-a-lc3-reference.md", """
# Appendix A: LC-3 ISA Quick Reference

The Little Computer 3 (LC-3) is a 16-bit, word-addressable load-store instruction set architecture featuring eight general-purpose registers (`R0`–`R7`), a 16-bit Program Counter (`PC`), and three mutually exclusive condition codes (`N`, `Z`, `P`).

## A.1 Instruction Encoding Table

| Mnemonic | Opcode `[15:12]` | Format / Operands | Sets CC? |
| :--- | :--- | :--- | :--- |
| `ADD` | `0001` | `DR[11:9] SR1[8:6] 0 00 SR2[2:0]` or `1 imm5[4:0]` | Yes |
| `AND` | `0101` | `DR[11:9] SR1[8:6] 0 00 SR2[2:0]` or `1 imm5[4:0]` | Yes |
| `BR` | `0000` | `n[11] z[10] p[9] PCoffset9[8:0]` | No |
| `JMP` / `RET` | `1100` | `000 BaseR[8:6] 000000` (`RET` uses `R7`) | No |
| `JSR` / `JSRR` | `0100` | `1 PCoffset11[10:0]` or `0 00 BaseR[8:6] 000000` | No |
| `LD` | `0010` | `DR[11:9] PCoffset9[8:0]` | Yes |
| `LDI` | `1010` | `DR[11:9] PCoffset9[8:0]` | Yes |
| `LDR` | `0110` | `DR[11:9] BaseR[8:6] offset6[5:0]` | Yes |
| `LEA` | `1110` | `DR[11:9] PCoffset9[8:0]` | Yes |
| `NOT` | `1001` | `DR[11:9] SR[8:6] 111111` | Yes |
| `RTI` | `1000` | `000000000000` (privileged) | No |
| `ST` | `0011` | `SR[11:9] PCoffset9[8:0]` | No |
| `STI` | `1011` | `SR[11:9] PCoffset9[8:0]` | No |
| `STR` | `0111` | `SR[11:9] BaseR[8:6] offset6[5:0]` | No |
| `TRAP` | `1111` | `0000 trapvect8[7:0]` | No |

## A.2 Memory Map and Standard Trap Vectors

| Range | Purpose |
| :--- | :--- |
| `0x0000` – `0x00FF` | Trap Vector Table |
| `0x0100` – `0x01FF` | Interrupt Vector Table |
| `0x0200` – `0x2FFF` | Operating System & Supervisor Stack |
| `0x3000` – `0xFDFF` | User Programs, Data, and Heap/Stack |
| `0xFE00` – `0xFFFF` | Memory-Mapped I/O (`KBSR=0xFE00`, `KBDR=0xFE02`, `DSR=0xFE04`, `DDR=0xFE06`) |

Common traps: `x20` (`GETC`), `x21` (`OUT`), `x22` (`PUTS`), `x23` (`IN`), `x25` (`HALT`).
""")

write("appendices/appendix-b-logisim-and-toolchain.md", """
# Appendix B: Simulation and Benchmarking Toolchain

## B.1 Logisim Evolution (Digital Logic)

Logisim Evolution simulates combinational and sequential circuits interactively using `.circ` XML project files. Core starter circuits included in the companion lab set cover:

- `and-not-or-complete.circ`: Functional completeness using universal gates
- `comparator.circ`: Multi-bit equality and magnitude comparison
- `decoder-3-8.circ`: 3-to-8 binary address decoder
- `majority-8-mux.circ`: Implementing Boolean functions via multiplexers
- `shifter-rotator.circ`: Multi-bit shift/rotate datapath unit
- `S-R-latch.circ`: Cross-coupled bistable latch timing

## B.2 LC-3 and RISC-V Emulation

- **LC-3 Simulator (`lc3sim` / web LC-3):** Load `.orig x3000` assembly programs, single-step fetch-decode-execute cycles, and inspect `R0`–`R7`, `PC`, `IR`, and `N/Z/P`.
- **RISC-V Toolchain (`riscv64-unknown-elf-gcc` + `qemu-riscv64`):** Cross-compile C functions with `-O2 -march=rv64gc` and inspect assembly output with `objdump -d`.

## B.3 Performance Profiling on Linux/macOS

- `perf stat -e cycles,instructions,cache-references,cache-misses,branch-misses ./bench`: Hardware performance counter capture on Linux.
- `objdump -d -M intel` / `otool -tV`: Disassemble compiled binaries and verify relocation/GOT entries.
""")

write("appendices/appendix-c-boolean-identities-and-ieee754.md", """
# Appendix C: Boolean Identities and IEEE 754 Reference

## C.1 Essential Boolean Identities

| Law | Dual Form 1 | Dual Form 2 |
| :--- | :--- | :--- |
| Identity | $A + 0 = A$ | $A \\cdot 1 = A$ |
| Null / Dominance | $A + 1 = 1$ | $A \\cdot 0 = 0$ |
| Idempotent | $A + A = A$ | $A \\cdot A = A$ |
| Complement | $A + \\bar{A} = 1$ | $A \\cdot \\bar{A} = 0$ |
| Distributive | $A(B + C) = AB + AC$ | $A + BC = (A + B)(A + C)$ |
| Absorption | $A + AB = A$ | $A(A + B) = A$ |
| De Morgan | $\\overline{A + B} = \\bar{A} \\cdot \\bar{B}$ | $\\overline{A \\cdot B} = \\bar{A} + \\bar{B}$ |

## C.2 Floating-Point Format Summary

| Format | Total Bits | Sign | Exponent (Bias) | Significand Bits | Approximate Dynamic Range |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `FP4` (`E2M1`) | 4 | 1 | 2 (1) | 1 | Sub-unit to 6.0 |
| `FP8` (`E4M3`) | 8 | 1 | 4 (7) | 3 | $\\approx 2^{-9}$ to 448 |
| `FP16` | 16 | 1 | 5 (15) | 10 | $\\approx 6 \\times 10^{-5}$ to $65{,}504$ |
| `BF16` | 16 | 1 | 8 (127) | 7 | $\\approx 10^{-38}$ to $3.4 \\times 10^{38}$ |
| `binary32` | 32 | 1 | 8 (127) | 23 | $\\approx 1.2 \\times 10^{-38}$ to $3.4 \\times 10^{38}$ |
| `binary64` | 64 | 1 | 11 (1023) | 52 | $\\approx 2.2 \\times 10^{-308}$ to $1.8 \\times 10^{308}$ |
""")

# --- 5 Standalone Consolidated Module Labs (for Leanpub & Print) ---
standalone_labs = [
    ("lab-01-number-systems-hamming.md", "Lab 1: Number Systems, Endianness, and Hamming ECC",
     "Verify positional radix conversion, inspect host byte ordering in C/Python, and implement a Hamming (12,8) encoder and single-bit error corrector.",
     "```python\ndef hamming12_encode(data_bits):\n    # data_bits: list of 8 ints (0/1) for D1..D8\n    code = [0] * 13  # 1-indexed\n    data_pos = [3, 5, 6, 7, 9, 10, 11, 12]\n    for pos, bit in zip(data_pos, data_bits):\n        code[pos] = bit\n    for p in (1, 2, 4, 8):\n        code[p] = sum(code[i] for i in range(1, 13) if i & p) % 2\n    return code[1:]\n\nencoded = hamming12_encode([1, 0, 1, 1, 0, 1, 0, 1])\nprint('Encoded:', ''.join(map(str, encoded)))\n```"),
    ("lab-02-digital-logic-circuits.md", "Lab 2: Combinational and Sequential Digital Logic Design",
     "Build and test a K-map minimized BCD seven-segment display driver, a 2-bit two's complement adder, and a clocked D flip-flop inside Logisim Evolution.",
     "```text\nVerification Checklist:\n1. Confirm outputs z1..z7 match digits 0 through 9 on the 7-segment display.\n2. Treat BCD inputs 1010..1111 as don't cares during K-map minimization.\n3. Test 2-bit signed addition: 11 (-1) + 01 (+1) = 00 (0), 01 (+1) + 01 (+1) = overflow.\n```"),
    ("lab-03-lc3-and-microarchitecture.md", "Lab 3: LC-3 Disassembly and Fetch-Decode-Execute Tracing",
     "Disassemble 16-bit LC-3 machine words into assembly mnemonics, trace PC/IR/N/Z/P transitions cycle by cycle, and analyze Mic-1 microinstruction execution.",
     "```text\nSample Program at 0x3000:\n0x3000: 0x20FF   ; LD R0, #255  -> loads M[0x3100]\n0x3001: 0x22FF   ; LD R1, #255  -> loads M[0x3101]\n0x3002: 0x1401   ; ADD R2, R0, R1\n0x3003: 0xF025   ; TRAP x25     -> HALT\n```"),
    ("lab-04-virtual-memory-and-assembler.md", "Lab 4: Virtual Memory Paging and Two-Pass Assembly",
     "Simulate a 4-level page table walk with a small associative TLB, compare LRU versus Clock page replacement, and build a minimal two-pass symbol-table generator in Python.",
     "```python\ndef split_va_48bit(va):\n    offset = va & 0xFFF\n    pt     = (va >> 12) & 0x1FF\n    pd     = (va >> 21) & 0x1FF\n    pdpt   = (va >> 30) & 0x1FF\n    pml4   = (va >> 39) & 0x1FF\n    return pml4, pdpt, pd, pt, offset\n\nprint(split_va_48bit(0x00007FFF12345678))\n```"),
    ("lab-05-parallel-performance.md", "Lab 5: Cache Locality, False Sharing, and Roofline Analysis",
     "Benchmark row-major versus column-major matrix traversal, observe false sharing across threads sharing one 64-byte cache line, and plot measured GFLOP/s against a theoretical Roofline.",
     "```python\ndef amat(l1_hit, l1_miss_rate, l2_hit, l2_miss_rate, dram):\n    return l1_hit + l1_miss_rate * (l2_hit + l2_miss_rate * dram)\n\nprint('AMAT (ns):', amat(1.0, 0.04, 5.0, 0.25, 80.0))\n```"),
]
for fname, title, obj, code in standalone_labs:
    write(f"labs/{fname}", f"# {title}\n\n## Objective\n\n{obj}\n\n## Guided Exercise\n\n{code}\n\n## Verification & Analysis Questions\n\n1. Record your observed outputs and compare against theoretical expectations.\n2. Identify the primary hardware bottleneck or edge case encountered during execution.\n3. Propose one optimization and quantify its expected improvement.\n")

# --- 14 Weekly Course Labs (Weeks 1-7, 9-15; skipping Midterm Week 8) ---
weekly_specs = [
    (1, "Level-Zero to Level-Five Inspection", "Chapter 1", "Inspect compiled C binaries, assembly output, and system call layers on Linux/macOS using `gcc -S` and `objdump`."),
    (2, "Byte Ordering and Fetch-Decode-Execute Simulation", "Chapter 2", "Inspect big-endian vs. little-endian representations in memory and trace a Python fetch-decode-execute interpreter."),
    (3, "Hamming (12,8) ECC Encoder & Syndrome Decoder", "Chapter 2", "Implement even-parity Hamming (12,8) encoding, inject single-bit faults, and automatically localize and repair errors."),
    (4, "Signed Two's Complement & IEEE 754 Bit Explorer", "Chapter 3", "Convert decimal/binary fractions, verify two's complement overflow flags, and unpack IEEE 754 `binary32` fields."),
    (5, "Boolean Simplification & BCD 7-Segment Decoder", "Chapter 4", "Minimize truth tables using Karnaugh maps and construct the 7-segment LED driver in Logisim Evolution."),
    (6, "Sequential Circuits: SR Latch, D Flip-Flop & Adder", "Chapter 4", "Simulate cross-coupled latches, edge-triggered flip-flops, and a 2-bit two's complement adder in Logisim."),
    (7, "Mic-1 Datapath & IJVM Stack Execution", "Chapter 5", "Trace Mic-1 control signals (`B`/`C` buses, ALU bits) while evaluating compound arithmetic expressions on IJVM."),
    (9, "Pipeline Hazards & 2-Bit Branch Prediction", "Chapter 5", "Measure stall cycles from RAW/load-use hazards and simulate 1-bit vs. 2-bit saturating branch predictors."),
    (10, "LC-3 Disassembly, Branches & Character Counter", "Chapter 6", "Decode LC-3 binary programs, trace `PC`/`IR`/`N`/`Z`/`P`, and run the character-counting loop with `TRAP` routines."),
    (11, "Multi-Level Paging, TLB & Replacement Policies", "Chapter 7", "Decompose 48-bit virtual addresses, measure TLB hit-rate impact on EAT, and compare LRU vs. Clock faults."),
    (12, "Building Pass 1 of a Two-Pass Assembler", "Chapter 8", "Write a Python Pass 1 scanner producing an ILC trace, Symbol Table, and Literal Pool for LC-3 assembly."),
    (13, "ELF Sections, Shared Libraries & ASLR Inspection", "Chapter 8", "Inspect `.text`, `.data`, `.got`, and `.plt` with `readelf`/`objdump` and observe randomized load addresses under ASLR."),
    (14, "MESI Coherence & False Sharing Benchmark", "Chapter 9", "Trace MESI transitions across two cores and benchmark padded vs. unpadded multi-threaded counters."),
    (15, "AMAT, Amdahl's Law & Roofline Optimization", "Chapter 10", "Profile matrix multiplication locality, compute Roofline ridge points, and evaluate speculative-execution mitigation overhead."),
]
for wk, topic, reading, task in weekly_specs:
    write(f"labs/week-{wk:02d}-lab.md", f"""# Week {wk} Lab: {topic}

**Companion Reading:** {reading}

## Learning Goals

- Apply core concepts from {reading} directly using hands-on simulation or systems tooling.
- Verify hardware and software behavior quantitatively with reproducible test cases.

## Lab Task

{task}

## Deliverables

1. Completed source file, circuit (`.circ`), or calculation worksheet.
2. Brief analysis note explaining observed measurements versus theoretical formulas.
3. Verification test cases demonstrating edge-case correctness.
""")

# --- Student Portal (solution-free) ---
write("student/assignments/assignment-01.md", """# Assignment 1: Number Systems, Hamming Codes, and LC-3 Fetch-Decode-Execute

**Coverage:** Chapters 1–3

1. Convert `0000 1100`, `1000 0011`, `0101 1100`, `1111 1000`, and `1010 1010` from binary to hexadecimal and unsigned decimal.
2. Convert `34.75`, `25.25`, `27.1875`, and `152.575` (base 10) to binary. Identify which fractions repeat.
3. Express decimal `50` in all radices from base 2 to base 9.
4. Re-interpret the binary values in Problem 1 as 8-bit two's complement signed integers and identify which values change.
5. Encode `10110101` using even-parity Hamming (12,8), inject a single-bit flip at position 6, and demonstrate syndrome decoding.
6. Disassemble a 6-word LC-3 program loaded at `0x3000`–`0x3005` and trace `PC`, `IR`, `R0`–`R7`, and `N`/`Z`/`P` step by step.
""")

write("student/assignments/assignment-02.md", """# Assignment 2: Digital Logic Circuit Design (Logisim)

**Coverage:** Chapter 4

1. Design a combinational circuit controlling a seven-segment LED display for 4-bit packed decimal inputs (`0000`–`1001`). Derive minimal Boolean SOP expressions using Karnaugh maps with inputs `1010`–`1111` treated as don't cares, and build the `.circ` circuit in Logisim.
2. Design a 2-bit two's complement adder taking four inputs (`s1 m1` and `s0 m0`) and outputting the 2-bit sum plus an overflow indicator bit. Validate all 16 input combinations.
3. Construct an edge-triggered D flip-flop from cross-coupled latches and document propagation behavior across a rising clock edge.
""")

write("student/assignments/assignment-03.md", """# Assignment 3: Microarchitecture and Instruction Set Architecture

**Coverage:** Chapters 5–6

1. Write Mic-1 microinstruction register-transfer steps for a custom stack-based `ISUB` operation and count clock cycles.
2. Analyze a 6-instruction loop for RAW, WAR, WAW, and load-use hazards on a classic 5-stage pipeline both with and without forwarding.
3. Compare 1-bit vs. 2-bit branch predictor accuracy on a nested loop sequence.
4. Write a complete LC-3 assembly program that counts occurrences of a character stored at `0x3100` in a null-terminated string starting at `0x3200`.
""")

write("student/assignments/assignment-04.md", """# Assignment 4: Virtual Memory, Assembly Translation, and Parallel Performance

**Coverage:** Chapters 7–10

1. Decompose three 48-bit virtual addresses into `(PML4, PDPT, PD, PT, Offset)` indices and compute page-table size.
2. Compare FIFO, LRU, and Optimal page-fault counts for a given 12-page reference string across 3 and 4 physical frames.
3. Perform Pass 1 of a two-pass assembler on a 10-line LC-3 snippet and produce the complete Symbol Table and ILC values.
4. Compute Amdahl's Law speedup, 2-level AMAT, and the Roofline ridge point for a dual-die HBM3E accelerator workload.
""")

for name, title, scope in [
    ("quiz-01-study-guide.md", "Quiz 1 Study Guide", "Chapters 1–3 (Weeks 1–3): Multilevel machines, von Neumann cycle, endianness, Hamming ECC, radix conversions, two's complement."),
    ("quiz-02-study-guide.md", "Quiz 2 Study Guide", "Chapters 6–7 (Weeks 10–11): ISA formats, addressing modes, LC-3 condition codes, paging, TLBs, replacement policies, virtualization."),
    ("midterm-study-guide.md", "Midterm Exam Study Guide (60 MC)", "Chapters 1–5 (Weeks 1–7): Multilevel machines, evolution, scaling walls, CPU organization, endianness, Hamming ECC, storage/RAID/PCIe/CXL, number systems, IEEE 754, Boolean algebra, K-maps, combinational/sequential circuits, SRAM/DRAM, Mic-1/IJVM, pipelines, and branch prediction."),
    ("final-study-guide.md", "Final Exam Study Guide (60 MC)", "Comprehensive (emphasis Chapters 6–10): ISA design, LC-3 encoding & tracing, RISC-V RVA23, virtual memory/TLB/EPT, two-pass assemblers, dynamic linking/PIC/ASLR, multicore/MESI/NUMA, Blackwell/UCIe 3.0 chiplets, Iron Law, Amdahl's Law, AMAT, Roofline model, and transient-execution security."),
]:
    write(f"student/exams/{name}", f"# {title}\n\n## Scope\n\n{scope}\n\n## Preparation Checklist\n\n- Review chapter Learning Objectives and Review Questions for every covered chapter.\n- Practice numerical problems by hand (Hamming syndromes, IEEE 754 encoding, K-maps, AMAT, and Amdahl's Law).\n- Trace at least two LC-3 instruction sequences and one 4-level virtual address split without notes.\n")

write("student/final-project/project-specification.md", """# Final Project Specification: Trace-Driven Cache & Pipeline Simulator

Design and implement a command-line simulator (Python, C, C++, or Rust) that reads a synthetic memory/instruction trace and reports:

1. **Configurable Cache Hierarchy:** L1D/L2 sizes, block size, associativity, and write-back vs. write-through policy.
2. **Branch Predictor Comparison:** 1-bit vs. 2-bit saturating counter accuracy over the same branch trace.
3. **Quantitative Report:** Hit/miss rates, computed AMAT, Roofline classification, and a 1-page design analysis discussing one hardware optimization.

Submit source code, automated unit tests, sample trace outputs, and the written report.
""")

# --- Private Instructor Materials (excluded by .gitignore) ---
write("instructor/rubrics/grading-rubric.md", """# Grading Rubric Template (Private Instructor Key)

| Criterion | Weight | Full Credit Standard |
| :--- | :--- | :--- |
| Technical Correctness | 50% | All numerical derivations, bit encodings, circuits, or traces match verified answers |
| Completeness & Edge Cases | 20% | All parts attempted including overflow, don't-care, or fault-injection cases |
| Verification & Tests | 15% | Reproducible test cases, Logisim screenshots, or simulator unit tests pass |
| Clarity & Engineering Explanation | 15% | Concise step-by-step reasoning using correct terminology and units |
""")

write("instructor/solutions/assignment-solutions-key.md", """# Assignment Solution Key (Instructor Only — Do Not Publish to `student/`)

## Assignment 1 Key Highlights
- `0000 1100` = `0x0C` = 12 (unsigned), +12 (signed)
- `1000 0011` = `0x83` = 131 (unsigned), -125 (signed)
- `0101 1100` = `0x5C` = 92 (unsigned), +92 (signed)
- `1111 1000` = `0xF8` = 248 (unsigned), -8 (signed)
- `1010 1010` = `0xAA` = 170 (unsigned), -86 (signed)
- `50_10`: base 2 = `110010`, base 3 = `1212`, base 4 = `302`, base 5 = `200`, base 6 = `122`, base 7 = `101`, base 8 = `62`, base 9 = `55`.
- Hamming (12,8) even parity for `10110101`: `001101100101`; flipping bit 6 yields syndrome `0110` (6).

## Assignment 2 Key Highlights
- Seven-segment BCD inputs `1010`–`1111` are marked `X` (don't care) to minimize SOP expressions for segments `z1`–`z7`.
- 2-bit signed range is `[-2, +1]`; overflow occurs on `(+1)+(+1)` and `(-2)+(-1)` / `(-2)+(-2)`.

## Assignment 3 Key Highlights
- Load-use hazard requires 1 stall cycle even with full EX/MEM forwarding.
- 2-bit saturating counter mispredicts only once per loop exit instead of twice for a 1-bit predictor.

## Assignment 4 Key Highlights
- 48-bit VA splits into `9 + 9 + 9 + 9 + 12` bits; 4 KiB page tables hold 512 8-byte entries.
- Amdahl with `f=0.8, k=8`: `S = 1 / (0.2 + 0.1) = 3.33x`.
""")

# --- Instructor Exam CSVs (NewQuestion,MC format) ---
def mc_block(qid, title, qtext, correct, wrongs):
    lines = [
        "NewQuestion,MC,,",
        f"ID,{qid},,",
        f"Title,{title},,",
        f"QuestionText,{qtext},,",
        "Points,1,,",
        f"Option,100,{correct},Correct",
    ]
    for w in wrongs:
        lines.append(f"Option,0,{w},Incorrect")
    lines.append(",,,")
    return "\n".join(lines) + "\n\n"

# Build Quiz 1 & Quiz 2 (10 MC each)
q1 = [
    ("Q1-001", "Multilevel Machines", "Which mechanism converts an entire level-n program into level-(n-1) before execution?", "Translation", ["Interpretation", "Pipelining", "Virtualization"]),
    ("Q1-002", "Scaling Laws", "Which physical scaling trend ended around 2005 and stalled single-core clock frequency growth?", "Dennard scaling", ["Moore's Law", "Amdahl's Law", "Little's Law"]),
    ("Q1-003", "Endianness", "In little-endian memory ordering, which byte of 0x12345678 is stored at the lowest address?", "0x78", ["0x12", "0x34", "0x56"]),
    ("Q1-004", "Hamming ECC", "How many parity check bits are required for a Hamming SEC code protecting 8 data bits?", "4", ["3", "5", "8"]),
    ("Q1-005", "Number Systems", "What is the hexadecimal equivalent of binary 1011 0101?", "0xB5", ["0xA5", "0xC5", "0x5B"]),
    ("Q1-006", "Two's Complement", "What is the valid signed integer range for an 8-bit two's complement number?", "-128 to +127", ["-127 to +127", "0 to 255", "-256 to +255"]),
    ("Q1-007", "IEEE 754", "What exponent bias is used by IEEE 754 binary32 single-precision floating point?", "127", ["128", "1023", "15"]),
    ("Q1-008", "PCIe 6.0", "Which modulation scheme enabled PCIe 6.0 to reach 64 GT/s per lane?", "PAM4", ["NRZ", "8b/10b", "QPSK"]),
    ("Q1-009", "RAID", "Which RAID level tolerates any two simultaneous disk failures using dual distributed parity?", "RAID 6", ["RAID 0", "RAID 1", "RAID 5"]),
    ("Q1-010", "UTF-8", "In UTF-8, what leading bits identify every continuation byte of a multi-byte character?", "10xxxxxx", ["0xxxxxxx", "110xxxxx", "1110xxxx"]),
]
write("instructor/exams/quiz-01.csv", "".join(mc_block(*q) for q in q1))

q2 = [
    ("Q2-001", "LC-3 ISA", "How many general-purpose registers are exposed by the LC-3 architecture?", "8 (R0-R7)", ["4 (R0-R3)", "16 (R0-R15)", "32 (x0-x31)"]),
    ("Q2-002", "LC-3 Branching", "Which condition codes are tested by the LC-3 BR instruction?", "N, Z, and P", ["C, V, and Z", "S, O, and P", "E, L, and G"]),
    ("Q2-003", "RISC-V RVA23", "Which two extensions are mandatory in the ratified RISC-V RVA23 application profile?", "Vector (V) and Hypervisor (H)", ["Scalar Crypto and Decimal FP", "x86 Compatibility and AVX-512", "16-bit Thumb and NEON"]),
    ("Q2-004", "Paging", "What hardware structure caches recent virtual-to-physical page translations?", "TLB", ["BTB", "ROB", "GOT"]),
    ("Q2-005", "Page Replacement", "Which page-replacement policy evicts the page not used for the longest future time?", "Optimal (Belady's)", ["FIFO", "Clock", "Random"]),
    ("Q2-006", "Segmentation", "What memory waste problem commonly occurs with variable-length segmentation?", "External fragmentation", ["Internal fragmentation", "False sharing", "Pipeline bubbles"]),
    ("Q2-007", "Virtualization", "What do Intel EPT and AMD NPT accelerate in hardware-assisted virtualization?", "Two-dimensional GVA-GPA-HPA translation", ["Branch prediction", "Floating-point division", "Instruction prefetch"]),
    ("Q2-008", "x86-64 Paging", "Which control register holds the physical base address of the active top-level page table on x86-64?", "CR3", ["CR0", "CR2", "RSP"]),
    ("Q2-009", "System Calls", "How do user-mode programs safely request privileged OS kernel services?", "System call trap (syscall/svc/ecall)", ["Direct MMIO write", "Disabling interrupts", "Jumping to ring 0"]),
    ("Q2-010", "Concurrency", "Which atomic primitive is used by ARM and RISC-V to construct lock-free updates?", "Load-Linked / Store-Conditional (LL/SC)", ["Branch-and-Link", "Compare-and-Flush", "Test-and-Yield"]),
]
write("instructor/exams/quiz-02.csv", "".join(mc_block(*q) for q in q2))

# Merge existing 50 midterm + 50 final CSV questions from materialized /ref files, adding 10 new modern questions each -> 60 MC each!
def expand_exam(src_path, dst_rel, extra_qs):
    base = ""
    if os.path.exists(src_path):
        with open(src_path, "r", encoding="utf-8", errors="replace") as f:
            base = f.read().strip() + "\n\n"
    extra = "".join(mc_block(*q) for q in extra_qs)
    write(dst_rel, base + extra)

extra_mid = [
    ("CA-MID-051", "RISC-V Standard", "What international standard number was assigned when RISC-V ISA manuals were ratified in December 2026?", "ISO/IEC 26791", ["IEEE 754-2026", "ISO 9001", "PCI-SIG 7.0"]),
    ("CA-MID-052", "PCIe 7.0", "What per-lane raw signaling rate does the finalized PCIe 7.0 specification deliver?", "128 GT/s", ["32 GT/s", "64 GT/s", "256 GT/s"]),
    ("CA-MID-053", "CXL 3.1", "Which capability does CXL 3.1 add atop PCIe 6.0 physical layers?", "Coherent memory pooling and sharing across hosts", ["Analog VGA output", "Legacy IDE disk control", "Wireless Wi-Fi framing"]),
    ("CA-MID-054", "BF16 Format", "Why does BF16 preserve FP32's 8-bit exponent?", "To maintain identical dynamic range for deep learning training", ["To double mantissa accuracy", "To eliminate rounding", "To store two signs"]),
    ("CA-MID-055", "FP4 Format", "Compared to FP8, how does FP4 affect model weight memory footprint?", "Cuts it in half", ["Doubles it", "No change", "Reduces it by 10%"]),
    ("CA-MID-056", "Digital Logic", "Which two logic gates are individually functionally complete?", "NAND and NOR", ["AND and OR", "XOR and AND", "NOT and OR"]),
    ("CA-MID-057", "SRAM vs DRAM", "Why does DRAM require periodic refresh cycles while SRAM does not?", "DRAM stores charge on decaying capacitors", ["SRAM uses magnetic cores", "DRAM has six transistors per cell", "SRAM is non-volatile"]),
    ("CA-MID-058", "Mic-1 Datapath", "Why does the Mic-1 shift MAR left by 2 bits when driving the external address bus?", "To convert 32-bit word addresses into byte addresses", ["To multiply operands by 4", "To clear parity bits", "To decode opcodes"]),
    ("CA-MID-059", "AMD Zen 5", "Why does AMD Zen 5 employ dual 4-wide decoder banks instead of one monolithic 8-wide decoder?", "Finding variable-length x86 instruction boundaries in parallel reduces critical path delay", ["To disable AVX-512", "To remove the L1 cache", "To run ARM binaries"]),
    ("CA-MID-060", "Branch Prediction", "How does a 2-bit saturating counter improve over a 1-bit branch predictor on loops?", "It avoids flipping prediction on a single anomalous loop exit", ["It eliminates all branch instructions", "It doubles clock speed", "It removes the BTB"]),
]

extra_fin = [
    ("ComArch-051", "MESI Protocol", "In MESI cache coherence, which state allows a core to write locally without broadcasting a bus invalidation?", "Exclusive (E)", ["Shared (S)", "Invalid (I)", "Modified only after broadcast"]),
    ("ComArch-052", "False Sharing", "What causes false sharing performance degradation in multicore programs?", "Two cores writing unrelated variables on the same cache line", ["Using too many registers", "Misaligned stack pointers", "Overlapping virtual pages"]),
    ("ComArch-053", "Blackwell Chiplets", "Why does NVIDIA Blackwell combine two reticle-sized dies instead of fabricating one monolithic 208B-transistor die?", "Lithography reticle area limits and defect yield constraints", ["To disable HBM3E", "To remove NVLink", "To run strictly over PCIe 4.0"]),
    ("ComArch-054", "NV-HBI Bandwidth", "Why is Blackwell's 10 TB/s die-to-die link faster than its 8 TB/s HBM3E bandwidth?", "So dual dies operate transparently as one unified GPU", ["To throttle memory reads", "To emulate disk swap", "To reduce core count"]),
    ("ComArch-055", "UCIe 3.0", "What per-lane data rates were introduced by the UCIe 3.0 specification in August 2025?", "48 and 64 GT/s", ["4 and 8 GT/s", "16 and 24 GT/s", "128 and 256 GT/s"]),
    ("ComArch-056", "Roofline Model", "What defines the ridge point of a Roofline performance graph?", "Peak Compute divided by Peak Memory Bandwidth", ["Cache hit rate times clock speed", "Instruction count times CPI", "Branch mispredict penalty"]),
    ("ComArch-057", "Amdahl's Law", "If 20% of a program is strictly sequential, what is the maximum theoretical speedup even with infinite cores?", "5x", ["10x", "20x", "Infinite"]),
    ("ComArch-058", "Transient Execution", "How do Spectre attacks extract secret data even though mispredicted instructions are squashed?", "By timing residual side effects left in shared microarchitectural state such as L1 cache", ["By modifying the BIOS ROM", "By unplugging DRAM", "By bypassing the assembler"]),
    ("ComArch-059", "Dynamic Linking", "What combination keeps shared library code pages read-only while supporting per-process relocation and ASLR?", "PIC with GOT/PLT indirection", ["Static linking only", "Absolute hard-coded jumps", "Self-modifying .text pages"]),
    ("ComArch-060", "Two-Pass Assembler", "Why does a basic assembler perform Pass 1 before emitting binary instructions in Pass 2?", "To populate the Symbol Table and resolve forward label references", ["To execute the program", "To allocate physical DRAM", "To compress ELF headers"]),
]

vm_root = os.path.dirname(ROOT)
expand_exam(os.path.join(vm_root, "ref_midterm.csv"), "instructor/exams/midterm-exam.csv", extra_mid)
expand_exam(os.path.join(vm_root, "ref_final.csv"), "instructor/exams/final-exam.csv", extra_fin)

print("All supporting content created cleanly!")
