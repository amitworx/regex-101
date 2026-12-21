import re

# Step 1: normalise. Step 2: validate the clean value. Much easier than one huge pattern.
def normalise_phone(raw: str) -> str | None:
    digits = re.sub(r"[\s().-]", "", raw)        # drop common separators
    if re.fullmatch(r"\+?\d{7,15}", digits):     # E.164 allows at most 15 digits
        return digits
    return None


for raw in ["+44 20 7946 0958", "(555) 867-5309", "555.0199", "call me", "12", "+1 555 867 5309 ext 9"]:
    print(f"{raw:24} -> {normalise_phone(raw)}")
