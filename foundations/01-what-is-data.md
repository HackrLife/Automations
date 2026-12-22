# Chapter 1: What data is

[Course home](../COURSE.md) · Next: [Chapter 2, looking after data](02-looking-after-data.md)

**Time:** 40 minutes · **You need:** pen and paper, or any blank document

## Start here

You have never done this before, and that is fine. In this chapter you take something you would say to a friend and write it so that a computer can use it. You will copy three finished examples, fill the gaps in a fourth, then do one of your own.

**Copy first. The explanations come afterwards.** Write each example out by hand or type it. Pasting is quicker, and you learn very little from it.

## Copy these three first

Every example has the same four steps:

1. **Say it** in one sentence, as you would to a friend.
2. **Ask** what facts are in it, and give each fact a short label.
3. **Table:** the labels go on top and the facts go underneath.
4. **JSON:** the same labels and facts, written the way n8n and most websites pass them around. You say it "jay-son".

### Example 1: an order

**Step 1. Say it**

> The Daily Grind ordered 10 bags of House Blend at $18.50 each, and they have paid.

**Step 2. Ask**

| Question | Fact | Label |
| --- | --- | --- |
| Who ordered? | The Daily Grind | `customer` |
| What did they order? | House Blend | `product` |
| How many? | 10 | `quantity` |
| How much is one? | 18.50 | `unit_price` |
| Have they paid? | yes | `paid` |

**Step 3. Table**

| customer | product | quantity | unit_price | paid |
| --- | --- | --- | --- | --- |
| The Daily Grind | House Blend | 10 | 18.50 | yes |

**Step 4. JSON**

```json
{
  "customer": "The Daily Grind",
  "product": "House Blend",
  "quantity": 10,
  "unit_price": 18.50,
  "paid": "yes"
}
```

### Example 2: an expense

**Step 1. Say it**

> I took a taxi to the airport on 4 November. It cost $42 and I haven't claimed it back yet.

**Step 2. Ask**

| Question | Fact | Label |
| --- | --- | --- |
| When was it? | 4 November 2026 | `date` |
| What was it for? | Taxi to the airport | `item` |
| How much? | 42 | `amount` |
| Have I claimed it? | no | `claimed` |

**Step 3. Table**

| date | item | amount | claimed |
| --- | --- | --- | --- |
| 2026-11-04 | Taxi to the airport | 42 | no |

**Step 4. JSON**

```json
{
  "date": "2026-11-04",
  "item": "Taxi to the airport",
  "amount": 42,
  "claimed": "no"
}
```

The date is written year, month, day. Chapter 3 explains why. For now, copy the style.

### Example 3: a booking

**Step 1. Say it**

> Priya booked a haircut for 6 November at 3 in the afternoon. It is $45, and she hasn't confirmed.

**Step 2. Ask**

| Question | Fact | Label |
| --- | --- | --- |
| Who booked? | Priya | `client` |
| What for? | Haircut | `service` |
| Which day? | 6 November 2026 | `date` |
| What time? | 3 in the afternoon | `time` |
| How much? | 45 | `price` |
| Has she confirmed? | no | `confirmed` |

**Step 3. Table**

| client | service | date | time | price | confirmed |
| --- | --- | --- | --- | --- | --- |
| Priya | Haircut | 2026-11-06 | 15:00 | 45 | no |

**Step 4. JSON**

```json
{
  "client": "Priya",
  "service": "Haircut",
  "date": "2026-11-06",
  "time": "15:00",
  "price": 45,
  "confirmed": "no"
}
```

### What was the same each time?

Look back at the three pieces of JSON. The stories are different and the punctuation is identical:

- It opens with `{` and closes with `}`.
- Every line is a label, a colon, then a fact.
- Labels always have double quotes.
- **Words, dates and times have double quotes. Numbers you would add up don't.**
- Every line ends with a comma except the last.

Those five rules are all the JSON you need for now.

### Example 4: you fill the gaps

**Step 1. Say it**

> Sam borrowed the book Dune on 2 November. It is 3 days late and he hasn't returned it.

**Step 2. Ask**

| Question | Fact | Label |
| --- | --- | --- |
| Who borrowed it? | Sam | `borrower` |
| Which book? | ______ | `book` |
| When? | 2 November 2026 | ______ |
| How many days late? | ______ | `days_late` |
| Is it back? | ______ | `returned` |

**Step 3. Table**

| borrower | book | ______ | days_late | returned |
| --- | --- | --- | --- | --- |
| Sam | ______ | 2026-11-02 | ______ | ______ |

**Step 4. JSON**

