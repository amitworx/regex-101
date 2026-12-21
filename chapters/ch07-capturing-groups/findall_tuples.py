import re

text = "Ada: 36, Alan: 41, Grace: 85"

# One group: a list of strings. Two or more groups: a list of tuples.
print(re.findall(r"(\w+): \d+", text))
print(re.findall(r"(\w+): (\d+)", text))

ages = {name: int(age) for name, age in re.findall(r"(\w+): (\d+)", text)}
print(ages)
