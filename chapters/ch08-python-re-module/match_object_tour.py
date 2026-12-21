import re

m = re.search(r"(?P<key>\w+)=(?P<value>\w+)", "  colour=blue  ")

print(repr(m.string))         # the text that was searched
print(m.re.pattern)           # the pattern used
print(m.lastgroup)            # name of the last group that matched
print(m.expand(r"\g<value> is the \g<key>"))  # fill a template from the groups
print(m.start("value"), m.end("value"))
