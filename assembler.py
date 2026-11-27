#!/usr/bin/env python3
"""
Hack assembler (Nand to Tetris, Part B).
Roll no 2501730503 -> K = 03 -> K mod 3 = 0
Extra feature: all labels and variables are saved with their addresses in symbols.txt

Usage: python assembler.py Prog.asm [Prog.hack]
"""
import os
import re
import sys

COMP = {
    "0": "101010", "1": "111111", "-1": "111010",
    "D": "001100", "A": "110000", "!D": "001101", "!A": "110001",
    "-D": "001111", "-A": "110011", "D+1": "011111", "A+1": "110111",
    "D-1": "001110", "A-1": "110010", "D+A": "000010", "D-A": "010011",
    "A-D": "000111", "D&A": "000000", "D|A": "010101",
}
ALIAS = {"A+D": "D+A", "A&D": "D&A", "A|D": "D|A"}
JUMP = {"": "000", "JGT": "001", "JEQ": "010", "JGE": "011",
        "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111"}
PREDEFINED = {"SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
              "SCREEN": 16384, "KBD": 24576}
PREDEFINED.update({"R%d" % i: i for i in range(16)})
SYMBOL_RE = re.compile(r"^[A-Za-z_.$:][A-Za-z0-9_.$:]*$")


def clean(line):
    """Remove comments and all whitespace."""
    return "".join(line.split("//")[0].split())


def comp_bits(c):
    a = "1" if "M" in c else "0"
    key = c.replace("M", "A")
    key = ALIAS.get(key, key)
    if key not in COMP:
        return None
    return a + COMP[key]


def dest_bits(d):
    if d == "":
        return "000"
    if len(set(d)) != len(d) or not set(d) <= set("ADM"):
        return None
    return "".join("1" if ch in d else "0" for ch in "ADM")


def assemble_c(code):
    dest, comp, jump = "", code, ""
    if "=" in code:
        dest, comp = code.split("=", 1)
    if ";" in comp:
        comp, jump = comp.split(";", 1)
    c, d, j = comp_bits(comp), dest_bits(dest), JUMP.get(jump)
    if c is None or d is None or j is None:
        return None
    return "111" + c + d + j


def assemble(lines):
    errors = []
    symbols = dict(PREDEFINED)
    labels = {}
    program = []  # (line number, code)

    # First reading: drop comments/blank lines, record labels
    for no, raw in enumerate(lines, 1):
        code = clean(raw)
        if not code:
            continue
        if code.startswith("("):
            if not code.endswith(")") or not SYMBOL_RE.match(code[1:-1]):
                errors.append("Line %d: invalid label '%s'" % (no, raw.strip()))
                continue
            name = code[1:-1]
            if name in labels:
                errors.append("Line %d: duplicate label '%s'" % (no, name))
                continue
            labels[name] = len(program)
            symbols[name] = len(program)
        else:
            program.append((no, code))

    # Second reading: translate to 16 bits, allocate variables from 16
    variables = {}
    next_var = 16
    out = []
    for no, code in program:
        if code.startswith("@"):
            sym = code[1:]
            if sym.isdigit():
                n = int(sym)
                if n > 32767:
                    errors.append("Line %d: address %d out of range" % (no, n))
                    continue
            elif SYMBOL_RE.match(sym):
                if sym not in symbols:
                    symbols[sym] = next_var
                    variables[sym] = next_var
                    next_var += 1
                n = symbols[sym]
            else:
                errors.append("Line %d: invalid instruction '%s'" % (no, code))
                continue
            out.append(format(n, "016b"))
        else:
            word = assemble_c(code)
            if word is None:
                errors.append("Line %d: invalid instruction '%s'" % (no, code))
                continue
            out.append(word)
    return out, labels, variables, errors


def write_symbols(path, labels, variables):
    with open(path, "w") as f:
        f.write("# Labels (ROM address)\n")
        for name, addr in sorted(labels.items(), key=lambda kv: kv[1]):
            f.write("%s\t%d\n" % (name, addr))
        f.write("\n# Variables (RAM address)\n")
        for name, addr in sorted(variables.items(), key=lambda kv: kv[1]):
            f.write("%s\t%d\n" % (name, addr))


def main():
    if len(sys.argv) < 2:
        print("Usage: python assembler.py Prog.asm [Prog.hack]")
        sys.exit(1)
    src = sys.argv[1]
    dst = sys.argv[2] if len(sys.argv) > 2 else os.path.splitext(src)[0] + ".hack"
    with open(src) as f:
        lines = f.read().splitlines()
    out, labels, variables, errors = assemble(lines)
    if errors:
        for e in errors:
            print(e)
        sys.exit(1)
    with open(dst, "w") as f:
        f.write("\n".join(out) + "\n")
    sym_path = os.path.join(os.path.dirname(os.path.abspath(dst)), "symbols.txt")
    write_symbols(sym_path, labels, variables)
    print("Wrote %s (%d instructions) and %s" % (dst, len(out), sym_path))


if __name__ == "__main__":
    main()
