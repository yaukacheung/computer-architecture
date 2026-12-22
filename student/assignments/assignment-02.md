# Assignment 2: Digital Logic Circuit Design (Logisim)

**Coverage:** Chapter 4  
**Starter Code:** [`a02_digital_logic_helpers.py`](a02_digital_logic_helpers.py) (complete every `# TODO:` block to verify your Boolean expressions, adder truth table, and flip-flop edge behavior before building your `.circ` circuits).

1. Design a combinational circuit controlling a seven-segment LED display for 4-bit packed decimal inputs (`0000`–`1001`). Derive minimal Boolean SOP expressions using Karnaugh maps with inputs `1010`–`1111` treated as don't cares, and build the `.circ` circuit in Logisim.
2. Design a 2-bit two's complement adder taking four inputs (`s1 m1` and `s0 m0`) and outputting the 2-bit sum plus an overflow indicator bit. Validate all 16 input combinations.
3. Construct an edge-triggered D flip-flop from cross-coupled latches and document propagation behavior across a rising clock edge.

## Starter Verification

```bash
python3 a02_digital_logic_helpers.py
```