```
{
  "borrower": "Sam",
  "book": ______,
  ______: "2026-11-02",
  "days_late": ______,
  "returned": ______
}
```

<details>
<summary>See the answer</summary>

| borrower | book | date | days_late | returned |
| --- | --- | --- | --- | --- |
| Sam | Dune | 2026-11-02 | 3 | no |

```json
{
  "borrower": "Sam",
  "book": "Dune",
  "date": "2026-11-02",
  "days_late": 3,
  "returned": "no"
}
```

Your label for the date may be different, such as `borrowed_on`. That is fine as long as it is the same in the table and the JSON. Check that `3` has no quotes and that the last line has no comma.
</details>

You have now turned four stories into data. The rest of the chapter gives you the names for what you did.

## Theory


### Data is a record of something that happened

A cafe placed an order, you took a taxi, Priya booked a haircut. Writing it down made it data. You could follow the sentence straight away. A computer can't, because nothing in a sentence says which word is the customer and which number is the price. The labels do that job.

### Rows, columns and values

One order is a table with one row. Real tables have many:

| customer | product | quantity | unit_price | paid |
| --- | --- | --- | --- | --- |
| The Daily Grind | House Blend | 10 | 18.50 | yes |
| Corner Cup | House Blend | 6 | 18.50 | yes |
| Mina's Bakery | Decaf | 4 | 21.00 | no |

- A **row** goes across. It is one thing that happened.
- A **column** goes down. It is one fact about all of them.
- A **value** is what sits in one box.

Before you use any table, finish this sentence: "One row is one ______."

| Table | One row is one |
| --- | --- |
| Example 1 | order |
| Example 2 | expense |
| Example 3 | booking |

If you can't finish the sentence, find out before you go on. Plenty of wrong totals come from someone thinking a row was a customer when it was an order.

### Values come in types

| Type | From the order | From the expense | From the booking |
| --- | --- | --- | --- |
| Text | `House Blend` | `Taxi to the airport` | `Priya` |
| Number | `10` | `42` | `45` |
| Date | | `2026-11-04` | `2026-11-06` |
| Yes or no | `yes` | `no` | `no` |

The type decides what you can do. You can add up numbers, sort dates, and split a list in two with a yes or no. `$18.50 each` is text, because of the dollar sign and the word, so a computer can't add it up.

Some values look like numbers and aren't. A phone number or an order number is a name made of digits, and nobody needs the average of their phone numbers. Treat them as text, or a phone number that starts with 0 will lose the 0.

### Many rows in JSON

One record sits in curly brackets. For several, put square brackets around the lot and a comma between them:

```json
[
  { "customer": "The Daily Grind", "quantity": 10, "paid": "yes" },
  { "customer": "Corner Cup", "quantity": 6, "paid": "yes" },
  { "customer": "Mina's Bakery", "quantity": 4, "paid": "no" }
]
```

### The same table as a file

When you save a table as a **CSV file**, it becomes plain text with commas between the values. Spreadsheets, Python and n8n can all open one. Here are the same three orders:

```
customer,quantity,paid
The Daily Grind,10,yes
Corner Cup,6,yes
Mina's Bakery,4,no
```

An email, a review or a headline is **loose text**, like your step 1 sentences. Getting from loose text to a table is what you did by hand today. In the use cases, a program or an AI model does it for you.

## Practice

Do all four steps for each of these. They get a little harder.

1. "Corner Cup ordered 6 bags of Decaf at $21 each and they haven't paid."
2. "I bought printer paper on 12 November for $12, and I've claimed it."
3. "Tom is coming for a beard trim on 6 November at 4:30 in the afternoon. It's $25 and he's confirmed."

<details>
<summary>See the answers</summary>

```json
{ "customer": "Corner Cup", "product": "Decaf", "quantity": 6, "unit_price": 21, "paid": "no" }
```

```json
{ "date": "2026-11-12", "item": "Printer paper", "amount": 12, "claimed": "yes" }
```

```json
{ "client": "Tom", "service": "Beard trim", "date": "2026-11-06", "time": "16:30", "price": 25, "confirmed": "yes" }
```

JSON can go on one line or many. The computer reads both the same way.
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

Now your own. Pick something you deal with every week: bills, bookings, job applications, football results, anything.

1. **Say** one real example, as you would to a friend.
2. **Ask** what facts are in it. Aim for four to six, and make sure one is a number and one is a yes or no.
3. Make the **table**, then make up two more rows.
4. Write the first row as **JSON**.
5. Write "One row is one ______" above the table and finish it.

Check your JSON against the five rules, one line at a time.

**You have done it well if** a friend can point at any value and tell you what it means without asking.

Keep this table. You will use it in every chapter that follows.
