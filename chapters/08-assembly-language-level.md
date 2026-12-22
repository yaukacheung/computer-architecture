# Chapter 8: The Assembly Language Level

## Learning Objectives

After completing this chapter, you will be able to:

- Explain the relationship between assembly language statements, pseudoinstructions, assembler directives, and binary machine opcodes.
- Contrast macros (compile-time inline text expansion) with procedures (runtime call/return stack execution).
- Trace Pass 1 and Pass 2 of a two-pass assembler, constructing the Instruction Location Counter (ILC), symbol table, opcode table, and literal pool.
- Analyze the sections and relocation entries inside modern object files (`ELF`, `PE`, `Mach-O`).
- Explain static linking, dynamic linking (`DLL`/`.so`), Position-Independent Code (`PIC`), `GOT`/`PLT` indirection, and `ASLR`.

## 8.1 Assembly Statements, Pseudoinstructions, and Directives

Assembly language (Level 4) replaces raw binary bit patterns with symbolic mnemonics (`MOV`, `ADD`, `LDR`, `BRzp`) and human-readable labels. A typical statement contains up to four fields:

```asm
label:  opcode  operand1, operand2   ; optional comment
```

Unlike Level 5 high-level languages where one statement often expands into dozens of machine instructions, assembly maintains a near one-to-one mapping with Level 2 opcodes. Assemblers extend convenience through **pseudoinstructions** (directives targeting the assembler rather than the CPU):

- **Segment controls:** `.text` (executable code), `.data` (initialized globals), `.bss` (zero-initialized globals).
- **Data allocation:** `.byte`, `.word`, `.quad`, `.asciz` / `DB`, `DW`, `DD`.
- **Symbol binding:** `.equ` / `EQU` constants, `.global` exports, `.extern` imports.
- **Pseudo-ops:** RISC-V `li rd, imm` or `mv rd, rs` lower transparently into real hardware instructions (`addi`).

## 8.2 Macros vs. Procedures

A **macro** defines a named template of assembly text expanded verbatim at every call site during assembly. Macros eliminate runtime call/return overhead and save stack operations, making them ideal for short, hot sequences.

| Attribute | Macro | Procedure (Subroutine) |
| :--- | :--- | :--- |
| Expansion Time | Assembly time (text substitution) | Runtime (jump &amp; return) |
| Code Size | Grows with every invocation | Stored once in memory |
| Runtime Overhead | Zero call/return penalty | Branch + stack frame setup/teardown |
| Parameter Passing | Textual token substitution | Registers or stack frame |

Parameterized macros allow reusable patterns (such as swapping two values or emitting aligned syscall wrappers) without duplicating boilerplate.

## 8.3 The Two-Pass Assembler

Assemblers face a fundamental ordering constraint: a **forward reference** occurs when a branch or load references a label defined later in the source file. A single top-to-bottom pass cannot encode the target offset because the label's address is unknown yet.

![Figure 8.1: Two-Pass Assembler and Linking Pipeline](../diagrams/charts/fig-08-01-two-pass-assembler.svg)

*Figure 8.1:* Two-pass assembler pipeline from assembly source through symbol table construction, object emission, and linking.

### 8.3.1 Pass 1: Symbol Discovery and ILC

Pass 1 scans every line without generating machine bytes, maintaining the **Instruction Location Counter (ILC)** starting at 0 (or `.ORIG` base):

- When a label appears, insert `(label_name, current_ILC, section, length, relocation_info)` into the **Symbol Table**.
- Look up the mnemonic in the **Opcode Table** (or Directive Table) to determine how many bytes the instruction occupies, and advance `ILC += instruction_size`.
- Collect inline constants (`=5`, strings) into the **Literal Pool** placed at the end of a segment.

### 8.3.2 Pass 2: Encoding and Relocation Records

With every internal label address resolved in the Symbol Table, Pass 2 re-reads the intermediate representation, encodes binary opcodes and PC-relative displacements, and emits a relocatable **object file** containing:

- Section payloads (`.text`, `.data`, `.rodata`)
- Symbol table (`.symtab`: local, exported global, and unresolved external symbols)
- Relocation entries (`.rela.text`: exact byte offsets patched later by the linker)

## 8.4 Linking, Relocation, and Loading

Separate compilation splits large programs across dozens of `.o` object modules. The **linker** (`ld`, `lld`, `link.exe`) merges sections from multiple object files, assigns final virtual addresses, resolves external symbol references across modules, and patches every relocation entry.

The **loader** maps the finished executable (`ELF` on Linux, `PE` on Windows, `Mach-O` on macOS) into a fresh process virtual address space, sets up stack/heap mappings, passes `argc`/`argv`/`envp`, and jumps to the entry point (`_start`).

## 8.5 Dynamic Linking, PIC, and ASLR

Static linking embeds a private copy of every library function inside every binary, wasting disk and RAM—and forcing full recompilation when a security patch lands in `libc` or `OpenSSL`.

![Figure 8.2: Dynamic Linking and Position-Independent Code](../diagrams/charts/fig-08-02-dynamic-linking.svg)

*Figure 8.2:* Shared library dynamic linking with copy-on-write data pages, GOT/PLT indirection, and ASLR.

**Dynamic linking** defers resolution of shared libraries (`.so`, `.dll`, `.dylib`) until load time or first call (**lazy binding**):

- **Shared `.text` pages:** Read-only machine instructions are mapped once into physical RAM and shared cleanly across dozens of running processes.
- **Position-Independent Code (`PIC`):** Uses PC-relative addressing instead of hard-coded absolute addresses so the same library executes correctly at *any* virtual address.
- **Global Offset Table (`GOT`) & Procedure Linkage Table (`PLT`):** Isolate runtime-patched pointers inside writable private per-process data pages without modifying shared code pages.
- **Address Space Layout Randomization (`ASLR`):** Security hardening enabled by modern operating systems that randomizes stack, heap, executable (`PIE`), and shared-library base addresses on every launch to defeat fixed-address code-reuse attacks (ROP).

## Review Questions

1. Explain why forward references require either a two-pass assembler or backpatching during a single pass.
2. When should an assembly programmer prefer a procedure over a macro even though a macro avoids call/return overhead?
3. Trace Pass 1 for a 4-instruction LC-3 program starting at `.ORIG x3000` containing a `LOOP` label, a `.FILL #10` directive, and a forward branch to `DONE`.
4. Contrast static relocation performed at link time with dynamic relocation via `PIC`/`GOT` at load time.
5. Why does `ASLR` depend on Position-Independent Executables (`PIE`) and shared libraries rather than absolute-addressed binaries?
