import re

try:
    re.compile(r"hello(?i)")   # a global inline flag not at the start
except re.error as err:
    print("re.error:", err)
