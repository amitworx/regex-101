import re

text = "Pi is 3.14, not 3514 or 3-14."

print(re.findall(r"3.14", text))   # the dot matches ANY character
print(re.findall(r"3\.14", text))  # the escaped dot matches only "."
