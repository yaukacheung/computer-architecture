"""CSCI 450 Final Project Starter: Trace-Driven Cache & Branch Simulator.

Standard-library Python 3 CLI simulator supporting:
- Configurable L1D and optional L2 set-associative caches with LRU replacement
- Write-back (write-allocate) vs. write-through (no-write-allocate) policies
- 1-bit vs. 2-bit saturating counter branch predictors
- Quantitative report: hit/miss rates, memory traffic, AMAT, Roofline model
"""

from __future__ import annotations

import argparse
from collections import OrderedDict
from dataclasses import dataclass
import json
from pathlib import Path


@dataclass
class CacheConfig:
    name: str
    size_bytes: int
    block_size: int
    associativity: int
    policy: str  # "write-back" or "write-through"
    hit_latency: float


@dataclass
class CacheLine:
    tag: int
    dirty: bool = False


class Cache:
    def __init__(self, cfg: CacheConfig, lower: Cache | None = None) -> None:
        if cfg.size_bytes <= 0 or cfg.block_size <= 0 or cfg.associativity <= 0:
            raise ValueError("Cache dimensions must be positive integers.")
        total_lines = cfg.size_bytes // cfg.block_size
        if total_lines % cfg.associativity != 0:
            raise ValueError("Cache lines must be divisible by associativity.")

        self.cfg = cfg
        self.lower = lower
        self.num_sets = total_lines // cfg.associativity
        self.sets: list[OrderedDict[int, CacheLine]] = [
            OrderedDict() for _ in range(self.num_sets)
        ]

        self.reads = 0
        self.writes = 0
        self.hits = 0
        self.misses = 0
        self.evictions = 0
        self.writebacks = 0
        self.mem_writes = 0

    def _split_addr(self, addr: int) -> tuple[int, int]:
        block_addr = addr // self.cfg.block_size
        set_idx = block_addr % self.num_sets
        tag = block_addr // self.num_sets
        return set_idx, tag

    def _reconstruct_addr(self, set_idx: int, tag: int) -> int:
        return (tag * self.num_sets + set_idx) * self.cfg.block_size

    def access(self, op: str, addr: int) -> bool:
        """Process a 'R' or 'W' access. Returns True on hit, False on miss."""
        op = op.upper()
        if op not in ("R", "W"):
            raise ValueError(f"Unsupported memory operation: {op}")

        if op == "R":
            self.reads += 1
        else:
            self.writes += 1

        set_idx, tag = self._split_addr(addr)
        cache_set = self.sets[set_idx]

        if tag in cache_set:
            self.hits += 1
            cache_set.move_to_end(tag)
            if op == "W":
                if self.cfg.policy == "write-back":
                    cache_set[tag].dirty = True
                else:
                    self.mem_writes += 1
                    if self.lower is not None:
                        self.lower.access("W", addr)
            return True

        self.misses += 1

        # Write-through uses no-write-allocate to avoid unnecessary line fills
        if op == "W" and self.cfg.policy == "write-through":
            self.mem_writes += 1
            if self.lower is not None:
                self.lower.access("W", addr)
            return False

        # Fetch missing block from lower level
        if self.lower is not None:
            self.lower.access("R", addr)

        if len(cache_set) >= self.cfg.associativity:
            victim_tag, victim_line = cache_set.popitem(last=False)
            self.evictions += 1
            if self.cfg.policy == "write-back" and victim_line.dirty:
                self.writebacks += 1
                self.mem_writes += 1
                if self.lower is not None:
                    self.lower.access("W", self._reconstruct_addr(set_idx, victim_tag))

        cache_set[tag] = CacheLine(tag=tag, dirty=(op == "W" and self.cfg.policy == "write-back"))
        return False

    def summary(self) -> dict[str, float | int | str]:
        total = self.hits + self.misses
        hit_rate = self.hits / total if total else 0.0
        miss_rate = self.misses / total if total else 0.0
        return {
            "name": self.cfg.name,
            "size_bytes": self.cfg.size_bytes,
            "block_size": self.cfg.block_size,
            "associativity": self.cfg.associativity,
            "policy": self.cfg.policy,
            "accesses": total,
            "reads": self.reads,
            "writes": self.writes,
            "hits": self.hits,
            "misses": self.misses,
            "hit_rate": round(hit_rate, 4),
            "miss_rate": round(miss_rate, 4),
            "evictions": self.evictions,
            "writebacks": self.writebacks,
            "mem_writes": self.mem_writes,
        }


def simulate_branch_predictors(
    branch_trace: list[tuple[int, bool]], table_entries: int = 64
) -> dict[str, dict[str, float | int]]:
    """Compare 1-bit vs. 2-bit saturating counter predictors indexed by PC."""
    one_bit = [False] * table_entries
    two_bit = [1] * table_entries  # Weakly Not Taken (0..3)
    hits_1 = 0
    hits_2 = 0

    for pc, taken in branch_trace:
        idx = (pc >> 2) % table_entries
        if one_bit[idx] == taken:
            hits_1 += 1
        one_bit[idx] = taken

        pred_2 = two_bit[idx] >= 2
        if pred_2 == taken:
            hits_2 += 1
        two_bit[idx] = min(3, two_bit[idx] + 1) if taken else max(0, two_bit[idx] - 1)

    total = len(branch_trace)
    return {
        "one_bit": {
            "hits": hits_1,
            "total": total,
            "accuracy": round(hits_1 / total, 4) if total else 0.0,
        },
        "two_bit": {
            "hits": hits_2,
            "total": total,
            "accuracy": round(hits_2 / total, 4) if total else 0.0,
        },
    }


