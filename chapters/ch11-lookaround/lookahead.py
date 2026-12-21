import re

text = "width: 100px; height: 50%; margin: 8px; z: 3"

print(re.findall(r"\d+px", text))       # the number AND the unit
print(re.findall(r"\d+(?=px)", text))   # just the number, if px follows
print(re.findall(r"\d+(?!px|%)", text))      # careful: backtracking finds "10"
print(re.findall(r"\b\d+\b(?!px|%)", text))  # boundaries stop that
