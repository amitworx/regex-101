import re

bad = r"(\d+"
try:
    re.compile(bad)
except re.error as err:
    print("message:", err.msg)
    print("position:", err.pos)
    print(bad)
    print(" " * err.pos + "^")
