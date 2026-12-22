# Chapter 3: Number Systems, Signed Arithmetic, and Floating-Point Representation

## Learning Objectives

After completing this chapter, you will be able to:

- Convert integers and fractional values accurately between binary, octal, decimal, hexadecimal, and arbitrary radices (2 through 16).
- Represent signed integers in sign-magnitude, one's complement, and two's complement, and detect signed versus unsigned overflow.
- Encode and decode IEEE 754 `binary32` (single-precision) and `binary64` (double-precision) numbers, including zero, subnormals, infinities, and NaN.
- Compare modern AI reduced-precision floating-point formats (`BF16`, `FP8 E4M3`, `FP4 E2M1`) against classical IEEE 754 tradeoffs in dynamic range and rounding error.

## 3.1 Positional Number Systems and Radix Conversion

In any positional base-$b$ system, a digit string $d_{n-1}\dots d_1 d_0 . d_{-1}\dots d_{-k}$ represents the value:

$$V = \sum_{i=-k}^{n-1} d_i \cdot b^i$$

Because $16 = 2^4$ and $8 = 2^3$, converting between binary and hexadecimal (or octal) requires only grouping bits into nibbles (4 bits) or triplets (3 bits) with no arithmetic division.

### 3.1.1 Converting Decimal Integers and Fractions

- **Integer part:** Repeatedly divide by target radix $b$ and record remainders from least significant digit to most significant digit.
- **Fractional part:** Repeatedly multiply by target radix $b$, recording integer carries from most significant fractional digit downward. Notice that many terminating decimal fractions (such as $0.1_{10}$ or $0.575_{10}$) become repeating binary fractions!

**Worked Example:** Convert $27.1875_{10}$ to binary:
- Integer $27$: $27 = 16 + 8 + 2 + 1 = 11011_2$.
- Fraction $0.1875$:
  - $0.1875 \times 2 = 0.375 \rightarrow 0$
  - $0.375 \times 2 = 0.75 \rightarrow 0$
  - $0.75 \times 2 = 1.50 \rightarrow 1$
  - $0.50 \times 2 = 1.00 \rightarrow 1$
- Result: $27.1875_{10} = 11011.0011_2$ (exact in binary because $0.1875 = 3/16$).

By contrast, $152.575_{10}$ produces a repeating binary fraction because $575/1000 = 23/40$ contains a prime factor of 5 in its denominator.

## 3.2 Signed Integer Representations and Overflow

To encode negative integers inside fixed $n$-bit registers, engineers historically evaluated three schemes:

| Scheme | Range ($n$-bit) | Zero Representations | Addition Hardware |
| :--- | :--- | :--- | :--- |
| Sign-Magnitude | $[-(2^{n-1}-1), +(2^{n-1}-1)]$ | Two (`+0`, `-0`) | Complex (compare signs &amp; magnitudes) |
| One's Complement | $[-(2^{n-1}-1), +(2^{n-1}-1)]$ | Two (`00..0`, `11..1`) | Requires end-around carry |
| **Two's Complement** | $[-2^{n-1}, +(2^{n-1}-1)]$ | **One** (`00..0`) | **Unified binary adder** |

In **two's complement**, the MSB carries weight $-2^{n-1}$ while remaining bits carry positive powers of two. Negating any integer $x$ takes simply inverting all bits and adding 1: $-x \equiv \bar{x} + 1 \pmod{2^n}$.

