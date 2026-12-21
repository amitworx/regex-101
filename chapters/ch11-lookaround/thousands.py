import re

# Insert a comma at every position that has a multiple of 3 digits after it.
pattern = r"\B(?=(?:\d{3})+(?!\d))"

for n in ["7", "1234", "1234567", "1000000000"]:
    print(f"{n:>10} -> {re.sub(pattern, ',', n)}")
