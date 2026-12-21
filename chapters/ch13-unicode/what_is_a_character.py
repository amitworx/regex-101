import unicodedata

for text in ["A", "é", "é", "😀", "👍🏽", "👨‍👩‍👧"]:
    points = " ".join(f"U+{ord(c):04X}" for c in text)
    print(f"code points={len(text)}  utf-8 bytes={len(text.encode()):2}  {text}  [{points}]")

print(unicodedata.name("é"), "|", unicodedata.name("́"))
