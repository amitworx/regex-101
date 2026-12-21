import re

words = "integer int interval"

# Normal group: if "int" leads to failure, the engine tries "integer" next.
print(re.findall(r"\b(?:int|integer)\b", words))

# Atomic group: once "int" matched, the other alternatives are thrown away.
print(re.findall(r"\b(?>int|integer)\b", words))

# Atomic is fine when the longer alternative comes first.
print(re.findall(r"\b(?>integer|int)\b", words))
