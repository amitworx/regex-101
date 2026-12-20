import re

text = "a1 b2 c3 d4"

# For single characters, a class is simpler and faster than alternation.
print(re.findall(r"[abc]\d", text))
print(re.findall(r"(?:a|b|c)\d", text))
