import re

print(re.findall(r"\b(?:ha)+\b", "ha haha hahah hahaha"))
print(re.fullmatch(r"(?:\d{1,3}\.){3}\d{1,3}", "192.168.0.1") is not None)
print(re.fullmatch(r"(?:\d{1,3}\.){3}\d{1,3}", "192.168.0") is not None)
