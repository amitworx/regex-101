import re

text = "aaab"

# X*+ is shorthand for (?>X*): both refuse to give anything back.
for pattern in [r"a*ab", r"a*+ab", r"(?>a*)ab"]:
    print(f"{pattern:10} -> {re.search(pattern, text)}")
