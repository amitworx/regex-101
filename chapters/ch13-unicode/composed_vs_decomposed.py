import re
import unicodedata

composed = "café"      # é as ONE code point
decomposed = "café"   # e + COMBINING ACUTE ACCENT

print(composed == decomposed, len(composed), len(decomposed))
print(re.findall(r"caf.$", composed), re.findall(r"caf.$", decomposed))

nfc = unicodedata.normalize("NFC", decomposed)
print(nfc == composed, re.findall(r"caf.$", nfc))
