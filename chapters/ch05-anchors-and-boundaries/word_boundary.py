import re

text = "cat catalog concat cat's bobcat"

print(re.findall(r"cat", text))        # anywhere
print(re.findall(r"\bcat\b", text))    # the whole word only
print(re.findall(r"\bcat\w*", text))   # words that START with cat
print(re.findall(r"\w*cat\b", text))   # words that END with cat
