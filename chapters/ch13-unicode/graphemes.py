import regex

text = "é 👍🏽 👨‍👩‍👧 🇮🇳"

print(len(text), "code points")
print(regex.findall(r"\X", text.replace(" ", "")))   # \X = one user-perceived character
print(len(regex.findall(r"\X", text.replace(" ", ""))), "graphemes")
