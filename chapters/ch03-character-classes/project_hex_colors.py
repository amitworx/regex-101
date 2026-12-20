import re

css = """
body   { color: #1a2B3c; background: #FFF; }
.alert { color: #ff0000; border: 1px solid #12345G; }
.logo  { fill: #00a3e0; }
"""

hex_digit = r"[0-9a-fA-F]"

# Step 1: "#" followed by six hex digits (Chapter 4 will shorten this).
six = "#" + hex_digit * 6
print(six)
print(re.findall(six, css))

# Step 2: three-digit shorthand colours like #FFF.
three = "#" + hex_digit * 3
print(re.findall(three, css))
