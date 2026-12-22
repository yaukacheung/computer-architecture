# Chapter 4: The Digital Logic Level

## Learning Objectives

After completing this chapter, you will be able to:

- Apply Boolean algebra identities and De Morgan's laws to prove circuit equivalence and simplify logic expressions.
- Minimize combinational functions of 3 to 4 variables using Karnaugh maps (K-maps), including don't-care conditions.
- Design and analyze foundational combinational blocks: multiplexers, 3-to-8 decoders, comparators, shifters, ripple-carry/carry-lookahead adders, and BCD seven-segment display drivers.
- Distinguish between level-sensitive latches and edge-triggered flip-flops, and contrast 6T SRAM against 1T1C DRAM cells.
- Trace bus arbitration, synchronous/asynchronous timing, address decoding, and USB root-hub framing at the hardware interface level.

## 4.1 CMOS Gates and Boolean Algebra

Every digital chip is constructed from complementary metal-oxide-semiconductor (**CMOS**) transistors acting as voltage-controlled switches. **NAND** and **NOR** gates are **functionally complete**: any Boolean function can be implemented exclusively from NAND gates (or exclusively from NOR gates), matching physical CMOS where a NAND gate requires only four transistors while a non-inverting AND gate requires six (NAND followed by an inverter).

Core identities used routinely in logic optimization include:

- **Identity & Null:** $A + 0 = A$, $A \cdot 1 = A$, $A + 1 = 1$, $A \cdot 0 = 0$.
- **Distributive:** $A(B + C) = AB + AC$ and $(A + B)(A + C) = A + BC$.
- **Absorption:** $A + AB = A$ and $A + \bar{A}B = A + B$.
- **De Morgan's Laws:** $\overline{A \cdot B} = \bar{A} + \bar{B}$ and $\overline{A + B} = \bar{A} \cdot \bar{B}$.

## 4.2 Boolean Simplification and Karnaugh Maps

A **Karnaugh map (K-map)** arranges truth-table minterms in **Gray-code order** (`00, 01, 11, 10`) so physically adjacent cells—including wrap-around edges—differ in exactly one variable. Grouping adjacent `1`s into rectangular powers of two ($2, 4, 8, 16$) eliminates the changing variables and yields minimal Sum-of-Products (SOP) expressions.

**Don't-care (`X`) conditions** arise when specific input combinations can never occur in a valid system—such as binary values `1010`–`1111` in a 4-bit **BCD seven-segment LED display decoder** (digits 0–9). Treating `X` cells as `1` only when they enlarge an existing prime-implicant group removes unnecessary gates and reduces propagation delay.

## 4.3 Combinational Logic Circuits

![Figure 4.1: Combinational Logic Building Blocks](../diagrams/charts/fig-04-01-combinational-blocks.svg)

*Figure 4.1:* Core combinational building blocks: full adder, 3-to-8 decoder, 8-to-1 multiplexer, and BCD 7-segment decoder.

### 4.3.1 Multiplexers, Decoders, Comparators, and Shifters

- **Multiplexer (Mux):** An $N$-to-1 mux selects one of $N$ data inputs using $\log_2 N$ control bits. Because any $k$-variable truth table can be wired directly into a $2^k$-to-1 mux's data inputs, multiplexers serve as universal programmable logic elements (the conceptual ancestor of FPGA LUTs).
- **Decoder:** A 3-to-8 decoder asserts exactly one of eight outputs corresponding to the 3-bit binary input, making decoders indispensable for **memory address decoding** and chip-select (`CS`) generation.
- **Comparator:** XOR/XNOR trees detect equality ($A = B$), while cascaded magnitude cells propagate $A > B$ or $A < B$ from MSB to LSB.
- **Barrel Shifter / Rotator:** Layers of multiplexers shift or rotate multi-bit words by an arbitrary distance in constant logarithmic depth instead of one bit per clock cycle.

### 4.3.2 Arithmetic Circuits: Adders and ALUs

