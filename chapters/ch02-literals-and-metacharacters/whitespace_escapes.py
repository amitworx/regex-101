import re

text = "name\tage\nAda\t36\nAlan\t41"

print(re.findall(r"\t", text))         # tab characters
print(len(re.findall(r"\n", text)))    # newline characters
print(re.split(r"\n", text))           # split into lines
