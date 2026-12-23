# Turn my receipts into one list

The fill-in-the-boxes version of the [receipts lesson](https://github.com/HackrLife/Automations/blob/main/receipts-tracker/learn.md). **You don't need to read or change any code.**

1. Choose **Runtime**, then **Run all** to see it work on made-up receipts.
2. Change the box to use your own, and run it again.

The first time, Colab warns that the notebook was not written by Google. It says this about every notebook opened from GitHub. Click **Run anyway** if you are happy to go on. You can read the code first with **Show code**.

**It is free.** It doesn't use AI, and your receipts stay in your own Colab session.

**To use your own receipts,** type or paste them into a plain text file, such as one made in Notepad or TextEdit. Leave one empty line between receipts, and none inside a receipt. Each one needs three things:

- the shop on the first line
- a line that starts with **Date**
- a line that starts with **Total**

```python form Your receipts
receipts_from = "Made-up receipts"  #@param ["Made-up receipts", "My own text file"]
```

```python form Make my list
import csv
import re

# insert: find_line, last_word, read_money, read_receipt, make_list, write_summary, save_list


PRACTICE = """{{practice}}"""

if receipts_from == "My own text file":
    from google.colab import files
    text = next(iter(files.upload().values())).decode("utf-8-sig").replace("\r", "")
else:
    text = PRACTICE

rows = make_list([receipt.strip() for receipt in re.split(r"\n\s*\n", text.strip())])
for row in rows:
    if row["status"] == "ok":
        print(f"✅ {row['date']}  {row['shop']}: {row['total']:,.2f}")
    else:
        print(f"✋ {row['shop']}: I could not find a date and a total")
print()
print(write_summary(rows))
save_list(rows, "expenses.csv")
print("\nYour list is saved as expenses.csv. To download it, click the folder on the left.")
```
