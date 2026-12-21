import re

text = "2026 was a good year"

print(re.search(r"\d+", text))      # anywhere in the text
print(re.match(r"\d+", text))       # only at the very start
print(re.match(r"good", text))      # not at the start -> None
print(re.fullmatch(r"\d+", text))   # the whole text must match -> None
print(re.fullmatch(r"\d+", "2026"))
