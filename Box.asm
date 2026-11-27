// Box.asm
// Roll no 2501730503 -> K = 03
// Box: starts at row 3, 20 rows tall, 16 * ((3 mod 4) + 1) = 64 pixels wide (4 words)
// Key pressed -> black box. Key released -> box cleared.
// First word address = SCREEN + 32*3 = 16384 + 96 = 16480

(LOOP)
    @KBD
    D=M
    @BLACK
    D;JNE
    @color
    M=0             // no key: white
    @DRAW
    0;JMP
(BLACK)
    @color
    M=-1            // key: black
(DRAW)
    @16480          // SCREEN + 32*3
    D=A
    @addr
    M=D             // addr = first word of the current row
    @20
    D=A
    @rows
    M=D             // rows left = 20
(ROW)
    @4
    D=A
    @cols
    M=D             // words left in this row = 4
    @addr
    D=M
    @p
    M=D             // p = current word
(COL)
    @color
    D=M
    @p
    A=M
    M=D             // RAM[p] = color
    @p
    M=M+1
    @cols
    M=M-1
    D=M
    @COL
    D;JGT
    @32
    D=A
    @addr
    M=D+M           // next row
    @rows
    M=M-1
    D=M
    @ROW
    D;JGT
    @LOOP
    0;JMP
