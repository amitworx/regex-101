"""A teaching-sized backtracking regex engine.

Supports: literal characters, . (any), [^x] (any but x), and the quantifiers
* (greedy) and *? (lazy) on a single item. That's enough to watch backtracking.
"""


def parse(pattern: str) -> list[tuple[str, str, str]]:
    """Turn the pattern into a list of (kind, value, quantifier) items."""
    items, i = [], 0
    while i < len(pattern):
        if pattern.startswith("[^", i):
            kind, value, i = "not", pattern[i + 2], i + 4
        elif pattern[i] == ".":
            kind, value, i = "any", "", i + 1
        else:
            kind, value, i = "lit", pattern[i], i + 1
        quant = ""
        if pattern.startswith("*?", i):
            quant, i = "*?", i + 2
        elif pattern.startswith("*", i):
            quant, i = "*", i + 1
        items.append((kind, value, quant))
    return items


def fits(item: tuple[str, str, str], ch: str) -> bool:
    kind, value, _ = item
    return kind == "any" or (kind == "lit" and ch == value) or (kind == "not" and ch != value)
