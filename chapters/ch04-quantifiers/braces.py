import re

text = "7 42 123 2024 99999"

print(re.findall(r"\d{3}", text))     # exactly 3 digits (in a row)
print(re.findall(r"\d{2,4}", text))   # 2 to 4 digits
print(re.findall(r"\d{4,}", text))    # 4 or more digits
print(re.findall(r"\d{,2}", "123"))   # up to 2 (Python only; includes empty matches)
