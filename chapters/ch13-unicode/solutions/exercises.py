"""Chapter 13 exercise solutions. Run this file: it checks itself."""
import re
import unicodedata

import regex

# 1. Make two spellings of "café" compare equal.
a, b = "café", "café"
assert unicodedata.normalize("NFC", a) == unicodedata.normalize("NFC", b)

# 2. Find all capitalised words in any script.
assert regex.findall(r"\b\p{Lu}\p{Ll}+\b", "Ada met Ωmega and Мир and bob") == ["Ada", "Ωmega", "Мир"]

# 3. Strip accents.
def strip_accents(s: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")

assert strip_accents("Ångström naïve") == "Angstrom naive"

# 4. Count user-perceived characters.
assert len(regex.findall(r"\X", "👨‍👩‍👧é")) == 2

# 5. Only ASCII word characters.
assert re.findall(r"\w+", "naïve", flags=re.A) == ["na", "ve"]

print("All checks passed.")
