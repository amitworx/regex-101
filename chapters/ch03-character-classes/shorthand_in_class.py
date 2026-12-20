import re

# A "word, dot or hyphen" character
print(re.findall(r"[\w.-]", "a.b-c!"))

# A digit or a whitespace character, as one class
print(re.findall(r"[\d\s]", "9 a 8\tb"))
