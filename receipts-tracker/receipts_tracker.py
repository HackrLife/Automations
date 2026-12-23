"""Receipt helper: reads the shop, the date and the total from each receipt and makes one tidy list.

  python receipts_tracker.py                  uses the practice receipts in sample/painter.txt
  python receipts_tracker.py my-receipts.txt  uses your own, with an empty line between receipts

It saves the list as expenses.csv, which opens in any spreadsheet.
Each receipt needs the shop on its first line, a line that starts with Date and a line that starts with Total.
Needs Python 3.9 or later and nothing else.
"""
import csv
import sys
from pathlib import Path


def read_receipts(name):
    with open(name, encoding="utf-8-sig") as file:
        text = file.read()
    return text.strip().split("\n\n")


def find_line(receipt, word):
    for line in receipt.split("\n"):
        if line.lower().startswith(word):
            return line
    return ""


def last_word(line):
    words = line.split()
    if len(words) == 0:
        return ""
    return words[-1]


def read_money(text):
    text = text.replace("$", "").replace(",", "")
    try:
        return float(text)
    except ValueError:
        return 0


def read_receipt(receipt):
    row = {
        "date": last_word(find_line(receipt, "date")),
        "shop": receipt.split("\n")[0],
        "total": read_money(last_word(find_line(receipt, "total"))),
        "status": "ok",
    }
    if row["total"] == 0 or row["date"] == "":
        row["status"] = "check"
    return row


def make_list(receipts):
    rows = []
    for receipt in receipts:
        rows.append(read_receipt(receipt))
    return rows


def write_summary(rows):
    spent = 0
    to_check = []
    for row in rows:
        if row["status"] == "ok":
            spent = spent + row["total"]
        else:
            to_check.append(row["shop"])
    lines = [f"Receipts: {len(rows)}", f"Spent: {spent:,.2f}"]
    for shop in to_check:
        lines.append(f"Please check: {shop}")
    return "\n".join(lines)


def save_list(rows, name):
    with open(name, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["date", "shop", "total", "status"])
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    source = sys.argv[1] if len(sys.argv) > 1 else here / "sample" / "painter.txt"
    found = make_list(read_receipts(source))
    save_list(found, "expenses.csv")
    print(write_summary(found))
    print("Saved the list as expenses.csv")
