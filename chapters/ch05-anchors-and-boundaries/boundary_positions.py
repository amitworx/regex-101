import re

text = "Hi, Bo-42!"

# Mark every word boundary position with a "|".
print(re.sub(r"\b", "|", text))

# \B is every position that is NOT a word boundary.
print(re.sub(r"\B", ".", text))
