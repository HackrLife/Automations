# Chapter 2: Looking after data

[Course home](../COURSE.md) · Back: [Chapter 1](01-what-is-data.md) · Next: [Chapter 3, cleaning data](03-cleaning-data.md)

**Time:** 40 minutes · **You need:** a spreadsheet

## Why this matters

An automation runs while you are asleep. If two people keep two versions of a list, it will use one of them, and you may not find out which until a customer rings. Good housekeeping costs a few minutes and prevents most of that.

## Copy these three first

People write notes for themselves, and a program can't follow them. Here are three real-looking notes and the tidy row each should become. Copy the tidy version of each, and ask the same question every time: **how many facts are in this box?** One box gets one fact.

### Example 1: an order

| Messy | | |
| --- | --- | --- |
| Corner Cup (Sam, 0400 000 000) | 6 House | $111 paid |

The first box holds three facts, the second holds two, and so does the third.

| order_id | customer | contact | phone | product | quantity | total | paid |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Corner Cup | Sam | 0400 000 000 | House Blend | 6 | 111 | yes |

### Example 2: an expense

| Messy | |
| --- | --- |
| Taxi Wed + coffee | 42 + 5.50 (taxi claimed) |

This is two expenses squeezed into one row. Two things happened, so it needs two rows.

| expense_id | date | item | amount | claimed |
| --- | --- | --- | --- | --- |
| 1 | 2026-11-04 | Taxi | 42 | yes |
| 2 | 2026-11-04 | Coffee | 5.50 | no |

### Example 3: a booking

| Messy | |
| --- | --- |
| Priya haircut | Fri 3pm, coloured red |

The red meant "not confirmed", and only the person who chose the colour knew that. Give it a column.

| booking_id | client | service | date | time | confirmed |
| --- | --- | --- | --- | --- | --- |
| 1 | Priya | Haircut | 2026-11-06 | 15:00 | no |

### What was the same each time?

- One fact in each box.
- One row for each thing that happened.
- Labels a stranger would understand.
- A number at the front, so that you can always say which row you mean.
- Nothing left in a colour, a bracket or somebody's memory.

### Example 4: you fill the gaps

| Messy | |
| --- | --- |
| Dune - Sam (sam@example.com) | 3 days late!! |

| loan_id | book | borrower | ______ | days_late | returned |
| --- | --- | --- | --- | --- | --- |
| 1 | ______ | ______ | sam@example.com | ______ | ______ |

<details>
<summary>See the answer</summary>

| loan_id | book | borrower | email | days_late | returned |
| --- | --- | --- | --- | --- | --- |
| 1 | Dune | Sam | sam@example.com | 3 | no |

"Late" tells you it isn't back, so `returned` is `no`.
</details>

## Theory

### Seven habits

**1. Keep the original.** Save the file exactly as it arrived and never edit it. Work on a copy. When you make a mistake, and everyone does, you can start again.

```
orders_2026-11_raw.csv      as it arrived, never touched
orders_2026-11_clean.csv    the one you work with
```

**2. One place for the truth.** Decide which file or sheet is the real one. Everything else is a copy, and copies are never edited.

**3. One fact in each cell.** `Mina's Bakery, 0400 000 000` is two facts. Split it into `customer` and `phone`. Joining columns later is easy, and pulling them apart is slow.

**4. One table on each sheet.** Put the column names in row 1 and start the data in row 2. Leave out titles, blank rows, totals and merged cells, because each one confuses a program that expects a plain table.

**5. Names a stranger would understand.** `unit_price` is better than `price2`. Use small letters and underscores instead of spaces, since that works in every tool.

**6. An id for every row.** Two customers can share a name. An `order_id` is never repeated, so you can always say exactly which row you mean.

**7. Colour is not data.** Painting unpaid orders red helps you and tells a program nothing. Add a `paid` column.

### Write down what the columns mean

A data dictionary is a short list of what each column holds and what is allowed. This is the one for Harbour Lane Coffee:

| Column | Meaning | Type | Allowed | Can be empty? |
| --- | --- | --- | --- | --- |
| `order_id` | Our number for the order | Text | Never repeated | No |
| `order_date` | The day the order was placed | Date | Year-month-day | No |
| `customer` | The cafe's trading name | Text | Any | No |
| `product` | The coffee ordered | Text | House Blend, Single Origin, Decaf | No |
| `quantity` | Bags ordered | Number | 1 to 500 | No |
| `unit_price` | Price of one bag in dollars | Number | 1 to 200 | No |
| `paid` | Whether we have the money | Yes or no | yes, no | Yes |

