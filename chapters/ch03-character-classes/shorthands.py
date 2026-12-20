import re

text = "Order #A-42 ships\tMon 09:30."

print(re.findall(r"\d", text))   # digit
print(re.findall(r"\w", text))   # word character: letter, digit or _
print(re.findall(r"\s", text))   # whitespace: space, tab, newline...
print(re.findall(r"\W", text))   # NOT a word character
