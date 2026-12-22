# Chapter 2: Computer Systems Organization

## Learning Objectives

After completing this chapter, you will be able to:

- Describe the internal components of a von Neumann CPU and trace the fetch-decode-execute cycle step by step.
- Compare pipelining, superscalar issue, SIMD vector execution, and multicore/multicomputer organizations.
- Calculate word counts, address space limits, and big-endian versus little-endian byte layouts for multi-byte data structures.
- Construct and decode Hamming single-error-correcting (SEC) and SEC-DED codes to locate and repair flipped bits in memory.
- Evaluate modern storage, RAID, PCIe 6.0/7.0, and CXL 3.1 interconnect tradeoffs across throughput, latency, and reliability.

## 2.1 Processor Organization and Instruction Execution

### 2.1.1 The CPU Datapath and Fetch-Decode-Execute Cycle

Every stored-program processor executes instructions by coordinating three internal units: a **control unit** (housing the Program Counter `PC` and Instruction Register `IR`), a **register file** (fast on-chip temporary storage), and an **Arithmetic Logic Unit (ALU)** performing arithmetic and bitwise logic.

Each instruction passes through a deterministic loop:

1. **Fetch:** Read the instruction word located at memory address `PC` into `IR`.
2. **Increment PC:** Advance `PC` to point to the next sequential instruction (typically `PC + instruction_length`).
3. **Decode:** Identify the opcode, operand registers, and addressing mode.
4. **Fetch Operands:** Read source values from registers or memory.
5. **Execute:** Perform the ALU operation, branch target evaluation, or memory transfer.
6. **Write Back:** Commit the result to the destination register or memory location and update status flags.

![Figure 2.1: Computer System Organization](../diagrams/charts/fig-02-01-system-organization.svg)

*Figure 2.1:* Computer system organization showing CPU internals, ECC primary memory, I/O controllers, and interconnect buses.

### 2.1.2 Design Principles for Modern Processors

Early CISC designs leaned heavily on microcode interpreters to pack rich, multi-step instructions into compact memory footprints. As silicon density grew and compilers matured, architects converged on a set of enduring principles:

- **Execute common instructions directly in hardware** without multi-cycle interpretation overhead.
- **Maximize instruction issue rate** via pipelining and superscalar parallel execution units.
- **Simplify decoding** using regular instruction lengths and register-to-register ALU operations.
- **Expose abundant registers** so compilers minimize expensive main-memory traffic.
- **Balance pipelines** so every stage completes within the same clock period.

## 2.2 Parallel Execution Organizations

Modern systems exploit parallelism at four complementary scales:

- **Pipelining** overlaps the stages of consecutive instructions (fetch, decode, execute, memory, write-back), approaching one completed instruction per cycle (CPI $\approx 1$) after pipeline fill.
- **Superscalar architectures** replicate pipelines and functional units (multiple integer ALUs, load/store units, floating-point pipelines) so the core fetches, decodes, and executes multiple independent instructions in the same clock cycle.
- **Data-parallel SIMD and GPUs** apply a single instruction across wide vectors or hundreds of warp/wavefront threads simultaneously, dominating matrix multiplication, graphics rendering, and scientific simulation.
- **Multiprocessors and multicomputers** connect multiple CPU cores either over a **shared physical address space** (symmetric multiprocessors, NUMA nodes) or across **distributed private memories** communicating via explicit message passing (clusters and warehouse-scale datacenters).

## 2.3 Primary Memory, Byte Ordering, and Error-Correcting Codes

### 2.3.1 Memory Organization and Endianness

Primary memory is addressed as an array of fixed-size **bytes** (8 bits) grouped logically into 16-, 32-, or 64-bit **words**. An $n$-bit address bus accesses at most $2^n$ distinct bytes (for instance, 32 bits address 4 GiB, while 48-bit canonical virtual addresses span 256 TiB).

Multi-byte integers are stored in memory using one of two byte-ordering conventions:

- **Big-endian** places the most significant byte (MSB) at the lowest memory address (used in network byte order and classic SPARC/IBM mainframe systems).
- **Little-endian** places the least significant byte (LSB) at the lowest memory address (used natively by x86-64, RISC-V, and modern ARM Linux/Windows/macOS environments).

Consider the 32-bit hexadecimal value `0x12345678` stored starting at address `0x1000`:

| Address | Big-Endian Byte | Little-Endian Byte |
| :--- | :--- | :--- |
| `0x1000` | `0x12` (MSB) | `0x78` (LSB) |
| `0x1001` | `0x34` | `0x56` |
| `0x1002` | `0x56` | `0x34` |
| `0x1003` | `0x78` (LSB) | `0x12` (MSB) |

### 2.3.2 Hamming Error-Correcting Codes (ECC)

Alpha particles, cosmic rays, and electrical noise can flip individual bits in DRAM. To detect and correct single-bit errors automatically, server memory uses **Hamming codes**—specifically **SEC-DED** (Single-Error Correction, Double-Error Detection).

To protect $m$ data bits with $r$ check (parity) bits capable of correcting any 1-bit error across the total codeword of $n = m + r$ bits, the syndrome must uniquely encode all $n$ error positions plus the no-error state:

$$m + r + 1 \le 2^r$$

