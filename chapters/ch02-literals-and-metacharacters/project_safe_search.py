import re


def highlight(text: str, term: str) -> str:
    """Wrap every case-insensitive occurrence of term in [[ ]]."""
    pattern = re.escape(term)
    return re.sub(pattern, lambda m: f"[[{m.group()}]]", text, flags=re.IGNORECASE)


notes = "Prices: $9.99 for C++ basics, $19.99 for c++ templates. Q&A? Yes."

for term in ["c++", "$9.99", "q&a?", "."]:
    print(f"{term!r:>8} -> {highlight(notes, term)}")
