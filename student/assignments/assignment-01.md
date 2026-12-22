# Assignment 1: Number Systems, Hamming Codes, and LC-3 Fetch-Decode-Execute

**Coverage:** Chapters 1–3  
**Starter Code:** [`a01_number_systems_hamming_lc3.py`](a01_number_systems_hamming_lc3.py) (complete every `# TODO:` block and uncomment the checks in `main()` to verify your work).

1. Convert `0000 1100`, `1000 0011`, `0101 1100`, `1111 1000`, and `1010 1010` from binary to hexadecimal and unsigned decimal.
2. Convert `34.75`, `25.25`, `27.1875`, and `152.575` (base 10) to binary. Identify which fractions repeat.
3. Express decimal `50` in all radices from base 2 to base 9.
4. Re-interpret the binary values in Problem 1 as 8-bit two's complement signed integers and identify which values change.
5. Encode `10110101` using even-parity Hamming (12,8), inject a single-bit flip at position 6, and demonstrate syndrome decoding.
6. Disassemble a 6-word LC-3 program loaded at `0x3000`–`0x3005` and trace `PC`, `IR`, `R0`–`R7`, and `N`/`Z`/`P` step by step.

## Starter Verification

```bash
python3 a01_number_systems_hamming_lc3.py
```
