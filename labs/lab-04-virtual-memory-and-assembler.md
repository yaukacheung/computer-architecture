# Lab 4: Virtual Memory Paging and Two-Pass Assembly

## Objective

Simulate a 4-level page table walk with a small associative TLB, compare LRU versus Clock page replacement, and build a minimal two-pass symbol-table generator in Python.

## Guided Exercise

```python
def split_va_48bit(va):
    offset = va & 0xFFF
    pt     = (va >> 12) & 0x1FF
    pd     = (va >> 21) & 0x1FF
    pdpt   = (va >> 30) & 0x1FF
    pml4   = (va >> 39) & 0x1FF
    return pml4, pdpt, pd, pt, offset

print(split_va_48bit(0x00007FFF12345678))
```

## Verification & Analysis Questions

1. Record your observed outputs and compare against theoretical expectations.
2. Identify the primary hardware bottleneck or edge case encountered during execution.
3. Propose one optimization and quantify its expected improvement.
