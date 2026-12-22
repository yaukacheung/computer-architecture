# Lab 1: Number Systems, Endianness, and Hamming ECC

## Objective

Verify positional radix conversion, inspect host byte ordering in C/Python, and implement a Hamming (12,8) encoder and single-bit error corrector.

## Guided Exercise

```python
def hamming12_encode(data_bits):
    # data_bits: list of 8 ints (0/1) for D1..D8
    code = [0] * 13  # 1-indexed
    data_pos = [3, 5, 6, 7, 9, 10, 11, 12]
    for pos, bit in zip(data_pos, data_bits):
        code[pos] = bit
    for p in (1, 2, 4, 8):
        code[p] = sum(code[i] for i in range(1, 13) if i & p) % 2
    return code[1:]

encoded = hamming12_encode([1, 0, 1, 1, 0, 1, 0, 1])
print('Encoded:', ''.join(map(str, encoded)))
```

## Verification & Analysis Questions

1. Record your observed outputs and compare against theoretical expectations.
2. Identify the primary hardware bottleneck or edge case encountered during execution.
3. Propose one optimization and quantify its expected improvement.
