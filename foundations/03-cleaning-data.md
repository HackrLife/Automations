# Chapter 3: Cleaning data

[Course home](../COURSE.md) · Back: [Chapter 2](02-looking-after-data.md) · Next: [Chapter 4, first steps in Python](04-python-first-steps.md)

**Time:** 50 minutes · **You need:** a browser. No code in this chapter

## Why this matters

Harbour Lane Coffee wants to know how much it is owed. Someone adds up the list and gets a number. The list holds an order entered twice, a price with an extra digit and a delivery of minus five bags, so the number is wrong. Nobody can tell by looking at it, and that is the danger: bad data gives an answer just as confidently as good data.

## Copy these three first

Cleaning is the same small job done over and over. Look at each value and choose one of three words:

- **Keep** it, because it is right.
- **Fix** it, because there is only one thing it could mean.
- **Flag** it, because you would have to guess. Somebody needs to check.

Copy each table, including the last column.

### Example 1: an order

| Column | Arrived as | Keep, fix or flag? | Becomes |
| --- | --- | --- | --- |
| `customer` | `   Corner Cup` | Fix. Spaces at the front | `Corner Cup` |
| `product` | `house blend` | Fix. Capitals | `House Blend` |
| `quantity` | `6` | Keep | `6` |
| `unit_price` | `$18.50` | Fix. Remove the $ | `18.50` |
| `paid` | `Yes` | Fix. Small letters | `yes` |

**Verdict:** ready to use.

### Example 2: an expense

| Column | Arrived as | Keep, fix or flag? | Becomes |
| --- | --- | --- | --- |
| `date` | `4 Nov 2026` | Fix. One date style | `2026-11-04` |
| `item` | `TAXI` | Fix. Capitals | `Taxi` |
| `amount` | `42 dollars` | Fix. Remove the word | `42` |
| `claimed` | `n` | Fix. Write it in full | `no` |

**Verdict:** ready to use.

### Example 3: a booking

| Column | Arrived as | Keep, fix or flag? | Becomes |
| --- | --- | --- | --- |
| `client` | `priya ` | Fix. Capital and a space | `Priya` |
| `service` | `Haircut` | Keep | `Haircut` |
| `date` | `31/11/2026` | **Flag.** November has 30 days | left as it is |
| `price` | *(empty)* | **Flag.** We don't know | left empty |
| `confirmed` | `no` | Keep | `no` |

**Verdict:** ask Priya. Two values need a person, so the whole row goes on the "to check" list.

### What was the same each time?

You went through one column at a time and made one decision for each. You never guessed, and one flag was enough to hold back the whole row.

### Example 4: you fill the gaps

| Column | Arrived as | Keep, fix or flag? | Becomes |
| --- | --- | --- | --- |
| `borrower` | `  sam` | ______ | ______ |
| `book` | `Dune` | ______ | ______ |
| `days_late` | `-3` | ______ | ______ |
| `returned` | `N` | ______ | ______ |

<details>
<summary>See the answer</summary>

| Column | Arrived as | Keep, fix or flag? | Becomes |
| --- | --- | --- | --- |
| `borrower` | `  sam` | Fix. Space and a capital | `Sam` |
| `book` | `Dune` | Keep | `Dune` |
| `days_late` | `-3` | **Flag.** Three days early, or a slip? | left as it is |
| `returned` | `N` | Fix. Write it in full | `no` |

**Verdict:** to check.
</details>

## Theory

### The seven usual problems

All seven are in [`data/orders_messy.csv`](data/orders_messy.csv), which is synthetic.

| Problem | In our file | What it breaks |
| --- | --- | --- |
| Same thing, different spelling | `House Blend`, `house blend`, `Hse Blend` | One product is counted as three |
| Stray spaces | `  Corner Cup` | Looks the same to you, and different to a computer |
| Mixed date styles | `2026-11-02`, `03/11/2026`, `3 Nov 2026` | Sorting and counting days |
| Numbers stored as text | `$18.50`, `ten` | Sums skip them or fail |
| Missing values | an order with no quantity | Totals come out too low |
| Repeats | order 1004, twice | Counted twice |
| Impossible values | `-5` bags, `31/11/2026` | Everything, quietly |

### Fix it, or flag it?

This is the most important idea in the chapter.

**Fix** a value when there is only one thing it could mean. `  Corner Cup` is Corner Cup. `$18.50` is 18.50.