A **half adder** sums two bits ($S = A \oplus B$, $C = AB$). A **full adder** adds two operand bits plus carry-in ($S = A \oplus B \oplus C_{\text{in}}$, $C_{\text{out}} = AB + C_{\text{in}}(A \oplus B)$). Chaining $n$ full adders builds a **ripple-carry adder**, whose worst-case latency grows linearly as $O(n)$. High-speed processors eliminate this bottleneck using **carry-lookahead adders (CLA)** that compute generate ($G_i = A_i B_i$) and propagate ($P_i = A_i \oplus B_i$) terms in parallel, shrinking delay to $O(\log n)$.

Combining adders, XOR-based conditional negation (for two's complement subtraction), bitwise logic gates, and a multiplexer forms an **Arithmetic Logic Unit (ALU)** controllable by a handful of function-select bits.

## 4.4 Sequential Logic, Latches, Flip-Flops, and Memory

Combinational circuits have no state: outputs depend strictly on present inputs. **Sequential circuits** introduce feedback so devices remember past events.

![Figure 4.2: Sequential Elements and Memory Cells](../diagrams/charts/fig-04-02-sequential-memory.svg)

*Figure 4.2:* Progression from SR latch to edge-triggered D flip-flop alongside 6T SRAM and 1T1C DRAM cell tradeoffs.

- **SR Latch:** Cross-coupled NOR (or NAND) gates store 1 bit, though asserting both Set and Reset simultaneously produces a forbidden/indeterminate state.
- **Clocked D Latch:** Adds a clock enable and guarantees $S$ and $R$ are never simultaneously active, remaining **transparent** while `CLK = 1`.
- **Edge-Triggered D Flip-Flop:** Chains two latches (master-slave) so the output updates solely on a sharp rising (or falling) clock edge, preventing race conditions across pipelined registers.

| Memory Technology | Cell Structure | Refresh Required | Typical Latency | Primary Role |
| :--- | :--- | :--- | :--- | :--- |
| **SRAM** | 6 transistors (cross-coupled inverters) | No | ~0.5–5 ns | CPU registers, L1/L2/L3 caches |
| **DRAM** | 1 transistor + 1 capacitor (1T1C) | Yes (periodic ms refresh) | ~50–80 ns | Main system memory (DDR5, HBM3E) |
| **Flash / ROM** | Floating-gate / charge-trap | No (non-volatile) | ~20–100 µs (read) | Firmware (UEFI), NVMe SSDs |

## 4.5 Buses, Address Decoding, and I/O Interfaces

Multiple hardware components share buses using **tri-state buffers** so only one driver actively places voltages on the wire at a time while others float in high-impedance (`Hi-Z`) state. **Synchronous buses** tie all transfers to a global clock signal; **asynchronous buses** replace the global clock with handshake lines (`REQ`/`ACK`) so fast CPUs interoperate cleanly with slower peripherals.

When a CPU issues a memory address, upper address bits feed a **chip-select decoder** partitioning the physical address space cleanly across boot ROM, main RAM, and memory-mapped I/O (such as a 24-bit Programmable I/O interface). External serial buses like **USB** replace bulky parallel ribbons with differential twisted pairs, hot-plug enumeration, and scheduled 1.00 ms root-hub frames carrying control, bulk, interrupt, and isochronous packets.

## Review Questions

1. Prove De Morgan's theorem $\overline{A + B} = \bar{A} \cdot \bar{B}$ using a truth table, and show how to construct a 2-input OR gate using only NAND gates.
2. Why are Gray-code indices mandatory along the axes of a Karnaugh map?
3. Explain the difference in timing behavior between a level-sensitive D latch and a positive-edge-triggered D flip-flop.
4. Why does a 64-bit ripple-carry adder limit maximum CPU clock frequency compared with a carry-lookahead adder?
5. Design the chip-select address range partitioning for a 16-bit (64 KiB) address space containing an 8 KiB boot ROM at `0x0000`, a 32 KiB RAM block, and memory-mapped I/O at the top 4 KiB.