![Figure 3.1: Two's Complement Arithmetic Properties](../diagrams/charts/fig-03-02-twos-complement.svg)

*Figure 3.1:* 4-bit two's complement representation, unique zero, negation rule, and signed overflow detection.

### 3.2.1 Detecting Carry vs. Overflow

Hardware distinguishes two independent error conditions after $n$-bit addition:

- **Unsigned Carry (`CF`):** Set when carry-out from the MSB equals 1, indicating the sum exceeded $2^n - 1$.
- **Signed Overflow (`OF`):** Set when two same-sign operands yield an opposite-sign result—equivalently, when the carry-in to the MSB differs from the carry-out from the MSB ($OF = C_{n-1} \oplus C_n$).

For example, in 8-bit arithmetic, `0111 1111` (+127) + `0000 0001` (+1) = `1000 0000`. As an unsigned byte this equals 128 (`CF = 0`, valid); as a signed two's complement byte it equals -128 (`OF = 1`, overflow).

## 3.3 IEEE 754 Floating-Point Standard

Fixed-point integers cannot simultaneously represent subatomic distances ($10^{-15}$ m) and astronomical scales ($10^{26}$ m). The **IEEE 754** standard encodes real numbers in binary scientific notation:

$$(-1)^S \times (1.F)_2 \times 2^{(E - \text{bias})}$$

![Figure 3.2: Floating-Point Bit-Field Formats](../diagrams/charts/fig-03-01-ieee754-formats.svg)

*Figure 3.2:* Bit-field layouts comparing IEEE 754 binary32/binary64 against modern AI reduced-precision floating-point formats.

### 3.3.1 Normal Numbers, Subnormals, and Special Values

In `binary32` (1 sign bit, 8-bit exponent with `bias = 127`, 23-bit fraction):

| Biased Exponent ($E$) | Fraction ($F$) | Meaning |
| :--- | :--- | :--- |
| `0x00` | `0` | Signed zero (`+0.0` or `-0.0`) |
| `0x00` | $\neq 0$ | **Subnormal** number: $(-1)^S \times (0.F)_2 \times 2^{-126}$ (gradual underflow) |
| `0x01` – `0xFE` | Any | **Normal** number: $(-1)^S \times (1.F)_2 \times 2^{E-127}$ |
| `0xFF` | `0` | Infinity (`+Inf` or `-Inf`) |
| `0xFF` | $\neq 0$ | `NaN` (Not a Number; quiet or signaling) |

**Worked Example:** Encode $-13.625_{10}$ into IEEE 754 `binary32`:
1. Sign: negative $\rightarrow S = 1$.
2. Binary magnitude: $13.625_{10} = 1101.101_2$.
3. Normalize: $1.101101_2 \times 2^3$.
4. Biased exponent: $E = 3 + 127 = 130 = 1000\,0010_2$.
5. Fraction (drop implicit leading `1.`): `10110100000000000000000`.
6. Combine: `1 10000010 10110100000000000000000` = **`0xC15A0000`**.

### 3.3.2 Rounding Modes and Floating-Point Pitfalls

Because finite bit fields cannot represent all real numbers, IEEE 754 mandates deterministic rounding (defaulting to **round-to-nearest, ties-to-even** to minimize statistical bias). Critically, floating-point addition is **not associative**: $(a + b) + c \neq a + (b + c)$ when extreme magnitude differences cause **catastrophic cancellation** or swallow smaller addends. Never compare computed floats for exact equality (`a == b`); compare $|a - b| < \epsilon$.

## 3.4 Modern Reduced-Precision AI Formats

Deep learning training and transformer inference rarely need 53 bits of significand precision, yet are severely bottlenecked by memory capacity and HBM bandwidth. Modern GPUs and NPUs therefore implement compact floating-point formats directly in matrix/tensor hardware:

- **Bfloat16 (`BF16`):** Keeps the full 8-bit exponent of `FP32` (identical dynamic range, preventing gradient underflow/overflow) while trimming the fraction to 7 bits.
- **FP8 (`E4M3` / `E5M2`):** Halves memory footprint relative to `FP16`; paired with per-tensor or block scaling factors inside Transformer Engines.
- **FP4 (`E2M1`):** Introduced natively in fifth-generation Tensor Cores (such as NVIDIA Blackwell), cutting memory consumption in half relative to `FP8` so 70B+ parameter models fit on a single 192 GB HBM3e package with substantial room left for KV caches.

## Review Questions

1. Express the decimal number $50_{10}$ in bases 2, 3, 5, 8, and 16.
2. Why does two's complement eliminate the need for separate subtraction hardware and avoid the `-0` ambiguity?
3. Decode the IEEE 754 `binary32` word `0x41280000` into its exact decimal value.
4. Explain the role of subnormal numbers in IEEE 754 and why flushing them to zero can break numerical invariants like `x - y == 0` implies `x == y`.
5. Why does `BF16` preserve `FP32`'s 8-bit exponent rather than matching `FP16`'s 5-bit exponent?
