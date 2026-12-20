import re

text = "<a><b>"

# Greedy: .* first eats everything, then gives back one character at a time.
m = re.search(r"<(.*)>", text)
print("greedy:", m.group(), "| inside:", m.group(1))

# Lazy: .*? first takes nothing, then grows one character at a time.
m = re.search(r"<(.*?)>", text)
print("lazy:  ", m.group(), "| inside:", m.group(1))
