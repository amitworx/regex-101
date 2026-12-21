import re
import unicodedata


def slugify(title: str) -> str:
    # 1. Split accented letters into base letter + accent mark (NFKD).
    text = unicodedata.normalize("NFKD", title)
    # 2. Drop the accent marks (Unicode category Mn, "nonspacing mark").
    text = "".join(c for c in text if unicodedata.category(c) != "Mn")
    # 3. Lowercase, then turn every run of non-word characters into one hyphen.
    text = re.sub(r"[\W_]+", "-", text.lower())
    # 4. Trim hyphens from the ends.
    return text.strip("-")


for title in ["Crème Brûlée: A Recipe!", "  Hello,   World  ", "Ünïcödé & Ümläuts",
              "Ελληνικά Νέα", "東京 2026"]:
    print(f"{title!r:28} -> {slugify(title)}")
