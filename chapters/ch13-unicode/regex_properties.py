import regex  # pip install regex (third-party, re-compatible)

text = "Ada Λόγος Мир 東京 42 ٤٢ 😀 Ünïcödé"

print(regex.findall(r"\p{L}+", text))           # letters in any script
print(regex.findall(r"\p{Lu}", text))            # uppercase letters
print(regex.findall(r"\p{Script=Greek}+", text))  # just Greek
print(regex.findall(r"\p{Han}+", text))          # Chinese characters
print(regex.findall(r"\p{Nd}+", text))           # decimal digits, any script
