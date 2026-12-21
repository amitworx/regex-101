import regex

# Variable-width lookbehind, which re cannot do.
print(regex.findall(r"(?<=\$|USD )\d+", "$5 USD 7 EUR 9"))

# Full case folding: ß matches "ss" with FULLCASE.
print(regex.findall(r"strasse", "Straße", flags=regex.I | regex.FULLCASE))

# Every repetition of a group, with captures().
m = regex.fullmatch(r"(?:(\d+),?)+", "10,20,30")
print(m.captures(1))

# Set operations in classes (VERSION1): letters except ASCII letters.
print(regex.findall(r"(?V1)[\p{L}--[a-zA-Z]]", "Ünïcödé abc"))