**Flag** a value when you would have to guess. A missing quantity might be 1 or 100. Minus five might be a return or a slip of the finger. Put these rows on a separate list and ask someone who knows.

If you guess, the mistake disappears into the data and nobody will ever find it. A short list to check by hand is a good result.

### Work in this order

1. **Copy** the original and work on the copy.
2. **Look** at it. Sort each column and read the top and bottom. Odd values collect at the ends.
3. **Tidy the text:** spaces, capitals, spellings.
4. **Fix the types:** dates in one style, numbers without symbols.
5. **Remove exact repeats.** Do this after tidying, because two copies of an order can hide behind different spacing.
6. **Check the limits** in your data dictionary.
7. **Flag** whatever is left.
8. **Count:** rows in = repeats + ready + flagged. If it doesn't add up, you have lost something.

### One trap with dates

`03/11/2026` is 3 November in Sydney and 11 March in New York. The file can't tell you which. Find out where it came from, decide once, and write the decision down. Our rule is day first, because Harbour Lane is in Australia. Storing dates as `2026-11-03` removes the doubt for good.

## Practice

### By hand first

Open [`data/orders_messy.csv`](data/orders_messy.csv) in a spreadsheet, or read it here. There are 18 rows.

1. Find the order that was entered twice.
2. Find the two orders that share a number but disagree with each other.
3. List every row you would flag, with a reason.
4. Which rows can be fixed without guessing?

<details>
<summary>See the answers</summary>

1. Order 1004 is there twice with identical details, so one copy can go.
2. The two rows for order 1014 say 4 bags and 6 bags. Someone has to say which is right.
3. Eight rows need checking:

| Order | Why |
| --- | --- |
| 1005 | The price is $1,026. The usual price is 26, so it looks like a slip |
| 1006 | No quantity |
| 1007 | Minus five bags |
| 1009 | No customer |
| 1011 | November has 30 days |
| 1012 | The quantity is the word `ten` |
| 1014, both rows | They disagree |

4. The other nine only need tidying.

You might argue that `ten` obviously means 10. That is a fair rule, as long as you write it down and apply it every time.
</details>

### Then let the notebook do it

**[Open the cleaning notebook in Google Colab](https://colab.research.google.com/github/HackrLife/Automations/blob/main/foundations/clean-your-data.ipynb)**

Colab runs notebooks in your browser, and its free plan is enough for this. You need a Google account and nothing else.

1. Choose **Runtime**, then **Run all**. It starts with the Harbour Lane file.
2. Colab warns that the notebook was not written by Google, as it does for every notebook opened from GitHub. Click **Run anyway**.
3. Compare its list with yours.

You should see this:

```
18 rows in, 1 repeated, 9 ready to use, 8 to check by hand
```

18 = 1 + 9 + 8, so every row is accounted for. Of the nine clean orders, $369 is still unpaid.

## Test yourself

<details>
<summary>1. A price reads <code>2650</code> where you expect <code>26.50</code>. Fix or flag?</summary>

Flag. You are probably right about the missing point, and "probably" is a guess.
</details>

<details>
<summary>2. Why remove repeats after tidying the text and not before?</summary>

`Corner Cup` and `  corner cup` don't match until they have been tidied, so an earlier check would miss them.
</details>

<details>
<summary>3. You start with 200 rows and finish with 180 ready and 15 flagged. What do you do?</summary>

Find the missing five. They might be repeats, and you need to know that before you trust the result.
</details>

<details>
<summary>4. Two customers have the same name and different phone numbers. Is one a repeat?</summary>

Not necessarily. They might be two people, or one person with two numbers. Flag it.
</details>

<details>
<summary>5. A column has 40 empty cells out of 50. What should you ask?</summary>

Why. The form may not ask for it, or it may only apply to some people. A column that is mostly empty may not be worth keeping.
</details>

## Practice work

Use the `mydata_raw.csv` you made in chapter 2.

1. Damage a copy on purpose. Add one repeat, two date styles, a number with a symbol, a missing value and an impossible value.
2. Write down what you did, so that you know the right answer.
3. Open the cleaning notebook, choose **My own file**, type in your column names and run it.
4. Compare what it found with your list.

**You have done it well if** the notebook finds everything you planted. If it misses something, look at your rules first: a limit you never set can't be broken.

The same cleaner is ready for n8n too. You will meet it in [chapter 6](06-n8n-first-steps.md).
