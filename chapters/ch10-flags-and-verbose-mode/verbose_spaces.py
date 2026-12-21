import re

text = "first name: Ada"

# In verbose mode, a plain space is ignored...
print(re.findall(r"first name", text, flags=re.X))
# ...so escape it, put it in a class, or use \s.
print(re.findall(r"first\ name", text, flags=re.X))
print(re.findall(r"first[ ]name", text, flags=re.X))
print(re.findall(r"first \s name", text, flags=re.X))
