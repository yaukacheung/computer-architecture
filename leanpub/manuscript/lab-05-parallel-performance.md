# Lab 5: Cache Locality, False Sharing, and Roofline Analysis

## Objective

Benchmark row-major versus column-major matrix traversal, observe false sharing across threads sharing one 64-byte cache line, and plot measured GFLOP/s against a theoretical Roofline.

## Guided Exercise

```python
def amat(l1_hit, l1_miss_rate, l2_hit, l2_miss_rate, dram):
    return l1_hit + l1_miss_rate * (l2_hit + l2_miss_rate * dram)

print('AMAT (ns):', amat(1.0, 0.04, 5.0, 0.25, 80.0))
```

## Verification & Analysis Questions

1. Record your observed outputs and compare against theoretical expectations.
2. Identify the primary hardware bottleneck or edge case encountered during execution.
3. Propose one optimization and quantify its expected improvement.
