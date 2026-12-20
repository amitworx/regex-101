import re

text = "Total: $5.00 (incl. tax) + tip? Call [555] 0199 now* | done"

print(re.search(r"\$5\.00", text).group())
print(re.search(r"\(incl\. tax\)", text).group())
print(re.search(r"\+ tip\?", text).group())
print(re.search(r"\[555\]", text).group())
print(re.search(r"now\*", text).group())
print(re.search(r"\| done", text).group())
