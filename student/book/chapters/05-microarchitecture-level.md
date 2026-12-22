# Chapter 5: The Microarchitecture Level

## Learning Objectives

After completing this chapter, you will be able to:

- Explain the structure and subcycle timing of the Mic-1 microarchitecture, including the B bus, C bus, ALU/shifter, MAR/MDR, and 36-bit control store.
- Trace how a stack-based ISA such as IJVM compiles Java expressions and executes them through microinstruction sequences.
- Compare microarchitectural speedup techniques across Mic-2 (prefetching/3-bus), Mic-3 (pipelining), and Mic-4 (deep seven-stage pipeline).
- Diagnose structural, data, and control hazards in pipelined CPUs and resolve them with forwarding, stalling, and dynamic branch prediction.
- Contrast classic academic pipelines with modern superscalar out-of-order cores (Intel Sandy Bridge, ARM Cortex-A9, and AMD Zen 5).

## 5.1 Datapath Architecture and Subcycle Timing

At the microarchitecture level (Level 1), the hardware implements the ISA either through a **microprogrammed control store** (executing low-level microinstructions) or via **hardwired finite-state control logic**.

The classic **Mic-1** reference design features a 32-bit datapath containing ten core registers (`MAR`, `MDR`, `PC`, `MBR`, `SP`, `LV`, `CPP`, `TOS`, `OPC`, and `H`), an ALU with 6 control bits (`F0`, `F1`, `ENA`, `ENB`, `INVA`, `INC`), and a 1-bit/8-bit shifter producing `N` (negative) and `Z` (zero) condition flags.

![Figure 5.1: The Mic-1 Microarchitecture Datapath](../diagrams/charts/fig-05-01-mic1-datapath.svg)

*Figure 5.1:* Simplified Mic-1 microarchitecture datapath with B/C buses, ALU/shifter, and 36-bit control store.

Each clock cycle splits into four sequential subcycles:

1. **Control Store Read:** `MPC` indexes a 512 × 36-bit microinstruction ROM into the Microinstruction Register (`MIR`).
2. **Bus Drive:** Selected source registers drive the `B` bus while `H` feeds the ALU's `A` input.
3. **ALU & Shifter Evaluation:** The ALU computes the result and the shifter optionally adjusts the output while updating `N` and `Z`.
4. **Register Write-Back:** The `C` bus broadcasts the result to one or more target registers on the falling/rising clock edge; concurrently, the sequencer computes the next `MPC`.

Because `MAR` addresses 32-bit aligned words while `PC` addresses individual bytes, the hardware shifts `MAR` left by 2 bits onto the external address bus during word reads/writes (`MAR = SP + 1; rd` reads a 4-byte stack word).

## 5.2 Stack Machines and IJVM Microprogramming

To demonstrate how a real ISA runs atop microcode, **IJVM** (Integer Java Virtual Machine) models a zero-address **operand stack machine**. Computing `(a + b) * (c - d)` compiles cleanly into postfix instructions:

```text
ILOAD a      ; push local variable a onto operand stack
ILOAD b      ; push local variable b
IADD         ; pop two operands, push sum
ILOAD c      ; push c
ILOAD d      ; push d
ISUB         ; pop d and c, push (c - d)
IMUL         ; pop two results, push product
```

In Mic-1 microcode, every IJVM instruction begins at `Main1`, which fetches the next opcode from `MBR` and dispatches via a `JMPC` multi-way branch directly into the corresponding microinstruction routine (for example, `ILOAD1` adds the byte offset to `LV`, reads memory into `MDR`, increments `SP`, and copies the value to `TOS`).

## 5.3 Microarchitectural Speedups: Mic-2 Through Mic-4

Performance engineers improve execution speed through three orthogonal levers: **reducing clock cycle time**, **reducing cycles per instruction (CPI)**, or **reducing dynamic instruction count**.

- **Three-Bus Architecture:** Adding a second read bus (`A` bus) allows reading two arbitrary registers simultaneously without wasting cycles copying operands into `H`.
- **Prefetching (`Mic-2`):** Adding an **Instruction Fetch Unit (IFU)** decouples opcode fetching from the main ALU, eliminating `PC + 1` bottlenecks and trimming `ILOAD` from 5 cycles to 3 cycles.
- **Pipelining (`Mic-3` & `Mic-4`):** Splitting execution into overlapping pipeline stages allows multiple instructions to occupy different hardware stages concurrently. `Mic-4` extends this to a **seven-stage pipeline**, decoding CISC-like bytecodes into uniform internal **micro-operations (µops)** buffered in a queue.

