# Use case 5: turn receipts into one tidy list

[Course home](../COURSE.md) · Back: [Use case 4](../reading-digest/learn.md)

**[Open this lesson in Colab](https://colab.research.google.com/github/HackrLife/Automations/blob/main/receipts-tracker/learn.ipynb)** and do it there. You press play, and it marks your answers.

**Time:** about an hour and a half · **Cost:** nothing · **Best after:** chapters 5 to 8

| Just want to use it? | |
| --- | --- |
| [Fill-in-the-boxes notebook](https://colab.research.google.com/github/HackrLife/Automations/blob/main/receipts-tracker/run.ipynb) | Paste your receipts and press run. No code |
| [Free n8n file](free-workflow.json) | Paste it into n8n and press run. No logins |

## The story

*This is the business need: who has a problem, and what it costs them.*

Priya is a freelance graphic designer in Sydney. She buys from printers, couriers, a coworking space and a few online services.

Every receipt arrives by email, and it stays there.

Every three months she has to send her figures to her bookkeeper. So she spends a Sunday opening emails. From each one she types three things into a spreadsheet: who she paid, the date and the total.

She misses some. If a business cost is missing from the list, she can't claim it.

Let's build her a helper. It will read the text of each receipt and make one row for it. It will add up the money. It will also tell her which receipts to look at herself.

Priya is made up, and so are all the suppliers. The job is real. A cafe owner has it, and so does a plumber, and so does someone who sells candles online.

This is a lesson about lists. It is not tax advice.

## Copy these three first

Before we ask a computer to do it, you do it. You only need your eyes and a pencil.

A receipt is loose text. A list is a table. To get from one to the other, we need three things from each receipt:

- **Supplier:** who was paid. It is on the first line.
- **Date:** the day on the receipt.
- **Total:** all the money, with the tax in it.

Real receipts use different words. One says `Total`. Another says `Amount paid`. They write dates in different ways too. One writes `02/11/2026`, and another writes `4 Nov 2026`.

You will also see `GST`. That is a sales tax in Australia, and it is 10 per cent. Other countries have VAT or sales tax. We want the total with GST in it. The `Subtotal` is the money before GST is added, so we leave it alone.

If something is missing or strange, we don't guess. We write the reason in a column called **Check?**, and a person looks at it.

In our tables we write every date as year, month, day. So 2 November 2026 is 2026-11-02.

### Example 1: Priya's design studio

Here are four receipts. A line of five dashes sits between them.

```
Northside Print Co
Tax invoice 10482
Date: 02/11/2026
500 business cards $86.00
Courier $12.50
Subtotal $98.50
GST $9.85
Total $108.35
-----
Pixelbay Stock Photos
Receipt PB-77310
Date: 4 Nov 2026
10 image pack, monthly plan US$29.00
Total US$29.00
-----
Harbour Coworking
Invoice HC-2291
Invoice date: 5 Nov 2026
Hot desk, 8 days at $38.50
GST included $28.00
Amount paid $308.00
-----
Cedar Office Supplies
Order 559120
Date: 09/11/2026
A3 paper, 2 reams $31.90
USB-C hub $64.95
Total $96.85
```

| Supplier | Date | Total | Check? |
| --- | --- | --- | --- |
| Northside Print Co | 2026-11-02 | 108.35 | |
| Pixelbay Stock Photos | 2026-11-04 | 29.00 | in US dollars |
| Harbour Coworking | 2026-11-05 | 308.00 | |
| Cedar Office Supplies | 2026-11-09 | 96.85 | |

**Sum:** 108.35 + 308.00 + 96.85 = **513.20**. One to check.

We left Pixelbay out of the sum. Its bill is in US dollars. It has to be changed into Australian dollars first. Priya can find the right amount on her card statement.

### Example 2: a cafe

```
Eastline Coffee Roasters
Tax invoice 30917
Date: 02/11/2026
House blend, 12 kg at $34.00
Delivery $15.00
Total $423.00
-----
Fresh Fields Produce
Invoice F-8820
Date: 3 Nov 2026
Avocados, 3 trays $87.00
Spinach, 4 kg $38.00
Tomatoes, 2 boxes $46.50
Total $171.50
-----
Metro Dairy
Weekly milk account
Date: 06/11/2026
Your invoice is attached as a PDF
Please pay within 7 days
-----
CleanPro Hygiene
Invoice 4471
Date: 09/11/2026
Dishwasher detergent, 20 L $118.00
Sanitiser, 5 L $42.00
Subtotal $160.00
GST $16.00
Total $176.00
```

| Supplier | Date | Total | Check? |
| --- | --- | --- | --- |
| Eastline Coffee Roasters | 2026-11-02 | 423.00 | |
| Fresh Fields Produce | 2026-11-03 | 171.50 | |
| Metro Dairy | 2026-11-06 | none | no total found |
| CleanPro Hygiene | 2026-11-09 | 176.00 | |

**Sum:** 423.00 + 171.50 + 176.00 = **770.50**. One to check.

Metro Dairy put its total in the PDF. Somebody has to open the PDF to see it.

### Example 3: a plumber

```
Trade Pipe and Fittings
Tax invoice 88213
Date: 03/11/2026
Copper pipe, 4 lengths $212.00
Ball valves, 6 $89.70
Subtotal $301.70
GST $30.17
Total $331.87
-----
Westbrook Hot Water
Invoice WHW-1054
Invoice date: 5 Nov 2026
Electric hot water unit, 250 L $1,180.00
Subtotal $1,180.00
GST $118.00
Total $1,298.00
-----
Bayside Fuel
Receipt 0093
06/11/2026 14:22 Pump 4
Diesel, 52.10 L at $1.959
Total $102.06
-----
Handy Tool Hire
Hire agreement 7719
Date: 09/11/2026
Drain camera, 1 day $165.00
Damage cover $14.85
Total $179.85
```

| Supplier | Date | Total | Check? |
| --- | --- | --- | --- |
| Trade Pipe and Fittings | 2026-11-03 | 331.87 | |
| Westbrook Hot Water | 2026-11-05 | 1,298.00 | |
| Bayside Fuel | none | 102.06 | no date found |
| Handy Tool Hire | 2026-11-09 | 179.85 | |

**Sum:** 331.87 + 1,298.00 + 179.85 = **1,809.72**. One to check.

You may have spotted the date on the Bayside Fuel receipt. It is there, but its line does not start with the word `Date`. Our helper will look for that word, so it will miss this one. A person can see it.

### What was the same each time?

1. Read one receipt.
2. Copy the supplier from the first line.
3. Find the date and write it as year, month, day.
4. Find the total, and leave the subtotal alone.
5. If something is missing, or in other money, write why.
6. Add up the good ones.

That is all the helper will do. If you can do it with a pencil, you can teach a computer to do it.

### Example 4: a candle shop, and it's your turn

```
Amberlight Wax Supplies
Tax invoice 2210
Date: 02/11/2026
Soy wax, 20 kg $158.00
Cotton wicks, 500 $41.50
Subtotal $199.50
GST $19.95
Total $219.45
-----
Parcelway Shipping
Receipt 99120
Date: 4 Nov 2026
14 parcels, standard post
Amount paid $131.60
-----
Shopfront Cloud
Invoice SC-5521
Date: 05/11/2026
Basic plan, November US$32.00
Total US$32.00
-----
Glassworks Direct
Order G-1187
Date: 10/11/2026
Amber jars, 120 $264.00
Freight $28.50
Total $292.50
```

| Supplier | Date | Total | Check? |
| --- | --- | --- | --- |
| ______ | ______ | ______ | ______ |
| ______ | ______ | ______ | ______ |
| ______ | ______ | ______ | ______ |
| ______ | ______ | ______ | ______ |

What is the sum? Which one should a person check?

<details>
<summary>See the answer</summary>

| Supplier | Date | Total | Check? |
| --- | --- | --- | --- |
| Amberlight Wax Supplies | 2026-11-02 | 219.45 | |
| Parcelway Shipping | 2026-11-04 | 131.60 | |
| Shopfront Cloud | 2026-11-05 | 32.00 | in US dollars |
| Glassworks Direct | 2026-11-10 | 292.50 | |

219.45 + 131.60 + 292.50 = **643.55**. Check Shopfront Cloud, because its bill is in US dollars.
</details>

## What do we want to know?

*This is the problem, made small enough to solve.*

Use the five questions from [chapter 4](../foundations/04-plan-a-pipeline.md).

| Question | Priya's answer |
| --- | --- |
| 1. What goes in? | The text of her receipts, with five dashes between them |
| 2. What do we look for? | The supplier, the date and the total |
| 3. What do we add? | A reason to check, if something is missing or strange |
| 4. What comes out? | One list, one sum, and the names of the receipts to check |
| 5. When does it run? | When she presses run, before she writes to her bookkeeper |

Say it in one breath: **"Read my receipts, make one row for each, add up the money, and tell me which ones to look at myself."**

## Build the data

*This is what the helper will read.*

We need receipts. We start with the ones you just did on paper, because you already know the right answers.

**Run the first cell.** It makes five small files. Four of them are the studio, the cafe, the plumber and the candle shop. The fifth is called `november.txt`, and we will use it later.

<!-- setup
import csv
from datetime import datetime

FILES = {
    "studio.txt": """Northside Print Co
Tax invoice 10482
Date: 02/11/2026
500 business cards $86.00
Courier $12.50
Subtotal $98.50
GST $9.85
Total $108.35
-----
Pixelbay Stock Photos
Receipt PB-77310
Date: 4 Nov 2026
10 image pack, monthly plan US$29.00
Total US$29.00
-----
Harbour Coworking
Invoice HC-2291
Invoice date: 5 Nov 2026
Hot desk, 8 days at $38.50
GST included $28.00
Amount paid $308.00
-----
Cedar Office Supplies
Order 559120
Date: 09/11/2026
A3 paper, 2 reams $31.90
USB-C hub $64.95
Total $96.85
""",
    "cafe.txt": """Eastline Coffee Roasters
Tax invoice 30917
Date: 02/11/2026
House blend, 12 kg at $34.00
Delivery $15.00
Total $423.00
-----
Fresh Fields Produce
Invoice F-8820
Date: 3 Nov 2026
Avocados, 3 trays $87.00
Spinach, 4 kg $38.00
Tomatoes, 2 boxes $46.50
Total $171.50
-----
Metro Dairy
Weekly milk account
Date: 06/11/2026
Your invoice is attached as a PDF
Please pay within 7 days
-----
CleanPro Hygiene
Invoice 4471
Date: 09/11/2026
Dishwasher detergent, 20 L $118.00
Sanitiser, 5 L $42.00
Subtotal $160.00
GST $16.00
Total $176.00
""",
    "plumber.txt": """Trade Pipe and Fittings
Tax invoice 88213
Date: 03/11/2026
Copper pipe, 4 lengths $212.00
Ball valves, 6 $89.70
Subtotal $301.70
GST $30.17
Total $331.87
-----
Westbrook Hot Water
Invoice WHW-1054
Invoice date: 5 Nov 2026
Electric hot water unit, 250 L $1,180.00
Subtotal $1,180.00
GST $118.00
Total $1,298.00
-----
Bayside Fuel
Receipt 0093
06/11/2026 14:22 Pump 4
Diesel, 52.10 L at $1.959
Total $102.06
-----
Handy Tool Hire
Hire agreement 7719
Date: 09/11/2026
Drain camera, 1 day $165.00
Damage cover $14.85
Total $179.85
""",
    "candles.txt": """Amberlight Wax Supplies
Tax invoice 2210
Date: 02/11/2026
Soy wax, 20 kg $158.00
Cotton wicks, 500 $41.50
Subtotal $199.50
GST $19.95
Total $219.45
-----
Parcelway Shipping
Receipt 99120
Date: 4 Nov 2026
14 parcels, standard post
Amount paid $131.60
-----
Shopfront Cloud
Invoice SC-5521
Date: 05/11/2026
Basic plan, November US$32.00
Total US$32.00
-----
Glassworks Direct
Order G-1187
Date: 10/11/2026
Amber jars, 120 $264.00
Freight $28.50
Total $292.50
""",
}
FILES["november.txt"] = """Northside Print Co
Tax invoice 10482
Date: 02/11/2026
500 business cards $86.00
Courier $12.50
Subtotal $98.50
GST $9.85
Total $108.35
-----
Pixelbay Stock Photos
Receipt PB-77310
Date: 4 Nov 2026
10 image pack, monthly plan US$29.00
Total US$29.00
-----
Harbour Coworking
Invoice HC-2291
Invoice date: 5 Nov 2026
Hot desk, 8 days at $38.50
GST included $28.00
Amount paid $308.00
-----
Cedar Office Supplies
Order 559120
Date: 09/11/2026
A3 paper, 2 reams $31.90
USB-C hub $64.95
Total $96.85
-----
City Parking
Receipt 20418
Date: 10/11/2026
Parking, 3 hours $27.00
Amount paid $27.00
-----
Fontworks Library
Licence FL-3380
Date: 10 Nov 2026
Desktop licence, 1 user $79.00
Subtotal $79.00
GST $7.90
Total $86.90
-----
Brightlane Hosting
Invoice 71902
Date: 11/11/2026
Website hosting, November US$18.00
Total US$18.00
-----
Harbour Coworking
Invoice HC-2340
Invoice date: 12 Nov 2026
Meeting room, 2 hours $66.00
Amount paid $66.00
-----
Swift Courier
Consignment 440127
Date: 12/11/2026
Same day delivery, Surry Hills to Manly $38.40
TOTAL $38.40
Paid by card
-----
Northside Print Co
Tax invoice 10533
Date: 13/11/2026
A2 posters, 40 $212.00
Proof print $18.00
Subtotal $230.00
GST $23.00
Total $253.00
-----
Rail and Ferry Top Up
Receipt 6620931
13/11/2026 08:04
Card top up
Total $50.00
-----
Cedar Office Supplies
Order 560388
Date: 16/11/2026
Notebooks, 5 $34.75
Ink cartridge set $89.00
Total $123.75
-----
Clearline Phone
Bill 0044812
Date: 16 Nov 2026
Mobile plan, November $45.00
Amount paid $45.00
-----
Fern Street Cafe
Receipt 1182
Date: 17/11/2026
Client lunch, 2 people $58.50
Card surcharge $0.88
TOTAL $59.38
-----
Studio Insurance Services
Policy renewal
Date: 18/11/2026
Your schedule and tax invoice are attached
No action is needed today
-----
Pinboard Projects
Invoice PP-9014
Date: 18 Nov 2026
Team plan, 2 users $30.00
Subtotal $30.00
GST $3.00
Total $33.00
-----
Swift Courier
Consignment 441806
Date: 19/11/2026
Next day delivery, Parramatta $16.90
TOTAL $16.90
Paid by card
-----
Lumen Camera Hire
Hire agreement 3015
Date: 20/11/2026
Camera body, 2 days $184.00
50 mm lens, 2 days $56.00
Subtotal $240.00
GST $24.00
Total AUD $264.00
-----
Cedar Office Supplies
Order 561975
Date: 23/11/2026
Desk lamp $72.95
Total $72.95
-----
Northside Print Co
Tax invoice 10590
Date: 24/11/2026
Swing tags, 1,000 $148.00
Courier $12.50
Subtotal $160.50
GST $16.05
Total $176.55
-----
Harbour Coworking
Invoice HC-2388
Invoice date: 26 Nov 2026
Hot desk, 6 days $231.00
Amount paid $231.00
-----
Accountsbook Online
Invoice AB-60217
Date: 27 Nov 2026
Starter plan, November $35.00
Total AUD $35.00
-----
City Parking
Receipt 21177
Date: 27/11/2026
Parking, 2 hours $18.00
Amount paid $18.00
-----
Papertree Books
Order 88102
Date: 30/11/2026
Type design handbook $64.99
Postage $9.95
Total $74.94
"""
for name, text in FILES.items():
    with open(name, "w", encoding="utf-8") as file:
        file.write(text)


def check(name, test, hint):
    try:
        right = bool(test())
    except Exception:
        right = False
    print(f"{name}: correct" if right else f"{name}: not yet. {hint}")


print("Ready:", ", ".join(FILES))
-->

If Colab says it wasn't written by Google, click **Run anyway**. If it says **Too many sessions**, click **Manage sessions** and use the bin beside the old one.

## Set it up

*This is getting your tools out of the drawer.*

The first cell has already fetched two tools for you. `csv` writes lists that a spreadsheet can open. `datetime` reads dates.

Now give the helper its settings. There are three short lists. The first has words that come before a date. The second has words that come before a total. The third has the ways a date can be written. We call those ways **shapes**.

```python
DATE_WORDS = ["date", "invoice date", "order date"]
TOTAL_WORDS = ["total", "amount paid", "amount due"]
DATE_SHAPES = ["%d/%m/%Y", "%d %b %Y", "%d %B %Y", "%Y-%m-%d"]
print(len(DATE_WORDS), "date words,", len(TOTAL_WORDS), "total words and", len(DATE_SHAPES), "date shapes")
```

```text
3 date words, 3 total words and 4 date shapes
```

The shapes look odd at first. Each `%` and its letter stands for one part of a date:

| Code | What it means | Example |
| --- | --- | --- |
| `%d` | the day | 02 or 4 |
| `%m` | the month as a number | 11 |
| `%b` | the month as three letters | Nov |
| `%B` | the whole month name | November |
| `%Y` | the year | 2026 |

So `%d/%m/%Y` fits `02/11/2026`, and `%d %b %Y` fits `4 Nov 2026`.

## Write the commands

*This is telling the computer what to do, one small step at a time.*

### Step 1: split the receipts

The receipts are in one long piece of text. We need to cut it wherever there is a line of five dashes.

`.split()` does the cutting. In code, `\n` means "start a new line". So `"\n-----\n"` means a line with only five dashes on it.

```python
# 1. studio
print("Northside Print Co\n-----\nPixelbay Stock Photos".split("\n-----\n"))

# 2. cafe
print("Metro Dairy\n-----\nCleanPro Hygiene".split("\n-----\n"))

# 3. plumber
print("Bayside Fuel\n-----\nHandy Tool Hire".split("\n-----\n"))
```

```text
['Northside Print Co', 'Pixelbay Stock Photos']
['Metro Dairy', 'CleanPro Hygiene']
['Bayside Fuel', 'Handy Tool Hire']
```

Each time, one piece of text became a list of two.

Here is the tool that does it for a whole file. It opens the file, reads the text and cuts it up. `.strip()` takes away empty space at the start and the end.

```python
def read_receipts(name):
    with open(name, encoding="utf-8-sig") as file:
        text = file.read()
    return text.strip().split("\n-----\n")
```

Use it on all three files. Then print one whole receipt. The computer counts from 0, so `studio[0]` is the first one.

```python
# 1. studio
studio = read_receipts("studio.txt")
print("Studio:", len(studio), "receipts")

# 2. cafe
cafe = read_receipts("cafe.txt")
print("Cafe:", len(cafe), "receipts")

# 3. plumber
plumber = read_receipts("plumber.txt")
print("Plumber:", len(plumber), "receipts")

print()
print(studio[0])
```

```text
Studio: 4 receipts
Cafe: 4 receipts
Plumber: 4 receipts

Northside Print Co
Tax invoice 10482
Date: 02/11/2026
500 business cards $86.00
Courier $12.50
Subtotal $98.50
GST $9.85
Total $108.35
```

**Now you try.** Read `candles.txt` and call it `candles`.

```python exercise
candles = ...
```

<!-- check
check("Step 1", lambda: len(candles) == 4 and candles[0].startswith("Amberlight"), 'Write read_receipts("candles.txt")')
-->

<details>
<summary>See the answer</summary>

```python solution
candles = read_receipts("candles.txt")
```
</details>

### Step 2: find a line

To find the total, you looked down the receipt for a line that starts with `Total`. The computer can do that too.

`.lower()` makes all the letters small, so that `Total` and `TOTAL` look the same. `.startswith()` asks "does the line begin with this?" The answer is `True` or `False`.

```python
# 1. studio
print("Total $108.35".lower())
print("total $108.35".startswith("total"))
print("subtotal $98.50".startswith("total"))

# 2. cafe
print("Total $423.00".lower().startswith("total"))

# 3. plumber
print("Invoice date: 5 Nov 2026".lower().startswith("date"))
print("Invoice date: 5 Nov 2026".lower().startswith("invoice date"))
```

```text
total $108.35
True
False
True
False
True
```

Look at the subtotal. It says `False`, because `subtotal` begins with `sub`. That is how the helper leaves the subtotal alone.

Look at the plumber too. `Invoice date` does not start with `date`. That is why `invoice date` has its own place on our list.

This tool goes down the receipt one line at a time. On each line it tries every word in the list. It gives back the first line that fits. If no line fits, it gives back `""`, which is an empty piece of text.

```python
def find_line(receipt, words):
    for line in receipt.split("\n"):
        for word in words:
            if line.lower().startswith(word):
                return line
    return ""
```

Try it on three real receipts:

```python
# 1. studio: Harbour Coworking
print(find_line(studio[2], TOTAL_WORDS))

# 2. cafe: Eastline Coffee Roasters
print(find_line(cafe[0], DATE_WORDS))

# 3. plumber: Westbrook Hot Water
print(find_line(plumber[1], DATE_WORDS))
```

```text
Amount paid $308.00
Date: 02/11/2026
Invoice date: 5 Nov 2026
```

**Now you try.** Find the total line for Parcelway Shipping. It is `candles[1]`. Call the line `paid_line`.

```python exercise
paid_line = ...
```

<!-- check
check("Step 2", lambda: paid_line == "Amount paid $131.60", "Write find_line(candles[1], TOTAL_WORDS)")
-->

<details>
<summary>See the answer</summary>

```python solution
paid_line = find_line(candles[1], TOTAL_WORDS)
```
</details>

### Step 3: read the date

We want every date to look the same. Then a spreadsheet can put them in order.

`datetime.strptime` reads a date. You give it the text and the shape. Then `str(... .date())` writes the date as year, month, day.

```python
# 1. studio
print(str(datetime.strptime("02/11/2026", "%d/%m/%Y").date()))

# 2. cafe
print(str(datetime.strptime("3 Nov 2026", "%d %b %Y").date()))

# 3. plumber
print(str(datetime.strptime("09/11/2026", "%d/%m/%Y").date()))
```

```text
2026-11-02
2026-11-03
2026-11-09
```

We chose the right shape each time. The helper doesn't know which shape is right, so it tries them one after another.

If a shape doesn't fit, Python stops with an error. Three words help us with that:

- `try` means "try this shape".
- `except` means "if it does not fit, do this".
- `pass` means "do nothing, and carry on". So the helper goes to the next shape.

```python
def read_date(line):
    text = line.split(":")[-1].strip()
    for shape in DATE_SHAPES:
        try:
            return str(datetime.strptime(text, shape).date())
        except ValueError:
            pass
    return ""
```

The first line inside the tool cuts at the `:` and keeps the last part. So `Date: 4 Nov 2026` becomes `4 Nov 2026`. If no shape fits, the tool gives back `""`.

```python
# 1. studio
print(read_date("Date: 4 Nov 2026"))

# 2. cafe
print(read_date("Date: 06/11/2026"))

# 3. plumber
print(read_date("Invoice date: 5 Nov 2026"))
```

```text
2026-11-04
2026-11-06
2026-11-05
```

**Now you try.** Read the date for Glassworks Direct. It is `candles[3]`. First find the line with `DATE_WORDS`, then read the date from it. Call it `jar_date`.

```python exercise
jar_date = ...
```

<!-- check
check("Step 3", lambda: jar_date == "2026-11-10", "Write read_date(find_line(candles[3], DATE_WORDS))")
-->

<details>
<summary>See the answer</summary>

```python solution
jar_date = read_date(find_line(candles[3], DATE_WORDS))
```
</details>

### Step 4: read the money

The line says `Total $1,298.00`. We only want the number.

First we keep what comes after the dollar sign. Then we take the comma out. Then `float()` turns the text into a number that can be added up.

```python
# 1. studio: keep what is after the dollar sign
print("Total $108.35".split("$")[-1])

# 2. cafe: turn text into a number
print(float("423.00"))

# 3. plumber: take the comma out first
print(float("1,298.00".replace(",", "")))
```

```text
108.35
423.0
1298.0
```

The computer writes `423.0` where you would write `423.00`. It is the same amount of money.

This tool does all three jobs. If there is no number, it gives 0.

```python
def read_money(line):
    text = line.split("$")[-1].replace(",", "")
    try:
        return float(text)
    except ValueError:
        return 0
```

```python
# 1. studio: Harbour Coworking
print(read_money("Amount paid $308.00"))

# 2. cafe: Metro Dairy has no total line
print(read_money(find_line(cafe[2], TOTAL_WORDS)))

# 3. plumber: Westbrook Hot Water
print(read_money("Total $1,298.00"))
```

```text
308.0
0
1298.0
```

**Now you try.** Read the total for Amberlight Wax Supplies. It is `candles[0]`. Call it `wax_total`.

```python exercise
wax_total = ...
```

<!-- check
check("Step 4", lambda: wax_total == 219.45, "Write read_money(find_line(candles[0], TOTAL_WORDS))")
-->

<details>
<summary>See the answer</summary>

```python solution
wax_total = read_money(find_line(candles[0], TOTAL_WORDS))
```
</details>

### Step 5: make one row

Now we put the pieces together. The supplier is the easiest one, because it is on the first line. We cut the receipt into lines and take line 0.

```python
# 1. studio
print(studio[0].split("\n")[0])

# 2. cafe
print(cafe[2].split("\n")[0])

# 3. plumber
print(plumber[2].split("\n")[0])
```

```text
Northside Print Co
Metro Dairy
Bayside Fuel
```

The next tool makes a whole row. It fills in the date, the supplier and the total. Then it asks three questions, in this order:

1. Is the total 0? Write `no total found`.
2. Does the total line have `US$` in it? Write `in US dollars`.
3. Is the date empty? Write `no date found`.

`elif` means "if the last answer was no, ask this one". So each row gets one reason at most. If all is well, `check` stays empty.

```python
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
```

Try one good receipt and two that need a person:

```python
# 1. studio: Northside Print Co
print(read_receipt(studio[0]))

# 2. cafe: Metro Dairy
print(read_receipt(cafe[2]))

# 3. plumber: Bayside Fuel
print(read_receipt(plumber[2]))
```

```text
{'date': '2026-11-02', 'supplier': 'Northside Print Co', 'total': 108.35, 'check': ''}
{'date': '2026-11-06', 'supplier': 'Metro Dairy', 'total': 0, 'check': 'no total found'}
{'date': '', 'supplier': 'Bayside Fuel', 'total': 102.06, 'check': 'no date found'}
```

One receipt makes one row. This small tool does it for every receipt and puts the rows in a list.

```python
def make_list(receipts):
    rows = []
    for receipt in receipts:
        rows.append(read_receipt(receipt))
    return rows
```

```python
# 1. studio
studio_rows = make_list(studio)
for row in studio_rows:
    print(row)

# 2. cafe
cafe_rows = make_list(cafe)
print("Cafe:", len(cafe_rows), "rows")

# 3. plumber
plumber_rows = make_list(plumber)
print("Plumber:", len(plumber_rows), "rows")
```

```text
{'date': '2026-11-02', 'supplier': 'Northside Print Co', 'total': 108.35, 'check': ''}
{'date': '2026-11-04', 'supplier': 'Pixelbay Stock Photos', 'total': 29.0, 'check': 'in US dollars'}
{'date': '2026-11-05', 'supplier': 'Harbour Coworking', 'total': 308.0, 'check': ''}
{'date': '2026-11-09', 'supplier': 'Cedar Office Supplies', 'total': 96.85, 'check': ''}
Cafe: 4 rows
Plumber: 4 rows
```

Look at the four studio rows. Do they match the table you saw in Example 1?

**Now you try.** Make the rows for the candle shop. Call them `candle_rows`.

```python exercise
candle_rows = ...
```

<!-- check
check("Step 5", lambda: len(candle_rows) == 4 and candle_rows[2]["check"] == "in US dollars", "Write make_list(candles)")
-->

<details>
<summary>See the answer</summary>

```python solution
candle_rows = make_list(candles)
```
</details>

### Step 6: add it up

Here are the three sums you saw on paper. The `:,.2f` part tells Python how to write money. It puts a comma in the thousands, and keeps two numbers after the dot.

```python
# 1. studio
print(f"${108.35 + 308.00 + 96.85:,.2f}")

# 2. cafe
print(f"${423.00 + 171.50 + 176.00:,.2f}")

# 3. plumber
print(f"${331.87 + 1298.00 + 179.85:,.2f}")
```

```text
$513.20
$770.50
$1,809.72
```

The next tool looks at every row. If `check` is empty, it adds the money. If `check` has a reason in it, it leaves the money out and puts the name on a list for you.

```python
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
```

```python
# 1. studio
print(write_summary(studio_rows))
print()

# 2. cafe
print(write_summary(cafe_rows))
print()

# 3. plumber
print(write_summary(plumber_rows))
```

```text
Receipts: 4
Spent: $513.20
To check: 1
  Pixelbay Stock Photos (in US dollars)

Receipts: 4
Spent: $770.50
To check: 1
  Metro Dairy (no total found)

Receipts: 4
Spent: $1,809.72
To check: 1
  Bayside Fuel (no date found)
```

Priya also needs the list itself, to send to her bookkeeper. This tool saves the rows as a CSV file. Any spreadsheet can open it.

```python
def save_list(rows, name):
    with open(name, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["date", "supplier", "total", "check"])
        writer.writeheader()
        writer.writerows(rows)
```

```python
# 1. studio
save_list(studio_rows, "studio.csv")

# 2. cafe
save_list(cafe_rows, "cafe.csv")

# 3. plumber
save_list(plumber_rows, "plumber.csv")

with open("studio.csv", encoding="utf-8") as file:
    print(file.read().strip())
```

```text
date,supplier,total,check
2026-11-02,Northside Print Co,108.35,
2026-11-04,Pixelbay Stock Photos,29.0,in US dollars
2026-11-05,Harbour Coworking,308.0,
2026-11-09,Cedar Office Supplies,96.85,
```

The first line has the names of the columns. After that, each line is one receipt.

**Now you try.** Write the summary for the candle shop. Call it `candle_summary`.

```python exercise
candle_summary = ...
```

<!-- check
check("Step 6", lambda: "Spent: $643.55" in candle_summary, "Write write_summary(candle_rows). Do Step 5 first, so that candle_rows is ready")
-->

<details>
<summary>See the answer</summary>

```python solution
candle_summary = write_summary(candle_rows)
```
</details>

## Run it

*This is putting the steps together and pressing go.*

### The whole helper

Read the receipts, make the rows, write the summary. We print the name of the business too, so we can tell them apart.

```python
# 1. studio
receipts = read_receipts("studio.txt")
rows = make_list(receipts)
print("STUDIO")
print(write_summary(rows))

# 2. cafe
receipts = read_receipts("cafe.txt")
rows = make_list(receipts)
print("CAFE")
print(write_summary(rows))

# 3. plumber
receipts = read_receipts("plumber.txt")
rows = make_list(receipts)
print("PLUMBER")
print(write_summary(rows))
```

```text
STUDIO
Receipts: 4
Spent: $513.20
To check: 1
  Pixelbay Stock Photos (in US dollars)
CAFE
Receipts: 4
Spent: $770.50
To check: 1
  Metro Dairy (no total found)
PLUMBER
Receipts: 4
Spent: $1,809.72
To check: 1
  Bayside Fuel (no date found)
```

These are the same sums you saw on paper: 513.20, 770.50 and 1,809.72.

**Now you try.** Do the whole thing for `candles.txt`. Call the summary `answer`.

```python exercise
answer = ...
```

<!-- check
check("The whole helper", lambda: answer == "Receipts: 4\nSpent: $643.55\nTo check: 1\n  Shopfront Cloud (in US dollars)", 'Read "candles.txt", make the rows, then answer = write_summary(rows)')
-->

<details>
<summary>See the answer</summary>

```python solution
receipts = read_receipts("candles.txt")
rows = make_list(receipts)
answer = write_summary(rows)
```
</details>

### Now a whole month

Four receipts are easy to do by hand. The file `november.txt` has all of Priya's November in it. The helper does the same steps as before.

```python
november = read_receipts("november.txt")
november_rows = make_list(november)
print(write_summary(november_rows))
```

```text
Receipts: 24
Spent: $2,134.97
To check: 4
  Pixelbay Stock Photos (in US dollars)
  Brightlane Hosting (in US dollars)
  Rail and Ferry Top Up (no date found)
  Studio Insurance Services (no total found)
```

It finds 24 receipts and adds up `$2,134.97`. It asks Priya to check four:

| Supplier | Why |
| --- | --- |
| Pixelbay Stock Photos | in US dollars |
| Brightlane Hosting | in US dollars |
| Rail and Ferry Top Up | no date found |
| Studio Insurance Services | no total found |

So a person still opens four emails, and not 24.

Now save the month as `expenses.csv`, and look at the first six lines.

```python
save_list(november_rows, "expenses.csv")

with open("expenses.csv", encoding="utf-8") as file:
    for line in file.read().split("\n")[:6]:
        print(line)
```

```text
date,supplier,total,check
2026-11-02,Northside Print Co,108.35,
2026-11-04,Pixelbay Stock Photos,29.0,in US dollars
2026-11-05,Harbour Coworking,308.0,
2026-11-09,Cedar Office Supplies,96.85,
2026-11-10,City Parking,27.0,
```

You see the column names and then the first five receipts.

To keep the file, click the folder on the left in Colab. Find `expenses.csv`, click the three dots beside it and choose **Download**. If you can't see it, click the refresh button at the top of the folder.

### Now one of your own

Find a receipt in your inbox. Copy its text and paste it between the triple speech marks, in place of the one that is there. Make sure the supplier's name is on the first line.

**Leave out card numbers and home addresses.** The helper doesn't need them.

There is a receipt in the cell already, so you can run it once to see how it works.

```python
my_receipt = """Harbour Coworking
Invoice HC-2291
Invoice date: 5 Nov 2026
Hot desk, 8 days at $38.50
GST included $28.00
Amount paid $308.00"""

print(read_receipt(my_receipt.strip()))
```

```text
{'date': '2026-11-05', 'supplier': 'Harbour Coworking', 'total': 308.0, 'check': ''}
```

Did yours say `no total found` or `no date found`? Look at your receipt. Which word comes before the total? How is the date written? The helper may not know that word or that shape yet. You can add it to the lists in **Set it up**.

The helper also looks for a dollar sign. If your receipt has another sign, such as `£`, type `$` in its place for this test.

### Is that enough to trust?

The money spent is **too low** until the four are dealt with. The helper left them out of the sum. Here is what Priya does with them:

- **In US dollars:** look at the card statement. Use the amount in Australian dollars.
- **No date found:** open the email and find the date.
- **No total found:** open the email, or the PDF that came with it, and find the total.

She types the right figures into the spreadsheet. Then she adds those receipts to the sum.

The other rows need a quick look too. An empty `check` means the helper found a date and a total. They could still be the wrong ones.

So pick three rows, and compare each one with the real receipt. This cell shows them together.

```python
for number in [2, 11, 20]:
    print(november[number])
    print("ROW:", november_rows[number])
    print()
```

```text
Harbour Coworking
Invoice HC-2291
Invoice date: 5 Nov 2026
Hot desk, 8 days at $38.50
GST included $28.00
Amount paid $308.00
ROW: {'date': '2026-11-05', 'supplier': 'Harbour Coworking', 'total': 308.0, 'check': ''}

Cedar Office Supplies
Order 560388
Date: 16/11/2026
Notebooks, 5 $34.75
Ink cartridge set $89.00
Total $123.75
ROW: {'date': '2026-11-16', 'supplier': 'Cedar Office Supplies', 'total': 123.75, 'check': ''}

Harbour Coworking
Invoice HC-2388
Invoice date: 26 Nov 2026
Hot desk, 6 days $231.00
Amount paid $231.00
ROW: {'date': '2026-11-26', 'supplier': 'Harbour Coworking', 'total': 231.0, 'check': ''}

```

For each one, ask three things. Is the supplier right? Is the date right? Is the total right?

Then change the three numbers and look at some more. You can use any number from 0 to 23.

### When the helper gets it wrong

The helper only looks for words and shapes. It doesn't understand a receipt. These three things really happen, and it does not warn you about any of them.

**1. The tax line starts with the word Total.**

```python
print(read_receipt("""Northside Print Co
Tax invoice 10482
Date: 02/11/2026
Subtotal $98.50
Total GST $9.85
Total $108.35"""))
```

```text
{'date': '2026-11-02', 'supplier': 'Northside Print Co', 'total': 9.85, 'check': ''}
```

The helper takes the first line that starts with `total`. Here that is the GST line. So it writes 9.85, and the right answer is 108.35. The `check` column is empty.

**What to do:** look down the list for totals that seem too small.

**2. The date is written the American way.**

A US website may write the month first. So it writes `11/02/2026` for 2 November.

```python
print(read_date("Date: 11/02/2026"))
```

```text
2026-02-11
```

The helper reads the day first. It thinks this is 11 February.

**What to do:** look for dates outside the month you are working on.

**3. The same invoice comes twice.**

A supplier sends an invoice. Later they send it again as a reminder. Now there are two emails for one bill.

```python
sent_twice = [studio[0], studio[0]]
print(write_summary(make_list(sent_twice)))
```

```text
Receipts: 2
Spent: $216.70
To check: 0
```

The helper counts it twice. It says `$216.70`, but the bill was only for 108.35.

**What to do:** look for the same supplier, date and total on two rows. If it is the same invoice, keep one row.

## Wire up the boxes

*This is the same helper in n8n, where each step is a box you can see.*

You have done the hard part. In n8n somebody has already joined the boxes, and you only paste them.

1. Open the JSON below and press the copy button in its corner. In Colab, open [the file on GitHub](free-workflow.json) and use the copy button there.
2. In n8n, make a new workflow. Click the empty space and paste with **Ctrl and V**, or **Cmd and V** on a Mac.
3. Press run. The file has only one start, so there is nothing to choose.

<details>
<summary><b>Show the n8n file to copy</b></summary>

<!-- insert file: free-workflow.json -->
```json
{
  "name": "Turn receipts into one tidy list for free, with no accounts",
  "nodes": [
    {
      "name": "Click to run",
      "type": "n8n-nodes-base.manualTrigger",
      "typeVersion": 1,
      "position": [
        0,
        0
      ],
      "parameters": {}
    },
    {
      "name": "Paste your receipts here",
      "type": "n8n-nodes-base.set",
      "typeVersion": 3.4,
      "position": [
        220,
        0
      ],
      "parameters": {
        "mode": "manual",
        "includeOtherFields": false,
        "assignments": {
          "assignments": [
            {
              "id": "receipts",
              "name": "receipts",
              "value": "Northside Print Co\nTax invoice 10482\nDate: 02/11/2026\n500 business cards $86.00\nCourier $12.50\nSubtotal $98.50\nGST $9.85\nTotal $108.35\n-----\nPixelbay Stock Photos\nReceipt PB-77310\nDate: 4 Nov 2026\n10 image pack, monthly plan US$29.00\nTotal US$29.00\n-----\nHarbour Coworking\nInvoice HC-2291\nInvoice date: 5 Nov 2026\nHot desk, 8 days at $38.50\nGST included $28.00\nAmount paid $308.00\n-----\nCedar Office Supplies\nOrder 559120\nDate: 09/11/2026\nA3 paper, 2 reams $31.90\nUSB-C hub $64.95\nTotal $96.85",
              "type": "string"
            }
          ]
        },
        "options": {}
      }
    },
    {
      "name": "One item for each receipt",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [
        440,
        0
      ],
      "parameters": {
        "jsCode": "// A line of dashes means a new receipt\nconst text = $input.first().json.receipts.replace(/\\r/g, '').trim();\nreturn text.split(/\\n-{5,}\\n/).map(receipt => ({ json: { receipt: receipt.trim() } }));"
      }
    },
    {
      "name": "Read supplier, date and total",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [
        660,
        0
      ],
      "parameters": {
        "jsCode": "// The words that a date line or a total line can start with. Add your own here\nconst dateWords = ['date', 'invoice date', 'order date'];\nconst totalWords = ['total', 'amount paid', 'amount due'];\nconst findLine = (receipt, words) =>\n  receipt.split('\\n').find(line => words.some(word => line.toLowerCase().startsWith(word))) || '';\nconst readDate = line => {\n  const text = line.split(':').pop().trim();\n  for (const shape of ['d/M/yyyy', 'd MMM yyyy', 'd MMMM yyyy', 'yyyy-MM-dd']) {\n    const date = DateTime.fromFormat(text, shape, { locale: 'en-GB' });\n    if (date.isValid) return date.toFormat('yyyy-MM-dd');\n  }\n  return '';\n};\nreturn $input.all().map(item => {\n  const receipt = item.json.receipt;\n  const totalLine = findLine(receipt, totalWords);\n  const date = readDate(findLine(receipt, dateWords));\n  const total = Number(totalLine.split('$').pop().replace(/,/g, '')) || 0;\n  let check = '';\n  if (total === 0) check = 'no total found';\n  else if (totalLine.includes('US$')) check = 'in US dollars';\n  else if (date === '') check = 'no date found';\n  return { json: { date, supplier: receipt.split('\\n')[0], total, check } };\n});"
      }
    },
    {
      "name": "Make a spreadsheet file",
      "type": "n8n-nodes-base.convertToFile",
      "typeVersion": 1.1,
      "position": [
        900,
        -110
      ],
      "parameters": {
        "operation": "csv",
        "options": {
          "fileName": "expenses.csv"
        }
      }
    },
    {
      "name": "Write my summary",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [
        900,
        110
      ],
      "parameters": {
        "jsCode": "// Add up the good rows and name the ones a person should look at\nconst rows = $input.all().map(item => item.json);\nconst good = rows.filter(row => row.check === '');\nconst problems = rows.filter(row => row.check !== '');\nconst spent = good.reduce((sum, row) => sum + row.total, 0);\nconst summary = [\n  'Receipts: ' + rows.length,\n  'Spent: $' + spent.toLocaleString('en-AU', { minimumFractionDigits: 2, maximumFractionDigits: 2 }),\n  'To check: ' + problems.length,\n  ...problems.map(row => '  ' + row.supplier + ' (' + row.check + ')')\n].join('\\n');\nreturn [{ json: { summary } }];"
      }
    },
    {
      "name": "Read me",
      "type": "n8n-nodes-base.stickyNote",
      "typeVersion": 1,
      "position": [
        -20,
        -260
      ],
      "parameters": {
        "width": 520,
        "height": 200,
        "content": "## Free to run\nNo accounts, no keys, no AI. Press run, then open **Make a spreadsheet file** to download your list, and **Write my summary** to read the total.\n\nTo use your own, open **Paste your receipts here**. Put a line of five dashes between receipts. Dates are read with the day first."
      }
    }
  ],
  "connections": {
    "Click to run": {
      "main": [
        [
          {
            "node": "Paste your receipts here",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Paste your receipts here": {
      "main": [
        [
          {
            "node": "One item for each receipt",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "One item for each receipt": {
      "main": [
        [
          {
            "node": "Read supplier, date and total",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Read supplier, date and total": {
      "main": [
        [
          {
            "node": "Make a spreadsheet file",
            "type": "main",
            "index": 0
          },
          {
            "node": "Write my summary",
            "type": "main",
            "index": 0
          }
        ]
      ]
    }
  },
  "settings": {
    "executionOrder": "v1"
  }
}
```
<!-- end -->
</details>

There are 6 boxes, and every one is a step you already know:

| Box in n8n | What it does | Your step |
| --- | --- | --- |
| Click to run | Starts the helper | You, pressing play |
| Paste your receipts here | Holds the text of your receipts | The text file, such as `studio.txt` |
| One item for each receipt | Cuts the text at the five dashes | Step 1, `read_receipts` |
| Read supplier, date and total | Makes one row for each receipt | Steps 2 to 5, `find_line` to `make_list` |
| Make a spreadsheet file | Makes `expenses.csv` | Step 6, `save_list` |
| Write my summary | Adds up the money and lists what to check | Step 6, `write_summary` |

After **Read supplier, date and total**, the line splits in two. One part goes to the spreadsheet file. The other part goes to the summary.

It arrives with Priya's four studio receipts inside. On your first run, you should see these numbers of items:

| Box in n8n | Items |
| --- | --- |
| Paste your receipts here | 1 |
| One item for each receipt | 4 |
| Read supplier, date and total | 4 |
| Make a spreadsheet file | 1 |
| Write my summary | 1 |

One long text goes in. It becomes four receipts. The four rows then become one file and one summary.

**Try another business.** Copy the cafe receipts from Example 2, with the `-----` lines. Open **Paste your receipts here** and paste them in place of Priya's. Run it again and open **Write my summary**. You should see `Spent: $770.50` and `Metro Dairy (no total found)`.

**Teach it a new word.** Your supplier may write `Balance due` where others write `Total`. Open **Read supplier, date and total** and find the list called `totalWords`. Add `'balance due'` to it, with a comma between it and the word before. Use small letters, because the helper makes every line small before it looks.

**The full version.** With the free file, you paste the receipts in yourself. The [full version](workflow.json) runs every Monday and does more:

1. It reads the emails you have labelled `receipts` in Gmail.
2. It uses Google Gemini, an AI model, to find the supplier, date, total, currency and kind of spending.
3. It adds each good one to a Google Sheet.
4. It emails you the totals, with a list of the ones to check.

It needs logins for Gmail, Google Sheets and Gemini. The [full tutorial](https://www.hackrlife.com/p/receipts-expense-log-n8n) shows you how to set it up.

AI helps here because it does not need a list of words. It can also be wrong. So compare a few rows with the real receipts, just as you did above.

## Practice

**1. Plumber.** Store the total of the Westbrook Hot Water receipt in `heater`. Use the functions you have. It is receipt number 1 in `plumber`, when you count from 0.

```python exercise
heater = ...
```

<!-- check
check("Question 1", lambda: heater == 1298.0, "Write read_money(find_line(plumber[1], TOTAL_WORDS))")
-->

<details>
<summary>See the answer</summary>

```python solution
heater = read_money(find_line(plumber[1], TOTAL_WORDS))
```
</details>

**2. Priya's November.** How much did each courier trip cost? Make a list called `couriers`. Put in the total of every row in `november_rows` where the supplier is `Swift Courier`.

```python exercise
couriers = []
# go through november_rows. row["supplier"] is the name and row["total"] is the money
```

<!-- check
check("Question 2", lambda: couriers == [38.4, 16.9], 'for row in november_rows: then if row["supplier"] == "Swift Courier": then couriers.append(row["total"])')
-->

<details>
<summary>See the answer</summary>

```python solution
couriers = []
for row in november_rows:
    if row["supplier"] == "Swift Courier":
        couriers.append(row["total"])
```
</details>

**3. All the GST.** Add up the GST from the studio, cafe and plumber receipts together. In each receipt, find the line that starts with `gst`. Add its money to `gst`. Some receipts have no GST line. That is fine, because `read_money` gives 0 for those.

```python exercise
gst = 0
# studio + cafe + plumber joins the three lists into one
```

<!-- check
check("Question 3", lambda: round(gst, 2) == 202.02, 'for receipt in studio + cafe + plumber: then gst = gst + read_money(find_line(receipt, ["gst"]))')
-->

<details>
<summary>See the answer</summary>

```python solution
gst = 0
for receipt in studio + cafe + plumber:
    gst = gst + read_money(find_line(receipt, ["gst"]))
```

9.85 + 28.00 + 16.00 + 30.17 + 118.00 = 202.02.
</details>

## Test yourself

<details>
<summary>1. What does the helper do, in one sentence?</summary>

It reads each receipt, makes one row for it, adds up the money, and tells you which receipts to look at yourself.
</details>

<details>
<summary>2. Which three things do we take from every receipt?</summary>

The supplier, the date and the total.
</details>

<details>
<summary>3. Why does the helper leave the Subtotal line alone?</summary>

It looks for lines that start with `total`. The word `subtotal` starts with `sub`, so it doesn't fit.
</details>

<details>
<summary>4. Why do we need more than one date shape?</summary>

Suppliers write dates in different ways. One writes `02/11/2026` and another writes `4 Nov 2026`. The helper tries each shape until one fits.
</details>

<details>
<summary>5. In read_date, what do try, except and pass do?</summary>

`try` tries a shape. If it doesn't fit, `except` catches the error. `pass` does nothing, so the helper carries on with the next shape.
</details>

<details>
<summary>6. What does read_money give back when there is no number? What happens next?</summary>

It gives 0. Then `read_receipt` writes `no total found` in the `check` column.
</details>

<details>
<summary>7. Why is the US dollar bill left out of the sum?</summary>

It is in different money. It has to be changed into Australian dollars first, using the amount on the card statement.
</details>

<details>
<summary>8. The summary says there are four to check. Is the money spent right yet?</summary>

No. The four are not in the sum, so it is too low until a person has dealt with them.
</details>

<details>
<summary>9. The check column is empty. Can the row still be wrong?</summary>

Yes. The helper may have taken a `Total GST` line, or read an American date the wrong way round. It may also have counted the same invoice twice. Compare a few rows with the real receipts.
</details>

<details>
<summary>10. A supplier writes "Balance due" before the total. What do you change?</summary>

Add `"balance due"` to `TOTAL_WORDS`. In n8n, add it to the list called `totalWords`.
</details>

## Practice work

**Make a list from your own receipts.**

1. Find five real receipts in your own inbox.
2. Copy the text of each one into a plain text file. Put the supplier's name on the first line of each. Leave out card numbers and home addresses.
3. Put a line with `-----` between them.
4. Write down the supplier, date and total for each one on paper.
5. Open the [fill-in-the-boxes notebook](https://colab.research.google.com/github/HackrLife/Automations/blob/main/receipts-tracker/run.ipynb) and run your receipts through it.
6. Add up the good ones with a calculator. Is it the same sum?
7. If one goes to the check list, find out why. Which word or date style did the helper not know?

**You have done it well if** the helper's sum matches your calculator, and you can say why each receipt on the check list is there.

## You built this

You can now make a helper that turns loose receipts into one tidy list, and tells you which ones need a person. Here is where to go next:

- **Use it:** [the notebook with boxes](https://colab.research.google.com/github/HackrLife/Automations/blob/main/receipts-tracker/run.ipynb), or [the free n8n file](free-workflow.json)
- **Go deeper:** [the full tutorial](https://www.hackrlife.com/p/receipts-expense-log-n8n) adds Gmail, Google Sheets and Gemini
- **Next use case:** [turn one piece of writing into three](../blog-drafts/learn.md), a short post, a thread and an email from the same words.
