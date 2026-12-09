
identification division.
program-id. commission-calculator.

environment division.

data division.
working-storage section.

01 qty-portrait       pic 9(4) value 0.
01 qty-halfbody       pic 9(4) value 0.
01 qty-fullbody       pic 9(4) value 0.
01 qty-chibi          pic 9(4) value 0.

01 sub-portrait       pic 9(7) value 0.
01 sub-halfbody       pic 9(7) value 0.
01 sub-fullbody       pic 9(7) value 0.
01 sub-chibi          pic 9(7) value 0.
01 grand-total        pic 9(8) value 0.

01 arg-1              pic x(20).
01 arg-2              pic x(20).
01 arg-3              pic x(20).
01 arg-4              pic x(20).

01 arg-count          pic 9.

procedure division.
main-logic.

    accept arg-count from argument-number

    if arg-count not = 4
        display "ERROR|Exactly four product quantities are required."
        move 1 to return-code
        stop run
    end-if

    accept arg-1 from argument-value
    accept arg-2 from argument-value
    accept arg-3 from argument-value
    accept arg-4 from argument-value

    if function trim(arg-1) = spaces
       or function trim(arg-2) = spaces
       or function trim(arg-3) = spaces
       or function trim(arg-4) = spaces
        display "ERROR|All quantities are required."
        move 1 to return-code
        stop run
    end-if

    if function trim(arg-1) is not numeric
       or function trim(arg-2) is not numeric
       or function trim(arg-3) is not numeric
       or function trim(arg-4) is not numeric
        display "ERROR|Quantities must be whole numbers."
        move 1 to return-code
        stop run
    end-if

    if function numval(arg-1) > 9999
       or function numval(arg-2) > 9999
       or function numval(arg-3) > 9999
       or function numval(arg-4) > 9999
        display "ERROR|Quantity is too large."
        move 1 to return-code
        stop run
    end-if

    move function numval(arg-1) to qty-portrait
    move function numval(arg-2) to qty-halfbody
    move function numval(arg-3) to qty-fullbody
    move function numval(arg-4) to qty-chibi

    if qty-portrait > 10
        display "ERROR|Portrait commissions have only 10 available slots."
        move 1 to return-code
        stop run
    end-if

    if qty-halfbody > 8
        display "ERROR|Half-body commissions have only 8 available slots."
        move 1 to return-code
        stop run
    end-if

    if qty-fullbody > 5
        display "ERROR|Full-body commissions have only 5 available slots."
        move 1 to return-code
        stop run
    end-if

    if qty-chibi > 12
        display "ERROR|Chibi commissions have only 12 available slots."
        move 1 to return-code
        stop run
    end-if

    compute sub-portrait = qty-portrait * 150
    compute sub-halfbody = qty-halfbody * 300
    compute sub-fullbody = qty-fullbody * 500
    compute sub-chibi = qty-chibi * 200

    compute grand-total = sub-portrait + sub-halfbody
                         + sub-fullbody + sub-chibi

    display "OK|" sub-portrait "|" sub-halfbody "|"
            sub-fullbody "|" sub-chibi "|" grand-total

    move 0 to return-code
    stop run.
