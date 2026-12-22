; Assignment 3 Starter Template: Count Character Occurrences in a String
; Target char stored at x3100; null-terminated string begins at x3200.
; Store final count in R2.

        .ORIG x3000

        ; 1. Initialize target char (R1), string pointer (R0), and counter (R2)
        LDI  R1, CHAR_PTR       ; R1 <- mem[x3100] (target char)
        LD   R0, STR_BASE       ; R0 <- x3200 (pointer to current char)
        AND  R2, R2, #0         ; R2 <- 0 (match counter)

        ; TODO (Step 2): Negate the target character into another register.
        ; Hint: Form its two's complement (bitwise invert, then add one) so you
        ;       can test equality by addition and inspect the zero condition code.

LOOP
        ; TODO (Step 3): Read the current character pointed to by R0.
        ; Hint: Check whether it is the null terminator; if so, branch to DONE.

        ; TODO (Step 4): Compare the current character with the target character.
        ; Hint: Add the negated target to the current character. Skip incrementing
        ;       the match counter when the result is non-zero.

SKIP
        ; TODO (Step 5): Move the string pointer to the next character and repeat
        ;                from LOOP unconditionally.

DONE
        TRAP x25                ; HALT

CHAR_PTR .FILL x3100
STR_BASE .FILL x3200

        .END
