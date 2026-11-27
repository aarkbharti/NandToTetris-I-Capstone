# Nand to Tetris - I Capstone: Make the Computer Draw a Box

**Name:** Aark Bharti  
**Roll no:** 2501730503  
**Course:** Nand to Tetris - I (ETCCNT301), K.R. Mangalam University  
**K = 03** (last two digits of the roll number)

| Item | Value for K = 03 |
|---|---|
| Box start row | 3 |
| Box height | 20 rows (rows 3 to 22) |
| Box width | 16 x ((3 mod 4) + 1) = 64 pixels (4 words) |
| First word address | SCREEN + 32 x 3 = 16480 |
| Extra assembler feature | K mod 3 = 0, so labels and variables are saved with their addresses in `symbols.txt` |

## What is in this folder

```
capstone/
  hdl/
    CPU.hdl  Memory.hdl  Computer.hdl      Part A
  assembler.py                              Part B (two-pass Hack assembler)
  symbols.txt                               output of the extra feature for Box.asm
  Box.asm  Box.hack                         Part C
  tests/                                    Add, Max, Rect programs and their .hack output
  screenshots/                              test results and box screenshots
```

## Part A - the computer

`Memory.hdl` splits the address with its top two bits: 0 to 16383 goes to RAM16K, 16384 to 24575 goes to Screen, 24576 reads Keyboard.
`CPU.hdl` uses bit 15 of the instruction to separate A and C instructions, and builds the load bits, ALU control and jump logic from the instruction bits.
`Computer.hdl` connects ROM32K, the CPU and Memory.
All parts are built from my own wiring around the simulator's built-in chips (RAM16K, Screen, Keyboard, ARegister, DRegister, ROM32K, PC, ALU and the basic gates).

| Test | Result |
|---|---|
| CPU.tst | passed (matches CPU.cmp on all 92 rows) |
| ComputerAdd.tst | passed |
| ComputerMax.tst | passed |
| ComputerRect.tst | passed |
| Memory | memory map checked with my own read/write script (see `screenshots/test_Memory.png`) |

The three Computer tests were run with `.hack` files produced by my own assembler.

## Part B - the assembler

```
python assembler.py Prog.asm [Prog.hack]
```

First reading: comments and blank lines are removed and every label like `(LOOP)` is stored with the address of the next instruction.
Second reading: each line is turned into 16 bits, and new variables get RAM addresses 16, 17, 18 and so on.
Output is identical to the official assembler on `Add.asm`, `Max.asm`, `Rect.asm` and `Pong.asm`.
Extra feature (K mod 3 = 0): every run writes `symbols.txt` next to the `.hack` file with all labels (ROM address) and variables (RAM address).
A wrong line prints its line number (for example `Line 7: invalid instruction 'D=Q'`) and no output file is written.

## Part C - Box.asm

While any key is pressed, a black box (rows 3 to 22, 64 pixels wide from the left edge) is drawn. When the key is released the box is cleared.

```
python assembler.py Box.asm Box.hack
```

Load `Box.hack` in the CPU Emulator, set the animation to "no animation" for speed, and hold a key.

## Screenshots

| | |
|---|---|
| ![CPU](screenshots/test_CPU.png) | ![Memory](screenshots/test_Memory.png) |
| ![Add](screenshots/test_ComputerAdd.png) | ![Max](screenshots/test_ComputerMax.png) |
| ![Rect](screenshots/test_ComputerRect.png) | ![Assembler](screenshots/assembler_vs_official.png) |
| ![Box key pressed](screenshots/box_key_pressed.png) | ![Box key released](screenshots/box_key_released.png) |
