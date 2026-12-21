import re

text = "Tea $2.50, cake €3.75, soup $4.00, 12 items"

print(re.findall(r"(?<=\$)\d+\.\d{2}", text))     # amounts after a dollar sign
print(re.findall(r"(?<![$€\d.])\b\d+\b", text))    # numbers with no currency before
