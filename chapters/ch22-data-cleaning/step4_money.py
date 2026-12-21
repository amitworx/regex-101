import re

AMOUNT = re.compile(r"""
    (?P<before> [$£€] | USD | GBP | EUR )? \s*
    (?P<number> \d{1,3}(?:[.,\s]\d{3})* (?:[.,]\d{1,2})? | \d+ (?:[.,]\d{1,2})? )
    \s* (?P<after> [$£€] )?
""", re.VERBOSE)

SYMBOLS = {"$": "USD", "£": "GBP", "€": "EUR"}


def parse_amount(raw: str) -> tuple[float, str | None] | None:
    m = AMOUNT.fullmatch(raw.strip())
    if not m:
        return None
    number = m["number"]
    # The LAST separator followed by 1-2 digits is the decimal point; others group thousands.
    number = re.sub(r"[.,\s](?=\d{3}(?:\D|$))", "", number).replace(",", ".")
    currency = m["before"] or m["after"]
    return float(number), SYMBOLS.get(currency, currency)



if __name__ == "__main__":
    for raw in ["$1,250.00", "£80", "1.234,50 €", "USD 99.9", "45", "lots"]:
        print(f"{raw:11} -> {parse_amount(raw)}")
