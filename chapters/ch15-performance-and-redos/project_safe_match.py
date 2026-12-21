import regex

MAX_INPUT = 10_000


def safe_search(pattern: str, text: str, timeout: float = 0.2):
    """Search with an input size limit and a time limit. Returns a match, None, or raises."""
    if len(text) > MAX_INPUT:
        raise ValueError(f"input too long ({len(text)} > {MAX_INPUT} characters)")
    try:
        return regex.search(pattern, text, timeout=timeout)
    except TimeoutError:
        raise ValueError("pattern took too long; it may be vulnerable to ReDoS") from None


for pattern, text in [
    (r"\d{4}-\d{2}-\d{2}", "due 2026-12-21"),
    (r"^(a|aa)+$", "a" * 40 + "b"),           # a classic ReDoS shape
    (r"\w+", "x" * 20_000),
]:
    try:
        m = safe_search(pattern, text)
        print("ok:", m.group() if m else None)
    except ValueError as err:
        print("refused:", err)
