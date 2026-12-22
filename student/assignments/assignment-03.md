# Assignment 3: Microarchitecture and Instruction Set Architecture

**Coverage:** Chapters 5–6  
**Starter Code:** [`a03_pipeline_branch_and_lc3.py`](a03_pipeline_branch_and_lc3.py) and [`a03_lc3_count_char_starter.asm`](a03_lc3_count_char_starter.asm) (complete every `TODO` section using the embedded guides).

1. Write Mic-1 microinstruction register-transfer steps for a custom stack-based `ISUB` operation and count clock cycles.
2. Analyze a 6-instruction loop for RAW, WAR, WAW, and load-use hazards on a classic 5-stage pipeline both with and without forwarding.
3. Compare 1-bit vs. 2-bit branch predictor accuracy on a nested loop sequence.
4. Write a complete LC-3 assembly program that counts occurrences of a character stored at `0x3100` in a null-terminated string starting at `0x3200`.

## Starter Verification

```bash
python3 a03_pipeline_branch_and_lc3.py
```