![Figure 5.2: Instruction Pipelining and Overlap](../diagrams/charts/fig-05-02-pipeline-stages.svg)

*Figure 5.2:* Five-stage instruction pipeline overlap diagram contrasted with modern superscalar out-of-order front ends.

## 5.4 Pipeline Hazards, Branch Prediction, and Out-of-Order Execution

### 5.4.1 Structural, Data, and Control Hazards

Pipelining achieves ideal 1 CPI only when stages flow continuously. Three hazard classes break overlap:

- **Structural Hazards:** Two instructions compete for the same hardware resource in one cycle (solved with split L1 instruction/data caches—Harvard L1—and duplicated ALUs).
- **Data Hazards (RAW, WAR, WAW):** An instruction requires a register value still being computed by an earlier stage. **Data forwarding (bypassing)** routes ALU results directly back to EX inputs, avoiding stalls except on classic **load-use hazards** (1 stall cycle unless scheduled by the compiler).
- **Control Hazards:** Conditional branches change `PC` only after decode or execute. Flushes waste cycles proportional to pipeline depth.

### 5.4.2 Dynamic Branch Prediction

Modern cores predict both **direction** (taken/not taken) and **target address** (via a Branch Target Buffer, BTB) during fetch:

- **1-bit predictor:** Remembers the last outcome; mispredicts twice on every loop exit/re-entry.
- **2-bit saturating counter:** Requires two consecutive disagreements before flipping prediction (`Strongly Taken` ↔ `Weakly Taken` ↔ `Weakly Not Taken` ↔ `Strongly Not Taken`), achieving high loop accuracy.
- **Correlating / TAGE predictors:** Track global and local branch history patterns across nested loops and indirect branches.

### 5.4.3 Superscalar Out-of-Order (OoO) Execution and Register Renaming

Deep superscalar processors (Intel Sandy Bridge, ARM Cortex-A9, AMD Zen 5) eliminate false data dependencies (`WAR` and `WAW`) using **register renaming**, mapping architectural registers (e.g., `rax`) to a much larger pool of **physical registers** (`P0..P200+`). Instructions wait in a **Reservation Station / Scheduler** until source operands are ready, execute **out of order** across parallel functional units, and commit results strictly **in order** through a **Reorder Buffer (ROB)** to preserve precise exceptions.

## 5.5 Real-World Pipeline Evolution: Sandy Bridge to AMD Zen 5

Classic mobile and desktop designs highlight contrasting width/power points:

| Microarchitecture | Decode Width | Execution Model | Defining Feature |
| :--- | :--- | :--- | :--- |
| ARM Cortex-A9 (OMAP4430) | 2-wide | Dual-issue OoO | Low-power mobile pipeline with NEON SIMD |
| Intel Sandy Bridge | 4-wide (+ µop cache) | Superscalar OoO | Decoded µop cache bypassing legacy x86 decode |
| **AMD Zen 5** | Dual 4-wide banks (8-wide peak) | Wide Superscalar OoO | Doubled AVX-512 SIMD throughput, 50% larger L1D cache, ~16% IPC uplift |

AMD Zen 5 splits its x86 variable-length decoder into two parallel 4-wide decoder banks—mitigating the critical path of finding variable instruction boundaries—and attributes its ~16% IPC gain over Zen 4 across execution resources (34%), data bandwidth (27%), wider front end (27%), and improved fetch/branch prediction (12%).

## Review Questions

1. Why does the Mic-1 shift `MAR` left by 2 bits when reading a 32-bit word from byte-addressed memory?
2. Trace the stack contents after each IJVM instruction when evaluating `(10 + 5) * (8 - 3)`.
3. Explain the difference between a true Read-After-Write (RAW) hazard and false Write-After-Read (WAR) or Write-After-Write (WAW) dependencies. How does register renaming solve the latter two?
4. Compare a 1-bit branch predictor against a 2-bit saturating counter on a loop executing 100 iterations repeatedly.
5. Why do modern x86-64 cores such as AMD Zen 5 use dual 4-wide decoder banks instead of a single monolithic 8-wide decoder?
