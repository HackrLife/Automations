# Chapter 7: Clean a whole file

[Course home](../COURSE.md) · Back: [Chapter 6](06-first-pipeline.md) · Next: [Chapter 8, add it up](08-add-it-up.md)

**[Open this chapter as a notebook in Colab](https://colab.research.google.com/github/HackrLife/Automations/blob/main/foundations/07-clean-a-whole-file.ipynb)** and work through it there.

**Time:** 60 minutes · **You need:** a browser and a Google account

## Start here

In chapter 3 you cleaned rows by hand and chose **keep, fix or flag** for each value. That works for ten rows. For a thousand you need the computer to do it.

You already know every command. This chapter puts them inside a pipeline. Each one makes **two** files:

- one that is **ready** to use
- one **to check**, for the rows that need a person

**Run the first cell.** It makes four messy practice files.

If Colab says **Too many sessions**, your last notebook is still running. Click **Manage sessions**, use the bin beside the old one, and try again.

<!-- setup
FILES = {
    "messy_orders.csv": """customer,product,quantity,unit_price,paid
  The Daily Grind,House Blend,12,$18.50,NO
Corner Cup ,House Blend,6,$18.50,Yes
Mina's Bakery,Decaf,,$21.00,no
 Station Cafe,Single Origin,8,$26.00,YES
""",
    "messy_expenses.csv": """item,date,amount,claimed
 Taxi,2026-11-04,42 dollars,NO
Team lunch ,2026-11-05,87 dollars,Yes
Train ticket,2026-11-09,ten dollars,no
  Printer paper,2026-11-12,12 dollars,No
""",
    "messy_bookings.csv": """client,service,price,confirmed
 Priya,Haircut,45 AUD,NO
Tom ,Beard trim,25 AUD,Yes
Aisha,Colour,?,no
  Leo,Haircut,45 AUD,YES
""",
    "messy_loans.csv": """borrower,book,days_late,returned
 Sam,Dune,3 days,NO
Grace ,Emma,0 days,Yes
Omar,Beloved,unknown,no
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

### Two tools to save you typing

In chapter 6 you copied the same **read** and **save** lines every time. You can give those lines a name and use the name instead. Run this cell once:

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

Nothing happens yet. You have made two tools:

- `read_file("orders.csv")` reads a file and gives you the rows.
- `save_file("new.csv", rows)` saves rows to a new file.

`def` is the word that makes a tool. You don't need to write your own. Copy these two into any notebook and use them.

## Copy these three first

### Example 1: orders

`messy_orders.csv` looks like this. Look for the extra spaces, the `$`, the capitals and the empty box.

| customer | product | quantity | unit_price | paid |
| --- | --- | --- | --- | --- |
| `  The Daily Grind` | House Blend | 12 | $18.50 | NO |
| `Corner Cup ` | House Blend | 6 | $18.50 | Yes |
| Mina's Bakery | Decaf | | $21.00 | no |
| ` Station Cafe` | Single Origin | 8 | $26.00 | YES |

```python
rows = read_file("messy_orders.csv")

ready = []
to_check = []
for row in rows:
    # FIX what is safe to fix
    row["customer"] = row["customer"].strip()
    row["unit_price"] = row["unit_price"].replace("$", "")
    row["paid"] = row["paid"].lower()

    # FLAG what needs a person
    if row["quantity"].isdigit():
        ready.append(row)
    else:
        to_check.append(row)

save_file("orders_ready.csv", ready)
save_file("orders_to_check.csv", to_check)
print(len(rows), "in,", len(ready), "ready,", len(to_check), "to check")
print(ready[0])
```

```text
4 in, 3 ready, 1 to check
{'customer': 'The Daily Grind', 'product': 'House Blend', 'quantity': '12', 'unit_price': '18.50', 'paid': 'no'}
```

There is one new command. `.isdigit()` asks "is this only digits?" For `12` the answer is yes. For an empty box, `ten` or `-5`, the answer is no.

`else` means "if the answer was no, do this instead".

### Example 2: expenses

| item | date | amount | claimed |
| --- | --- | --- | --- |
| ` Taxi` | 2026-11-04 | 42 dollars | NO |
| `Team lunch ` | 2026-11-05 | 87 dollars | Yes |
| Train ticket | 2026-11-09 | ten dollars | no |
| `  Printer paper` | 2026-11-12 | 12 dollars | No |

```python
rows = read_file("messy_expenses.csv")

ready = []
to_check = []
for row in rows:
    # FIX what is safe to fix
    row["item"] = row["item"].strip()
    row["amount"] = row["amount"].replace(" dollars", "")
    row["claimed"] = row["claimed"].lower()

    # FLAG what needs a person
    if row["amount"].isdigit():
        ready.append(row)
    else:
        to_check.append(row)

save_file("expenses_ready.csv", ready)
save_file("expenses_to_check.csv", to_check)
print(len(rows), "in,", len(ready), "ready,", len(to_check), "to check")
print(ready[0])
```

```text
4 in, 3 ready, 1 to check
{'item': 'Taxi', 'date': '2026-11-04', 'amount': '42', 'claimed': 'no'}
```

### Example 3: bookings

| client | service | price | confirmed |
| --- | --- | --- | --- |
| ` Priya` | Haircut | 45 AUD | NO |
| `Tom ` | Beard trim | 25 AUD | Yes |
| Aisha | Colour | ? | no |
| `  Leo` | Haircut | 45 AUD | YES |

```python
rows = read_file("messy_bookings.csv")

ready = []
to_check = []
for row in rows:
    # FIX what is safe to fix
    row["client"] = row["client"].strip()
    row["price"] = row["price"].replace(" AUD", "")
    row["confirmed"] = row["confirmed"].lower()

    # FLAG what needs a person
    if row["price"].isdigit():
        ready.append(row)
    else:
        to_check.append(row)

save_file("bookings_ready.csv", ready)
save_file("bookings_to_check.csv", to_check)
print(len(rows), "in,", len(ready), "ready,", len(to_check), "to check")
print(ready[0])
```

```text
4 in, 3 ready, 1 to check
{'client': 'Priya', 'service': 'Haircut', 'price': '45', 'confirmed': 'no'}
```

### What was the same each time?

| | Remove spaces | Remove a word or symbol | Small letters | Must be digits |
| --- | --- | --- | --- | --- |
| Orders | `customer` | `$` in `unit_price` | `paid` | `quantity` |
| Expenses | `item` | ` dollars` in `amount` | `claimed` | `amount` |
| Bookings | `client` | ` AUD` in `price` | `confirmed` | `price` |

Fix first, then flag. Two files come out. The two counts add up to the number that went in.

### Example 4: you change it

Clean `messy_loans.csv`.

| borrower | book | days_late | returned |
| --- | --- | --- | --- |
| ` Sam` | Dune | 3 days | NO |
| `Grace ` | Emma | 0 days | Yes |
| Omar | Beloved | unknown | no |

Copy any example and change it. Take the spaces off `borrower`, take ` days` off `days_late`, make `returned` small letters, and check that `days_late` is digits. Save `loans_ready.csv` and `loans_to_check.csv`.

```python exercise
ready = []
to_check = []
# paste an example here and change it
```

<!-- check
check("Ready", lambda: [(row["borrower"], row["days_late"], row["returned"]) for row in ready] == [("Sam", "3", "no"), ("Grace", "0", "yes")], 'The word to remove is " days", with a space in front')
check("To check", lambda: [row["borrower"] for row in to_check] == ["Omar"], 'Flag a row when row["days_late"] is not digits')
check("Files", lambda: "Dune" in open("loans_ready.csv").read() and "Beloved" in open("loans_to_check.csv").read(), 'Save "loans_ready.csv" and "loans_to_check.csv"')
-->

<details>
<summary>See the answer</summary>

```python solution
rows = read_file("messy_loans.csv")

ready = []
to_check = []
for row in rows:
    row["borrower"] = row["borrower"].strip()
    row["days_late"] = row["days_late"].replace(" days", "")
    row["returned"] = row["returned"].lower()

    if row["days_late"].isdigit():
        ready.append(row)
    else:
        to_check.append(row)

save_file("loans_ready.csv", ready)
save_file("loans_to_check.csv", to_check)
print(len(rows), "in,", len(ready), "ready,", len(to_check), "to check")
```
</details>

## Theory

### Part 1: one spelling for one thing

If a file says `Hse Blend` and `House Blend`, the computer sees two products. Swap one for the other:

```python
# 1. the order
product = "Hse Blend"
if product == "Hse Blend":
    product = "House Blend"
print(product)

# 2. the expense
item = "Cab"
if item == "Cab":
    item = "Taxi"
print(item)

# 3. the booking
service = "Hair cut"
if service == "Hair cut":
    service = "Haircut"
print(service)
```

```text
House Blend
Taxi
Haircut
```

**Your turn.** The file says `N` and you want `no`. Finish the `if`.

```python exercise
returned = "N"
if returned == ...:
    returned = "no"
```

<!-- check
check("Part 1", lambda: returned == "no", 'Ask if it is the same as "N", with the quotes')
-->

<details>
<summary>See the answer</summary>

```python solution
returned = "N"
if returned == "N":
    returned = "no"
```
</details>

### Part 2: numbers that make no sense

A number can be a real number and still be wrong. Nobody orders 5,000 bags for one cafe. Choose a limit and flag anything over it.

```python
# 1. the order: more than 500 bags?
if float("5000") > 500:
    print("Check the quantity")

# 2. the expense: a taxi for more than $300?
if float("420") > 300:
    print("Check the taxi")

# 3. the booking: a haircut for less than $10?
if float("4.5") < 10:
    print("Check the price")
```

```text
Check the quantity
Check the taxi
Check the price
```

You choose the limits, because you know your work and the computer doesn't. They come from the "Allowed" column you wrote in chapter 2.

### Part 3: the same row twice

Keep a list of the numbers you have seen. If a number is already on the list, it is a repeat.

```python
# 1. order numbers
seen = []
for number in ["1001", "1002", "1001"]:
    if number in seen:
        print("Repeat order:", number)
    else:
        seen.append(number)

# 2. receipt numbers
seen = []
for number in ["R7", "R7", "R8"]:
    if number in seen:
        print("Repeat receipt:", number)
    else:
        seen.append(number)

# 3. booking numbers
seen = []
for number in ["B1", "B2", "B3", "B2"]:
    if number in seen:
        print("Repeat booking:", number)
    else:
        seen.append(number)
```

```text
Repeat order: 1001
Repeat receipt: R7
Repeat booking: B2
```

`in` asks "is it somewhere in the list?" This is why every row needs its own number.

### Part 4: say why

A row on the "to check" list should say what is wrong. Add a column called `why` before you put it there.

```python
# 1. the order
row = {"customer": "Mina's Bakery", "quantity": ""}
row["why"] = "no quantity"
print(row)

# 2. the expense
row = {"item": "Train ticket", "amount": "ten"}
row["why"] = f"amount is {row['amount']}"
print(row)

# 3. the booking
row = {"client": "Aisha", "price": "?"}
row["why"] = f"price is {row['price']}"
print(row)
```

```text
{'customer': "Mina's Bakery", 'quantity': '', 'why': 'no quantity'}
{'item': 'Train ticket', 'amount': 'ten', 'why': 'amount is ten'}
{'client': 'Aisha', 'price': '?', 'why': 'price is ?'}
```

The person who checks the list will thank you, and it may be you.

### Part 5: count, every time

Rows in must equal ready plus to check. Let the computer do that sum too:

```python
# 1. orders
print(4 == 3 + 1)

# 2. expenses
print(4 == 3 + 1)

# 3. bookings, where one row got lost
print(4 == 2 + 1)
```

```text
True
True
False
```

`False` means you have lost a row. Find it before you trust the file. In a real pipeline you would write `print(len(rows) == len(ready) + len(to_check))`.

## Practice

**1. The order.** Go through `prices` and make a list called `clean_prices` without the `$`.

```python exercise
prices = ["$18.50", "$21.00", "$26.00"]
clean_prices = []
# write a for loop
```

<!-- check
check("Question 1", lambda: clean_prices == ["18.50", "21.00", "26.00"], 'for price in prices: then, four spaces in, clean_prices.append(price.replace("$", ""))')
-->

<details>
<summary>See the answer</summary>

```python solution
prices = ["$18.50", "$21.00", "$26.00"]
clean_prices = []
for price in prices:
    clean_prices.append(price.replace("$", ""))
```
</details>

**2. The expense.** Put every amount that isn't digits into a list called `ask_about`.

```python exercise
amounts = ["42", "ten", "12", ""]
ask_about = []
# write a for loop with an if and an else, or use "not"
```

<!-- check
check("Question 2", lambda: ask_about == ["ten", ""], "You can write: if not amount.isdigit():")
-->

<details>
<summary>See the answer</summary>

```python solution
amounts = ["42", "ten", "12", ""]
ask_about = []
for amount in amounts:
    if not amount.isdigit():
        ask_about.append(amount)
```

`not` turns the question around: "if it is not digits".
</details>

**3. The booking.** Clean every name in `clients`. Take off the spaces and save them in `clean_clients`.

```python exercise
clients = [" Priya", "Tom ", "  Leo  "]
clean_clients = []
# write a for loop
```

<!-- check
check("Question 3", lambda: clean_clients == ["Priya", "Tom", "Leo"], "Use .strip() on each one, then append it")
-->

<details>
<summary>See the answer</summary>

```python solution
clients = [" Priya", "Tom ", "  Leo  "]
clean_clients = []
for client in clients:
    clean_clients.append(client.strip())
```
</details>

## Test yourself

<details>
<summary>1. What does <code>"ten".isdigit()</code> give you?</summary>

`False`. It is a word.
</details>

<details>
<summary>2. What about <code>"18.50".isdigit()</code>?</summary>

`False`, because of the dot. `.isdigit()` is for whole numbers. For prices with cents, take the dot out first, only for the question: `price.replace(".", "").isdigit()`.
</details>

<details>
<summary>3. Why fix before you flag?</summary>

`42 dollars` isn't digits and `42` is. If you flag first, you send good rows to a person for no reason.
</details>

<details>
<summary>4. 200 rows in, 180 ready, 15 to check. Is that all right?</summary>

No. 180 and 15 make 195, so 5 rows are missing.
</details>

<details>
<summary>5. A price is empty. Should the pipeline put in the usual price?</summary>

No. That is a guess, and nobody will ever know it was made. Flag it.
</details>

<details>
<summary>6. What does <code>else</code> mean?</summary>

"If the answer was no, do this instead."
</details>

## Practice work

**First, make the orders cleaner better.** Start from example 1 and add one line, so that each row in `to_check` has a `why` column that says `quantity is missing`.

```python exercise
ready = []
to_check = []
# paste example 1 here and add the why line in the right place
```

<!-- check
check("Why", lambda: len(ready) == 3 and [row["why"] for row in to_check] == ["quantity is missing"], 'After else: and before to_check.append(row), write row["why"] = "quantity is missing"')
-->

<details>
<summary>See one solution</summary>

```python solution
rows = read_file("messy_orders.csv")

ready = []
to_check = []
for row in rows:
    row["customer"] = row["customer"].strip()
    row["unit_price"] = row["unit_price"].replace("$", "")
    row["paid"] = row["paid"].lower()

    if row["quantity"].isdigit():
        ready.append(row)
    else:
        row["why"] = "quantity is missing"
        to_check.append(row)

save_file("orders_ready.csv", ready)
save_file("orders_to_check.csv", to_check)
```
</details>

**Then clean your own file.**

1. Upload the messy copy of your table from chapter 3.
2. Write down what should be ready and what should be flagged, before you run anything.
3. Copy an example. Change the file names and the four column names.
4. Run it and compare the result with what you wrote.

**You have done it well if** the two counts add up and every row on the "to check" list belongs there.
