import re

text = "Hello\nhello there"

print(re.findall(r"^hello", text))                         # no flags
print(re.findall(r"^hello", text, flags=re.I | re.M))      # combine with |
print(re.findall(r"Hello.hello", text))                    # . stops at newline
print(re.findall(r"Hello.hello", text, flags=re.S))        # DOTALL: . matches \n
print(re.findall(r"\w+", "naïve café", flags=re.A))        # ASCII-only \w
