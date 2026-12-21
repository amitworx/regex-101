import re

TOKEN = re.compile(r"""
    (?P<NUMBER>\d+(?:\.\d+)?)
  | (?P<NAME>[A-Za-z_]\w*)
  | (?P<OP>[+\-*/=()])
  | (?P<SPACE>\s+)
  | (?P<ERROR>.)
""", re.VERBOSE)


def tokenize(code: str) -> list[tuple[str, str]]:
    tokens = []
    for m in TOKEN.finditer(code):
        kind = m.lastgroup
        if kind == "SPACE":
            continue
        if kind == "ERROR":
            raise SyntaxError(f"unexpected {m.group()!r} at position {m.start()}")
        tokens.append((kind, m.group()))
    return tokens


print(tokenize("total = price * 1.2 + (tax - 3)"))
try:
    tokenize("x = 4 $ 2")
except SyntaxError as err:
    print("SyntaxError:", err)
