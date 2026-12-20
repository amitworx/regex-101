import re

text = "a-b a.b a*b a^b a]b a\\b"

print(re.findall(r"a[.*]b", text))    # . and * are literal inside a class
print(re.findall(r"a[-^]b", text))    # - first, ^ not first: both literal
print(re.findall(r"a[\]\\]b", text))  # ] and \ must be escaped
