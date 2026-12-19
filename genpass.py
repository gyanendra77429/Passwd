#!/usr/bin/env python3
"""
genpass.py - Interactive custom wordlist generator (CUPP-style)

Terminal mein user se seedha words puchta hai (naam, pet, birth year, etc.)
aur unke mutations se ek password wordlist banata hai.

Usage:
    python3 genpass.py
    python3 genpass.py -o custom.txt
"""
import argparse

LEET = str.maketrans({"a": "@", "e": "3", "i": "1", "o": "0", "s": "$"})
SUFFIXES = ["", "1", "12", "123", "1234", "!", "@", "#", "007", "99"]
SEPARATORS = ["", "_", ".", "-"]


def ask(prompt, required=False):
    while True:
        val = input(prompt).strip()
        if val or not required:
            return val


def case_variants(word):
    if not word:
        return set()
    return {word, word.lower(), word.upper(), word.capitalize(), word.swapcase()}


def leet_variants(words):
    out = set(words)
    out |= {w.translate(LEET) for w in words}
    return out


def collect_inputs():
    print("=== Custom Password Wordlist Generator ===")
    print("Jitni fields chaho utni bharo, baaki khali chhod sakte ho (Enter dabao).\n")
    fields = {
        "name": ask("Naam / Nickname        : "),
        "partner": ask("Partner/Family naam     : "),
        "pet": ask("Pet ka naam             : "),
        "city": ask("City/Place              : "),
        "word": ask("Koi favourite word      : "),
        "year": ask("Birth year / important saal: "),
        "number": ask("Favourite number        : "),
    }
    return {k: v for k, v in fields.items() if v}


def build_wordlist(fields):
    base_words = [v for v in fields.values() if not v.isdigit()]
    numbers = [v for v in fields.values() if v.isdigit()]

    base = set()
    for w in base_words:
        base |= case_variants(w)
    base = leet_variants(base)

    # do-word combos (e.g. NameCity, PetYear)
    combos = set(base)
    word_list = list(base)
    for i, w1 in enumerate(word_list):
        for w2 in word_list[i + 1:]:
            for sep in SEPARATORS:
                combos.add(f"{w1}{sep}{w2}")

    result = set()
    for w in combos:
        for suf in SUFFIXES:
            result.add(w + suf)
        for n in numbers:
            result.add(w + n)
            result.add(n + w)

    return sorted(x for x in result if x)


def main():
    p = argparse.ArgumentParser(description="Interactive password wordlist generator")
    p.add_argument("-o", "--outfile", default="custom-passwords.txt")
    args = p.parse_args()

    fields = collect_inputs()
    if not fields:
        print("[-] Koi input nahi mila, exit ho raha hai.")
        return

    wordlist = build_wordlist(fields)

    with open(args.outfile, "w", encoding="utf-8") as f:
        f.write("\n".join(wordlist) + "\n")

    print(f"\n[+] {len(wordlist)} passwords generate hue -> {args.outfile}")


if __name__ == "__main__":
    main()
