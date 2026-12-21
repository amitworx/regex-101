import re

print(re.split(r"[,;]\s*", "red, green;blue;  yellow"))
print(re.split(r"\s+", "  leading and   trailing  "))
print(re.split(r"[,;]", "a,b;c,d", maxsplit=2))
# A capturing group keeps the separators in the result.
print(re.split(r"([+\-*/])", "12+7*3-4"))
