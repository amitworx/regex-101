import re

# Python's \b knows that "é" is a letter, so "caf" is not a whole word here.
print(re.findall(r"\bcaf\b", "café"))
print(re.findall(r"\bcaf\b", "café", flags=re.ASCII))
