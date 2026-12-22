# Chapter 4: Plan a pipeline on paper

[Course home](../COURSE.md) · Back: [Chapter 3](03-cleaning-data.md) · Next: [Chapter 5, first steps in Python](05-python-first-steps.md)

**Time:** 35 minutes · **You need:** pen and paper. No code in this chapter

## Start here

A **data pipeline** is a set of steps that data goes through, always in the same order. Data goes in at one end. Something useful comes out at the other.

You have used one today. A coffee machine takes in beans and water, does the same steps every time, and gives you coffee. A data pipeline does that with rows.

In this chapter you will be the computer. You will do three pipelines by hand, so that when you write one in code you already know what it should do.

## Copy these three first

Every plan answers the same five questions. Copy the plan, then copy the two tables under it.

### Example 1: an order

**The wish:** "I want to know who hasn't paid us."

| Question | Answer |
| --- | --- |
| 1. What goes in? | `orders.csv`. One row is one order |
| 2. Which rows do I want? | The ones where `paid` is `no` |
| 3. What do I add? | A reminder: "______ owes $______" |
| 4. What comes out? | `reminders.csv` |
| 5. When does it run? | Every Monday morning |

**In**

| customer | total | paid |
| --- | --- | --- |
| The Daily Grind | 222 | no |
| Corner Cup | 111 | yes |
| Mina's Bakery | 84 | no |

**Out**

| customer | total | paid | reminder |
| --- | --- | --- | --- |
| The Daily Grind | 222 | no | The Daily Grind owes $222 |
| Mina's Bakery | 84 | no | Mina's Bakery owes $84 |

**Count:** 3 rows in, 2 rows out.

### Example 2: an expense

**The wish:** "I want to claim back what work owes me."

| Question | Answer |
| --- | --- |
| 1. What goes in? | `expenses.csv`. One row is one expense |
| 2. Which rows do I want? | The ones where `claimed` is `no` |
| 3. What do I add? | A note: "Claim $______ for ______" |
| 4. What comes out? | `to_claim.csv` |
| 5. When does it run? | On the last day of the month |

**In**

| item | amount | claimed |
| --- | --- | --- |
| Taxi | 42 | no |
| Team lunch | 87 | yes |
| Printer paper | 12 | no |

**Out**

| item | amount | claimed | note |
| --- | --- | --- | --- |
| Taxi | 42 | no | Claim $42 for Taxi |
| Printer paper | 12 | no | Claim $12 for Printer paper |

**Count:** 3 rows in, 2 rows out.

### Example 3: a booking

**The wish:** "I want to check who is really coming."

| Question | Answer |
| --- | --- |
| 1. What goes in? | `bookings.csv`. One row is one booking |
| 2. Which rows do I want? | The ones where `confirmed` is `no` |
| 3. What do I add? | A message: "Hi ______, is your ______ still on?" |
| 4. What comes out? | `messages.csv` |
| 5. When does it run? | Every day at 4 in the afternoon |

**In**

| client | service | confirmed |
| --- | --- | --- |
| Priya | haircut | no |
| Tom | beard trim | yes |
| Aisha | colour | no |

**Out**

| client | service | confirmed | message |
| --- | --- | --- | --- |
| Priya | haircut | no | Hi Priya, is your haircut still on? |
| Aisha | colour | no | Hi Aisha, is your colour still on? |

**Count:** 3 rows in, 2 rows out.

### What was the same each time?

You went down the table one row at a time. For each row you asked one question. If the answer was yes, you copied the row and added something. If it was no, you moved on.

That is exactly what the computer will do.

### Example 4: you fill the gaps

**The wish:** "I want our library books back."

| Question | Answer |
| --- | --- |
| 1. What goes in? | `loans.csv`. One row is one ______ |
| 2. Which rows do I want? | The ones where ______ is ______ |
| 3. What do I add? | A message: "______, please return ______" |
| 4. What comes out? | ______ |
| 5. When does it run? | ______ |

**In**

| book | borrower | returned |
| --- | --- | --- |
| Dune | Sam | no |
| Emma | Grace | yes |
| Beloved | Omar | no |

Now write the **out** table and the count.

<details>
<summary>See the answer</summary>

1. One row is one loan.
2. The ones where `returned` is `no`.
3. "Sam, please return Dune"
4. Any clear name, such as `book_reminders.csv`.
5. Your choice. Once a week makes sense.

