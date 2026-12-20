import re

text = "color, colour, colouur"

print(re.findall(r"colou?r", text))
print(re.findall(r"https?://", "http:// https:// httpss://"))
