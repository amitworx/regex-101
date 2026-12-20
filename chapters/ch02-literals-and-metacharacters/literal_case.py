import re

text = "Python, python and PYTHON are all here."

print(re.findall(r"python", text))
print(re.findall(r"Python", text))
print(re.findall(r"python", text, flags=re.IGNORECASE))
