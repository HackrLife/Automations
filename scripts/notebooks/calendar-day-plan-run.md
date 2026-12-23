# Write my day

The fill-in-the-boxes version of the [calendar lesson](https://github.com/HackrLife/Automations/blob/main/calendar-day-plan/learn.md). **You don't need to read or change any code.**

1. Choose **Runtime**, then **Run all** to see it work on a made-up calendar.
2. Change the boxes to use your own day, and run it again.

The first time, Colab warns that the notebook was not written by Google. It says this about every notebook opened from GitHub. Click **Run anyway** if you are happy to go on. You can read the code first with **Show code**.

**It is free.** It doesn't use AI, it doesn't read your real calendar, and what you type stays in your own Colab session.

```python form Your day
calendar_from = "Made-up calendar"  #@param ["Made-up calendar", "I will type my day here", "My own file"]
#@markdown Only for **I will type my day here**: put a `|` between things. Write each one as start, end, what, where. Leave start and end empty for something that lasts all day.
my_day = "09:00, 10:00, Dentist, High Street | 13:00, 14:00, Lunch with Sam, Corner Cafe | , , Post the parcel,"  #@param {type:"string"}
#@markdown Only for **My own file**: a CSV file with `date,start,end,what,where` on the first line. Write dates as 2027-01-15 and times as 09:00.
which_day = "today"  #@param {type:"string"}
time_zone = "Australia/Sydney"  #@param {type:"string"}
```

```python form Write my day
import csv
import io
from datetime import datetime
from zoneinfo import ZoneInfo

# insert: pick_day, start_time, put_in_order, write_line, write_plan


PRACTICE = """{{practice}}"""

day = str(datetime.now(ZoneInfo(time_zone)).date()) if which_day.strip().lower() == "today" else which_day.strip()
if calendar_from == "My own file":
    from google.colab import files
    text = next(iter(files.upload().values())).decode("utf-8-sig")
    rows = list(csv.DictReader(io.StringIO(text)))
    missing = [label for label in ("date", "start", "end", "what", "where") if not rows or label not in rows[0]]
    if missing:
        raise SystemExit(f"Your file needs these labels on its first line: {missing}")
    rows = [{label: (row[label] or "").strip() for label in ("date", "start", "end", "what", "where")} for row in rows]
elif calendar_from == "I will type my day here":
    rows = []
    for thing in my_day.split("|"):
        parts = [part.strip() for part in thing.split(",", 3)] + ["", "", "", ""]
        rows.append({"date": day, "start": parts[0], "end": parts[1], "what": parts[2], "where": parts[3]})
else:
    rows = list(csv.DictReader(io.StringIO(PRACTICE)))
    day = "2026-11-09"
    print("The made-up calendar is for Monday 9 November 2026.\n")

odd = [row["what"] for row in rows if row["start"] and len(row["start"]) != 5]
if odd:
    print("✋ Write these times with four digits, such as 09:00, or the order may be wrong:", ", ".join(odd), "\n")
print(write_plan(rows, day))
```
