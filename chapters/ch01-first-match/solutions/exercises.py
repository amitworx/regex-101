"""Chapter 1 exercise solutions. Run this file: it checks itself."""
import re

# 1. Does the word "regex" appear in this sentence?
sentence = "Learning regex is fun."
assert re.search("regex", sentence) is not None

# 2. Where does "fun" start and end?
m = re.search("fun", sentence)
assert m.span() == (18, 21)

# 3. Find every three-letter word ending in "og".
text = "The dog and the frog sat on a log in the fog."
assert re.findall(".og", text) == ["dog", "rog", "log", "fog"]
# "frog" gives "rog" because . matches exactly one character. Chapter 5 fixes this with \b.
assert re.findall(r"\b.og\b", text) == ["dog", "log", "fog"]

# 4. Count the numbers in a string.
assert len(re.findall(r"\d+", "3 apples, 12 pears and 100 grapes")) == 3

print("All checks passed.")
