import csv
import re

from step2_names import tidy_name
from step3_dates import to_iso
from step4_money import parse_amount
from step5_extract import QTY


def clean_phone(raw: str) -> str:
    digits = re.sub(r"[^\d+]", "", raw)
    return digits if re.fullmatch(r"\+?\d{7,15}", digits) else ""


def clean_row(row: dict[str, str]) -> dict[str, object]:
    amount = parse_amount(row["amount"]) or (None, None)
    item = QTY.search(row["notes"])
    return {
        "name": tidy_name(row["name"]),
        "date": to_iso(row["date"]),
        "amount": amount[0],
        "currency": amount[1],
        "phone": clean_phone(row["phone"]),
        "qty": int(item["qty"]) if item else None,
        "item": item["item"].title() if item else None,
    }


with open("orders_raw.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        r = clean_row(row)
        amount = f"{r['amount']:.2f} {r['currency'] or '???'}"
        print(f"{r['name']:17} {r['date']} {amount:>11} {r['phone']:>13} {r['qty'] or '-'} {r['item'] or ''}")
