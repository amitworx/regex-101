import re

user_input = "C++ (2nd ed.)"
print(re.escape(user_input))

text = "I am reading C++ (2nd ed.) and C# (3rd ed.)."
pattern = re.escape(user_input)
print(re.search(pattern, text).group())
