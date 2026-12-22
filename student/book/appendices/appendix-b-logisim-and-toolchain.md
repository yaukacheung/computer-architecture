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
