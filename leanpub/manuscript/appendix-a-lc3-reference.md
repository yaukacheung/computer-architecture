# Appendix A: LC-3 ISA Quick Reference

The Little Computer 3 (LC-3) is a 16-bit, word-addressable load-store instruction set architecture featuring eight general-purpose registers (`R0`–`R7`), a 16-bit Program Counter (`PC`), and three mutually exclusive condition codes (`N`, `Z`, `P`).

## A.1 Instruction Encoding Table

| Mnemonic | Opcode `[15:12]` | Format / Operands | Sets CC? |
| :--- | :--- | :--- | :--- |
| `ADD` | `0001` | `DR[11:9] SR1[8:6] 0 00 SR2[2:0]` or `1 imm5[4:0]` | Yes |
| `AND` | `0101` | `DR[11:9] SR1[8:6] 0 00 SR2[2:0]` or `1 imm5[4:0]` | Yes |
| `BR` | `0000` | `n[11] z[10] p[9] PCoffset9[8:0]` | No |
| `JMP` / `RET` | `1100` | `000 BaseR[8:6] 000000` (`RET` uses `R7`) | No |
| `JSR` / `JSRR` | `0100` | `1 PCoffset11[10:0]` or `0 00 BaseR[8:6] 000000` | No |
| `LD` | `0010` | `DR[11:9] PCoffset9[8:0]` | Yes |
| `LDI` | `1010` | `DR[11:9] PCoffset9[8:0]` | Yes |
| `LDR` | `0110` | `DR[11:9] BaseR[8:6] offset6[5:0]` | Yes |
| `LEA` | `1110` | `DR[11:9] PCoffset9[8:0]` | Yes |
| `NOT` | `1001` | `DR[11:9] SR[8:6] 111111` | Yes |
| `RTI` | `1000` | `000000000000` (privileged) | No |
| `ST` | `0011` | `SR[11:9] PCoffset9[8:0]` | No |
| `STI` | `1011` | `SR[11:9] PCoffset9[8:0]` | No |
| `STR` | `0111` | `SR[11:9] BaseR[8:6] offset6[5:0]` | No |
| `TRAP` | `1111` | `0000 trapvect8[7:0]` | No |

## A.2 Memory Map and Standard Trap Vectors

| Range | Purpose |
| :--- | :--- |
| `0x0000` – `0x00FF` | Trap Vector Table |
| `0x0100` – `0x01FF` | Interrupt Vector Table |
| `0x0200` – `0x2FFF` | Operating System & Supervisor Stack |
| `0x3000` – `0xFDFF` | User Programs, Data, and Heap/Stack |
| `0xFE00` – `0xFFFF` | Memory-Mapped I/O (`KBSR=0xFE00`, `KBDR=0xFE02`, `DSR=0xFE04`, `DDR=0xFE06`) |

Common traps: `x20` (`GETC`), `x21` (`OUT`), `x22` (`PUTS`), `x23` (`IN`), `x25` (`HALT`).
