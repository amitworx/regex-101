import re

text = "The cat sat on the mat."
match = re.search("dog", text)

print(match)

if match:
    print("Found a dog!")
else:
    print("No dog here.")
