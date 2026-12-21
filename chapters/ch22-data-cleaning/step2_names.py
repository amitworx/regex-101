import re


def tidy_name(raw: str) -> str:
    name = re.sub(r"\s+", " ", raw).strip().lower()
    # Capitalise the first letter of each word, and after an apostrophe or hyphen.
    return re.sub(r"(^|[\s'-])(\w)", lambda m: m.group(1) + m.group(2).upper(), name)



if __name__ == "__main__":
    for raw in ["  ada   LOVELACE ", "GRACE hopper", "linus o'reilly", "jean-luc picard"]:
        print(f"{raw!r:20} -> {tidy_name(raw)}")
