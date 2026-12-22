# Chapter 1: What data is

[Course home](../COURSE.md) · Next: [Chapter 2, looking after data](02-looking-after-data.md)

**Time:** 25 minutes · **You need:** nothing, though a spreadsheet helps

## Why this comes first

Every automation in this course does the same three things: it takes some data in, changes it, and sends it somewhere. When one goes wrong, the cause is usually the data and not the code. Learn to look at data properly and the rest becomes much easier.

## Theory

### Data is a record of something that happened

Harbour Lane Coffee is an invented company that sells coffee beans to cafes. We will use it all the way through these chapters. On Monday, The Daily Grind orders ten bags. Someone writes it down:

> The Daily Grind, ten bags of House Blend, $18.50 each, paid

That note is data. It is easy for you to read and hard for a computer, because nothing says which part is the customer and which is the price.

### Tables give data a shape

Put the same order in a table and every value has a label:

| order_id | order_date | customer | product | quantity | unit_price | paid |
| --- | --- | --- | --- | --- | --- | --- |
| 1001 | 2026-11-02 | The Daily Grind | House Blend | 10 | 18.50 | yes |
| 1002 | 2026-11-03 | Corner Cup | House Blend | 6 | 18.50 | yes |

- A **row** is one thing. Here, one order.
- A **column** is one fact about every thing. Here, the customer or the price.
- A **value** is what sits where they meet.

Before you use any table, finish this sentence: "One row is one ______." If you can't, stop and find out. Many wrong totals come from someone thinking a row was a customer when it was an order.

### Values come in types

| Type | Example | What you can do with it |
| --- | --- | --- |
| Text | `Corner Cup` | Search it, join it, compare it |
| Number | `18.50` | Add, multiply, compare sizes |
| Date | `2026-11-03` | Sort by time, count days between |
| Yes or no | `yes` | Split a list in two |
| Empty | | Notice it, and find out why |

The type decides what is possible. `18.50` can be added up. `$18.50 each` is text, so a computer will either refuse to add it or quietly skip it.

Some values look like numbers and are not. A phone number or an order number is a name made of digits. Nobody needs the average of their order numbers. Store these as text, or a phone number that starts with 0 will lose the 0.

### Data comes in three shapes

- **Tables**, such as a spreadsheet or a CSV file. A CSV is a table saved as plain text, with commas between the values.
- **Labelled data**, such as JSON. Each value carries its own label, and one record can hold a list inside it. n8n and most online services use it.
- **Loose text**, such as an email, a review or a headline. The meaning is there with no labels at all. This is where AI helps: it can read loose text and hand back a table.

Here is order 1001 as CSV and as JSON. Both hold the same facts.

```
order_id,customer,quantity
1001,The Daily Grind,10
```

```json
{ "order_id": 1001, "customer": "The Daily Grind", "quantity": 10 }
```

JSON has only a few rules. Curly brackets hold one record, square brackets hold a list, a label and its value are joined by a colon, and text goes in double quotes.

## Practice

Open [`data/orders_clean.csv`](data/orders_clean.csv). GitHub shows it as a table.

1. Finish the sentence: "One row is one ______."
2. Name the type of each of the seven columns.
3. Which column would you add up, and which would you never add up?
4. Write the last row as JSON.

<details>
<summary>See the answers</summary>

1. One row is one order.
2. `order_id` is text made of digits, `order_date` is a date, `customer` and `product` are text, `quantity` and `unit_price` are numbers, and `paid` is a yes or no.
3. You would add up `quantity`. You would never add up `order_id`. Adding up `unit_price` gives a number with no meaning, because it ignores how many bags were sold.
4. One correct answer:

```json
{ "order_id": 1016, "order_date": "2026-11-17", "customer": "Station Cafe", "product": "House Blend", "quantity": 11, "unit_price": 18.5, "paid": "yes" }
```
</details>

## Test yourself

<details>
<summary>1. A sheet has one row per customer per month. How many rows will 20 customers make in a year?</summary>

240, if every customer appears every month. A row here is "one customer in one month", not one customer.
</details>

<details>
<summary>2. A cell contains <code>12 kg</code>. What type is it, and what would you change?</summary>

It is text. Keep the number on its own and put the unit in the column name: `weight_kg` with the value `12`.
</details>

<details>
<summary>3. Is a postcode a number?</summary>

No. You never do sums with it, and some start with 0. Store it as text.
</details>

<details>
<summary>4. Which of these is loose text: a bank statement in CSV, a customer complaint by email, a calendar event?</summary>

The complaint. The other two arrive with labels attached.
</details>

<details>
<summary>5. What is wrong with this JSON? <code>{ "customer": Corner Cup, "quantity": 6 }</code></summary>

`Corner Cup` is text and needs double quotes: `"Corner Cup"`.
</details>

## Practice work

Pick something you deal with each week, such as expenses, bookings or job applications.

1. Write one real example as a sentence, the way you would tell a friend.
2. Turn it into a table with five to seven columns and make up three rows.
3. Under each column, write its type.
4. Write "One row is one ______" above the table.
5. Write the first row as JSON.

Keep it. You will use it again in the next two chapters.

**You have done it well if** a friend can read any single value and tell you what it means without asking.
