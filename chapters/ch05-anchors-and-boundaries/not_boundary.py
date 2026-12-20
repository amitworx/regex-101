import re

text = "cat catalog concat bobcat scatter"

print(re.findall(r"\Bcat\B", text))   # "cat" strictly inside a word
print(re.findall(r"\w*\Bcat\B\w*", text))