| Data Bits ($m$) | Check Bits ($r$) | Total Codeword ($m+r$) | Parity Overhead |
| :--- | :--- | :--- | :--- |
| 8 | 4 | 12 | 50.0% |
| 16 | 5 | 21 | 31.3% |
| 32 | 6 | 38 | 18.8% |
| 64 | 7 (+1 overall parity for DED) | 72 | 12.5% |

Check bits occupy power-of-two positions (`1, 2, 4, 8, ...`). Each check bit enforces even (or odd) parity over every codeword position whose binary index has that power-of-two bit set.

![Figure 2.2: Hamming (12,8) Error-Correcting Code Layout](../diagrams/charts/fig-02-02-hamming-ecc.svg)

*Figure 2.2:* Hamming (12,8) single-error-correcting layout showing parity bit placement and syndrome decoding.

**Worked Example (Even Parity, Hamming (12,8)):** Encode the 8-bit data byte `10110101` (`D1..D8`). Place data bits in non-power-of-two slots:

```text
Pos:   1   2   3   4   5   6   7   8   9  10  11  12
Label: P1  P2  D1  P4  D2  D3  D4  P8  D5  D6  D7  D8
Bits:  ?   ?   1   ?   0   1   1   ?   0   1   0   1
```

Compute even parity check bits:
- `P1` (1, 3, 5, 7, 9, 11): data bits `1, 0, 1, 0, 0` → sum is 2 (even) → `P1 = 0`.
- `P2` (2, 3, 6, 7, 10, 11): data bits `1, 1, 1, 1, 0` → sum is 4 (even) → `P2 = 0`.
- `P4` (4, 5, 6, 7, 12): data bits `0, 1, 1, 1` → sum is 3 (odd) → `P4 = 1`.
- `P8` (8, 9, 10, 11, 12): data bits `0, 1, 0, 1` → sum is 2 (even) → `P8 = 0`.

Resulting codeword: `001101100101`. If bit 6 flips in transit, recomputing parity flags `P2` and `P4` as invalid, giving syndrome `P8 P4 P2 P1 = 0110₂ = 6`, pinpointing and flipping bit 6 back cleanly.

## 2.4 Secondary Storage, RAID, and High-Speed I/O Interconnects

### 2.4.1 Storage Hierarchy and RAID

Secondary storage bridges the capacity gap below DRAM. **NVMe SSDs** eliminate legacy rotational seek latency by speaking directly over PCIe lanes to parallel NAND flash channels. To tolerate drive failures and scale throughput, storage arrays deploy **RAID** levels:

- **RAID 0 (Striping):** Splits blocks across disks for maximum bandwidth; zero fault tolerance.
- **RAID 1 (Mirroring):** Duplicates data identically; survives 1 failure per mirror pair at 50% capacity efficiency.
- **RAID 5 (Distributed Parity):** Stripes data plus one parity block across $N$ disks; tolerates 1 disk failure with $(N-1)/N$ usable capacity.
- **RAID 6 (Dual Parity):** Adds a second independent parity stripe; tolerates any 2 simultaneous disk failures.

### 2.4.2 PCIe 6.0/7.0 and Compute Express Link (CXL 3.1)

Modern server I/O has transitioned from narrow parallel buses to high-speed, point-to-point serial links running **PCIe**:

| Generation | Year | Lane Rate | x16 Unidirectional Bandwidth (approx.) | Key Physical/Link Innovation |
| :--- | :--- | :--- | :--- | :--- |
| PCIe 4.0 | 2017 | 16 GT/s | ~31.5 GB/s | Tighter channel loss budget, 128b/130b |
| PCIe 5.0 | 2019 | 32 GT/s | ~63 GB/s | Foundation for CXL 1.0/2.0 |
| PCIe 6.0 | 2022 | 64 GT/s | ~121 GB/s | PAM4 signaling, 256-byte FLIT mode, FEC, L0p |
| PCIe 7.0 | 2025 | 128 GT/s | ~242 GB/s | Doubled PAM4 frequency for AI/800G fabrics |

Built directly atop the PCIe physical layer, **Compute Express Link (CXL)** provides cache-coherent load/store communication between CPUs, memory expanders, and accelerators. CXL 3.0–3.2 (over PCIe 6.0 at 64 GT/s) introduces multi-tier switching, **memory pooling**, and coherent host-to-host memory sharing across racks.

## 2.5 Character Encodings: ASCII and UTF-8

Text is represented numerically via standardized character tables. **7-bit ASCII** encodes 128 basic Latin characters, digits, and control codes (`'A' = 0x41`, `'0' = 0x30`). To support global scripts while keeping ASCII backward compatibility, **UTF-8** encodes Unicode code points in 1 to 4 bytes: single-byte `0xxxxxxx` values map directly to ASCII, while multi-byte sequences prefix leading bytes with the byte count (`110xxxxx`, `1110xxxx`, `11110xxx`) and continuation bytes with `10xxxxxx`.

## Review Questions

1. Trace the six steps of the fetch-decode-execute cycle and identify which registers change during a branch instruction.
2. Store the 32-bit word `0xCAFEBABE` starting at address `0x2000` in both big-endian and little-endian byte orders.
3. Determine the minimum number of check bits required for a Hamming SEC code protecting a 12-bit data word. Encode `10011010` using even parity Hamming (12,8).
4. Explain why PCIe 6.0 adopted PAM4 signaling and fixed 256-byte FLITs with forward error correction instead of retaining NRZ encoding.
5. What problem does CXL memory pooling solve in modern cloud servers compared with traditional DDR5-only NUMA nodes?
