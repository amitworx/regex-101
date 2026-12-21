import re

text = "Iraq, quiz, qatar, qi"

print(re.findall(r"q[^u]", text))    # Chapter 3: consumes the next character
print(re.findall(r"q(?!u)", text))   # lookahead: q not followed by u, consumes only q
print(re.findall(r"\w*q(?!u)\w*", text))  # whole words containing such a q
