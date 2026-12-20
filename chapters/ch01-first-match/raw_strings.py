# In a normal string, Python turns \b into a backspace character.
normal = "\bcat"
raw = r"\bcat"

print(len(normal), repr(normal))
print(len(raw), repr(raw))
