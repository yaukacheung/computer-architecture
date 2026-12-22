# Chapter 7: The Operating System Machine Level

## Learning Objectives

After completing this chapter, you will be able to:

- Trace virtual-to-physical address translation using single-level and multi-level page tables alongside a Translation Lookaside Buffer (TLB).
- Compare page replacement policies (OPT/Belady, LRU, Clock, Working-Set) and identify Belady's anomaly and thrashing conditions.
- Contrast paging (fixed frames, internal fragmentation) with segmentation (variable logical blocks, external fragmentation).
- Explain real-world address translation on x86-64 (Core i7 4-level/5-level paging) and ARM (OMAP4430/ARMv9), plus hardware-assisted virtualization (EPT/NPT).
- Describe OS-level I/O control, traps, process synchronization primitives, and hardware memory protection rings.

## 7.1 Virtual Memory and Paging

At the **Operating System Machine (OSM) level** (Level 3), programs execute inside isolated **virtual address spaces** decoupled from physical DRAM capacity.

**Paging** partitions virtual memory into fixed-size **pages** (commonly 4 KiB, with optional 2 MiB or 1 GiB huge pages) and physical RAM into identically sized **page frames**. Each virtual address splits into a **Virtual Page Number (VPN)** and a **Page Offset**. The Memory Management Unit (**MMU**) maps `VPN → PPN` (Physical Page Number) using per-process **page tables**, while the offset passes straight through unchanged.

![Figure 7.1: Virtual Memory Translation and TLB](../diagrams/charts/fig-07-01-virtual-memory-tlb.svg)

*Figure 7.1:* Four-level virtual-to-physical address translation with TLB lookup, page table walk, and page fault path.

### 7.1.1 Demand Paging, TLBs, and Page Faults

Loading an entire multi-gigabyte binary before starting execution wastes time and RAM. Under **demand paging**, pages enter physical frames only when first referenced. When a process touches an unmapped page (`Present = 0`), hardware raises a **page fault** trap:

1. Save faulting process registers and faulting virtual address (`CR2` on x86-64).
2. Kernel locates the page on disk/NVMe (or allocates a zeroed anonymous frame).
3. If RAM is full, select a victim frame using a replacement policy (writing it back if `Dirty = 1`).
4. Issue DMA read into the frame, update the Page Table Entry (`Present = 1`, `PPN`), flush stale TLB entry, and restart the faulting instruction.

Because walking a 4-level page table in DRAM would add 4 extra memory accesses per load/store, CPUs cache hot translations in the **Translation Lookaside Buffer (TLB)**—a small, fast, associative on-chip cache hitting >99% of the time for workloads with strong spatial and temporal locality.

### 7.1.2 Page Replacement Policies and Working Sets

- **Optimal (Belady's):** Evicts the page unused for the longest time in the future (unimplementable online; theoretical lower bound).
- **Least Recently Used (LRU):** Evicts the oldest referenced page; approximates Optimal well, though sequential scans larger than RAM cause complete cache thrashing.
- **Clock (Second-Chance):** Uses hardware `Referenced (R)` bits arranged in a circular ring—cheap and widely deployed in Linux/BSD kernels.
- **Working-Set Model:** Tracks the set of pages actively referenced inside a sliding window $\Delta$. If $\sum |WS_i| > \text{RAM}$, the system enters **thrashing**, spending nearly all time swapping rather than executing instructions.

## 7.2 Segmentation and Hybrid Protection

Whereas paging divides memory mechanically into fixed physical chunks, **segmentation** exposes multiple independent variable-length logical regions—code, data, stack, symbol table—each able to grow dynamically without colliding. However, variable-sized allocation causes **external fragmentation** (free holes scattered between allocated segments) requiring costly compaction.

Classic **MULTICS** and **x86** paired segmentation with paging. Modern 64-bit x86-64 (`Long Mode`) largely flattens segmentation (`base = 0` for code/data/stack) and enforces protection (`User/Supervisor`, `Read/Write`, `Execute-Disable NX/XD`) directly inside page table entries.

## 7.3 Real-World Translation: x86-64 vs. ARM

| Feature | Intel Core i7 (x86-64) | ARM (OMAP4430 / ARMv9) |
| :--- | :--- | :--- |
| Page Table Root Register | `CR3` | `TTBR0` / `TTBR1` (split user/kernel) |
| Standard Page Size | 4 KiB (2 MiB / 1 GiB huge) | 4 KiB (plus 16 KiB / 64 KiB granules) |
| Hierarchy Depth | 4-level (48-bit VA) / 5-level (57-bit VA) | 3- or 4-level translation tables |
| Key Protection Bits | `P`, `R/W`, `U/S`, `NX`, `D`, `A` | `AP` (access perm), `PXN`/`UXN`, `AF`, `ASID` |

Notice **ASIDs** (Address Space Identifiers on ARM) and **PCIDs** (Process-Context Identifiers on x86-64): tagging TLB entries with a process ID avoids flushing the entire TLB on every OS context switch.

## 7.4 Hardware Virtualization

Running multiple isolated guest operating systems concurrently on one physical server requires trapping privileged instructions safely. Early software binary translation gave way to hardware-assisted virtualization (**Intel VT-x**, **AMD-V**, **ARMv9 `EL2`**, and **RISC-V `H` extension**).

![Figure 7.2: Hardware Virtualization Architecture](../diagrams/charts/fig-07-02-virtualization-layers.svg)

*Figure 7.2:* Hardware-assisted virtualization stack with nested page tables and IOMMU isolation.

Under **two-dimensional (nested) paging** (`EPT` / `NPT`), the MMU translates Guest Virtual Addresses (`GVA`) to Guest Physical Addresses (`GPA`) via guest tables, and then `GPA` to Host Physical Addresses (`HPA`) via hypervisor tables—eliminating expensive hypervisor traps on guest page faults. An **IOMMU** extends equivalent translation and DMA isolation to PCIe devices passed directly to VMs.

## 7.5 I/O, Traps, and Concurrency Primitives

At the OSM level, user processes never manipulate raw disk or NIC registers directly; they issue **system calls** (`syscall`, `svc`, `ecall`) that transition from unprivileged mode into kernel mode. To coordinate concurrent threads safely across multicore CPUs without race conditions, ISAs expose atomic read-modify-write primitives:

- **Compare-and-Swap (`CAS` / `CMPXCHG`):** Atomically updates memory only if its current value equals an expected value.
- **Load-Linked / Store-Conditional (`LL/SC` / `LR/SC`):** Used in ARM and RISC-V to build lock-free counters, queues, and mutexes (`Ziccrse` in RVA23 guarantees forward progress).

## Review Questions

1. A 48-bit virtual address space uses 4-level paging with 4 KiB pages (9 bits per index level). Compute the maximum number of entries in a single page table page and the size of each entry (8 bytes).
2. Explain how a TLB miss differs from a page fault in terms of latency and whether the operating system kernel must intervene.
3. Why does a simple LRU page-replacement policy perform poorly during a sequential scan over a file larger than physical RAM?
4. Calculate Effective Access Time (EAT) if TLB lookup takes 1 ns, RAM access takes 80 ns, and the TLB hit rate is 98% (assuming a single-level page table).
5. How do nested page tables (`EPT`/`NPT`) reduce VM-exit overhead compared with shadow page tables?
