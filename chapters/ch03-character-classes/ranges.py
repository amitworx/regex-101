import re

text = "Room B7, floor 3, code x9Z"

print(re.findall(r"[0-9]", text))          # any digit
print(re.findall(r"[A-Z]", text))          # any uppercase ASCII letter
print(re.findall(r"[a-zA-Z][0-9]", text))  # a letter followed by a digit
