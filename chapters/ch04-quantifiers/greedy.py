import re

html = '<b>bold</b> and <i>italic</i>'

print(re.findall(r"<.+>", html))    # greedy: as much as possible
print(re.findall(r"<.+?>", html))   # lazy: as little as possible
print(re.findall(r"<[^>]+>", html))  # negated class: can't run past ">"
