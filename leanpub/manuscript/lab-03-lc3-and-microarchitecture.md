# Lab 3: LC-3 Disassembly and Fetch-Decode-Execute Tracing

## Objective

Disassemble 16-bit LC-3 machine words into assembly mnemonics, trace PC/IR/N/Z/P transitions cycle by cycle, and analyze Mic-1 microinstruction execution.

## Guided Exercise

```text
Sample Program at 0x3000:
0x3000: 0x20FF   ; LD R0, #255  -> loads M[0x3100]
0x3001: 0x22FF   ; LD R1, #255  -> loads M[0x3101]
0x3002: 0x1401   ; ADD R2, R0, R1
0x3003: 0xF025   ; TRAP x25     -> HALT
```

## Verification & Analysis Questions

1. Record your observed outputs and compare against theoretical expectations.
2. Identify the primary hardware bottleneck or edge case encountered during execution.
3. Propose one optimization and quantify its expected improvement.
