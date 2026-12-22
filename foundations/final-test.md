# Final test

[Course home](../COURSE.md) · Back: [Chapter 10](10-n8n-run-it-by-itself.md) · Next: [the first use case](../news-tracker/lesson.md)

**Time:** about an hour · **You need:** Colab for part 2

There are 20 questions, two from each chapter, and one project. Write all your answers down before you open any of them.

**How did you do?** With 16 or more, go on to the use cases. Between 11 and 15, read the chapters you got wrong again. With 10 or fewer, do the "Copy these three first" part of every chapter once more. It is the quickest way to improve.

## Part 1: 20 questions

**Chapter 1**

<details>
<summary>1. Write this as JSON: "Leo booked a haircut for $45 and has confirmed."</summary>

`{ "client": "Leo", "service": "Haircut", "price": 45, "confirmed": "yes" }`. Your labels may be different. The words need quotes and `45` doesn't.
</details>

<details>
<summary>2. In a table of orders, what is one row and what is one column?</summary>

One row is one order. One column is one fact about every order.
</details>

**Chapter 2**

<details>
<summary>3. A box says "6 House Blend, paid". What is wrong with it?</summary>

It holds three facts: how many, which coffee and whether it is paid. Each needs its own box.
</details>

<details>
<summary>4. Why does each row need its own number?</summary>

Two rows can look the same. The number tells you which one you mean.
</details>

**Chapter 3**

<details>
<summary>5. Keep, fix or flag: a price of <code>$21.00</code>?</summary>

Fix. Take off the `$`.
</details>

<details>
<summary>6. Keep, fix or flag: a date of 31 November?</summary>

Flag. There is no such day, and you would have to guess the right one.
</details>

**Chapter 4**

<details>
<summary>7. Put these in order: save, read, change.</summary>

Read, change, save.
</details>

<details>
<summary>8. What should you write down before you run a pipeline?</summary>

How many rows you expect to come out.
</details>

**Chapter 5**

<details>
<summary>9. What does <code>print("2" + "2")</code> show?</summary>

`22`. They are text, so they are stuck together.
</details>

<details>
<summary>10. How do you turn the text <code>"18.50"</code> into a number?</summary>

`float("18.50")`
</details>

**Chapter 6**

<details>
<summary>11. Which three things do you change to use the pipeline on another file?</summary>

The file to read, the question to ask and the file to save.
</details>

<details>
<summary>12. What does <code>for row in rows:</code> mean?</summary>

Go through the rows one at a time, and call each one `row`.
</details>

**Chapter 7**

<details>
<summary>13. 50 rows in, 44 ready. How many should be on the "to check" list?</summary>

6, if there were no repeats.
</details>

<details>
<summary>14. What does <code>"-5".isdigit()</code> give you?</summary>

`False`, because of the minus sign.
</details>

**Chapter 8**

<details>
<summary>15. Which kind of question does the adding pattern answer?</summary>

"How much for each ______?" or "how many for each ______?"
</details>

<details>
<summary>16. How do you check your totals?</summary>

Add up the small ones. They should match the big one.
</details>

**Chapter 9**

<details>
<summary>17. <code>answer["orders"][0]["customer"]</code> gives you what?</summary>

The customer in the first order.
</details>

<details>
<summary>18. What are <code>try</code> and <code>except</code> for?</summary>

They tell the pipeline what to do if something goes wrong, such as a website that doesn't answer.
</details>

**Chapter 10**

<details>
<summary>19. Five items go into a box that sends an email. How many emails go out?</summary>

Five.
</details>

<details>
<summary>20. Which box starts a workflow at 8 every morning, and what else must you do?</summary>

A Schedule Trigger. You must also switch the workflow on.
</details>

## Part 2: one project

A friend runs a small gym. She says: **"People keep forgetting to pay, and I don't know how much I'm owed."**

Here is her list. She typed it herself.

```
member,plan,fee,paid
 Ana,Monthly,$60,YES
Ben ,Weekly,$20,no
Cara,Monthly,sixty,No
 Dev,Monthly,$60,NO
Eve,Weekly,$20,no
Finn,Weekly,$20,Yes
```

Do all of it in one notebook:

1. **Plan** it. Answer the five questions from chapter 4.
2. **Guess** how many rows will be ready, to check and unpaid.
3. **Save** the list as `gym.csv`. Paste it into a text file, or into a spreadsheet and download it as CSV.
4. **Clean** it. Make a ready list and a to-check list.
5. **Pick** the ready rows that aren't paid and add a reminder to each.
6. **Add up** how much is owed for each plan.
7. **Save** the reminders.

<details>
<summary>What the answers should be</summary>

- 6 rows in, 5 ready, 1 to check. Cara's fee is a word.
- 3 unpaid: Ben, Dev and Eve.
- Owed: Weekly $40, Monthly $60. That is $100 altogether, and Cara is still to be checked.
- The reminders say, for example, `Ben owes $20.00`.
</details>

<details>
<summary>See one solution</summary>

This uses the two tools from [chapter 7](07-clean-a-whole-file.md).

```py
rows = read_file("gym.csv")

# clean
ready = []
to_check = []
for row in rows:
    row["member"] = row["member"].strip()
    row["fee"] = row["fee"].replace("$", "")
    row["paid"] = row["paid"].lower()
    if row["fee"].isdigit():
        ready.append(row)
    else:
        row["why"] = "fee is not a number"
        to_check.append(row)

# pick the unpaid ones, add a reminder, add up each plan
unpaid = []
owed = {}
for row in ready:
    if row["paid"] == "no":
        row["reminder"] = f"{row['member']} owes ${float(row['fee']):.2f}"
        unpaid.append(row)
        name = row["plan"]
        owed[name] = owed.get(name, 0) + float(row["fee"])

# save
save_file("gym_reminders.csv", unpaid)
save_file("gym_to_check.csv", to_check)
print(len(rows), "in,", len(ready), "ready,", len(to_check), "to check,", len(unpaid), "unpaid")
print(owed)
```
</details>

**You have passed if** your numbers match, and you could explain each step to the friend with the gym.

You can now run a data pipeline. [Go to the use cases](../COURSE.md#part-2-use-cases).
