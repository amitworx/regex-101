import re

QTY = re.compile(r"(?:qty\s*:?\s*)?(?P<qty>\d+)\s*x\s*(?P<item>[a-z]+)", re.IGNORECASE)


if __name__ == "__main__":
    for note in ["Qty: 3 x Widget", "qty 10 x gadget  ", "2x Sprocket", "Qty:1 x Widget", "no quantity given"]:
        m = QTY.search(note)
        print(f"{note!r:22} -> {(int(m['qty']), m['item'].title()) if m else None}")
