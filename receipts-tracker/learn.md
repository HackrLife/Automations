# Use case 5: turn receipts into one tidy list

[Course home](../COURSE.md) · Back: [Use case 4](../reading-digest/learn.md)

**[Open this lesson in Colab](https://colab.research.google.com/github/HackrLife/Automations/blob/main/receipts-tracker/learn.ipynb)** and do it there. You press play, and it marks your answers.

**Time:** about an hour · **Cost:** nothing · **Best after:** chapters 5 to 8

| Just want to use it? | |
| --- | --- |
| [Fill-in-the-boxes notebook](https://colab.research.google.com/github/HackrLife/Automations/blob/main/receipts-tracker/run.ipynb) | Put in your receipts and press run. No code |
| [Free n8n file](free-workflow.json) | Paste it into n8n and press run. No logins |

## The story

*This is the business need: who has a problem, and what it costs them.*

Rosa paints faces at parties. She paints tigers, butterflies and pirates.

Rosa buys paint, brushes and glitter. She keeps every receipt in a shoebox.

At the end of the month she tips them all out on the floor. She types them into a list, one by one. It takes the whole evening, and she misses some. Then she does not know how much she has spent.

Let's build her a helper. It will read each receipt and write one row for it. It will add up the money. Then it will tell her which receipts it could not read. ✋

Rosa is made up. Lots of people have her problem: a baker, a gardener, a dog groomer.

## Copy these three first

Before we ask a computer to do it, you do it. You only need your eyes and a pencil.

A receipt is loose text. A list is a table. We only need three things from each receipt:

- The **shop**
- The **date**
- The **total**

We leave everything else behind.

Look out for the word **Subtotal**. That is the price before tax. We want the **Total**, which is what Rosa really paid.

Some receipts have no total. Do not guess. Put a hand next to them, so that a person takes a look.

- 👍 We found everything
- ✋ A person needs to check

The dates start with the year, then the month, then the day. So `2026-11-02` is 2 November 2026.

### Example 1: Rosa the face painter

Here are the four receipts in her shoebox.

```
Paint Palace
Date: 2026-11-02
Red paint: 4.50
Blue paint: 4.50
Total: 9.00

Brush Shop
Date: 2026-11-03
Small brush: 3.00
Subtotal: 3.00
Tax: 0.30
Total: 3.30

Party Town
Date: 2026-11-05
Glitter: 6.20
TOTAL: $6.20

Book Nook
Date: 2026-11-06
Drawing book
See page 2 for the price
```

Here is the tidy list.

| Shop | Date | Total | OK? |
| --- | --- | --- | --- |
| Paint Palace | 2026-11-02 | 9.00 | 👍 ok |
| Brush Shop | 2026-11-03 | 3.30 | 👍 ok |
| Party Town | 2026-11-05 | 6.20 | 👍 ok |
| Book Nook | 2026-11-06 | none | ✋ check |

Brush Shop has a Subtotal and a Total. We took the Total. Party Town writes TOTAL in big letters and adds a dollar sign. It still means the total.

**Add up:** 9.00 + 3.30 + 6.20 = **18.50**. Please check Book Nook. ✋

### Example 2: the baker

```
Flour Mill
Date: 2026-11-02
Flour: 12.00
Total: 12.00

Egg Farm
Date: 2026-11-04
Eggs: 5.50
Butter: 4.25
TOTAL: $9.75

Cake Box Co
Date: 2026-11-04
Boxes: 8.00
Subtotal: 8.00
Tax: 0.80
Total: 8.80

Oven Fixers
Date: 2026-11-07
Mend the oven door
We will send the price later
```

| Shop | Date | Total | OK? |
| --- | --- | --- | --- |
| Flour Mill | 2026-11-02 | 12.00 | 👍 ok |
| Egg Farm | 2026-11-04 | 9.75 | 👍 ok |
| Cake Box Co | 2026-11-04 | 8.80 | 👍 ok |
| Oven Fixers | 2026-11-07 | none | ✋ check |

**Add up:** 12.00 + 9.75 + 8.80 = **30.55**. Please check Oven Fixers. ✋

### Example 3: the gardener

```
Seed Shed
Date: 2026-11-03
Bean seeds: 2.40
Carrot seeds: 2.60
Total: 5.00

Pot Corner
Date: 2026-11-05
Big pot: 15.00
Subtotal: 15.00
Tax: 1.50
Total: 16.50

Tool Barn
Date: 2026-11-06
Lawn mower: 1,250.00
TOTAL: $1,250.00

Hose House
Date: 2026-11-08
Long hose
The price is in the attached file
```

| Shop | Date | Total | OK? |
| --- | --- | --- | --- |
| Seed Shed | 2026-11-03 | 5.00 | 👍 ok |
| Pot Corner | 2026-11-05 | 16.50 | 👍 ok |
| Tool Barn | 2026-11-06 | 1,250.00 | 👍 ok |
| Hose House | 2026-11-08 | none | ✋ check |

Look at Tool Barn. There is a comma inside the number. The comma helps people read big numbers.

**Add up:** 5.00 + 16.50 + 1,250.00 = **1,271.50**. Please check Hose House. ✋

### What was the same each time?

1. Read one receipt.
2. Copy the shop from the first line.
3. Copy the date.
4. Copy the total. Leave the subtotal behind.
5. If there is no total, mark it to check.
6. Do the next one.
7. Add up the good ones.

That is all the helper will do. If you can do it with a pencil, you can teach a computer to do it.

### Example 4: the dog groomer, and it's your turn

```
Bubble Bath Co
Date: 2026-11-02
Dog shampoo: 7.30
TOTAL: $7.30

Towel Town
Date: 2026-11-03
Two towels: 12.00
Subtotal: 12.00
Tax: 1.20
Total: 13.20

Treat Street
Date: 2026-11-05
Dog treats: 4.50
Total: 4.50

Clip and Co
Date: 2026-11-06
Mend the clippers
Ask for the price at the desk
```

| Shop | Date | Total | OK? |
| --- | --- | --- | --- |
| ______ | ______ | ______ | ______ |
| ______ | ______ | ______ | ______ |
| ______ | ______ | ______ | ______ |
| ______ | ______ | ______ | ______ |

What do the good ones add up to? Which one needs a person to check it?

<details>
<summary>See the answer</summary>

| Shop | Date | Total | OK? |
| --- | --- | --- | --- |
| Bubble Bath Co | 2026-11-02 | 7.30 | 👍 ok |
| Towel Town | 2026-11-03 | 13.20 | 👍 ok |
| Treat Street | 2026-11-05 | 4.50 | 👍 ok |
| Clip and Co | 2026-11-06 | none | ✋ check |

7.30 + 13.20 + 4.50 = **25.00**. Please check Clip and Co. ✋
</details>

## What do we want to know?

*This is the problem, made small enough to solve.*

Use the five questions from [chapter 4](../foundations/04-plan-a-pipeline.md).

| Question | Rosa's answer |
| --- | --- |
| 1. What goes in? | Receipts, typed as text. An empty line sits between them |
| 2. What do we look for? | The shop, the date and the total |
| 3. What do we add? | A mark that says `ok` or `check` |
| 4. What comes out? | One tidy list and one short summary |
| 5. When does it run? | At the end of the month, when Rosa presses run |

Say it in one breath: **"At the end of the month, read every receipt, make one tidy list, and tell Rosa what she spent and which ones to check."**

## Build the data

*This is what the helper will read.*

We need receipts. We start with made-up ones, because then we already know the right answer. You worked them out with your pencil.

**Run the first cell.** It makes four small files: painter, baker, gardener and groomer. Each file is one shoebox.

<!-- setup
import csv

FILES = {
    "painter.txt": """Paint Palace
Date: 2026-11-02
Red paint: 4.50
Blue paint: 4.50
Total: 9.00

Brush Shop
Date: 2026-11-03
Small brush: 3.00
Subtotal: 3.00
Tax: 0.30
Total: 3.30

Party Town
Date: 2026-11-05
Glitter: 6.20
TOTAL: $6.20

Book Nook
Date: 2026-11-06
Drawing book
See page 2 for the price
""",
    "baker.txt": """Flour Mill
Date: 2026-11-02
Flour: 12.00
Total: 12.00

Egg Farm
Date: 2026-11-04
Eggs: 5.50
Butter: 4.25
TOTAL: $9.75

Cake Box Co
Date: 2026-11-04
Boxes: 8.00
Subtotal: 8.00
Tax: 0.80
Total: 8.80

Oven Fixers
Date: 2026-11-07
Mend the oven door
We will send the price later
""",
    "gardener.txt": """Seed Shed
Date: 2026-11-03
Bean seeds: 2.40
Carrot seeds: 2.60
Total: 5.00

Pot Corner
Date: 2026-11-05
Big pot: 15.00
Subtotal: 15.00
Tax: 1.50
Total: 16.50

Tool Barn
Date: 2026-11-06
Lawn mower: 1,250.00
TOTAL: $1,250.00

Hose House
Date: 2026-11-08
Long hose
The price is in the attached file
""",
    "groomer.txt": """Bubble Bath Co
Date: 2026-11-02
Dog shampoo: 7.30
TOTAL: $7.30

Towel Town
Date: 2026-11-03
Two towels: 12.00
Subtotal: 12.00
Tax: 1.20
Total: 13.20

Treat Street
Date: 2026-11-05
Dog treats: 4.50
Total: 4.50

Clip and Co
Date: 2026-11-06
Mend the clippers
Ask for the price at the desk
""",
}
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

We need one tool that comes with Python. It is called `csv`. It writes lists that a spreadsheet can open. Run the cell.

```python
import csv

print("The list tool is ready")
```

```text
The list tool is ready
```

We will make the other tools ourselves, one at a time.

## Write the commands

*This is telling the computer what to do, one small step at a time.*

### Step 1: split the receipts

All the receipts are in one long piece of text. We want to cut it into single receipts.

The computer writes the end of a line as `\n`. An empty line is two line endings in a row. So we write it as `"\n\n"`.

`.split("\n\n")` cuts the text at every empty line. Try it on some shop names first.

```python
# 1. painter
print("Paint Palace\n\nBrush Shop".split("\n\n"))

# 2. baker
print("Flour Mill\n\nEgg Farm\n\nCake Box Co".split("\n\n"))

# 3. gardener
print("Seed Shed\n\nPot Corner".split("\n\n"))
```

```text
['Paint Palace', 'Brush Shop']
['Flour Mill', 'Egg Farm', 'Cake Box Co']
['Seed Shed', 'Pot Corner']
```

Now make a tool that does this to a whole file. `.strip()` takes away any empty space at the start and the end.

```python
def read_receipts(name):
    with open(name, encoding="utf-8-sig") as file:
        text = file.read()
    return text.strip().split("\n\n")
```

Use it on all three boxes. How many receipts are in each one?

```python
# 1. painter
painter = read_receipts("painter.txt")
print("Painter:", len(painter), "receipts")

# 2. baker
baker = read_receipts("baker.txt")
print("Baker:", len(baker), "receipts")

# 3. gardener
gardener = read_receipts("gardener.txt")
print("Gardener:", len(gardener), "receipts")
```

```text
Painter: 4 receipts
Baker: 4 receipts
Gardener: 4 receipts
```

Now look at one whole receipt. The computer starts counting at 0, so `painter[0]` is the first one.

```python
print(painter[0])
```

```text
Paint Palace
Date: 2026-11-02
Red paint: 4.50
Blue paint: 4.50
Total: 9.00
```

**Now you try.** Read `groomer.txt` and call it `groomer`.

```python exercise
groomer = ...
```

<!-- check
check("Step 1", lambda: len(groomer) == 4 and groomer[0].startswith("Bubble Bath Co"), 'Write read_receipts("groomer.txt")')
-->

<details>
<summary>See the answer</summary>

```python solution
groomer = read_receipts("groomer.txt")
```
</details>

### Step 2: find a line

Some shops write `Total`. Some write `TOTAL`. `.lower()` makes all the letters small, so that they look the same.

```python
# 1. painter
print("TOTAL: $6.20".lower())

# 2. baker
print("TOTAL: $9.75".lower())

# 3. gardener
print("TOTAL: $1,250.00".lower())
```

```text
total: $6.20
total: $9.75
total: $1,250.00
```

Next, `.startswith()` asks "does the line begin with this?" The computer says `True` for yes and `False` for no.

```python
# 1. painter
print("subtotal: 3.00".startswith("total"))

# 2. baker
print("total: 8.80".startswith("total"))

# 3. gardener
print("date: 2026-11-03".startswith("total"))
```

```text
False
True
False
```

Look at the first answer. The word `subtotal` begins with `sub`, so the computer says `False`. That is how the helper leaves the subtotal behind.

Now make a tool that looks down a receipt, one line at a time. It gives back the first line that begins with your word. If there is no such line, it gives back `""`, which is empty text.

```python
def find_line(receipt, word):
    for line in receipt.split("\n"):
        if line.lower().startswith(word):
            return line
    return ""
```

Always give it the word in small letters.

```python
# 1. painter: the second receipt
print(find_line(painter[1], "total"))

# 2. baker: the second receipt
print(find_line(baker[1], "total"))

# 3. gardener: the third receipt
print(find_line(gardener[2], "date"))
```

```text
Total: 3.30
TOTAL: $9.75
Date: 2026-11-06
```

**Now you try.** Towel Town is the groomer's second receipt, so it is number 1. Find its total line and call it `towel_line`.

```python exercise
towel_line = ...
```

<!-- check
check("Step 2", lambda: towel_line == "Total: 13.20", 'Write find_line(groomer[1], "total")')
-->

<details>
<summary>See the answer</summary>

```python solution
towel_line = find_line(groomer[1], "total")
```
</details>

### Step 3: get the money

We have a line such as `Total: 3.30`. We only want the money at the end.

`.split()` with nothing inside cuts at the spaces. `.replace()` swaps one thing for another. If we swap a dollar sign for `""`, the dollar sign goes away.

```python
# 1. painter: cut the line into words
print("Total: 3.30".split())

# 2. baker: take away the dollar sign
print("$9.75".replace("$", ""))

# 3. gardener: take away the comma
print("1,250.00".replace(",", ""))
```

```text
['Total:', '3.30']
9.75
1250.00
```

Now make two tools. The first one gives you the last word on a line. In Python, `[-1]` means "the last one".

```python
def last_word(line):
    words = line.split()
    if len(words) == 0:
        return ""
    return words[-1]
```

If the line is empty, there are no words, so it gives back empty text.

The second tool turns the text into a number that the computer can add up. `float` does the turning. `try` and `except` mean: try this, and if it goes wrong, do that.

```python
def read_money(text):
    text = text.replace("$", "").replace(",", "")
    try:
        return float(text)
    except ValueError:
        return 0
```

If the text is not a number, it gives back 0.

```python
# 1. painter
print(read_money(last_word("Total: 9.00")))

# 2. baker
print(read_money(last_word("TOTAL: $9.75")))

# 3. gardener
print(read_money(last_word("TOTAL: $1,250.00")))

# a word that is not money
print(read_money("price"))
```

```text
9.0
9.75
1250.0
0
```

The computer shows 9.00 as `9.0`. It is the same amount.

**Now you try.** Get the money out of the line `TOTAL: $7.30` and call it `shampoo`.

```python exercise
shampoo = ...
```

<!-- check
check("Step 3", lambda: shampoo == 7.3, 'Write read_money(last_word("TOTAL: $7.30"))')
-->

<details>
<summary>See the answer</summary>

```python solution
shampoo = read_money(last_word("TOTAL: $7.30"))
```
</details>

### Step 4: make one row

One receipt becomes one row. You already have the tools to find each part.

```python
# 1. painter: the shop is the first line
print(painter[0].split("\n")[0])

# 2. baker: the date is the last word on the date line
print(last_word(find_line(baker[1], "date")))

# 3. gardener: the money is the last word on the total line
print(read_money(last_word(find_line(gardener[2], "total"))))
```

```text
Paint Palace
2026-11-04
1250.0
```

Now put the parts together. Each part gets a name, such as `"shop"`, so that we can find it later.

```python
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
```

Every row starts as `ok`. Then the tool looks again. If the total is 0, or the date is empty, it changes the mark to `check`.

```python
# 1. painter
print(read_receipt(painter[0]))

# 2. baker
print(read_receipt(baker[3]))

# 3. gardener
print(read_receipt(gardener[2]))
```

```text
{'date': '2026-11-02', 'shop': 'Paint Palace', 'total': 9.0, 'status': 'ok'}
{'date': '2026-11-07', 'shop': 'Oven Fixers', 'total': 0, 'status': 'check'}
{'date': '2026-11-06', 'shop': 'Tool Barn', 'total': 1250.0, 'status': 'ok'}
```

The baker's one is Oven Fixers. It has no total, so it says `check`.

Next we need a tool for the whole box. It starts with an empty list. Then it takes one receipt at a time and adds its row to the list.

```python
def make_list(receipts):
    rows = []
    for receipt in receipts:
        rows.append(read_receipt(receipt))
    return rows
```

Use it on all three boxes, and look at the last row in each.

```python
# 1. painter
painter_rows = make_list(painter)
print(painter_rows[3]["shop"], "is marked", painter_rows[3]["status"])

# 2. baker
baker_rows = make_list(baker)
print(baker_rows[3]["shop"], "is marked", baker_rows[3]["status"])

# 3. gardener
gardener_rows = make_list(gardener)
print(gardener_rows[3]["shop"], "is marked", gardener_rows[3]["status"])
```

```text
Book Nook is marked check
Oven Fixers is marked check
Hose House is marked check
```

**Now you try.** Make the list for the groomer and call it `groomer_rows`.

```python exercise
groomer_rows = ...
```

<!-- check
check("Step 4", lambda: len(groomer_rows) == 4 and groomer_rows[0]["total"] == 7.3 and groomer_rows[3]["status"] == "check", "Write make_list(groomer)")
-->

<details>
<summary>See the answer</summary>

```python solution
groomer_rows = make_list(groomer)
```
</details>

### Step 5: add it up

First, make the money easy to read. We put `:,.2f` after the number. The comma puts commas in big numbers. The `.2f` shows two numbers after the dot.

```python
# 1. painter
print(f"{18.5:,.2f}")

# 2. baker
print(f"{30.55:,.2f}")

# 3. gardener
print(f"{1271.5:,.2f}")
```

```text
18.50
30.55
1,271.50
```

Now make a tool that writes the summary. It goes through the rows, one at a time. If a row is `ok`, it adds the money. If a row says `check`, it keeps the name of the shop.

```python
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
```

The last line joins the parts, and puts each one on its own line.

Do the sums match your pencil?

```python
# 1. painter
print(write_summary(painter_rows))
print()

# 2. baker
print(write_summary(baker_rows))
print()

# 3. gardener
print(write_summary(gardener_rows))
```

```text
Receipts: 4
Spent: 18.50
Please check: Book Nook

Receipts: 4
Spent: 30.55
Please check: Oven Fixers

Receipts: 4
Spent: 1,271.50
Please check: Hose House
```

An empty `print()` leaves a gap, so that it is easy to read.

One more tool. This one saves the list in a CSV file. Any spreadsheet can open it.

```python
def save_list(rows, name):
    with open(name, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["date", "shop", "total", "status"])
        writer.writeheader()
        writer.writerows(rows)
```

It writes the names of the columns first. Then it writes the rows under them. We will use it soon.

**Now you try.** Write the summary for the groomer and call it `groomer_summary`.

```python exercise
groomer_summary = ...
```

<!-- check
check("Step 5", lambda: "Spent: 25.00" in groomer_summary and "Please check: Clip and Co" in groomer_summary, "Write write_summary(groomer_rows)")
-->

<details>
<summary>See the answer</summary>

```python solution
groomer_summary = write_summary(groomer_rows)
```
</details>

## Run it

*This is putting the steps together and pressing go.*

### The whole helper

Read, make the list, write the summary. Three lines.

```python
# 1. painter
receipts = read_receipts("painter.txt")
rows = make_list(receipts)
print(write_summary(rows))
print()

# 2. baker
receipts = read_receipts("baker.txt")
rows = make_list(receipts)
print(write_summary(rows))
print()

# 3. gardener
receipts = read_receipts("gardener.txt")
rows = make_list(receipts)
print(write_summary(rows))
```

```text
Receipts: 4
Spent: 18.50
Please check: Book Nook

Receipts: 4
Spent: 30.55
Please check: Oven Fixers

Receipts: 4
Spent: 1,271.50
Please check: Hose House
```

**Now you try.** Do all three lines for the groomer. Call the last one `answer`.

```python exercise
answer = ...
```

<!-- check
check("The whole helper", lambda: answer == "Receipts: 4\nSpent: 25.00\nPlease check: Clip and Co", 'Read "groomer.txt", make the list, then answer = write_summary(rows)')
-->

<details>
<summary>See the answer</summary>

```python solution
receipts = read_receipts("groomer.txt")
rows = make_list(receipts)
answer = write_summary(rows)
```
</details>

### Save the list

Rosa wants to keep her list. Save it in a file called `expenses.csv`. Then open the file and see what is in it.

```python
save_list(painter_rows, "expenses.csv")

with open("expenses.csv", encoding="utf-8") as file:
    print(file.read())
```

```text
date,shop,total,status
2026-11-02,Paint Palace,9.0,ok
2026-11-03,Brush Shop,3.3,ok
2026-11-05,Party Town,6.2,ok
2026-11-06,Book Nook,0,check

```

The first line has the names of the columns. Every other line is one receipt.

Book Nook has a 0. That means the helper could not find the price. The word `check` at the end tells Rosa to look.

In Colab, click the folder on the left. Find `expenses.csv` there. Click the three dots beside it and choose **Download**. Then you can open it in a spreadsheet.

### Now with your own receipt

So far the receipts were made up. Now find a real one and type it in.

Three speech marks in a row, `"""`, let you type text on many lines. Put the shop on the first line. Then put a Date line. Then put a Total line.

Here is one to start you off. Run it first. Then change it to yours and run it again.

```python
my_receipt = """Corner Shop
Date: 2026-11-09
Apples: 2.00
Total: 2.00"""

print(read_receipt(my_receipt))
```

```text
{'date': '2026-11-09', 'shop': 'Corner Shop', 'total': 2.0, 'status': 'ok'}
```

Start typing the shop right after the first three speech marks. Write the date with no spaces, like `2026-11-09`. The helper only takes the last word on the line, so spaces would make it lose part of the date.

### Is that enough to trust?

Let's count the rows. How many are `ok`, and how many need a person?

```python
for box_name, box in [("Painter", painter_rows), ("Baker", baker_rows), ("Gardener", gardener_rows)]:
    good = 0
    not_sure = 0
    for row in box:
        if row["status"] == "ok":
            good = good + 1
        else:
            not_sure = not_sure + 1
    print(box_name, "has", good, "ok and", not_sure, "to check")
```

```text
Painter has 3 ok and 1 to check
Baker has 3 ok and 1 to check
Gardener has 3 ok and 1 to check
```

Each box has one receipt that the helper could not read. Rosa paid for that drawing book, but its price is missing from her sum. So the money spent is too low until somebody checks.

**Look at the `Please check` lines before you use the sum.** Find the receipt. Find the price. If you know it, type a Total line on that receipt and run the helper again.

### When the helper gets it wrong

The helper follows simple rules. It doesn't understand what it reads. Here are three ways to fool it.

**1. The last word is a number, but it is not the price.**

```python
page_receipt = """Lamp Shop
Date: 2026-11-09
Total: see page 2"""

print(read_receipt(page_receipt))
```

```text
{'date': '2026-11-09', 'shop': 'Lamp Shop', 'total': 2.0, 'status': 'ok'}
```

The last word is `2`, so the helper thinks the lamp cost 2.0. It even says `ok`. This is a quiet mistake, because nothing tells you to look.

**What to do:** pick a few receipts each month. Compare them with the list.

**2. Two lines begin with "total".**

```python
items_receipt = """Toy Shop
Date: 2026-11-09
Total items: 3
Total: 9.00"""

print(read_receipt(items_receipt))
```

```text
{'date': '2026-11-09', 'shop': 'Toy Shop', 'total': 3.0, 'status': 'ok'}
```

The helper takes the first line that begins with `total`. That line says how many things were bought. So it writes 3.0, and the right answer is 9.00.

**What to do:** look down the list for amounts that seem odd. Then find those receipts and read them.

**3. The same receipt is in the box twice.**

```python
same_twice = [painter[0], painter[0]]

print(write_summary(make_list(same_twice)))
```

```text
Receipts: 2
Spent: 18.00
```

Rosa paid 9.00 once. The helper counted it two times and says 18.00.

**What to do:** look for the same shop, date and total twice. Then look at the paper receipts. Sometimes a person really does buy the same thing twice in one day.

There is one more thing to know. This helper thinks that all money is the same kind. It would add 5 dollars and 5 pounds and say 10. So do not mix dollars and pounds in one box. Make one box for each.

## Wire up the boxes

*This is the same helper in n8n, made of boxes joined by lines.*

You have done the hard part. In n8n somebody has already joined the boxes, and you only paste them.

1. Open the JSON below and press the copy button in its corner. In Colab, open [the file on GitHub](free-workflow.json) and use the copy button there.
2. In n8n, make a new workflow. Click the empty space and paste with **Ctrl and V**, or **Cmd and V** on a Mac.
3. Press run. There is only one start, so there is nothing to choose.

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

There are six boxes. Every box is a step you already know:

| Box in n8n | What it does | Your step |
| --- | --- | --- |
| Click to run | Starts the helper | You, pressing play |
| Paste your receipts here | Holds the text of your receipts | The file `painter.txt` |
| One item for each receipt | Cuts the text at the empty lines | Step 1, `read_receipts` |
| Read shop, date and total | Makes one row for each receipt | Steps 2 to 4: find, get the money, make a row |
| Make a spreadsheet file | Makes `expenses.csv` for you to download | Step 5, `save_list` |
| Write my summary | Adds up the money and names the ones to check | Step 5, `write_summary` |

After **Read shop, date and total**, the line splits in two. One line goes to the spreadsheet file. The other line goes to the summary.

n8n shows you how many items came out of each box. An item is one thing, such as one receipt. On your first run you should see this:

| Box in n8n | Items |
| --- | --- |
| Paste your receipts here | 1 |
| One item for each receipt | 4 |
| Read shop, date and total | 4 |
| Make a spreadsheet file | 1 |
| Write my summary | 1 |

One long text goes in. It becomes four receipts. Then the four rows become one file and one summary.

Open **Write my summary** to read it. Open **Make a spreadsheet file** to download `expenses.csv`.

**Try another box.** Go back up to Example 2 and copy the baker's four receipts. Open **Paste your receipts here** and paste them in place of Rosa's. Keep one empty line between receipts. Press run.

You should see `Spent: 30.55` and `Please check: Oven Fixers`.

**There is no timer.** You paste the receipts yourself, so you press run when you are ready.

**The full version.** There is a bigger helper in [workflow.json](workflow.json). It runs every Monday, and it does these things:

1. It reads the emails you have labelled `receipts` in Gmail.
2. It asks Google Gemini to find the shop, the date, the total, the currency and the kind of spending in each one. Currency means the kind of money, such as dollars or pounds.
3. It adds each good one to a Google Sheet.
4. It emails you the totals, with a list of the ones to check.

It needs logins for Gmail, Google Sheets and Gemini.

Gemini is an AI model. AI is useful here because real receipts do not all look alike. It can read ones with no Total line, which our rules would miss. It can also be wrong, so compare a few with the real receipts.

The [full tutorial](https://www.hackrlife.com/p/receipts-expense-log-n8n) shows you how to set it up. Start with the free one.

## Practice

**1. The biggest.** The gardener bought a lawn mower at Tool Barn. It is the third receipt, so it is number 2 when you count from 0. Use your tools to get its total, and store it in `mower`.

```python exercise
mower = ...
```

<!-- check
check("Question 1", lambda: mower == 1250.0, 'Find the line, take the last word, read the money: read_money(last_word(find_line(gardener[2], "total")))')
-->

<details>
<summary>See the answer</summary>

```python solution
mower = read_money(last_word(find_line(gardener[2], "total")))
```
</details>

**2. The good shops.** Make a list called `shops`. Put in the name of every shop in the baker's box that is marked `ok`.

```python exercise
shops = []
# go through baker_rows. row["status"] is the mark and row["shop"] is the name
```

<!-- check
check("Question 2", lambda: shops == ["Flour Mill", "Egg Farm", "Cake Box Co"], 'for row in baker_rows: then if row["status"] == "ok": then shops.append(row["shop"])')
-->

<details>
<summary>See the answer</summary>

```python solution
shops = []
for row in baker_rows:
    if row["status"] == "ok":
        shops.append(row["shop"])
```
</details>

**3. The tax.** How much tax did the painter, the baker and the gardener pay all together? Go through all their receipts. Find the line that starts with `tax` in each one. Add the money into `tax`.

Some receipts have no tax line. That is fine. Your tools give 0 for those.

```python exercise
tax = 0
# painter + baker + gardener is one long list of receipts. Go through it with a for
```

<!-- check
check("Question 3", lambda: round(tax, 2) == 2.6, 'for receipt in painter + baker + gardener: then tax = tax + read_money(last_word(find_line(receipt, "tax")))')
-->

<details>
<summary>See the answer</summary>

```python solution
tax = 0
for receipt in painter + baker + gardener:
    tax = tax + read_money(last_word(find_line(receipt, "tax")))
```

0.30 + 0.80 + 1.50 = 2.60
</details>

## Test yourself

<details>
<summary>1. What does the helper do, in one sentence?</summary>

It reads each receipt, writes one row for it, adds up the money, and names the ones a person should check.
</details>

<details>
<summary>2. Which three things do we take from each receipt?</summary>

The shop, the date and the total.
</details>

<details>
<summary>3. A receipt has a Subtotal and a Total. Which one do we want, and why?</summary>

The Total. It is what the person really paid. The Subtotal is the price before tax.
</details>

<details>
<summary>4. How does the helper know where one receipt ends and the next one starts?</summary>

There is an empty line between them. In code that is `"\n\n"`, and `split` cuts the text there.
</details>

<details>
<summary>5. Why do we use .lower() before we look for "total"?</summary>

Some shops write `TOTAL` and some write `Total`. Small letters make them look the same.
</details>

<details>
<summary>6. What does read_money("price") give you, and why?</summary>

0. The word `price` can't be turned into a number, so the helper does what `except` says and gives back 0.
</details>

<details>
<summary>7. A receipt has a total but no date. What mark does it get?</summary>

`check`. The helper marks a row to check if the total is 0 or the date is empty.
</details>

<details>
<summary>8. The summary says "Please check: Book Nook". Is the money spent right?</summary>

Not yet. The Book Nook price is missing, so the sum is too low until somebody looks.
</details>

<details>
<summary>9. A row is marked ok. Can it still be wrong?</summary>

Yes. `Total: see page 2` gives 2.0 and is marked `ok`. That is why you compare a few receipts with the list.
</details>

<details>
<summary>10. Rosa has some receipts in dollars and some in pounds. What should she do?</summary>

Put them in two boxes, one for each kind of money. The helper would add them together as if they were the same.
</details>

## Practice work

**Build one with your own receipts.**

1. Find five receipts of your own.
2. Type them into a plain text file. Put the shop first, then a Date line, then a Total line.
3. Leave one empty line between receipts, and no empty lines inside a receipt.
4. Add up the totals with a calculator. Write down the answer.
5. Now open the [fill-in-the-boxes notebook](https://colab.research.google.com/github/HackrLife/Automations/blob/main/receipts-tracker/run.ipynb) and run your receipts through it.
6. Look at the sum. Is it the same as your calculator?
7. If it says `Please check`, find that receipt and see what is missing.

**You have done it well if** the helper gives the same sum as your calculator, and you can say why any receipt was marked to check.

## You built this

You can now make a helper that turns loose receipts into one tidy list, and tells somebody which ones to look at. Here is where to go next:

- **Use it:** [the notebook with boxes](https://colab.research.google.com/github/HackrLife/Automations/blob/main/receipts-tracker/run.ipynb), or [the free n8n file](free-workflow.json)
- **Go deeper:** [the full tutorial](https://www.hackrlife.com/p/receipts-expense-log-n8n) adds Gmail, Gemini and Google Sheets
- **Next use case:** [turn one piece of writing into three](../blog-drafts/learn.md), a short post, a thread and an email from the same words
