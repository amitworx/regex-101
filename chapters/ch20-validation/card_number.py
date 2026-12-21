import re


def luhn_ok(digits: str) -> bool:
    """The Luhn checksum used by payment cards."""
    total = 0
    for i, ch in enumerate(reversed(digits)):
        n = int(ch)
        if i % 2 == 1:
            n = n * 2 - 9 if n > 4 else n * 2
        total += n
    return total % 10 == 0


def valid_card(raw: str) -> bool:
    digits = re.sub(r"[ -]", "", raw)
    return re.fullmatch(r"\d{12,19}", digits) is not None and luhn_ok(digits)


for raw in ["4111 1111 1111 1111", "4111-1111-1111-1112", "1234", "5555 5555 5555 4444"]:
    print(f"{raw:21} {valid_card(raw)}")
