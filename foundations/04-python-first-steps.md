# Chapter 4: First steps in Python

[Course home](../COURSE.md) · Back: [Chapter 3](03-cleaning-data.md) · Next: [Chapter 5, your first data pipeline](05-python-doing-the-work.md)

**[Open this chapter as a notebook in Colab](https://colab.research.google.com/github/HackrLife/Automations/blob/main/foundations/04-python-first-steps.ipynb)** and work through it there. You can run every example, and it marks your answers.

**Time:** 45 minutes · **You need:** a browser and a Google account. There is nothing to install

## Start here

You have never written code, and you won't need much. This course teaches enough Python to move data from one file to another and tidy it on the way. That takes four small skills in this chapter and one pattern in the next. You can leave the rest of Python alone.

**How to run code.** In the notebook, code sits in grey boxes called cells. Click inside one and press **Shift and Enter**. The result appears underneath.

The first time, Colab warns that the notebook was not written by Google. It says this about every notebook opened from GitHub. Click **Run anyway**.

You can't break anything. If it goes wrong, close the tab and open the link again.

<!-- setup
def check(name, test, hint):
    try:
        right = bool(test())
    except Exception:
        right = False
    print(f"{name}: correct" if right else f"{name}: not yet. {hint}")
-->

## Copy these three first

Run each one. Then make a new cell with the **+ Code** button, type the same thing out yourself and run that. You don't need to understand it yet.

### Example 1: an order

```python
customer = "The Daily Grind"
quantity = 10
unit_price = 18.50
total = quantity * unit_price
print(customer, "owes", total)
```

```text
The Daily Grind owes 185.0
```

### Example 2: an expense

```python
item = "Taxi"
trips = 2
cost = 42
total = trips * cost
print(item, "cost", total)
```

```text
Taxi cost 84
```

### Example 3: a booking

```python
client = "Priya"
hours = 2
rate = 45
total = hours * rate
print(client, "will pay", total)
```

```text
Priya will pay 90
```

### What was the same each time?

1. Give each fact a name, using one `=`.
2. Words have quotes and numbers don't, exactly as in JSON.
3. `*` means multiply.
4. `print` shows the answer on the screen.

### Example 4: you fill the gaps

Sam's library book is 3 days late and the fine is $2 a day. Replace each `...` and run the cell. Then run **Check my answer** below it.

```python exercise
borrower = "Sam"
days_late = ...
fine_per_day = ...
total = ...
print(borrower, "owes", total)
```

<!-- check
check("Example 4", lambda: days_late == 3 and fine_per_day == 2 and total == 6, "days_late is 3, fine_per_day is 2, and total is days_late * fine_per_day")
-->

<details>
<summary>See the answer</summary>

```python solution
borrower = "Sam"
days_late = 3
fine_per_day = 2
total = days_late * fine_per_day
print(borrower, "owes", total)
```
</details>

You have written a program. Now for the four skills, each with the same three stories.

## Theory

### Skill 1: give a fact a name

One equals sign means "remember this as".

```python
# 1. the order
quantity = 10
print(quantity)

# 2. the expense
item = "Taxi"
print(item)

# 3. the booking
confirmed = "no"
print(confirmed)
```

```text
10
Taxi
no
```

A line that starts with `#` is a note for people, and Python skips it. A name can't have a space in it, so write `unit_price` and not `unit price`.

**Your turn.** Store the book title Dune under the name `book`.

```python exercise
book = ...
```

<!-- check
check("Skill 1", lambda: book == "Dune", 'Words need quotes: "Dune"')
-->

<details>
<summary>See the answer</summary>

```python solution
book = "Dune"
```
</details>

### Skill 2: turn text into a number

Look at what happens here:

```python
print(5 + 5)
print("5" + "5")
```

```text
10
55
```

The second line has quotes, so Python sees two pieces of text and sticks them together. **Everything that comes out of a file arrives as text**, even the numbers. Before you do a sum, change it with `float()`. The name is short for "floating point", which is a number that can have a decimal.

```python
# 1. the order
print(float("18.50") * 10)

# 2. the expense
print(float("42") + float("5.50"))

# 3. the booking
print(float("45") * 2)
```

```text
185.0
47.5
90.0
```

**Your turn.** The fine arrived from a file as the text `"2"`. Multiply it by 3 days and store the answer in `fine`.

```python exercise
from_file = "2"
fine = ...
```

<!-- check
check("Skill 2", lambda: fine == 6 and not isinstance(fine, str), "Write float(from_file) * 3")
-->

<details>
<summary>See the answer</summary>

```python solution
from_file = "2"
fine = float(from_file) * 3
```
</details>

### Skill 3: tidy text

Three commands do most of the cleaning you did by hand in chapter 3. Each one goes after a dot.

```python
# 1. the order: remove spaces from both ends
print("   Corner Cup ".strip())

# 2. the expense: remove a symbol by swapping it for nothing
print("$42".replace("$", ""))

# 3. the booking: make everything small letters
print("YES".lower())
```

```text
Corner Cup
42
yes
```

You can use more than one. They run from left to right:

```python
print("  YES ".strip().lower())
print(float("$18.50".replace("$", "")) * 10)
```

```text
yes
185.0
```

**Your turn.** Tidy `"  NO "` into `no` and store it in `returned`.

```python exercise
from_file = "  NO "
returned = ...
```

<!-- check
check("Skill 3", lambda: returned == "no", "Write from_file.strip().lower()")
-->

<details>
<summary>See the answer</summary>

```python solution
from_file = "  NO "
returned = from_file.strip().lower()
```
</details>

### Skill 4: put facts into a sentence

Put an `f` before the opening quote. Then anything in curly brackets is replaced by its value.

```python
# 1. the order
customer = "Corner Cup"
owed = 111
print(f"{customer} owes ${owed}")

# 2. the expense
item = "Taxi"
print(f"Please claim: {item}")

# 3. the booking
client = "Priya"
service = "haircut"
print(f"Hi {client}, is your {service} still on?")
```

```text
Corner Cup owes $111
Please claim: Taxi
Hi Priya, is your haircut still on?
```

For money, add `:.2f` inside the brackets to show two decimal places:

```python
owed = 110.5
print(f"${owed:.2f}")
```

```text
$110.50
```

**Your turn.** Make `message` say `Sam, please return Dune`.

```python exercise
borrower = "Sam"
book = "Dune"
message = ...
```

<!-- check
check("Skill 4", lambda: message == "Sam, please return Dune", 'Write f"{borrower}, please return {book}"')
-->

<details>
<summary>See the answer</summary>

```python solution
borrower = "Sam"
book = "Dune"
message = f"{borrower}, please return {book}"
```
</details>

### When you see red

Everyone gets errors, every day, including people who do this for a living. Read the **last line** and ignore the rest.

| The last line says | What to do |
| --- | --- |
| `NameError` | Check the spelling, or run the cells above first |
| `SyntaxError` | Look for a missing quote or bracket |
| `TypeError` | You mixed text and a number. Use `float()` |
| `ValueError: could not convert string to float` | There is a `$`, a comma or a word in your number. Remove it |

## Practice

One messy value from each story. Use the skills together.

**1. The order.** Turn `"$21.00"` into a number called `price`.

```python exercise
from_file = "$21.00"
price = ...
```

<!-- check
check("Question 1", lambda: price == 21.0 and not isinstance(price, str), 'Remove the $ with .replace("$", ""), then put float( ) around it')
-->

<details>
<summary>See the answer</summary>

```python solution
from_file = "$21.00"
price = float(from_file.replace("$", ""))
```
</details>

**2. The expense.** Turn `"42 dollars"` into a number called `amount`.

```python exercise
from_file = "42 dollars"
amount = ...
```

<!-- check
check("Question 2", lambda: amount == 42 and not isinstance(amount, str), 'Replace " dollars" with nothing, then use float()')
-->

<details>
<summary>See the answer</summary>

```python solution
from_file = "42 dollars"
amount = float(from_file.replace(" dollars", ""))
```
</details>

**3. The booking.** Tidy `" Yes"` into `yes` and store it in `confirmed`.

```python exercise
from_file = " Yes"
confirmed = ...
```

<!-- check
check("Question 3", lambda: confirmed == "yes", "Use .strip() and then .lower()")
-->

<details>
<summary>See the answer</summary>

```python solution
from_file = " Yes"
confirmed = from_file.strip().lower()
```
</details>

## Test yourself

Say what each one shows before you open it.

<details>
<summary>1. <code>print("10" + "5")</code></summary>

`105`. Both are text, so they are stuck together.
</details>

<details>
<summary>2. <code>print(float("10") + float("5"))</code></summary>

`15.0`. Now they are numbers.
</details>

<details>
<summary>3. <code>print("PAID".lower())</code></summary>

`paid`
</details>

<details>
<summary>4. What is wrong with <code>unit price = 18.50</code>?</summary>

A name can't have a space. Use `unit_price`.
</details>

<details>
<summary>5. <code>float("1,250")</code> gives an error. Why?</summary>

The comma. Remove it first: `float("1,250".replace(",", ""))`.
</details>

## Practice work

Write an invoice line. These three values arrived from a form, exactly like this:

```python exercise
customer_typed = "  Mina's Bakery "
quantity_typed = "4"
price_typed = "$21.00"

customer = ...
quantity = ...
price = ...
invoice = ...
```

Make `invoice` say `Mina's Bakery owes $84.00`. Clean one value at a time and print it before you go to the next.

<!-- check
check("Practice work", lambda: invoice == "Mina's Bakery owes $84.00", "Clean each value on its own line first. For the money, write ${quantity * price:.2f}")
-->

<details>
<summary>See one solution</summary>

```python solution
customer_typed = "  Mina's Bakery "
quantity_typed = "4"
price_typed = "$21.00"

customer = customer_typed.strip()
quantity = float(quantity_typed)
price = float(price_typed.replace("$", ""))
invoice = f"{customer} owes ${quantity * price:.2f}"
```
</details>

**You have done it well if** it still works when you change the three values at the top.

Next you will do this to a whole file at once.
