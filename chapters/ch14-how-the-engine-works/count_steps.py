from tiny_backtracker import fits, parse


def search(pattern: str, text: str) -> tuple[str | None, int]:
    """Return (match, steps). A step is one attempt to match an item at a position."""
    items, steps = parse(pattern), 0

    def here(i, pos):
        nonlocal steps
        steps += 1
        if i == len(items):
            return pos
        item = items[i]
        if item[2] == "":
            return here(i + 1, pos + 1) if pos < len(text) and fits(item, text[pos]) else None
        run = pos
        while run < len(text) and fits(item, text[run]):
            run += 1
        order = range(run, pos - 1, -1) if item[2] == "*" else range(pos, run + 1)
        for end in order:
            if (r := here(i + 1, end)) is not None:
                return r
        return None

    for start in range(len(text) + 1):
        if (end := here(0, start)) is not None:
            return text[start:end], steps
    return None, steps


if __name__ == "__main__":
    text = 'say "hi" to "everyone" in the room please'
    for p in ['".*"', '".*?"', '"[^"]*"']:
        m, steps = search(p, text)
        print(f"{p:8} -> {m!r:26} steps={steps}")
