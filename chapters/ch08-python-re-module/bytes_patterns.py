import re

data = b"\x00\x01HEADER v2\x00payload"

# bytes patterns work on bytes data; str patterns work on str data.
print(re.search(rb"HEADER v(\d)", data).group(1))
print(re.findall(rb"[A-Z]+", data))
