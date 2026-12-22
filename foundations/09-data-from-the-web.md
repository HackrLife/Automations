# Chapter 9: Get data from the web

[Course home](../COURSE.md) · Back: [Chapter 8](08-add-it-up.md) · Next: [Chapter 10, run it by itself](10-n8n-run-it-by-itself.md)

**[Open this chapter as a notebook in Colab](https://colab.research.google.com/github/HackrLife/Automations/blob/main/foundations/09-data-from-the-web.ipynb)** and work through it there.

**Time:** 50 minutes · **You need:** a browser and a Google account

## Start here

So far your data came from a file that somebody saved. That file is already old. Many websites will give your pipeline fresh data each time it asks.

You do this yourself every day. You type an address into a browser and a page comes back. Some addresses send back data in place of a page, and that data is usually JSON, which you wrote by hand in chapter 1.

Only the **read** step changes in this chapter. Everything after it is what you did in chapter 6.

Run this cell first.

If Colab says **Too many sessions**, your last notebook is still running. Click **Manage sessions**, use the bin beside the old one, and try again.

<!-- setup
def check(name, test, hint):
    try:
        right = bool(test())
    except Exception:
        right = False
    print(f"{name}: correct" if right else f"{name}: not yet. {hint}")


print("Ready")
-->

You have used the first two of these tools before. The third one, `read_web`, is new. It opens an address and gives you the answer. Run the cell.

```python
import csv
import json
import urllib.request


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


def read_web(address):
    request = urllib.request.Request(address, headers={"User-Agent": "my-first-pipeline"})
    with urllib.request.urlopen(request, timeout=20) as page:
        return json.loads(page.read())
```

## Copy these three first

Open this address in your browser before you begin, so that you can see what the computer sees: [orders.json](https://raw.githubusercontent.com/HackrLife/Automations/main/foundations/data/orders.json)

It starts like this:

```
{
  "shop": "Harbour Lane Coffee",
  "orders": [
    { "customer": "The Daily Grind", "product": "House Blend", "quantity": 12, ...
```

There is a label called `orders`, and the rows are inside it. Web data nearly always has a wrapper like this. **First you open the wrapper, then you use the rows.**

### Example 1: unpaid orders

The rows are inside `orders`.

```python
address = "https://raw.githubusercontent.com/HackrLife/Automations/main/foundations/data/orders.json"
answer = read_web(address)
rows = answer["orders"]

picked = []
for row in rows:
    if row["paid"] == "no":
        picked.append(row)

save_file("web_orders_unpaid.csv", picked)
print(len(rows), "in,", len(picked), "out")
print(picked[0])
```

```text
5 in, 3 out
{'customer': 'The Daily Grind', 'product': 'House Blend', 'quantity': 12, 'unit_price': 18.5, 'paid': 'no'}
```

### Example 2: expenses to claim

Look at [expenses.json](https://raw.githubusercontent.com/HackrLife/Automations/main/foundations/data/expenses.json) first. The rows are inside `expenses`.

```python
address = "https://raw.githubusercontent.com/HackrLife/Automations/main/foundations/data/expenses.json"
answer = read_web(address)
rows = answer["expenses"]

picked = []
for row in rows:
    if row["claimed"] == "no":
        picked.append(row)

save_file("web_expenses_to_claim.csv", picked)
print(len(rows), "in,", len(picked), "out")
print(picked[0])
```

```text
4 in, 3 out
{'date': '2026-11-04', 'item': 'Taxi to the airport', 'amount': 42, 'claimed': 'no'}
```

### Example 3: bookings to confirm

Look at [bookings.json](https://raw.githubusercontent.com/HackrLife/Automations/main/foundations/data/bookings.json) first. The rows are inside `bookings`.

```python
address = "https://raw.githubusercontent.com/HackrLife/Automations/main/foundations/data/bookings.json"
answer = read_web(address)
rows = answer["bookings"]

picked = []
for row in rows:
    if row["confirmed"] == "no":
        picked.append(row)

save_file("web_bookings_to_confirm.csv", picked)
print(len(rows), "in,", len(picked), "out")
print(picked[0])
```

```text
4 in, 2 out
{'client': 'Priya', 'service': 'Haircut', 'date': '2026-11-06', 'price': 45, 'confirmed': 'no'}
```

### What was the same each time?

1. **Ask:** `read_web(address)`
2. **Open the wrapper:** `answer["orders"]`
3. **Pick and save,** as before

Look closely at the first row that was printed. The numbers have no quotes. JSON keeps numbers as numbers, so you don't need `float()` here. With a CSV file you do.

### Example 4: you change it

Find the library books that aren't back. The address is `https://raw.githubusercontent.com/HackrLife/Automations/main/foundations/data/loans.json`. Open it in your browser and find the name of the wrapper. Save `web_loans.csv`.

```python exercise
picked = []
# paste an example here and change it
```

<!-- check
check("Example 4", lambda: [row["book"] for row in picked] == ["Dune", "Beloved"], 'The wrapper is called "loans" and the question is about row["returned"]')
check("The file", lambda: "Beloved" in open("web_loans.csv").read(), 'Save it as "web_loans.csv"')
-->

<details>
<summary>See the answer</summary>

```python solution
address = "https://raw.githubusercontent.com/HackrLife/Automations/main/foundations/data/loans.json"
answer = read_web(address)
rows = answer["loans"]

picked = []
for row in rows:
    if row["returned"] == "no":
        picked.append(row)

save_file("web_loans.csv", picked)
print(len(rows), "in,", len(picked), "out")
```
</details>

## Theory

### What is an API?

You will hear the word **API** a lot. It is an address that gives data to programs. A web page is made for people to look at. An API is made for programs to read.

Think of a cafe. You don't walk into the kitchen. You ask at the counter, in a way the staff understand, and they bring you what you asked for. The API is the counter.

### Part 1: look before you use it

You can't guess the shape of somebody else's data. Print the labels first:

```python
# 1. orders
answer = read_web("https://raw.githubusercontent.com/HackrLife/Automations/main/foundations/data/orders.json")
print(answer.keys())

# 2. expenses
answer = read_web("https://raw.githubusercontent.com/HackrLife/Automations/main/foundations/data/expenses.json")
print(answer.keys())

# 3. bookings
answer = read_web("https://raw.githubusercontent.com/HackrLife/Automations/main/foundations/data/bookings.json")
print(answer.keys())
```

```text
dict_keys(['shop', 'orders'])
dict_keys(['month', 'expenses'])
dict_keys(['salon', 'bookings'])
```

`.keys()` shows the labels. In each one, the first label is a name and the second holds the rows.

### Part 2: open one box at a time

To reach a value deep inside, go in one step at a time. `[0]` is the first row.

```python
# 1. the first customer
answer = read_web("https://raw.githubusercontent.com/HackrLife/Automations/main/foundations/data/orders.json")
print(answer["orders"][0]["customer"])

# 2. the first item
answer = read_web("https://raw.githubusercontent.com/HackrLife/Automations/main/foundations/data/expenses.json")
print(answer["expenses"][0]["item"])

# 3. the first client
answer = read_web("https://raw.githubusercontent.com/HackrLife/Automations/main/foundations/data/bookings.json")
print(answer["bookings"][0]["client"])
```

```text
The Daily Grind
Taxi to the airport
Priya
```

Read the first one aloud: "in the answer, open orders, take the first row, give me the customer".

**Your turn.** Get the **price** of the first booking and store it in `first_price`. `answer` still holds the bookings.

```python exercise
first_price = ...
```

<!-- check
check("Part 2", lambda: first_price == 45, 'answer["bookings"][0]["price"]')
-->

<details>
<summary>See the answer</summary>

```python solution
first_price = answer["bookings"][0]["price"]
```
</details>

### Part 3: when the website doesn't answer

A file on your computer is always there. A website can be slow, broken or gone. Tell your pipeline what to do when that happens, or it will stop with a page of red text.

These three addresses don't exist:

```python
# 1. orders
try:
    rows = read_web("https://raw.githubusercontent.com/HackrLife/Automations/main/foundations/data/no-orders.json")["orders"]
except Exception:
    rows = []
    print("Could not get the orders. Try again later.")

# 2. expenses
try:
    rows = read_web("https://raw.githubusercontent.com/HackrLife/Automations/main/foundations/data/no-expenses.json")["expenses"]
except Exception:
    rows = []
    print("Could not get the expenses. Try again later.")

# 3. bookings
try:
    rows = read_web("https://raw.githubusercontent.com/HackrLife/Automations/main/foundations/data/no-bookings.json")["bookings"]
except Exception:
    rows = []
    print("Could not get the bookings. Try again later.")
```

```text
Could not get the orders. Try again later.
Could not get the expenses. Try again later.
Could not get the bookings. Try again later.
```

`try` means "have a go at this". `except` means "if it goes wrong, do this". Setting `rows = []` gives you an empty list, so the next steps have nothing to do.

Always print a message. "We couldn't check" and "nobody owes us money" are very different, and an empty list looks the same for both.

### Part 4: three live ones to try

These are real services that need no key. The answers change, so yours will be different each time you run them.

**1. The order.** Is the delivery day a public holiday in Australia?

```python live
answer = read_web("https://date.nager.at/api/v3/PublicHolidays/2027/AU")
for holiday in answer:
    print(holiday["date"], holiday["name"])
```

This one has no wrapper. The rows come straight away. Some of these days are holidays in only one state, so check before you plan around one. Change `AU` to `NZ`, `SG` or `GB` for another country. It doesn't cover every country. If yours is missing, you will see an error, and that is what `try` is for.

**2. The expense.** You paid 3,000 yen for a taxi in Tokyo. How much is that in Australian dollars?

```python live
answer = read_web("https://api.frankfurter.dev/v1/latest?base=JPY&symbols=AUD")
rate = answer["rates"]["AUD"]
print(f"3000 yen is ${3000 * rate:.2f}")
```

**3. The booking.** Is it warm enough in Sydney to sit outside?

```python live
answer = read_web("https://api.open-meteo.com/v1/forecast?latitude=-33.87&longitude=151.21&current=temperature_2m")
print(answer["current"]["temperature_2m"], "degrees")
```

The part of an address after the `?` is where you say what you want. In the last one, `latitude` and `longitude` choose the place.

### Good manners

- **Read the rules.** Every service has them. Open-Meteo, for example, is free for personal use, and [a business has to pay](https://open-meteo.com/en/terms).
- **Don't ask too often.** Once an hour is plenty for most things. If you ask hundreds of times a minute, you may be blocked.
- **Keep keys secret.** Some services give you a key, which works like a password. Never put one in a notebook you share. In Colab, use the key picture on the left, called **Secrets**.

## Practice

**1. Orders.** From the web, make a list called `coffees` with the product in every order.

```python exercise
coffees = []
# read orders.json, open the wrapper, write a loop
```

<!-- check
check("Question 1", lambda: coffees == ["House Blend", "House Blend", "Decaf", "Single Origin", "Decaf"], 'for row in answer["orders"]: then append row["product"]')
-->

<details>
<summary>See the answer</summary>

```python solution
coffees = []
answer = read_web("https://raw.githubusercontent.com/HackrLife/Automations/main/foundations/data/orders.json")
for row in answer["orders"]:
    coffees.append(row["product"])
```
</details>

**2. Expenses.** From the web, add up every amount and store it in `spent`.

```python exercise
spent = 0
# read expenses.json, open the wrapper, write a loop
```

<!-- check
check("Question 2", lambda: round(spent, 2) == 158.7, 'spent = spent + row["amount"]')
-->

<details>
<summary>See the answer</summary>

```python solution
spent = 0
answer = read_web("https://raw.githubusercontent.com/HackrLife/Automations/main/foundations/data/expenses.json")
for row in answer["expenses"]:
    spent = spent + row["amount"]
```
</details>

**3. Bookings.** From the web, count the haircuts and store the number in `haircuts`.

```python exercise
haircuts = 0
# read bookings.json, open the wrapper, write a loop with an if
```

<!-- check
check("Question 3", lambda: haircuts == 2, 'if row["service"] == "Haircut": then haircuts = haircuts + 1')
-->

<details>
<summary>See the answer</summary>

```python solution
haircuts = 0
answer = read_web("https://raw.githubusercontent.com/HackrLife/Automations/main/foundations/data/bookings.json")
for row in answer["bookings"]:
    if row["service"] == "Haircut":
        haircuts = haircuts + 1
```
</details>

## Test yourself

<details>
<summary>1. What is an API, in your own words?</summary>

An address that gives data to programs.
</details>

<details>
<summary>2. Which step of the pipeline changes when the data comes from the web?</summary>

Only **read**.
</details>

<details>
<summary>3. You see <code>KeyError: 'order'</code>. What is wrong?</summary>

There is no label called `order`. Print `answer.keys()` and look. It is probably `orders`.
</details>

<details>
<summary>4. Why don't you need <code>float()</code> here?</summary>

JSON keeps numbers as numbers. A CSV file turns everything into text.
</details>

<details>
<summary>5. The website is down and your report says "0 unpaid orders". Is that right?</summary>

No. You don't know how many there are. The report should say that it couldn't check.
</details>

<details>
<summary>6. A friend shares a notebook with a key in it. What should they do?</summary>

Cancel that key and make a new one. Then keep it in Secrets.
</details>

## Practice work

**First, put four chapters together.** Get the orders from the web, keep the unpaid ones, add a `reminder` such as `Mina's Bakery owes $84.00`, and save `web_reminders.csv`. If the website doesn't answer, print a message and carry on with an empty list.

```python exercise
picked = []
# try to read, pick, add the reminder, save
```

<!-- check
check("Reminders", lambda: [row["reminder"] for row in picked] == ["The Daily Grind owes $222.00", "Mina's Bakery owes $84.00", "Harbour Kiosk owes $105.00"], "Inside the if, work out quantity times unit_price, then write the sentence with :.2f")
check("The file", lambda: "Harbour Kiosk owes $105.00" in open("web_reminders.csv").read(), 'Save it as "web_reminders.csv"')
-->

<details>
<summary>See one solution</summary>

```python solution
try:
    rows = read_web("https://raw.githubusercontent.com/HackrLife/Automations/main/foundations/data/orders.json")["orders"]
except Exception:
    rows = []
    print("Could not get the orders. Try again later.")

picked = []
for row in rows:
    if row["paid"] == "no":
        total = row["quantity"] * row["unit_price"]
        row["reminder"] = f"{row['customer']} owes ${total:.2f}"
        picked.append(row)

save_file("web_reminders.csv", picked)
print(len(rows), "in,", len(picked), "out")
```
</details>

**Then use one live service in your own work.** Choose one from part 4. Change the country, the money or the place to one you care about. Save the answer to a file.

**You have done it well if** you can point at each `[ ]` in your code and say which box it opens.

You can now read, change and save data from a file or from the web. One thing is missing: you still have to press the button. Chapter 10 fixes that.
