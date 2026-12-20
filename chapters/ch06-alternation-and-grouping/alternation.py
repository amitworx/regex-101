import re

text = "I have a cat, a dog and a parrot."

print(re.findall(r"cat|dog", text))
print(re.findall(r"cat|dog|parrot|fish", text))
