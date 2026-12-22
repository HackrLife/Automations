# Clean your data

Part of [chapter 3](https://github.com/HackrLife/Automations/blob/main/foundations/03-cleaning-data.md) of the free course. **You don't need to read or change any code.**

1. Choose **Runtime**, then **Run all**. It cleans the practice file first.
2. To clean your own file, choose **My own file** below, fill in your column names and run it again. You will be asked to pick the file.

The first time, Colab warns that the notebook was not written by Google. It says this about every notebook opened from GitHub. Click **Run anyway** if you are happy to go on. You can read the code first with **Show code**.

It uses no AI and needs no keys. Your file is only read by your own copy of this notebook.

```python form Your settings
which_file = "Practice file"  #@param ["Practice file", "My own file"]
#@markdown **Which columns hold what?** Put commas between the names, spelled exactly as they are in your file.
id_column = "order_id"  #@param {type:"string"}
date_columns = "order_date"  #@param {type:"string"}
name_columns = "customer, product"  #@param {type:"string"}
number_columns = "quantity, unit_price"  #@param {type:"string"}
yes_no_columns = "paid"  #@param {type:"string"}
#@markdown **Which columns must never be empty?**
must_have = "order_id, order_date, customer, product, quantity, unit_price"  #@param {type:"string"}
#@markdown **What is the smallest and largest sensible number?** Write it like this: `quantity 1 to 500, unit_price 1 to 200`
limits = "quantity 1 to 500, unit_price 1 to 200"  #@param {type:"string"}
#@markdown **Different spellings of the same thing.** Write it like this: `Hse Blend = House Blend`
same_thing = "Hse Blend = House Blend"  #@param {type:"string"}
#@markdown **When a date looks like 03/11/2026, which comes first?**
date_order = "Day first"  #@param ["Day first", "Month first"]
```

```python form Run the cleaner
import csv
import io
from datetime import datetime
from pathlib import Path

# insert: RULES, DATE_FORMATS, tidy_text, tidy_name, read_date, read_number, read_yes_no, clean_row, clean_table, write_csv


PRACTICE = """{{practice}}"""


def names(text):
    return [name.strip() for name in text.split(",") if name.strip()]


if date_order == "Month first":
    DATE_FORMATS = ["%Y-%m-%d", "%m/%d/%Y", "%d %b %Y"]
rules = {
    "id_column": id_column.strip(),
    "date_columns": names(date_columns),
    "name_columns": names(name_columns),
    "number_columns": names(number_columns),
    "yes_no_columns": names(yes_no_columns),
    "must_have": names(must_have),
    "limits": {},
    "same_thing": {},
}
for item in names(limits):
    column, low, _, high = item.rsplit(" ", 3)
    rules["limits"][column] = (read_number(low), read_number(high))
for item in names(same_thing):
    wrong, right = item.split("=")
    rules["same_thing"][tidy_name(wrong, {})] = tidy_text(right)

if which_file == "My own file":
    from google.colab import files
    text = next(iter(files.upload().values())).decode("utf-8-sig")
else:
    text = PRACTICE
rows = list(csv.DictReader(io.StringIO(text)))

wanted = [rules["id_column"]] + [c for key in ("date_columns", "name_columns", "number_columns", "yes_no_columns", "must_have") for c in rules[key]]
missing = sorted({column for column in wanted if rows and column not in rows[0]})
if not rows:
    print("That file has no rows in it.")
elif missing:
    print("These columns are not in your file:", ", ".join(missing))
    print("Your file has:", ", ".join(rows[0]))
else:
    good, to_check, repeats = clean_table(rows, rules)
    print(f"{len(rows)} rows in, {repeats} repeated, {len(good)} ready to use, {len(to_check)} to check by hand")
    for row in to_check:
        print(f"  {row[rules['id_column']] or '(no id)'}: {row['why']}")
    write_csv("clean.csv", good)
    write_csv("to_check.csv", to_check)
    print("\nSaved as clean.csv and to_check.csv. Open the folder icon on the left to download them.")
```

Want to know how it works? Learn to write a small pipeline of your own in [chapter 5](https://github.com/HackrLife/Automations/blob/main/foundations/05-python-doing-the-work.md).
