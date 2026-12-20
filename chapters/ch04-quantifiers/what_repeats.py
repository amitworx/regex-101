import re

text = "ha haha hahaha hhh"

print(re.findall(r"ha+", text))      # + repeats only the "a"
print(re.findall(r"(?:ha)+", text))  # a group makes "ha" repeat as a unit
print(re.findall(r"[ha]+", text))    # a class repeats "h or a", in any order
