import re

article = """
The first web browser appeared in 1990. Python was released in 1991,
JavaScript followed in 1995, and the 2000s brought smartphones.
Room 42 is not a year, and neither is 12345.
"""

# Step 1: four digits in a row.
print(re.findall(r"\d\d\d\d", article))

# Step 2: four digits that start with 19 or 20.
print(re.findall(r"(?:19|20)\d\d", article))

# Step 3: also require that no other digit touches either end.
print(re.findall(r"\b(?:19|20)\d\d\b", article))