The same thing for an expense:

| Column | Meaning | Type | Allowed | Can be empty? |
| --- | --- | --- | --- | --- |
| `date` | The day I paid | Date | Year-month-day | No |
| `item` | What I bought | Text | Any | No |
| `amount` | What it cost in dollars | Number | 1 to 5000 | No |
| `claimed` | Whether I have asked for it back | Yes or no | yes, no | No |

And for a booking:

| Column | Meaning | Type | Allowed | Can be empty? |
| --- | --- | --- | --- | --- |
| `client` | First name | Text | Any | No |
| `service` | What they booked | Text | Haircut, Beard trim, Colour | No |
| `date` | The day of the booking | Date | Year-month-day | No |
| `price` | Price in dollars | Number | 10 to 300 | No |
| `confirmed` | Whether they replied to say yes | Yes or no | yes, no | No |

It takes ten minutes to write. In the next chapter it becomes the list of rules for cleaning, and in the use cases it tells you what to ask a model for.

### Where to keep it

| Where | Good for | Watch out for |
| --- | --- | --- |
| A CSV file | Moving data between tools | No formatting, one table only |
| Google Sheets or Excel | Up to a few thousand rows that people edit | Anyone can type anything |
| A database | Many rows, many users, strict rules | Takes setting up |

Start with a sheet. Move when it gets slow or when people keep breaking it.

### Personal data is a responsibility

If a row can be linked to a person, treat it with care. Collect only what you will use, share it only with people who need it, and delete it when you have finished. Before you send it to an AI service, check that service's terms on how it uses what you send.

When you are learning or testing, use **synthetic data**, which is made up to look real. Every file in this course is synthetic. You can break it, share it and publish it without harming anyone.

## Practice

This sheet breaks at least six of the habits. Find them, then sketch a better version.

| Harbour Lane orders NOVEMBER | | | |
| --- | --- | --- | --- |
| **Who** | **What** | **$** | |
| Corner Cup (Sam, 0400 000 000) | 6 House | $111 | |
| | | | |
| Mina's | 4 decaf | 84 (paid) | |
| Corner Cup | 9 house blend | 166.50 | red = not paid |
| **TOTAL** | | **361.50** | |

<details>
<summary>See the answers</summary>

- There is a title above the column names.
- There is a blank row in the middle.
- The total sits inside the data and would be counted as an order.
- `Corner Cup (Sam, 0400 000 000)` holds three facts in one cell.
- `6 House` holds a quantity and a product together.
- `84 (paid)` holds a price and a payment status.
- Payment is shown by colour.
- There is no `order_id` and no date.
- One customer is written `Mina's` and the names of the products vary.

A better version uses the columns in the data dictionary above, with one row for each order.
</details>

## Test yourself

<details>
<summary>1. A supplier sends a price list. What is the first thing you do with it?</summary>

Save it untouched, with a name that says it is the original. Then make a copy to work on.
</details>

<details>
<summary>2. Two customers are both called "Corner Cup". How do you tell them apart?</summary>

Give each customer an id and use it wherever you mean one of them.
</details>

<details>
<summary>3. Why is a total at the bottom of a data sheet a problem?</summary>

A program reads it as one more order. Your sales double and the biggest customer is called TOTAL. Put totals on another sheet.
</details>

<details>
<summary>4. You want to test an automation that emails customers. Which data do you use?</summary>

Synthetic data with your own email address in it. Testing on real customers means a mistake reaches real people.
</details>

<details>
<summary>5. What does a data dictionary give you that the column names don't?</summary>

What each column means, what values are allowed, and whether it may be empty.
</details>

## Practice work

Go back to the table you made in chapter 1.

1. Check it against the seven habits and fix what fails.
2. Write its data dictionary with the same five headings used above.
3. Add an id column.
4. Write ten rows of synthetic data that follow your dictionary.
5. Save it as `mydata_raw.csv`. In Google Sheets, that is File, Download, Comma-separated values.

**You have done it well if** someone else could add an eleventh row correctly using only your dictionary.
