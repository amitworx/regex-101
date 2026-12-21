import regex

# The regex module spots some dangerous shapes, like (\w+)+, and stays fast...
print(regex.match(r"^(\w+)+!$", "a" * 40 + "?", timeout=0.5))

# ...but not all of them. A timeout is your safety net.
try:
    regex.match(r"^(a|aa)+$", "a" * 40 + "b", timeout=0.5)
except TimeoutError as err:
    print("TimeoutError:", err)
