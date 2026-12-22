# Chapter 4: First steps in Python

[Course home](../COURSE.md) · Back: [Chapter 3](03-cleaning-data.md) · Next: [Chapter 5, making Python do the work](05-python-doing-the-work.md)

**[Open this chapter as a notebook in Colab](https://colab.research.google.com/github/HackrLife/Automations/blob/main/foundations/04-python-first-steps.ipynb)**, where you can run every example and have your answers marked. You don't need to install anything. When Colab warns that the notebook was not written by Google, click **Run anyway**. It says this about every notebook opened from GitHub.

**Time:** 45 minutes · **You need:** a browser

## Why learn any Python

You can finish this course without writing a line of it, because the notebooks and n8n files run as they are. But a little Python lets you read what they do, change one thing and trust the result. You need far less than people expect. This chapter covers four ideas and the next covers five, and those nine are enough to read every script in the course.

## Theory

### How to read and run code

Python reads from top to bottom, one line at a time. In a notebook the code sits in boxes called cells. Click a cell and press **Shift and Enter** to run it.

<!-- setup
def check(name, test, hint):
    try:
        right = bool(test())
    except Exception:
        right = False
    print(f"{name}: correct" if right else f"{name}: not yet. {hint}")
-->

`print` shows something on the screen. It is how you ask Python what it is thinking.

```python
print("Hello, Harbour Lane")
print(10 * 18.50)
```

```text
Hello, Harbour Lane
185.0
```

Anything after a `#` is a note for people. Python ignores it.

### Idea 1: give a value a name

One equals sign means "remember this as".

```python
quantity = 10
unit_price = 18.50
total = quantity * unit_price
print(total)
```

```text
185.0
```

Read it aloud: "quantity is ten, unit price is eighteen fifty, total is quantity times unit price". A name can use letters, digits and underscores, and it can't contain spaces.

If you change `quantity` later, `total` does not change by itself. Python worked it out once, when it reached that line. Run the line again to update it.

### Idea 2: every value has a type

These are the types from chapter 1, under Python's names.

| Type | Python calls it | Example |
| --- | --- | --- |
| Text | `str`, short for string | `"Corner Cup"` |
| Whole number | `int` | `10` |
| Number with a decimal point | `float` | `18.50` |
| Yes or no | `bool` | `True` or `False` |

Text always has quotes around it, and numbers never do. This matters more than anything else in the chapter:

```python
print(5 + 5)
print("5" + "5")
```

```text
10
55
```

With numbers, `+` adds. With text, `+` joins. Data that comes from a file usually arrives as text, so you often have to convert it first:

```python
typed = "18.50"
price = float(typed)
print(price * 2)
```

```text
37.0
```

`int("10")` makes a whole number, `float("18.50")` makes a decimal and `str(10)` makes text.

### Idea 3: text comes with tools

Put a dot after some text and you can ask it to do things.

```python
name = "  corner CUP "
print(name.strip())
print(name.strip().lower())
print("$18.50".replace("$", ""))
print("House Blend, Decaf".split(", "))
```

```text
corner CUP
corner cup
18.50
['House Blend', 'Decaf']
```

| Command | What it does |
| --- | --- |
| `.strip()` | Removes spaces from both ends |
| `.lower()` | Turns everything into small letters |
| `.capitalize()` | Makes the first letter a capital and the rest small |
| `.replace("a", "b")` | Swaps one piece of text for another |
| `.split(",")` | Cuts text into a list at every comma |

You can chain them, and they run from left to right. Those five commands do most of the text cleaning in chapter 3.

### Idea 4: put values inside a sentence

Write an `f` before the quotes and Python fills in anything inside curly brackets.

```python
customer = "Corner Cup"
owed = 111
print(f"{customer} owes ${owed}")
print(f"With tax that is ${owed * 1.1:.2f}")
```

```text
Corner Cup owes $111
With tax that is $122.10
```

The `:.2f` means "show two decimal places". Every message and email in this course is written this way.

### When it goes wrong

Everyone gets errors, including people who do this for a living. Read the **last line** first, because it says what happened.

| Last line says | Usually means |
| --- | --- |
| `NameError: name 'totl' is not defined` | A spelling mistake, or you haven't run the cell that creates it |
| `SyntaxError` | A missing quote, bracket or colon |
| `TypeError: can only concatenate str` | You tried to join text and a number. Use an f-string |
| `ValueError: could not convert string to float` | The text isn't a plain number. Look for a `$` or a comma |

## Practice

Try each one before you open the answer. In the notebook, run the box underneath and it will mark your work.

**1.** Station Cafe orders 8 bags at $26 each. Store the total as `station_total`.

```python exercise
station_total = ...
```

<!-- check
check("Question 1", lambda: station_total == 208, "Multiply 8 by 26")
-->

<details>
<summary>See the answer</summary>

```python solution
station_total = 8 * 26
```
</details>

**2.** Turn the text `"$21.00"` into a number called `decaf_price`.

```python exercise
raw = "$21.00"
decaf_price = ...
```

<!-- check
check("Question 2", lambda: decaf_price == 21.0 and not isinstance(decaf_price, str), "Replace the $ with nothing, then use float()")
-->

<details>
<summary>See the answer</summary>

```python solution
raw = "$21.00"
decaf_price = float(raw.replace("$", ""))
```
</details>

**3.** Tidy `"  hARBOUR "` into `Harbour`.

```python exercise
messy = "  hARBOUR "
tidy = ...
```

<!-- check
check("Question 3", lambda: tidy == "Harbour", "Use .strip() and then .capitalize()")
-->

<details>
<summary>See the answer</summary>

```python solution
messy = "  hARBOUR "
tidy = messy.strip().capitalize()
```
</details>

## Test yourself

Say what each one prints before you open it.

<details>
<summary>1. <code>print("10" + "5")</code></summary>

`105`. They are both text, so `+` joins them.
</details>

<details>
<summary>2. <code>print("Decaf".lower())</code></summary>

`decaf`
</details>

<details>
<summary>3. After <code>a = 5</code>, <code>b = a * 2</code>, <code>a = 100</code>, what is <code>b</code>?</summary>

`10`. It was worked out when `a` was 5.
</details>

<details>
<summary>4. What is wrong with <code>unit price = 18.50</code>?</summary>

A name can't contain a space. Use `unit_price`.
</details>

<details>
<summary>5. <code>float("1,250.00")</code> gives an error. Why, and what fixes it?</summary>

The comma. Use `float("1,250.00".replace(",", ""))`.
</details>

## Practice work

Write an invoice line. Start with these three pieces of text, exactly as they might arrive from a form:

```python exercise
customer_typed = "  mina's "
quantity_typed = "4"
price_typed = "$21.00"

invoice = ...
```

Make `invoice` say `Mina's: 4 bags at $21.00 = $84.00`. Clean each piece first, then build the sentence with an f-string.

<!-- check
check("Practice work", lambda: invoice == "Mina's: 4 bags at $21.00 = $84.00", "Clean each value on its own line, print it, then build the sentence. Use :.2f for the money")
-->

<details>
<summary>See one solution</summary>

```python solution
customer_typed = "  mina's "
quantity_typed = "4"
price_typed = "$21.00"

customer = customer_typed.strip().capitalize()
quantity = int(quantity_typed)
price = float(price_typed.replace("$", ""))
invoice = f"{customer}: {quantity} bags at ${price:.2f} = ${quantity * price:.2f}"
```
</details>

**You have done it well if** it still works when you change the three values at the top.
