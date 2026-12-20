import re

print(re.findall(r"[^aeiou ]", "hello world"))   # not a vowel and not a space
print(re.findall(r"q[^u]", "Iraq, quiz, qatar, qi"))
