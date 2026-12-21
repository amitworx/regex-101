import re

# A repeated group keeps only its LAST repetition.
m = re.fullmatch(r"(\d+,)+", "10,20,30,")
print(m.group(1))

# To get every piece, match the piece with findall instead.
print(re.findall(r"\d+", "10,20,30,"))
