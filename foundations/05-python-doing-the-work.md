# Chapter 5: Your first data pipeline

[Course home](../COURSE.md) · Back: [Chapter 4](04-python-first-steps.md) · Next: [Chapter 6, first steps in n8n](06-n8n-first-steps.md)

**[Open this chapter as a notebook in Colab](https://colab.research.google.com/github/HackrLife/Automations/blob/main/foundations/05-python-doing-the-work.ipynb)** and work through it there.

**Time:** 60 minutes · **You need:** a browser and a Google account

## Start here

A data pipeline sounds grand. It means three steps:

1. **Read** a file.
2. **Pick** or change the rows you care about.
3. **Save** a new file.

Every automation in this course is those three steps with different things at each end. You are about to run three of them, and then write your own by changing three words.

**Run the first cell** before anything else. It puts four small practice files in your notebook. All of them are made up.

If Colab says **Too many sessions**, your last notebook is still running. Click **Manage sessions**, use the bin beside the old one, and try again.

<!-- setup
FILES = {
    "orders.csv": """customer,product,quantity,unit_price,paid
The Daily Grind,House Blend,12,18.50,no
Corner Cup,House Blend,6,18.50,yes
Mina's Bakery,Decaf,4,21.00,no
Station Cafe,Single Origin,8,26.00,yes
Harbour Kiosk,Decaf,5,21.00,no
""",
    "expenses.csv": """date,item,amount,claimed
2026-11-04,Taxi to the airport,42.00,no
2026-11-05,Team lunch,86.50,yes
2026-11-09,Train ticket,18.20,no
2026-11-12,Printer paper,12.00,no
""",
    "bookings.csv": """client,service,date,price,confirmed
Priya,Haircut,2026-11-06,45,no
Tom,Beard trim,2026-11-06,25,yes
Aisha,Colour,2026-11-07,120,no
Leo,Haircut,2026-11-07,45,yes
""",
    "loans.csv": """book,borrower,days_late,returned
Dune,Sam,3,no
Emma,Grace,0,yes
Beloved,Omar,5,no
""",
}
for name, text in FILES.items():
    with open(name, "w") as file:
        file.write(text)


def check(name, test, hint):
    try:
        right = bool(test())
    except Exception:
        right = False
    print(f"{name}: correct" if right else f"{name}: not yet. {hint}")


print("Ready:", ", ".join(FILES))
-->

## Copy these three first

### Example 1: which orders haven't been paid?

`orders.csv` looks like this:

| customer | product | quantity | unit_price | paid |
| --- | --- | --- | --- | --- |
| The Daily Grind | House Blend | 12 | 18.50 | no |
| Corner Cup | House Blend | 6 | 18.50 | yes |
| Mina's Bakery | Decaf | 4 | 21.00 | no |
| Station Cafe | Single Origin | 8 | 26.00 | yes |
| Harbour Kiosk | Decaf | 5 | 21.00 | no |

```python
import csv

# 1. READ the file
with open("orders.csv") as file:
    rows = list(csv.DictReader(file))

# 2. PICK the rows
picked = []
for row in rows:
    if row["paid"] == "no":
        picked.append(row)

# 3. SAVE a new file
with open("orders_unpaid.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(picked)

print(len(rows), "rows in,", len(picked), "rows out")
```

```text
5 rows in, 3 rows out
```

That is a working pipeline. To see the file it made, click the **folder** on the left of Colab and open `orders_unpaid.csv`. The three dots beside it let you download it.

### Example 2: which expenses haven't I claimed?

The same code again. Before you run it, find the **three things** that changed.

```python
import csv

# 1. READ the file
with open("expenses.csv") as file:
    rows = list(csv.DictReader(file))

# 2. PICK the rows
picked = []
for row in rows:
    if row["claimed"] == "no":
        picked.append(row)

# 3. SAVE a new file
with open("expenses_to_claim.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(picked)

print(len(rows), "rows in,", len(picked), "rows out")
```

```text
4 rows in, 3 rows out
```

### Example 3: which bookings haven't been confirmed?

```python
import csv

# 1. READ the file
with open("bookings.csv") as file:
    rows = list(csv.DictReader(file))

# 2. PICK the rows
picked = []
for row in rows:
    if row["confirmed"] == "no":
        picked.append(row)

# 3. SAVE a new file
with open("bookings_to_confirm.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(picked)

print(len(rows), "rows in,", len(picked), "rows out")
```

```text
4 rows in, 2 rows out
```

### What changed each time?

| | File to read | Question to ask | File to save |
| --- | --- | --- | --- |
| Orders | `orders.csv` | `row["paid"] == "no"` | `orders_unpaid.csv` |
| Expenses | `expenses.csv` | `row["claimed"] == "no"` | `expenses_to_claim.csv` |
| Bookings | `bookings.csv` | `row["confirmed"] == "no"` | `bookings_to_confirm.csv` |

Everything else stayed the same, and it will stay the same in your own.

### Example 4: you change the three things

Which library books are still out? The file is `loans.csv`, the column is `returned`, and you should save `loans_still_out.csv`.

Copy the code from any example into this cell and change the three things.

```python exercise
picked = []
# paste the code here, then change three things
```

<!-- check
check("Example 4", lambda: [row["book"] for row in picked] == ["Dune", "Beloved"], 'Read "loans.csv" and ask if row["returned"] == "no"')
check("The new file", lambda: "Beloved" in open("loans_still_out.csv").read() and "Emma" not in open("loans_still_out.csv").read(), 'Save it as "loans_still_out.csv"')
-->

<details>
<summary>See the answer</summary>

```python solution
import csv

with open("loans.csv") as file:
    rows = list(csv.DictReader(file))

picked = []
for row in rows:
    if row["returned"] == "no":
        picked.append(row)

with open("loans_still_out.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(picked)

print(len(rows), "rows in,", len(picked), "rows out")
```
</details>

If that worked, you can run a data pipeline. The rest of the chapter explains what each part does and shows you how to do a little more with it.

## Theory

### The parts you copy and never change

Two parts of the code are the same every time, and most people who write Python look them up or copy them.

- **Read** opens the file and turns it into `rows`. `import csv` lets Python work with CSV files.
- **Save** opens a new file, writes the labels, then writes the rows. The `"w"` means "write". If a file with that name already exists, it is **replaced**, so never save over your original.

Your work is in the middle.

### Part 1: a row is something you know already

Read each file and look at its first row:

```python
# 1. orders
with open("orders.csv") as file:
    orders = list(csv.DictReader(file))
print(orders[0])

# 2. expenses
with open("expenses.csv") as file:
    expenses = list(csv.DictReader(file))
print(expenses[0])

# 3. bookings
with open("bookings.csv") as file:
    bookings = list(csv.DictReader(file))
print(bookings[0])
```

```text
{'customer': 'The Daily Grind', 'product': 'House Blend', 'quantity': '12', 'unit_price': '18.50', 'paid': 'no'}
{'date': '2026-11-04', 'item': 'Taxi to the airport', 'amount': '42.00', 'claimed': 'no'}
{'client': 'Priya', 'service': 'Haircut', 'date': '2026-11-06', 'price': '45', 'confirmed': 'no'}
```

It is the JSON from chapter 1: labels and facts in curly brackets. Python counts from **0**, so `[0]` is the first row. Notice the quotes around `'12'`. Numbers from a file are text until you change them.

To get one fact, put its label in square brackets:

```python
print(orders[0]["customer"])
print(expenses[0]["item"])
print(bookings[0]["client"])
```

```text
The Daily Grind
Taxi to the airport
Priya
```

**Your turn.** Store the service in the first booking as `first_service`.

```python exercise
first_service = ...
```

<!-- check
check("Part 1", lambda: first_service == "Haircut", 'Write bookings[0]["service"]')
-->

<details>
<summary>See the answer</summary>

```python solution
first_service = bookings[0]["service"]
```
</details>

### Part 2: `for` goes through every row

```python
# 1. orders
for row in orders:
    print(row["customer"])

# 2. expenses
for row in expenses:
    print(row["item"])

# 3. bookings
for row in bookings:
    print(row["client"])
```

```text
The Daily Grind
Corner Cup
Mina's Bakery
Station Cafe
Harbour Kiosk
Taxi to the airport
Team lunch
Train ticket
Printer paper
Priya
Tom
Aisha
Leo
```

Read it aloud: "for each row in orders, show the customer". Two small things matter, and forgetting them causes most errors:

- The `for` line ends with a **colon**.
- The line underneath starts with **four spaces**. That tells Python it belongs to the `for`.

### Part 3: `if` asks a question

```python
# 1. orders
for row in orders:
    if row["paid"] == "no":
        print("Remind", row["customer"])

# 2. expenses
for row in expenses:
    if float(row["amount"]) > 40:
        print("Needs a receipt:", row["item"])

# 3. bookings
for row in bookings:
    if row["service"] != "Haircut":
        print("Not a haircut:", row["client"])
```

```text
Remind The Daily Grind
Remind Mina's Bakery
Remind Harbour Kiosk
Needs a receipt: Taxi to the airport
Needs a receipt: Team lunch
Not a haircut: Tom
Not a haircut: Aisha
```

| You write | It asks |
| --- | --- |
| `==` | Is it the same? |
| `!=` | Is it different? |
| `>` | Is it more than? |
| `<` | Is it less than? |

One `=` gives a fact a name. Two `==` ask a question. Everybody mixes them up at first.

The second example uses `float()` because the amount came from a file as text.

### Part 4: keep a running total

Start at nothing and add to it as you go through the rows.

```python
# 1. orders: how much are we owed?
total = 0
for row in orders:
    if row["paid"] == "no":
        total = total + float(row["quantity"]) * float(row["unit_price"])
print(f"We are owed ${total:.2f}")

# 2. expenses: how much can I claim?
total = 0
for row in expenses:
    if row["claimed"] == "no":
        total = total + float(row["amount"])
print(f"I can claim ${total:.2f}")

# 3. bookings: how much is not confirmed?
total = 0
for row in bookings:
    if row["confirmed"] == "no":
        total = total + float(row["price"])
print(f"Not confirmed: ${total:.2f}")
```

```text
We are owed $411.00
I can claim $72.20
Not confirmed: $165.00
```

The `print` line has no spaces in front of it, so it runs once, after the last row.

**Your turn.** Add up the price of **all** the bookings and store it in `all_bookings`.

```python exercise
all_bookings = 0
# write your for loop here
```

<!-- check
check("Part 4", lambda: all_bookings == 235, 'for row in bookings: then, four spaces in, all_bookings = all_bookings + float(row["price"])')
-->

<details>
<summary>See the answer</summary>

```python solution
all_bookings = 0
for row in bookings:
    all_bookings = all_bookings + float(row["price"])
```
</details>

### Part 5: add a new column

Give the row a new label and it gets a new column. It will be in the file when you save.

```python
# 1. orders
for row in orders:
    row["total"] = float(row["quantity"]) * float(row["unit_price"])
print(orders[0])

# 2. expenses
for row in expenses:
    row["note"] = f"Claim for {row['item']}"
print(expenses[0])

# 3. bookings
for row in bookings:
    row["message"] = f"Hi {row['client']}, is your {row['service']} still on?"
print(bookings[0])
```

```text
{'customer': 'The Daily Grind', 'product': 'House Blend', 'quantity': '12', 'unit_price': '18.50', 'paid': 'no', 'total': 222.0}
{'date': '2026-11-04', 'item': 'Taxi to the airport', 'amount': '42.00', 'claimed': 'no', 'note': 'Claim for Taxi to the airport'}
{'client': 'Priya', 'service': 'Haircut', 'date': '2026-11-06', 'price': '45', 'confirmed': 'no', 'message': 'Hi Priya, is your Haircut still on?'}
```

Inside an f-string that uses double quotes, put single quotes around the label, as in `{row['client']}`.

## Practice

Use `orders`, `expenses` and `bookings` from the cells above.

**1. Orders.** Make a list called `names` with every customer who hasn't paid.

```python exercise
names = []
# write a for with an if inside it
```

<!-- check
check("Question 1", lambda: names == ["The Daily Grind", "Mina's Bakery", "Harbour Kiosk"], 'Inside the if, write names.append(row["customer"])')
-->

<details>
<summary>See the answer</summary>

```python solution
names = []
for row in orders:
    if row["paid"] == "no":
        names.append(row["customer"])
```

`append` means "add to the end of the list".
</details>

**2. Expenses.** Make a list called `small` with every item that cost less than $20.

```python exercise
small = []
# write a for with an if inside it
```

<!-- check
check("Question 2", lambda: small == ["Train ticket", "Printer paper"], 'The question is float(row["amount"]) < 20')
-->

<details>
<summary>See the answer</summary>

```python solution
small = []
for row in expenses:
    if float(row["amount"]) < 20:
        small.append(row["item"])
```
</details>

**3. Bookings.** Make a list called `messages` with one line for each person who hasn't confirmed, such as `Hi Priya, please confirm`.

```python exercise
messages = []
# write a for with an if inside it
```

<!-- check
check("Question 3", lambda: messages == ["Hi Priya, please confirm", "Hi Aisha, please confirm"], "Inside the if, append f\"Hi {row['client']}, please confirm\"")
-->

<details>
<summary>See the answer</summary>

```python solution
messages = []
for row in bookings:
    if row["confirmed"] == "no":
        messages.append(f"Hi {row['client']}, please confirm")
```
</details>

## Test yourself

<details>
<summary>1. What are the three steps of a pipeline?</summary>

Read, pick or change, save.
</details>

<details>
<summary>2. What is the difference between <code>paid = "no"</code> and <code>paid == "no"</code>?</summary>

The first gives a fact a name. The second asks a question.
</details>

<details>
<summary>3. Your total prints five times when you wanted it once. Why?</summary>

The `print` line has spaces in front of it, so it runs for every row. Move it to the left edge.
</details>

<details>
<summary>4. <code>row["quantity"] * 2</code> gives <code>1212</code>. What happened?</summary>

The quantity is still text, so Python repeated it. Write `float(row["quantity"]) * 2`.
</details>

<details>
<summary>5. You see <code>KeyError: 'Paid'</code>. What do you check?</summary>

The label. The column is called `paid`, with a small p, and it has to match exactly.
</details>

## Practice work

**First, finish the job for Harbour Lane.** Read `orders.csv`, keep the unpaid orders, add a column called `reminder` that says, for example, `Mina's Bakery owes $84.00`, and save `reminders.csv`.

Start from example 1. You only need to add one line, just before `picked.append(row)`.

```python exercise
picked = []
# paste example 1 here, add the reminder line, and change the name of the file you save
```

One warning: the save step uses the labels from the first row, `rows[0]`. The new label has to be in there too. In this file the first row is unpaid, so it is. For your own data, use `picked[0].keys()`, which always works when at least one row was picked.

<!-- check
check("The reminders", lambda: [row["reminder"] for row in picked] == ["The Daily Grind owes $222.00", "Mina's Bakery owes $84.00", "Harbour Kiosk owes $105.00"], "Work out the total with float() twice, then build the sentence with an f-string and :.2f")
check("The new file", lambda: "Harbour Kiosk owes $105.00" in open("reminders.csv").read(), 'Save it as "reminders.csv"')
-->

<details>
<summary>See one solution</summary>

```python solution
import csv

with open("orders.csv") as file:
    rows = list(csv.DictReader(file))

picked = []
for row in rows:
    if row["paid"] == "no":
        total = float(row["quantity"]) * float(row["unit_price"])
        row["reminder"] = f"{row['customer']} owes ${total:.2f}"
        picked.append(row)

with open("reminders.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=picked[0].keys())
    writer.writeheader()
    writer.writerows(picked)

print(len(rows), "rows in,", len(picked), "rows out")
```
</details>

**Then do your own.** Take the table you have kept since chapter 1.

1. Save it as a CSV file. In Google Sheets, that is File, Download, Comma-separated values.
2. In Colab, click the folder on the left and drag your file in.
3. Copy example 1 and change the three things: the file to read, the question to ask and the file to save.
4. Run it, open the new file and check that the count is right.

If your file is messy, put it through the [cleaning notebook](https://colab.research.google.com/github/HackrLife/Automations/blob/main/foundations/clean-your-data.ipynb) first.

**You have done it well if** rows in and rows out are the numbers you expected before you ran it.

## You can use code you can't write

The scripts in the use cases are longer than this one, and you don't have to be able to write them. They are the same three steps, and the values you change sit at the top. When you look inside, you will meet two things you haven't used:

| You will see | It means |
| --- | --- |
| `def clean_price(text):` | Here is a job, and its name is `clean_price`. Later lines use the name to run it |
| `try:` and `except:` | Try this. If it fails, do that instead of stopping |

Recognising them is enough. Keep the [cheat sheet](python-cheatsheet.txt) open beside you.
