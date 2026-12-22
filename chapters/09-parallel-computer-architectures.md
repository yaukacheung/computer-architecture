# Chapter 9: Parallel Computer Architectures

## Learning Objectives

After completing this chapter, you will be able to:

- Classify parallel architectures across instruction-level (VLIW/superscalar), thread-level (SMT/multicore), data-level (SIMD/GPU), and distributed-memory message-passing systems.
- Contrast homogeneous chip multiprocessors (CMPs) with heterogeneous SoCs and hybrid performance/efficiency cores.
- Trace cache coherence state transitions using the MESI protocol and explain directory-based coherence and NUMA latency effects.
- Analyze modern chiplet-scale accelerators including NVIDIA Blackwell dual-die NV-HBI, HBM3E memory stacks, NVLink 5, and the open UCIe 3.0 die-to-die standard.

## 9.1 Taxonomy of On-Chip and System Parallelism

Modern throughput gains derive from overlapping work across multiple granularities simultaneously:

- **Instruction-Level Parallelism (ILP):** Pipelining, superscalar dynamic dispatch, and **VLIW** (Very Long Instruction Word) designs such as TriMedia TM3260, where compilers statically pack multiple independent operations into a single wide instruction bundle.
- **Simultaneous Multithreading (SMT / Hyper-Threading):** Replicates architectural register state (`PC`, GPRs, flags) while sharing execution units, L1/L2 caches, and issue slots across 2 hardware threads per core—converting memory-stall bubbles in one thread into useful progress for another.
- **Homogeneous Multicore (CMP):** Places identical general-purpose cores on one die (or across chiplets) connected via ring or mesh networks-on-chip.
- **Heterogeneous SoCs:** Integrates specialized accelerators—big/little efficiency cores, GPUs, neural processing units (NPUs), video codecs, and network processors—each tuned to distinct energy/throughput profiles.

## 9.2 Shared-Memory Multiprocessors and Cache Coherence

When multiple CPU cores share a single physical address space while keeping private L1/L2 caches, two cores can simultaneously cache the same memory line. If Core 0 modifies address `0x4000`, Core 1 must never read the stale old value.

![Figure 9.1: MESI Cache Coherence States](../diagrams/charts/fig-09-01-mesi-coherence.svg)

*Figure 9.1:* MESI cache coherence four-state protocol regulating read/write transitions across multicore private caches.

### 9.2.1 The MESI Protocol

The canonical **MESI** snooping protocol tags every cache line with one of four states:

- **Modified (`M`):** Line is exclusive to this cache and *dirty* (differs from main memory); must be written back before eviction or supplied to another requester.
- **Exclusive (`E`):** Line is exclusive to this cache and *clean* (matches memory); can silently transition to `M` on a local write without issuing a bus broadcast.
- **Shared (`S`):** Line is *clean* and may reside in multiple caches; writes require an invalidation/read-for-ownership broadcast (`BusRdX`).
- **Invalid (`I`):** Line contains stale/empty data and must be fetched on access.

**False sharing** occurs when two cores modify *unrelated* variables that happen to occupy the same 64-byte cache line—causing the line to ping-pong endlessly between `M` and `I` states and devastating multicore scaling. Padding hot per-thread counters to 64-byte boundaries eliminates false sharing completely.

### 9.2.2 NUMA and Directory Coherence

Bus-based snooping saturates beyond ~8–16 cores. Large servers split memory controllers across sockets or chiplets (**Non-Uniform Memory Access, NUMA**) and replace global snooping with **directory-based coherence** (recording which nodes cache each line) over coherent mesh/fabric protocols (AMD Infinity Fabric, Intel UPI, ARM AMBA CHI).

## 9.3 Message Passing, Clusters, and Grid/Warehouse-Scale Computing

At rack and datacenter scales, global cache coherence becomes prohibitively expensive. **Multicomputers** connect independent nodes—each with private DRAM—via high-bandwidth low-latency networks (InfiniBand, RoCEv2, Slingshot, NVLink fabrics). Software coordinates explicitly through **message passing** (such as `MPI`), trading transparent load/store sharing for near-linear scaling across thousands of nodes.

**Warehouse-scale computers (WSCs)** and scientific **grid infrastructures** add orchestration layers for scheduling, fault tolerance, resource telemetry, and power-capping across heterogeneous CPU/GPU fleets.

## 9.4 Chiplet Architectures, HBM3E, and UCIe 3.0

Leading-edge lithography scanners expose roughly **26 mm × 33 mm (~858 mm²)** in a single reticle field. Pushing transistor counts beyond ~100 billion on a single monolithic die crushes manufacturing yield because Poisson defect probability scales exponentially with area.

![Figure 9.2: Chiplet-Scale Accelerator Architecture](../diagrams/charts/fig-09-02-chiplet-blackwell.svg)

*Figure 9.2:* Dual-die chiplet accelerator architecture modeled on Blackwell NV-HBI and UCIe 3.0 packaging principles.

Modern flagship processors and AI accelerators therefore adopt **chiplets** joined by advanced 2.5D/3D packaging:

| Technology | Key Verified Specs | Architectural Purpose |
| :--- | :--- | :--- |
| **NVIDIA Blackwell (B200)** | 2 reticle dies, **208B transistors**, **10 TB/s** NV-HBI die-to-die, **192 GB HBM3E @ 8 TB/s** | Software sees one coherent GPU via unified shared L2 & memory space |
| **Grace-Blackwell / NVL72** | NVLink-C2C **900 GB/s** CPU-GPU; NVLink 5 **1.8 TB/s** per GPU (72-GPU rack domain) | Eliminates PCIe bottleneck for large-model tensor parallelism |
| **UCIe 3.0** (Aug 2025) | **48 & 64 GT/s** across `UCIe-S` (2D organic) & `UCIe-A` (2.5D silicon interposer) | Open industry standard for multi-vendor die-to-die interconnects |

Because the 10 TB/s die-to-die link on Blackwell *exceeds* its own 8 TB/s HBM3E memory bandwidth, dual dies behave seamlessly like a single giant GPU without forcing programmers to rewrite kernels.

## Review Questions

1. Contrast VLIW static instruction scheduling against superscalar dynamic scheduling. Why does VLIW struggle with unpredictable cache-miss latencies?
2. Trace what happens to cache line states across Core 0 and Core 1 in MESI when Core 0 reads `X`, Core 1 reads `X`, and then Core 0 writes `X`.
3. Explain **false sharing** and describe a concrete C/C++ struct alignment technique to eliminate it.
4. Why does a dual-die accelerator like NVIDIA Blackwell require die-to-die bandwidth faster than its aggregate HBM memory bandwidth?
5. Compare `UCIe-S` (standard 2D organic substrate) and `UCIe-A` (2.5D silicon interposer) in bump pitch, reach, and bandwidth density.
