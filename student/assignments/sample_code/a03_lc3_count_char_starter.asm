; Assignment 3 Starter Template: Count Character Occurrences in a String
; Target char stored at x3100; null-terminated string begins at x3200.
; Store final count in R2 (and optionally print ASCII digit).

        .ORIG x3000

        ; 1. Load target character into R1 and string base address into R0
        LDI  R1, CHAR_PTR       ; R1 <- mem[x3100] (target char)
        LD   R0, STR_BASE       ; R0 <- x3200 (pointer to current char)
        AND  R2, R2, #0         ; R2 <- 0 (match counter)

        ; 2. Compute -R1 in R3 for comparison (two's complement negation)
        NOT  R3, R1
        ADD  R3, R3, #1         ; R3 <- -target

LOOP
        LDR  R4, R0, #0         ; Load current character from string
        BRz  DONE               ; If null terminator (0x0000), exit loop

        ; TODO: Compare R4 against R1 using R3 (R5 <- R4 + R3)
        ;       If R5 == 0, increment R2 (match found)

        ADD  R0, R0, #1         ; Advance string pointer
        BRnzp LOOP

DONE
        ; TODO: Store R2 to a result address (if required) and HALT
        TRAP x25                ; HALT

CHAR_PTR .FILL x3100
STR_BASE .FILL x3200

        .END
