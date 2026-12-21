import re

text = '"hello" world'

print(re.search(r'".*"', text))    # greedy: backtracks to find the closing quote
print(re.search(r'".*+"', text))   # possessive: never gives back, so no closing quote left
print(re.search(r'"[^"]*+"', text))  # possessive is safe when it can't eat the delimiter
