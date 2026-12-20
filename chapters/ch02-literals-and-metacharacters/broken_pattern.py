import re

try:
    re.compile(r"(555")  # an unescaped "(" opens a group that never closes
except re.error as err:
    print("re.error:", err)

try:
    re.compile(r"+1 555")  # "+" needs something before it to repeat
except re.error as err:
    print("re.error:", err)