| book | borrower | returned | message |
| --- | --- | --- | --- |
| Dune | Sam | no | Sam, please return Dune |
| Beloved | Omar | no | Omar, please return Beloved |

3 rows in, 2 rows out.
</details>

## Theory

### The three steps

Every pipeline has the same three steps. In the next chapters you will see these words again and again.

| Step | What happens | In the coffee machine |
| --- | --- | --- |
| **Read** | Get the data | Beans and water go in |
| **Change** | Clean it, pick rows, add things up | Grind and brew |
| **Save** | Put the result somewhere | Coffee goes in the cup |

Your five questions fit into them. Question 1 is **read**. Questions 2 and 3 are **change**. Question 4 is **save**. Question 5 is when to press the button.

### Four kinds of change

The middle step is where the work is. There are only four common kinds:

| Kind | Order | Expense | Booking | Chapter |
| --- | --- | --- | --- | --- |
| **Pick** rows | Unpaid ones | Ones to claim | Not confirmed | 6 |
| **Clean** values | Take off the `$` | Take off the word `dollars` | Remove extra spaces | 7 |
| **Add** something to a row | A reminder | A note | A message | 6 |
| **Sum up** many rows | Sales for each product | Cost for each type | Money for each service | 8 |

You can use one kind or all four. Do the cleaning first, because the other three trust the data to be right.

### Guess the count before you run it

Before you press the button, write down how many rows should come out. If you expect 2 and get 0, something is wrong, and you know at once. A wrong answer looks just as neat as a right one, so the count is your best friend.

### Never write over the original

Read from one file and save to a **different** one. If the pipeline makes a mess, you still have what you started with and you can run it again.

### A wish is not a plan

"I want to be on top of my bills" can't be built. Nobody can say when it is done. Ask the five questions until each one has an answer that you could check.

| Wish | Plan |
| --- | --- |
| Be on top of unpaid orders | Every Monday, list orders where `paid` is `no` |
| Stop losing receipts | At month end, list expenses where `claimed` is `no` |
| Fewer people missing bookings | Each day at 4, list tomorrow's bookings where `confirmed` is `no` |

## Practice

Write the five answers for each of these.

1. **The order.** "I want to thank anyone who spends more than $200."
2. **The expense.** "I want to see everything that cost more than $50, to find the receipts."
3. **The booking.** "I want a list of just the haircuts, for the person who cuts hair."

<details>
<summary>See the answers</summary>

Your file names and times can be different.

| | 1. Order | 2. Expense | 3. Booking |
| --- | --- | --- | --- |
| In | `orders.csv`, one row is one order | `expenses.csv`, one row is one expense | `bookings.csv`, one row is one booking |
| Which rows | `total` is more than 200 | `amount` is more than 50 | `service` is `haircut` |
| Add | "Thank you, ______" | Nothing | Nothing |
| Out | `thank_you.csv` | `find_receipts.csv` | `haircuts.csv` |
| When | Every Friday | Month end | Every morning |

Adding nothing is fine. Picking the right rows is often enough.

Using the tables above, 1 gives you The Daily Grind, 2 gives you the team lunch, and 3 gives you Priya.
</details>

## Test yourself

<details>
<summary>1. What are the three steps of every pipeline?</summary>

Read, change, save.
</details>

<details>
<summary>2. You expect 12 rows and get 0. What do you do?</summary>

Stop and look. Check that the question matches the data. For example, you may have asked for `no` when the file says `No`.
</details>

<details>
<summary>3. Why save to a new file?</summary>

So that the original is safe and you can try again.
</details>

<details>
<summary>4. Your data is messy and you want to pick rows. Which do you do first?</summary>

Clean it. If some rows say `no` and others say `NO`, picking `no` will miss some.
</details>

<details>
<summary>5. Which of the four kinds of change is this: "how much did we sell of each coffee?"</summary>

Sum up. Many rows become one row for each coffee.
</details>

<details>
<summary>6. What is missing from this plan? "Read bookings.csv, pick the ones not confirmed, save messages.csv."</summary>

When it runs.
</details>

## Practice work

Use your own table from chapter 1.

1. Write a wish, in one sentence that starts "I want".
2. Answer the five questions.
3. Do it by hand. Write the **out** table.
4. Write the count: ______ rows in, ______ rows out.

**You have done it well if** a friend could follow your plan and get the same **out** table without asking you anything.

Keep the plan. In chapter 6 you will make the computer do it.
