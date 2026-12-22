# Vector Diagram Index

All diagrams in `diagrams/charts/` are original vector SVGs validated with Python `xml.etree.ElementTree` and synchronized 1-to-1 with chapter figure captions.

| Figure | File | Caption |
| :--- | :--- | :--- |
| Figure 1.1 | `charts/fig-01-01-six-level-machine.svg` | Six-level computer organization hierarchy from problem-oriented languages down to digital logic gates. |
| Figure 1.2 | `charts/fig-01-02-evolution-moores-law.svg` | Generations of computer hardware and the divergence between transistor scaling and single-core clock frequency. |
| Figure 2.1 | `charts/fig-02-01-system-organization.svg` | Simplified computer system organization showing CPU internals, ECC primary memory, I/O controllers, and interconnect buses. |
| Figure 2.2 | `charts/fig-02-02-hamming-ecc.svg` | Hamming (12,8) single-error-correcting layout showing parity bit placement and syndrome decoding. |
| Figure 3.2 | `charts/fig-03-01-ieee754-formats.svg` | Bit-field layouts comparing IEEE 754 binary32/binary64 against modern AI reduced-precision floating-point formats. |
| Figure 3.1 | `charts/fig-03-02-twos-complement.svg` | 4-bit two's complement representation, unique zero, negation rule, and signed overflow detection. |
| Figure 4.1 | `charts/fig-04-01-combinational-blocks.svg` | Core combinational building blocks: full adder, 3-to-8 decoder, 8-to-1 multiplexer, and BCD 7-segment decoder. |
| Figure 4.2 | `charts/fig-04-02-sequential-memory.svg` | Progression from SR latch to edge-triggered D flip-flop alongside 6T SRAM and 1T1C DRAM cell tradeoffs. |
| Figure 5.1 | `charts/fig-05-01-mic1-datapath.svg` | Simplified Mic-1 microarchitecture datapath with B/C buses, ALU/shifter, and 36-bit control store. |
| Figure 5.2 | `charts/fig-05-02-pipeline-stages.svg` | Five-stage instruction pipeline overlap diagram contrasted with modern superscalar out-of-order front ends. |
| Figure 6.1 | `charts/fig-06-01-isa-formats.svg` | LC-3 16-bit instruction format alongside x86-64, ARMv9-A, and RISC-V RVA23 architecture profiles. |
| Figure 6.2 | `charts/fig-06-02-lc3-memory-modes.svg` | LC-3 16-bit memory map regions and core instruction addressing modes. |
| Figure 7.1 | `charts/fig-07-01-virtual-memory-tlb.svg` | Four-level virtual-to-physical address translation with TLB lookup, page table walk, and page fault path. |
| Figure 7.2 | `charts/fig-07-02-virtualization-layers.svg` | Hardware-assisted virtualization stack with nested page tables and IOMMU isolation. |
| Figure 8.1 | `charts/fig-08-01-two-pass-assembler.svg` | Two-pass assembler pipeline from assembly source through symbol table construction, object emission, and linking. |
| Figure 8.2 | `charts/fig-08-02-dynamic-linking.svg` | Shared library dynamic linking with copy-on-write data pages, GOT/PLT indirection, and ASLR. |
| Figure 9.1 | `charts/fig-09-01-mesi-coherence.svg` | MESI cache coherence four-state protocol regulating read/write transitions across multicore private caches. |
| Figure 9.2 | `charts/fig-09-02-chiplet-blackwell.svg` | Dual-die chiplet accelerator architecture modeled on Blackwell NV-HBI and UCIe 3.0 packaging principles. |
| Figure 10.1 | `charts/fig-10-01-roofline-model.svg` | The Roofline performance model separating memory-bandwidth-bound and compute-bound execution regimes. |
| Figure 10.2 | `charts/fig-10-02-security-and-iron-law.svg` | Transient-execution side-channel pipeline alongside the Iron Law of CPU performance and Amdahl's Law. |
