import re

text = "line one\nline two"

print(re.findall(r"e.l", text))   # . will not cross the newline
print(re.findall(r"e\sl", text))  # \s does match the newline
print(re.findall(r"e[\s\S]l", text))  # [\s\S] means truly any character
