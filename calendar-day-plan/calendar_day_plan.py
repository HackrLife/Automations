"""Morning helper: picks today out of a calendar, puts it in time order and writes a short list.

  python calendar_day_plan.py                          uses the practice calendar in sample/plumber.csv for 9 November 2026
  python calendar_day_plan.py my_calendar.csv          uses your own file and today's date
  python calendar_day_plan.py my_calendar.csv 2027-01-15

The file needs columns called date, start, end, what and where. Write dates as 2027-01-15 and times as 09:00.
Leave start and end empty for something that lasts all day. Needs Python 3.9 or later and nothing else.
"""
import csv
import sys
from datetime import date
from pathlib import Path


def read_file(name):
    with open(name, encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


def pick_day(rows, today):
    mine = []
    for row in rows:
        if row["date"] == today:
            mine.append(row)
    return mine


def start_time(row):
    return row["start"]


def put_in_order(rows):
    return sorted(rows, key=start_time)


def write_line(row):
    if row["start"] == "":
        when = "All day"
    else:
        when = row["start"] + " to " + row["end"]
    line = when + ": " + row["what"]
    if row["where"] != "":
        line = line + " (" + row["where"] + ")"
    return line


def write_plan(rows, today):
    mine = put_in_order(pick_day(rows, today))
    if len(mine) == 0:
        return "Good morning. There is nothing in the calendar today."
    lines = [f"Good morning. Things today: {len(mine)}"]
    for row in mine:
        lines.append("- " + write_line(row))
    return "\n".join(lines)


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    if len(sys.argv) > 1:
        source = sys.argv[1]
        today = sys.argv[2] if len(sys.argv) > 2 else str(date.today())
    else:
        source, today = here / "sample" / "plumber.csv", "2026-11-09"
    print(write_plan(read_file(source), today))
