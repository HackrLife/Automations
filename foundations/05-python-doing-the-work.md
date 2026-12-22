# Chapter 5: Making Python do the work

[Course home](../COURSE.md) · Back: [Chapter 4](04-python-first-steps.md) · Next: [Chapter 6, first steps in n8n](06-n8n-first-steps.md)

**[Open this chapter as a notebook in Colab](https://colab.research.google.com/github/HackrLife/Automations/blob/main/foundations/05-python-doing-the-work.ipynb)**

**Time:** 60 minutes · **You need:** a browser

## Why this matters

In chapter 4 you handled one value at a time. A calculator can do that. The point of code is to do the same thing to a thousand rows and make the same decision every time. That takes five more ideas.

## Theory

<!-- setup
def check(name, test, hint):
    try:
        right = bool(test())
    except Exception:
        right = False
    print(f"{name}: correct" if right else f"{name}: not yet. {hint}")
-->

### Idea 5: a list holds many things in order

Square brackets make a list.

```python
quantities = [10, 6, 4, 12]
print(len(quantities))
print(sum(quantities))
print(quantities[0])
print(quantities[:2])
```

```text
4
32
10
[10, 6]
```

`len` counts the items and `sum` adds them. Python counts from **0**, so `quantities[0]` is the first item. `[:2]` means "the first two".

### Idea 6: a dictionary holds labelled values

Curly brackets make a dictionary. You look things up by label. It looks like the JSON in chapter 1 because it is the same idea.

```python
order = {"customer": "Corner Cup", "quantity": 6, "unit_price": 18.5, "paid": "no"}
print(order["customer"])
print(order["quantity"] * order["unit_price"])
```

```text
Corner Cup
111.0
```

One dictionary is one row. A table is a list of dictionaries:

```python
orders = [
    {"customer": "Corner Cup", "quantity": 6, "unit_price": 18.5, "paid": "no"},
    {"customer": "Station Cafe", "quantity": 8, "unit_price": 26, "paid": "yes"},
    {"customer": "Mina's Bakery", "quantity": 4, "unit_price": 21, "paid": "no"},
]
print(len(orders), "orders")
print(orders[1]["customer"])
```

```text
3 orders
Station Cafe
```

### Idea 7: a loop repeats a job for every item

```python
for order in orders:
    total = order["quantity"] * order["unit_price"]
    print(order["customer"], total)
```

```text
Corner Cup 111.0
Station Cafe 208
Mina's Bakery 84
```

Read it aloud: "for each order in orders, work out the total and print it". Two details matter:

- The first line ends with a **colon**.
- The lines that repeat are pushed in by **four spaces**. That is how Python knows which lines belong to the loop.

`order` is a name you choose. Each time round, it holds the next row.

### Idea 8: an if makes a decision

```python
for order in orders:
    if order["paid"] == "no":
        print("Remind", order["customer"])
    else:
        print("Thank", order["customer"])
```

```text
Remind Corner Cup
Thank Station Cafe
Remind Mina's Bakery
```

One equals sign stores a value. **Two** ask a question: are these the same? Everyone mixes them up at first.

| Written | Means |
| --- | --- |
| `==` | is the same as |
| `!=` | is not the same as |
| `>` and `<` | is more than, is less than |
| `>=` and `<=` | is at least, is at most |
| `and`, `or`, `not` | join questions together |
| `in` | is somewhere inside |

### The pattern you will use most

Start with nothing, go through the rows, and add to it when the row matches.

```python
owed = 0
for order in orders:
    if order["paid"] == "no":
        owed = owed + order["quantity"] * order["unit_price"]
print(f"We are owed ${owed}")
```

```text
We are owed $195.0
```

### Idea 9: a function is a job with a name

When you do something more than once, give it a name. `def` creates it, the brackets say what it needs, and `return` hands back the answer.

```python
def order_total(order):
    return order["quantity"] * order["unit_price"]


print(order_total(orders[0]))
print(order_total(orders[1]))
```

```text
111.0
208
```

Nothing happens when you define a function. It runs when you call it by name with brackets. Every script in this course is a handful of small functions called in order, which is very like the nodes in n8n.

### When something might fail

Some rows will be bad. `try` attempts a job, and `except` says what to do if it fails, so one bad row can't stop the rest.

```python
for typed in ["10", "ten", "6"]:
    try:
        print(int(typed) * 2)
    except ValueError:
        print(f"'{typed}' needs checking")
```

```text
20
'ten' needs checking
12
```

This is "fix or flag" from chapter 3, written in code.

## Practice

**1.** Store the number of bags across all three `orders` in `bags`.

```python exercise
bags = 0
# write a loop here
```

<!-- check
check("Question 1", lambda: bags == 18, "Loop over orders and add order['quantity'] to bags each time")
-->

<details>
<summary>See the answer</summary>

```python solution
bags = 0
for order in orders:
    bags = bags + order["quantity"]
```
</details>

**2.** Make a list called `big` with the names of customers who ordered 6 bags or more. `big.append(x)` adds `x` to a list.

```python exercise
big = []
# write a loop with an if inside it
```

<!-- check
check("Question 2", lambda: big == ["Corner Cup", "Station Cafe"], "Inside the loop: if order['quantity'] >= 6: big.append(order['customer'])")
-->

<details>
<summary>See the answer</summary>

```python solution
big = []
for order in orders:
    if order["quantity"] >= 6:
        big.append(order["customer"])
```
</details>

**3.** Write a function `clean_price` that turns `"$1,250.00"` into `1250.0`.

```python exercise
def clean_price(text):
    return ...
```

<!-- check
check("Question 3", lambda: clean_price("$1,250.00") == 1250.0 and clean_price("$21.00") == 21.0, "Use .replace() twice, once for $ and once for the comma, then float()")
-->

<details>
<summary>See the answer</summary>

```python solution
def clean_price(text):
    return float(text.replace("$", "").replace(",", ""))
```
</details>

### Now read a real script

Open [`clean_data.py`](clean_data.py), the program behind the notebook in chapter 3. This is one of its functions:

<!-- insert python: read_yes_no -->
```python
def read_yes_no(value):
    answer = tidy_text(value).lower()
    if answer in ("yes", "y", "true", "paid"):
        return "yes"
    if answer in ("no", "n", "false", "unpaid"):
        return "no"
    raise ValueError(f"'{value}' is not a yes or a no")
```
<!-- end -->

You know every piece of it:

- `def` gives the job a name, and `value` is what it needs.
- `tidy_text(value).lower()` removes stray spaces and capitals, so `Yes`, `YES` and ` yes` all match.
- `in (...)` asks whether the answer is one of those four words.
- `raise` is new. It stops and reports a problem, and the code that called this function catches it with `except` and flags the row.

Find `RULES` at the top of the file. It is a dictionary, and it is the data dictionary from chapter 2 written for a computer.

## Test yourself

<details>
<summary>1. What is <code>[5, 8, 2][1]</code>?</summary>

`8`. Counting starts at 0.
</details>

<details>
<summary>2. What is the difference between <code>paid = "no"</code> and <code>paid == "no"</code>?</summary>

The first stores the text. The second asks whether they match, and gives `True` or `False`.
</details>

<details>
<summary>3. A loop prints the final total ten times when you wanted it once. What happened?</summary>

The `print` line is pushed in, so it belongs to the loop. Move it back to the left edge.
</details>

<details>
<summary>4. You wrote a function and nothing happened. Why?</summary>

You defined it and never called it. Write its name with brackets.
</details>

<details>
<summary>5. Why wrap <code>int(typed)</code> in a <code>try</code>?</summary>

One value that isn't a number would stop the whole run. With `try`, you flag it and carry on.
</details>

## Practice work

Write the program Harbour Lane needs: a list of who to remind, with how much each one owes. Use this data, which has a trap in it.

```python exercise
rows = [
    {"customer": " corner cup ", "quantity": "6", "unit_price": "$18.50", "paid": "no"},
    {"customer": "Station Cafe", "quantity": "8", "unit_price": "26", "paid": "yes"},
    {"customer": "Harbour Kiosk", "quantity": "ten", "unit_price": "18.50", "paid": "no"},
    {"customer": "mina's bakery", "quantity": "4", "unit_price": "$21.00", "paid": "no"},
]
reminders = []
to_check = []
# go through the rows and fill both lists
```

- `reminders` should hold one sentence for each unpaid order, such as `Corner Cup owes $111.00`.
- `to_check` should hold the name of any customer whose numbers can't be read.

Give yourself time. Get the loop printing each name first, then add one thing at a time.

<!-- check
check("Reminders", lambda: reminders == ["Corner Cup owes $111.00", "Mina's Bakery owes $84.00"], "Clean the name and numbers first, then use if row['paid'] == 'no'. Capitalise every word, not only the first")
check("To check", lambda: to_check == ["Harbour Kiosk"], "Put the number conversion inside try, and append to to_check inside except")
-->

<details>
<summary>See one solution</summary>

```python solution
rows = [
    {"customer": " corner cup ", "quantity": "6", "unit_price": "$18.50", "paid": "no"},
    {"customer": "Station Cafe", "quantity": "8", "unit_price": "26", "paid": "yes"},
    {"customer": "Harbour Kiosk", "quantity": "ten", "unit_price": "18.50", "paid": "no"},
    {"customer": "mina's bakery", "quantity": "4", "unit_price": "$21.00", "paid": "no"},
]
reminders = []
to_check = []


def clean_name(text):
    words = []
    for word in text.split():
        words.append(word.capitalize())
    return " ".join(words)


for row in rows:
    customer = clean_name(row["customer"])
    try:
        quantity = int(row["quantity"])
        price = float(row["unit_price"].replace("$", ""))
    except ValueError:
        to_check.append(customer)
        continue
    if row["paid"] == "no":
        reminders.append(f"{customer} owes ${quantity * price:.2f}")
```

`continue` means "leave this row and go to the next one". `" ".join(words)` glues a list back together with spaces.
</details>

**You have done it well if** the two lists come out right and you can explain every line to somebody else.

Keep the [Python cheat sheet](python-cheatsheet.txt) open while you work through the use cases.
