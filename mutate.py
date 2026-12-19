#!/usr/bin/env python3
"""Base words se variations banata hai (capitalize, leet, numbers, symbols).

Usage:
    python3 mutate.py base.txt -o out.txt
    python3 mutate.py base.txt --years 2020-2026 -o out.txt
"""
import argparse

LEET = str.maketrans({"a": "@", "e": "3", "i": "1", "o": "0", "s": "$"})
SUFFIXES = ["1", "12", "123", "1234", "!", "@", "#", "@123", "!@#"]


def variants(word, years):
    base = {word, word.lower(), word.upper(), word.capitalize(), word.swapcase()}
    base |= {w.translate(LEET) for w in list(base)}
    out = set(base)
    for w in base:
        for s in SUFFIXES:
            out.add(w + s)
        for y in years:
            out.add(f"{w}{y}")
            out.add(f"{w}@{y}")
    return out


def main():
    p = argparse.ArgumentParser(description="Wordlist mutator")
    p.add_argument("infile", help="base words file (ek line = ek word)")
    p.add_argument("-o", "--outfile", default="mutated.txt")
    p.add_argument("--years", default="", help="range, e.g. 2020-2026")
    a = p.parse_args()

    years = []
    if a.years:
        start, end = a.years.split("-")
        years = list(range(int(start), int(end) + 1))

    result = set()
    with open(a.infile, encoding="utf-8", errors="ignore") as f:
        for line in f:
            word = line.strip()
            if word:
                result |= variants(word, years)

    with open(a.outfile, "w", encoding="utf-8") as f:
        f.write("\n".join(sorted(result)) + "\n")
    print(f"[+] {len(result)} words -> {a.outfile}")


if __name__ == "__main__":
    main()
