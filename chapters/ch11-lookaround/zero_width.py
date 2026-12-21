import re

# A lookaround checks, but does not consume: the match itself is empty here.
for m in re.finditer(r"(?=\d{3}\b)", "a 1234 b"):
    print("empty match at", m.start(), repr(m.group()))

# Two lookaheads at the same position: both must be true.
print(re.findall(r"\b(?=\w*\d)(?=\w*[a-z])\w+\b", "abc 123 a1b2 X9 ok7"))
