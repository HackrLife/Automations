# Turn my receipts into one list

The fill-in-the-boxes version of the [receipts lesson](https://github.com/HackrLife/Automations/blob/main/receipts-tracker/learn.md). **You don't need to read or change any code.**

1. Choose **Runtime**, then **Run all** to see it work on a made-up month of receipts.
2. Change the box to use your own, and run it again.

The first time, Colab warns that the notebook was not written by Google. It says this about every notebook opened from GitHub. Click **Run anyway** if you are happy to go on. You can read the code first with **Show code**.

**It is free.** It doesn't use AI, and your receipts stay in your own Colab session.

**To use your own receipts,** paste the text of each one into a plain text file, such as one made in Notepad or TextEdit. Put a line of five dashes, `-----`, between receipts. Each one needs three things:

- the supplier on the first line
- a line that starts with **Date**, **Invoice date** or **Order date**, then a colon
- a line that starts with **Total**, **Amount paid** or **Amount due**, with a dollar sign

Dates are read with the day first, so 02/11/2026 is 2 November.

```python form Your receipts
receipts_from = "Made-up receipts"  #@param ["Made-up receipts", "My own text file"]
```

```python form Make my list
import csv
import re
from datetime import datetime

DATE_WORDS = ["date", "invoice date", "order date"]
TOTAL_WORDS = ["total", "amount paid", "amount due"]
DATE_SHAPES = ["%d/%m/%Y", "%d %b %Y", "%d %B %Y", "%Y-%m-%d"]

# insert: find_line, read_date, read_money, read_receipt, make_list, write_summary, save_list


PRACTICE = """{{practice}}"""

if receipts_from == "My own text file":
    from google.colab import files
    text = next(iter(files.upload().values())).decode("utf-8-sig").replace("\r", "")
else:
    text = PRACTICE

rows = make_list([receipt.strip() for receipt in re.split(r"\n-{5,}\n", text.strip())])
for row in rows:
    mark = "✅" if row["check"] == "" else "✋"
    print(f"{mark} {row['date'] or 'no date   '}  {row['supplier']}: {row['total']:,.2f}  {row['check']}")
print()
print(write_summary(rows))
save_list(rows, "expenses.csv")
print("\nYour list is saved as expenses.csv. To download it, click the folder on the left.")
```
