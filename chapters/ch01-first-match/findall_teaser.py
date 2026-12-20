import re

text = "Order 1042 shipped in 3 boxes on day 17."

# \d+ means "one or more digits". You will learn exactly why in chapters 3 and 4.
print(re.findall(r"\d+", text))
