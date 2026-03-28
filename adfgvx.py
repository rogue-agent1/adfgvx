#!/usr/bin/env python3
"""adfgvx - ADFGVX cipher (WWI fractionation + transposition)."""
import sys, math
LABELS = "ADFGVX"
GRID = "NA1C3H8TB2OME5WRPD4F6G7I9J0KLQSUVXYZ"
def encrypt(text, key):
    text = text.upper().replace(" ","")
    # Fractionation
    pairs = []
    for c in text:
        if c in GRID:
            i = GRID.index(c)
            pairs.append(LABELS[i//6] + LABELS[i%6])
    flat = "".join(pairs)
    # Columnar transposition
    cols = len(key); rows = math.ceil(len(flat) / cols)
    padded = flat.ljust(rows * cols)
    order = sorted(range(cols), key=lambda i: key[i])
    return " ".join("".join(padded[r*cols+c] for r in range(rows)) for c in order)
if __name__ == "__main__":
    if len(sys.argv) < 3: print("Usage: adfgvx <key> <text>"); sys.exit(1)
    print(encrypt(" ".join(sys.argv[2:]), sys.argv[1]))
