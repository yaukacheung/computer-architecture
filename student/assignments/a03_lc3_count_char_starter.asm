; Assignment 3 Starter Template: Count Character Occurrences in a String
; Target char stored at x3100; null-terminated string begins at x3200.
; Store final count in R2.

        .ORIG x3000

        ; 1. Initialize target char (R1), string pointer (R0), and counter (R2)
        LDI  R1, CHAR_PTR       ; R1 <- mem[x3100] (target char)
        LD   R0, STR_BASE       ; R0 <- x3200 (pointer to current char)
        AND  R2, R2, #0         ; R2 <- 0 (match counter)

        ; TODO (Step 2): Negate R1 into R3 using two's complement (~R1 + 1)
        ; Guide:
        ;   NOT R3, R1
        ;   ADD R3, R3, #1

LOOP
        ; TODO (Step 3): Load current char from mem[R0] into R4 using LDR.
        ;                Branch to DONE if the char is 0x0000 (BRz DONE).

        ; TODO (Step 4): Compare R4 and R1 via R5 <- R4 + R3.
        ;                If R5 != 0, skip incrementing R2 (BRnp SKIP).
        ;                Increment R2 (match found).

SKIP
        ; TODO (Step 5): Advance string pointer R0 by 1 and jump back to LOOP.

DONE
        TRAP x25                ; HALT

CHAR_PTR .FILL x3100
STR_BASE .FILL x3200

        .END
