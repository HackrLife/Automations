"""Contact form helper: tidy each message, save it in one place and write a note about it.

  python contact_form.py                   uses the practice messages in sample/dogs.csv
  python contact_form.py my_messages.csv   uses your own file, with columns called name, email and message

It saves two files next to the one it reads: _book.csv and _to_check.csv.
Needs Python 3.9 or later and nothing else.
"""
import csv
import sys
from pathlib import Path


def read_file(name):
    with open(name, encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


def save_file(name, rows):
    if len(rows) == 0:
        print("Nothing to save in", name)
        return
    with open(name, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


def tidy(row):
    return {
        "name": row["name"].strip(),
        "email": row["email"].strip().lower(),
        "message": row["message"].strip(),
    }


def can_reply(row):
    return "@" in row["email"] and row["message"] != ""


def write_note(row):
    return f'New message from {row["name"]}: "{row["message"]}" Reply to {row["email"]}'


def sort_messages(rows):
    book = []
    to_check = []
    seen = []
    repeats = 0
    for row in rows:
        row = tidy(row)
        ticket = row["email"] + " " + row["message"]
        if ticket in seen:
            repeats = repeats + 1
        else:
            seen.append(ticket)
            if can_reply(row):
                book.append(row)
            else:
                to_check.append(row)
    return book, to_check, repeats


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else here / "sample" / "dogs.csv"
    rows = read_file(source)
    book, to_check, repeats = sort_messages(rows)
    if len(sys.argv) > 1:
        save_file(source.with_name(f"{source.stem}_book.csv"), book)
        save_file(source.with_name(f"{source.stem}_to_check.csv"), to_check)
    print(f"{len(rows)} in, {len(book)} in the book, {len(to_check)} to check, {repeats} repeated")
    for row in book:
        print(write_note(row))
