import re

# Inline flags at the very start apply to the whole pattern.
print(re.findall(r"(?im)^hello", "Hello\nhello there"))

# Scoped flags apply only inside their group.
print(re.findall(r"(?i:hello) World", "HELLO World, hello world"))

# Turn a flag OFF inside a group with a minus sign.
print(re.findall(r"(?i)hello (?-i:World)", "HELLO World, hello world"))
