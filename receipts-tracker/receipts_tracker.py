"""Receipt helper: reads the supplier, the date and the total from each receipt and makes one tidy list.

  python receipts_tracker.py                  uses a made-up month of receipts in sample/november.txt
  python receipts_tracker.py my-receipts.txt  uses your own, with a line of five dashes between receipts

It saves the list as expenses.csv, which opens in any spreadsheet.
The supplier must be on the first line of each receipt. Dates are read with the day first, as in 02/11/2026.
Needs Python 3.9 or later and nothing else.
"""
import csv
import sys
from datetime import datetime
from pathlib import Path

DATE_WORDS = ["date", "invoice date", "order date"]
TOTAL_WORDS = ["total", "amount paid", "amount due"]
DATE_SHAPES = ["%d/%m/%Y", "%d %b %Y", "%d %B %Y", "%Y-%m-%d"]


def read_receipts(name):
    with open(name, encoding="utf-8-sig") as file:
        text = file.read()
    return text.strip().split("\n-----\n")


def find_line(receipt, words):
    for line in receipt.split("\n"):
        for word in words:
            if line.lower().startswith(word):
                return line
    return ""


def read_date(line):
    text = line.split(":")[-1].strip()
    for shape in DATE_SHAPES:
        try:
            return str(datetime.strptime(text, shape).date())
        except ValueError:
            pass
    return ""


def read_money(line):
    text = line.split("$")[-1].replace(",", "")
    try:
        return float(text)
    except ValueError:
        return 0


def read_receipt(receipt):
    total_line = find_line(receipt, TOTAL_WORDS)
    row = {
        "date": read_date(find_line(receipt, DATE_WORDS)),
        "supplier": receipt.split("\n")[0],
        "total": read_money(total_line),
        "check": "",
    }
    if row["total"] == 0:
        row["check"] = "no total found"
    elif "US$" in total_line:
        row["check"] = "in US dollars"
    elif row["date"] == "":
        row["check"] = "no date found"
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
        if row["check"] == "":
            spent = spent + row["total"]
        else:
            to_check.append(f"{row['supplier']} ({row['check']})")
    lines = [f"Receipts: {len(rows)}", f"Spent: ${spent:,.2f}", f"To check: {len(to_check)}"]
    for problem in to_check:
        lines.append(f"  {problem}")
    return "\n".join(lines)


def save_list(rows, name):
    with open(name, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["date", "supplier", "total", "check"])
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    source = sys.argv[1] if len(sys.argv) > 1 else here / "sample" / "november.txt"
    found = make_list(read_receipts(source))
    save_list(found, "expenses.csv")
    print(write_summary(found))
    print("Saved the list as expenses.csv")
