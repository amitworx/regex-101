import re

text = "gray grey griy, Mon Monday Tue Tuesday"

print(re.findall(r"gr(?:a|e)y", text))           # same as gr[ae]y
print(re.findall(r"\b(?:Mon|Tue)(?:day)?\b", text))  # optional group
print(re.findall(r"\bTue(?:s|sday)?\b", "Tue Tues Tuesday Tuesd"))
