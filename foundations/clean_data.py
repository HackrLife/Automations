"""Clean a table of data. Chapter 3 explains the ideas. You can run this without being able to write it.

  python clean_data.py                     cleans data/orders_messy.csv
  python clean_data.py my_file.csv         cleans your own file, using the RULES below

Needs Python 3.9 or later and nothing else.
"""
import csv
import sys
from datetime import datetime
from pathlib import Path

RULES = {
    "id_column": "order_id",
    "date_columns": ["order_date"],
    "name_columns": ["customer", "product"],
    "number_columns": ["quantity", "unit_price"],
    "yes_no_columns": ["paid"],
    "must_have": ["order_id", "order_date", "customer", "product", "quantity", "unit_price"],
    "limits": {"quantity": (1, 500), "unit_price": (1, 200)},
    "same_thing": {"Hse Blend": "House Blend"},
}
DATE_FORMATS = ["%Y-%m-%d", "%d/%m/%Y", "%d %b %Y"]


def tidy_text(value):
    return " ".join(str(value).split())


def tidy_name(value, same_thing):
    name = " ".join(word.capitalize() for word in tidy_text(value).split())
    return same_thing.get(name, name)


def read_date(value):
    for date_format in DATE_FORMATS:
        try:
            return datetime.strptime(tidy_text(value), date_format).strftime("%Y-%m-%d")
        except ValueError:
            continue
    raise ValueError(f"'{value}' is not a date")


def read_number(value):
    text = tidy_text(value).replace("$", "").replace(",", "")
    try:
        number = float(text)
    except ValueError:
        raise ValueError(f"'{value}' is not a number")
    return int(number) if number.is_integer() else number


def read_yes_no(value):
    answer = tidy_text(value).lower()
    if answer in ("yes", "y", "true", "paid"):
        return "yes"
    if answer in ("no", "n", "false", "unpaid"):
        return "no"
    raise ValueError(f"'{value}' is not a yes or a no")


def clean_row(row, rules):
    clean, reasons = {}, []
    for column, value in row.items():
        value = tidy_text(value)
        if value == "":
            clean[column] = ""
            if column in rules["must_have"]:
                reasons.append(f"{column} is missing")
            continue
        try:
            if column in rules["date_columns"]:
                value = read_date(value)
            elif column in rules["number_columns"]:
                value = read_number(value)
                low, high = rules["limits"].get(column, (float("-inf"), float("inf")))
                if not low <= value <= high:
                    reasons.append(f"{column} is {value}, outside {low} to {high}")
            elif column in rules["yes_no_columns"]:
                value = read_yes_no(value)
            elif column in rules["name_columns"]:
                value = tidy_name(value, rules["same_thing"])
        except ValueError as problem:
            reasons.append(f"{column}: {problem}")
        clean[column] = value
    return clean, reasons


def clean_table(rows, rules=RULES):
    cleaned = [clean_row(row, rules) for row in rows]
    unique, repeats = [], 0
    for item in cleaned:
        if item in unique:
            repeats += 1
        else:
            unique.append(item)
    ids = [row[rules["id_column"]] for row, _ in unique]
    good, to_check = [], []
    for row, reasons in unique:
        row_id = row[rules["id_column"]]
        if row_id != "" and ids.count(row_id) > 1:
            reasons = reasons + [f"{rules['id_column']} {row_id} appears with different details"]
        if reasons:
            to_check.append({**row, "why": "; ".join(reasons)})
        else:
            good.append(row)
    return good, to_check, repeats


def read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


def write_csv(path, rows):
    if not rows:
        return
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else here / "data" / "orders_messy.csv"
    rows = read_csv(source)
    good, to_check, repeats = clean_table(rows)
    name = source.stem.replace("_messy", "")
    write_csv(source.with_name(f"{name}_clean.csv"), good)
    write_csv(source.with_name(f"{name}_to_check.csv"), to_check)
    print(f"{len(rows)} rows in, {repeats} repeated, {len(good)} ready to use, {len(to_check)} to check by hand")
    for row in to_check:
        print(f"  {row[RULES['id_column']]}: {row['why']}")
