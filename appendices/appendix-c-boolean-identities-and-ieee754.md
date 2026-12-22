# Appendix C: Boolean Identities and IEEE 754 Reference

## C.1 Essential Boolean Identities

| Law | Dual Form 1 | Dual Form 2 |
| :--- | :--- | :--- |
| Identity | $A + 0 = A$ | $A \cdot 1 = A$ |
| Null / Dominance | $A + 1 = 1$ | $A \cdot 0 = 0$ |
| Idempotent | $A + A = A$ | $A \cdot A = A$ |
| Complement | $A + \bar{A} = 1$ | $A \cdot \bar{A} = 0$ |
| Distributive | $A(B + C) = AB + AC$ | $A + BC = (A + B)(A + C)$ |
| Absorption | $A + AB = A$ | $A(A + B) = A$ |
| De Morgan | $\overline{A + B} = \bar{A} \cdot \bar{B}$ | $\overline{A \cdot B} = \bar{A} + \bar{B}$ |

## C.2 Floating-Point Format Summary

| Format | Total Bits | Sign | Exponent (Bias) | Significand Bits | Approximate Dynamic Range |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `FP4` (`E2M1`) | 4 | 1 | 2 (1) | 1 | Sub-unit to 6.0 |
| `FP8` (`E4M3`) | 8 | 1 | 4 (7) | 3 | $\approx 2^{-9}$ to 448 |
| `FP16` | 16 | 1 | 5 (15) | 10 | $\approx 6 \times 10^{-5}$ to $65{,}504$ |
| `BF16` | 16 | 1 | 8 (127) | 7 | $\approx 10^{-38}$ to $3.4 \times 10^{38}$ |
| `binary32` | 32 | 1 | 8 (127) | 23 | $\approx 1.2 \times 10^{-38}$ to $3.4 \times 10^{38}$ |
| `binary64` | 64 | 1 | 11 (1023) | 52 | $\approx 2.2 \times 10^{-308}$ to $1.8 \times 10^{308}$ |