def compute_amat(
    l1_hit_time: float,
    l1_miss_rate: float,
    l2_hit_time: float,
    l2_miss_rate: float,
    mem_penalty: float,
) -> float:
    return l1_hit_time + l1_miss_rate * (l2_hit_time + l2_miss_rate * mem_penalty)


def roofline_report(
    peak_gflops: float, mem_bw_gbs: float, arithmetic_intensity: float
) -> dict[str, float | str]:
    ridge = peak_gflops / mem_bw_gbs
    attainable = min(peak_gflops, arithmetic_intensity * mem_bw_gbs)
    bound = "compute-bound" if arithmetic_intensity >= ridge else "memory-bound"
    return {
        "peak_gflops": peak_gflops,
        "mem_bw_gbs": mem_bw_gbs,
        "ridge_point_flop_per_byte": round(ridge, 3),
        "arithmetic_intensity": arithmetic_intensity,
        "attainable_gflops": round(attainable, 3),
        "classification": bound,
    }


def load_memory_trace(path: Path) -> list[tuple[str, int]]:
    entries: list[tuple[str, int]] = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        op, addr_str = line.split()
        entries.append((op.upper(), int(addr_str, 16)))
    return entries


def load_branch_trace(path: Path) -> list[tuple[int, bool]]:
    entries: list[tuple[int, bool]] = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        pc_str, outcome = line.split()
        entries.append((int(pc_str, 16), outcome.upper() == "T"))
    return entries


def build_report(args: argparse.Namespace) -> dict[str, object]:
    l2 = Cache(
        CacheConfig(
            name="L2",
            size_bytes=args.l2_size,
            block_size=args.block_size,
            associativity=args.l2_assoc,
            policy=args.policy,
            hit_latency=args.l2_latency,
        )
    )
    l1 = Cache(
        CacheConfig(
            name="L1D",
            size_bytes=args.l1_size,
            block_size=args.block_size,
            associativity=args.l1_assoc,
            policy=args.policy,
            hit_latency=args.l1_latency,
        ),
        lower=l2,
    )

    for op, addr in load_memory_trace(Path(args.mem_trace)):
        l1.access(op, addr)

    l1_sum = l1.summary()
    l2_sum = l2.summary()
    amat = compute_amat(
        args.l1_latency,
        float(l1_sum["miss_rate"]),
        args.l2_latency,
        float(l2_sum["miss_rate"]),
        args.mem_latency,
    )

    branches = load_branch_trace(Path(args.branch_trace))
    branch_sum = simulate_branch_predictors(branches)
    roof = roofline_report(args.peak_gflops, args.mem_bw_gbs, args.arithmetic_intensity)

    return {
        "cache": {"L1D": l1_sum, "L2": l2_sum, "amat_cycles": round(amat, 3)},
        "branch_prediction": branch_sum,
        "roofline": roof,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="CSCI 450 Cache & Branch Simulator")
    parser.add_argument("--mem-trace", required=True, help="Path to memory trace file")
    parser.add_argument("--branch-trace", required=True, help="Path to branch trace file")
    parser.add_argument("--l1-size", type=int, default=512, help="L1D size in bytes")
    parser.add_argument("--l1-assoc", type=int, default=2, help="L1D associativity")
    parser.add_argument("--l2-size", type=int, default=2048, help="L2 size in bytes")
    parser.add_argument("--l2-assoc", type=int, default=4, help="L2 associativity")
    parser.add_argument("--block-size", type=int, default=32, help="Cache line size in bytes")
    parser.add_argument(
        "--policy",
        choices=("write-back", "write-through"),
        default="write-back",
        help="Write policy",
    )
    parser.add_argument("--l1-latency", type=float, default=1.0)
    parser.add_argument("--l2-latency", type=float, default=10.0)
    parser.add_argument("--mem-latency", type=float, default=180.0)
    parser.add_argument("--peak-gflops", type=float, default=40000.0)
    parser.add_argument("--mem-bw-gbs", type=float, default=8000.0)
    parser.add_argument("--arithmetic-intensity", type=float, default=3.2)
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args()

    report = build_report(args)
    if args.json:
        print(json.dumps(report, indent=2))
        return

    l1 = report["cache"]["L1D"]
    l2 = report["cache"]["L2"]
    bp = report["branch_prediction"]
    rf = report["roofline"]

    print("=== Cache Hierarchy Report ===")
    for lvl in (l1, l2):
        print(
            f"  {lvl['name']}: {lvl['size_bytes']}B, {lvl['associativity']}-way, "
            f"{lvl['block_size']}B lines, {lvl['policy']} | "
            f"hit={lvl['hit_rate']*100:.2f}% miss={lvl['miss_rate']*100:.2f}% "
            f"(H={lvl['hits']}, M={lvl['misses']}, evict={lvl['evictions']}, "
            f"wb={lvl['writebacks']})"
        )
    print(f"  2-level AMAT: {report['cache']['amat_cycles']} cycles")

    print("\n=== Branch Prediction Comparison ===")
    print(
        f"  1-bit: {bp['one_bit']['hits']}/{bp['one_bit']['total']} "
        f"({bp['one_bit']['accuracy']*100:.2f}%)"
    )
    print(
        f"  2-bit: {bp['two_bit']['hits']}/{bp['two_bit']['total']} "
        f"({bp['two_bit']['accuracy']*100:.2f}%)"
    )

    print("\n=== Roofline Classification ===")
    print(
        f"  Ridge={rf['ridge_point_flop_per_byte']} FLOP/B | "
        f"AI={rf['arithmetic_intensity']} FLOP/B -> {rf['classification']} "
        f"(attainable={rf['attainable_gflops']} GFLOP/s)"
    )


if __name__ == "__main__":
    main()
