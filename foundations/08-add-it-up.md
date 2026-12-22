# Chapter 8: Add it up

[Course home](../COURSE.md) · Back: [Chapter 7](07-clean-a-whole-file.md) · Next: [Chapter 9, get data from the web](09-data-from-the-web.md)

**[Open this chapter as a notebook in Colab](https://colab.research.google.com/github/HackrLife/Automations/blob/main/foundations/08-add-it-up.ipynb)** and work through it there.

**Time:** 50 minutes · **You need:** a browser and a Google account

## Start here

Nobody wants to read a list of 500 orders. They want to know which coffee sells best. To answer that, you turn many rows into a few.

You could do it with pen and paper. Write the name of each coffee, go down the list, and add each order to the right one. The computer does it the same way.

**Run the first cell.** It makes four clean practice files.

If Colab says **Too many sessions**, your last notebook is still running. Click **Manage sessions**, use the bin beside the old one, and try again.

<!-- setup
FILES = {
    "orders.csv": """customer,product,total
The Daily Grind,House Blend,222
Corner Cup,House Blend,111
Mina's Bakery,Decaf,84
Station Cafe,Single Origin,208
Harbour Kiosk,Decaf,105
Corner Cup,Single Origin,52
""",
    "expenses.csv": """item,type,amount
Taxi,Travel,42
Team lunch,Food,87
Train ticket,Travel,18
Printer paper,Office,12
Coffee,Food,6
Pens,Office,9
""",
    "bookings.csv": """client,service,price
Priya,Haircut,45
Tom,Beard trim,25
Aisha,Colour,120
Leo,Haircut,45
Mia,Colour,120
Ben,Haircut,45
""",
    "loans.csv": """book,borrower,days_late
Dune,Sam,3
Emma,Grace,2
Beloved,Sam,5
Middlemarch,Grace,1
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

Here are your two tools from chapter 7 again. Run this cell too.

```python
import csv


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
```

## Copy these three first

### Example 1: how much did we sell of each coffee?

| customer | product | total |
| --- | --- | --- |
| The Daily Grind | House Blend | 222 |
| Corner Cup | House Blend | 111 |
| Mina's Bakery | Decaf | 84 |
| Station Cafe | Single Origin | 208 |
| Harbour Kiosk | Decaf | 105 |
| Corner Cup | Single Origin | 52 |

```python
rows = read_file("orders.csv")

totals = {}
for row in rows:
    name = row["product"]
    totals[name] = totals.get(name, 0) + float(row["total"])

for name in totals:
    print(name, totals[name])
```

```text
House Blend 333.0
Decaf 189.0
Single Origin 260.0
```

### Example 2: how much did I spend on each type of thing?

| item | type | amount |
| --- | --- | --- |
| Taxi | Travel | 42 |
| Team lunch | Food | 87 |
| Train ticket | Travel | 18 |
| Printer paper | Office | 12 |
| Coffee | Food | 6 |
| Pens | Office | 9 |

```python
rows = read_file("expenses.csv")

totals = {}
for row in rows:
    name = row["type"]
    totals[name] = totals.get(name, 0) + float(row["amount"])

for name in totals:
    print(name, totals[name])
```

```text
Travel 60.0
Food 93.0
Office 21.0
```

### Example 3: how much did each service bring in?

| client | service | price |
| --- | --- | --- |
| Priya | Haircut | 45 |
| Tom | Beard trim | 25 |
| Aisha | Colour | 120 |
| Leo | Haircut | 45 |
| Mia | Colour | 120 |
| Ben | Haircut | 45 |

```python
rows = read_file("bookings.csv")

totals = {}
for row in rows:
    name = row["service"]
    totals[name] = totals.get(name, 0) + float(row["price"])

for name in totals:
    print(name, totals[name])
```

```text
Haircut 135.0
Beard trim 25.0
Colour 240.0
```

### What changed each time?

| | File | One total for each | Add up |
| --- | --- | --- | --- |
| Orders | `orders.csv` | `product` | `total` |
| Expenses | `expenses.csv` | `type` | `amount` |
| Bookings | `bookings.csv` | `service` | `price` |

Three words change. The rest stays the same.

Any question that sounds like "how much for **each** ______?" can be answered this way.

### Example 4: you change the three things

How many days late is each **borrower**, in total? The file is `loans.csv` and the number to add up is `days_late`.

```python exercise
totals = {}
# paste an example here and change three things
```

<!-- check
check("Example 4", lambda: totals == {"Sam": 8, "Grace": 3}, 'The name is row["borrower"] and the number is row["days_late"]')
-->

<details>
<summary>See the answer</summary>

```python solution
rows = read_file("loans.csv")

totals = {}
for row in rows:
    name = row["borrower"]
    totals[name] = totals.get(name, 0) + float(row["days_late"])

for name in totals:
    print(name, totals[name])
```
</details>

## Theory

### How the adding line works

This is the only hard line in the chapter:

```
totals[name] = totals.get(name, 0) + float(row["total"])
```

Think of `totals` as a sheet of paper with names and numbers. `totals.get(name, 0)` means "what have I written next to this name so far? If nothing, call it 0". Then you add the new number and write the answer back.

Go through the first four orders by hand:

| Row | Written so far | Add | Write |
| --- | --- | --- | --- |
| House Blend, 222 | nothing, so 0 | 222 | House Blend 222 |
| House Blend, 111 | 222 | 111 | House Blend 333 |
| Decaf, 84 | nothing, so 0 | 84 | Decaf 84 |
| Single Origin, 208 | nothing, so 0 | 208 | Single Origin 208 |

You don't have to remember this line. Copy it.

### Part 1: how many?

`len` counts the rows. To count only some of them, start at 0 and add 1 each time.

```python
orders = read_file("orders.csv")
expenses = read_file("expenses.csv")
bookings = read_file("bookings.csv")

# 1. orders: how many altogether?
print(len(orders), "orders")

# 2. expenses: how many were travel?
count = 0
for row in expenses:
    if row["type"] == "Travel":
        count = count + 1
print(count, "travel expenses")

# 3. bookings: how many haircuts?
count = 0
for row in bookings:
    if row["service"] == "Haircut":
        count = count + 1
print(count, "haircuts")
```

```text
6 orders
2 travel expenses
3 haircuts
```

**Your turn.** Count the orders for Decaf and store the answer in `decaf`.

```python exercise
decaf = 0
# write a for with an if inside it
```

<!-- check
check("Part 1", lambda: decaf == 2, 'if row["product"] == "Decaf": then, further in, decaf = decaf + 1')
-->

<details>
<summary>See the answer</summary>

```python solution
decaf = 0
for row in orders:
    if row["product"] == "Decaf":
        decaf = decaf + 1
```
</details>

### Part 2: what is the average?

Add them all up, then divide by how many there are. `/` means divide.

```python
# 1. orders
total = 0
for row in orders:
    total = total + float(row["total"])
print(f"Average order: ${total / len(orders):.2f}")

# 2. expenses
total = 0
for row in expenses:
    total = total + float(row["amount"])
print(f"Average expense: ${total / len(expenses):.2f}")

# 3. bookings
total = 0
for row in bookings:
    total = total + float(row["price"])
print(f"Average booking: ${total / len(bookings):.2f}")
```

```text
Average order: $130.33
Average expense: $29.00
Average booking: $66.67
```

Be careful with averages. One very big order pulls the average up, and then it describes nobody. Look at the biggest and smallest as well.

### Part 3: which is the biggest?

Remember the biggest one so far. When you meet a bigger one, remember that instead.

```python
# 1. orders
biggest = orders[0]
for row in orders:
    if float(row["total"]) > float(biggest["total"]):
        biggest = row
print("Biggest order:", biggest["customer"], biggest["total"])

# 2. expenses
biggest = expenses[0]
for row in expenses:
    if float(row["amount"]) > float(biggest["amount"]):
        biggest = row
print("Biggest expense:", biggest["item"], biggest["amount"])

# 3. bookings
biggest = bookings[0]
for row in bookings:
    if float(row["price"]) > float(biggest["price"]):
        biggest = row
print("Biggest booking:", biggest["client"], biggest["price"])
```

```text
Biggest order: The Daily Grind 222
Biggest expense: Team lunch 87
Biggest booking: Aisha 120
```

Aisha and Mia both paid 120. This finds the first one only, so check for ties when they matter.

### Part 4: check your total

Add up your small totals. They should match the big one.

```python
# 1. orders
print(333 + 189 + 260, "should be", 222 + 111 + 84 + 208 + 105 + 52)

# 2. expenses
print(60 + 93 + 21, "should be", 42 + 87 + 18 + 12 + 6 + 9)

# 3. bookings
print(135 + 25 + 240, "should be", 45 + 25 + 120 + 45 + 120 + 45)
```

```text
782 should be 782
174 should be 174
400 should be 400
```

If they don't match, a row was missed or counted twice.

### Part 5: save the answer

`totals` isn't a list of rows, so turn it into one before you save.

```python
# 1. orders
totals = {"House Blend": 333, "Decaf": 189, "Single Origin": 260}
summary = []
for name in totals:
    summary.append({"product": name, "total": totals[name]})
save_file("sales_by_product.csv", summary)
print(summary[0])

# 2. expenses
totals = {"Travel": 60, "Food": 93, "Office": 21}
summary = []
for name in totals:
    summary.append({"type": name, "amount": totals[name]})
save_file("spend_by_type.csv", summary)
print(summary[0])

# 3. bookings
totals = {"Haircut": 135, "Beard trim": 25, "Colour": 240}
summary = []
for name in totals:
    summary.append({"service": name, "price": totals[name]})
save_file("money_by_service.csv", summary)
print(summary[0])
```

```text
{'product': 'House Blend', 'total': 333}
{'type': 'Travel', 'amount': 60}
{'service': 'Haircut', 'price': 135}
```

You can open these files in a spreadsheet and make a chart from them.

## Practice

**1. Orders.** How much did each **customer** spend? Store the answer in `by_customer`.

```python exercise
by_customer = {}
# write the loop
```

<!-- check
check("Question 1", lambda: by_customer.get("Corner Cup") == 163 and len(by_customer) == 5, 'Same as example 1, with row["customer"] as the name and by_customer in place of totals')
-->

<details>
<summary>See the answer</summary>

```python solution
by_customer = {}
for row in orders:
    name = row["customer"]
    by_customer[name] = by_customer.get(name, 0) + float(row["total"])
```
</details>

**2. Expenses.** What did everything cost altogether? Store it in `spent`.

```python exercise
spent = 0
# write the loop
```

<!-- check
check("Question 2", lambda: spent == 174, 'spent = spent + float(row["amount"])')
-->

<details>
<summary>See the answer</summary>

```python solution
spent = 0
for row in expenses:
    spent = spent + float(row["amount"])
```
</details>

**3. Bookings.** How many bookings were there for each service? Add 1 each time in place of the price. Store it in `how_many`.

```python exercise
how_many = {}
# write the loop
```

<!-- check
check("Question 3", lambda: how_many == {"Haircut": 3, "Beard trim": 1, "Colour": 2}, "how_many[name] = how_many.get(name, 0) + 1")
-->

<details>
<summary>See the answer</summary>

```python solution
how_many = {}
for row in bookings:
    name = row["service"]
    how_many[name] = how_many.get(name, 0) + 1
```
</details>

## Test yourself

<details>
<summary>1. Which three things change when you add up a different file?</summary>

The file, the column you want one total for, and the column you add up.
</details>

<details>
<summary>2. What does <code>totals.get("Tea", 0)</code> give you if there is no Tea yet?</summary>

`0`.
</details>

<details>
<summary>3. Your totals show both <code>Decaf</code> and <code>decaf</code>. What went wrong?</summary>

The file wasn't cleaned. Go back to chapter 7 and make them the same first.
</details>

<details>
<summary>4. Nine people paid $10 and one paid $910. What is the average, and is it useful?</summary>

It is $100, and nobody paid anything like that. Say "most paid $10 and one paid $910".
</details>

<details>
<summary>5. The small totals add up to 780 and the big total is 782. What do you do?</summary>

Find the missing 2 before you show anyone.
</details>

<details>
<summary>6. Can you add up order numbers?</summary>

Python will do it if you ask. The answer means nothing, because an order number is a name.
</details>

## Practice work

**First, make a report for Harbour Lane.** Work out the sales for each product from `orders.csv`, then save `report.csv` with two columns, `product` and `total`. Call your list of rows `summary`.

```python exercise
summary = []
# 1. read orders.csv   2. add up each product   3. fill summary   4. save report.csv
```

<!-- check
check("The rows", lambda: summary == [{"product": "House Blend", "total": 333}, {"product": "Decaf", "total": 189}, {"product": "Single Origin", "total": 260}], "Use example 1 to make totals, then part 5 to turn it into rows")
check("The file", lambda: "Single Origin" in open("report.csv").read(), 'Save it with save_file("report.csv", summary)')
-->

<details>
<summary>See one solution</summary>

```python solution
rows = read_file("orders.csv")

totals = {}
for row in rows:
    name = row["product"]
    totals[name] = totals.get(name, 0) + float(row["total"])

summary = []
for name in totals:
    summary.append({"product": name, "total": totals[name]})
save_file("report.csv", summary)
```
</details>

**Then do your own.**

1. Write a question about your table that sounds like "how much for each ______?" or "how many for each ______?"
2. Work it out by hand for your first few rows.
3. Upload your clean file, copy an example and change the three things.
4. Check that the small totals add up to the big one.

**You have done it well if** the answer tells you something you didn't know, and you can show that it is right.
