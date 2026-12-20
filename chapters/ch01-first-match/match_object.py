import re

text = "The cat sat on the mat."
match = re.search("cat", text)

print("Matched text:", match.group())
print("Starts at:   ", match.start())
print("Ends at:     ", match.end())
print("Span:        ", match.span())
print("Slice check: ", text[4:7])
