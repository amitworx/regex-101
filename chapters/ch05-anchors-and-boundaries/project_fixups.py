import re

css = "a { color: #1a2B3c; } b { color: #FFF; } c { color: #12345G; }"
print(re.findall(r"#[0-9a-fA-F]{3}\b", css))      # Chapter 3's 3-digit pattern, now fenced
print(re.findall(r"#[0-9a-fA-F]{6}\b", css))

numbers = "7 42 123 2024 99999"
print(re.findall(r"\b\d{3}\b", numbers))          # Chapter 4: only real 3-digit numbers

code = "id = get_id(); idle = id + 1"
print(re.sub(r"\bid\b", "user_id", code))         # rename a variable, not every "id"
