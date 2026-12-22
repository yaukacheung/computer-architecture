"""Automated unit tests for CSCI 450 Final Project reference simulator."""

from __future__ import annotations

import unittest

from simulator import (
    Cache,
    CacheConfig,
    compute_amat,
    roofline_report,
    simulate_branch_predictors,
)


class TestSimulator(unittest.TestCase):
    def test_write_back_eviction_triggers_writeback(self) -> None:
        l1 = Cache(
            CacheConfig(
                name="L1D",
                size_bytes=64,
                block_size=32,
                associativity=1,  # 2 sets
                policy="write-back",
                hit_latency=1.0,
            )
        )
        # Same set (addr 0x00 and 0x40 map to set 0 with 2 sets x 32B)
        self.assertFalse(l1.access("W", 0x0000))  # miss + allocate dirty
        self.assertTrue(l1.access("R", 0x0000))   # hit
        self.assertFalse(l1.access("R", 0x0040))  # conflict miss -> evict dirty
        s = l1.summary()
        self.assertEqual(s["evictions"], 1)
        self.assertEqual(s["writebacks"], 1)

    def test_write_through_no_write_allocate(self) -> None:
        l1 = Cache(
            CacheConfig(
                name="L1D",
                size_bytes=64,
                block_size=32,
                associativity=2,
                policy="write-through",
                hit_latency=1.0,
            )
        )
        self.assertFalse(l1.access("W", 0x0000))
        self.assertFalse(l1.access("R", 0x0000))  # still misses (no-write-allocate)
        self.assertEqual(l1.summary()["mem_writes"], 1)

    def test_two_bit_beats_one_bit_on_nested_loop(self) -> None:
        trace = [(0x400100, t) for t in ([True, True, True, False] * 5)]
        res = simulate_branch_predictors(trace)
        self.assertGreater(res["two_bit"]["accuracy"], res["one_bit"]["accuracy"])

    def test_amat_and_roofline(self) -> None:
        amat = compute_amat(1.0, 0.05, 10.0, 0.2, 180.0)
        self.assertAlmostEqual(amat, 3.3, places=3)
        mem_bound = roofline_report(40000.0, 8000.0, 2.0)
        comp_bound = roofline_report(40000.0, 8000.0, 8.0)
        self.assertEqual(mem_bound["classification"], "memory-bound")
        self.assertEqual(comp_bound["classification"], "compute-bound")


if __name__ == "__main__":
    unittest.main()
